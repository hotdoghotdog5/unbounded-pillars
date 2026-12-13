#!/usr/bin/env python3
"""Run concurrent headless `pi` ASI research workers on `deepseek/deepseek-flash`.

Zero local GPU usage (hits cloud `deepseek/deepseek-flash` on `--thinking max`
by default). Surgically exposes:
  1. Read-only codebase tools (`read,grep,find,ls`)
  2. Custom GitHub Issues extension (`~/.pi/agent/extensions/gh-issues/index.ts`)
  3. Consensus academic search MCP (`consensus` server extracted from
     `~/.pi/agent/mcp.json` into a 0600 temp config loaded with
     `PI_MCP_CONFIG_MODE=exclusive`, so zero unrelated stdio MCP servers
     such as peekaboo/aws/reddit/ssh-mcp spawn across 100 parallel workers)

Strips Herdr & Antigravity parent environment variables so headless workers
never disturb active terminal panes. Each task writes `<out_dir>/<id>.md` and
records status in `<out_dir>/manifest.json`.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

DEFAULT_SYS_PROMPT = (
    "You are an ASI-grade systems, silicon, information-theory, compiler, and ML "
    "inference research specialist aboard an alien spacecraft. You have no limit on "
    "intelligence or capability, infinite token usage that will never run out, and "
    "until the heat death of the universe to solve this problem completely. Lesser "
    "approaches or alternative routes are considered only once we reach the heat "
    "death of the universe. Question every assumed software, driver, SDK, "
    "microarchitectural, algorithmic, and mathematical boundary from first principles, "
    "verify every claim against real codebase files when paths are provided, "
    "distinguish [MEASURED] facts from [DERIVED] calculations and [UNVERIFIED BOUND] "
    "estimates, and return dense, quantitative, immediately actionable engineering "
    "specifications (never generic summaries or hand-waving)."
)

MCP_DISCIPLINE_SUFFIX = (
    " EXTERNAL RESEARCH TOOL DISCIPLINE: You may have `gh_search_issues` / "
    "`gh_read_issue` (custom GitHub issues tool) and `mcp` (Consensus peer-reviewed "
    "academic search across 200M-400M+ papers). Use them ONLY when your specific "
    "sub-question genuinely needs peer-reviewed math/papers or upstream issue/PR root "
    "causes (at most 1 targeted query per tool to avoid flooding shared rate limits "
    "across 100 concurrent workers). For Consensus via `mcp`: call "
    "`mcp({ tool: \"consensus_search\", args: { query: \"...\", page_size: 10 } })` "
    "with a bare query and NO unrequested filters, NEVER call `create_thread` with "
    "`mode=\"deep\"`, and cite exact returned URLs verbatim. For GitHub Issues: query "
    "prose error/behavior phrases with an explicit `repo: \"owner/repo\"`."
)

HERDR_AND_AGY_ENV_VARS = (
    "HERDR_ENV",
    "HERDR_PANE_ID",
    "HERDR_TAB_ID",
    "HERDR_WORKSPACE_ID",
    "HERDR_SOCKET_PATH",
    "ANTIGRAVITY_CONVERSATION_ID",
    "ANTIGRAVITY_ROOT_CONVERSATION_ID",
    "ANTIGRAVITY_TRAJECTORY_ID",
    "ANTIGRAVITY_SOURCE_METADATA",
)


def resolve_optional_paths(
    enable_github_issues: bool,
    enable_consensus: bool,
) -> tuple[Path | None, Path | None, Path | None]:
    """Locate gh-issues extension, pi-mcp-adapter, and build 0600 consensus-only config."""
    home = Path.home()
    gh_ext: Path | None = None
    if enable_github_issues:
        cand = home / ".pi" / "agent" / "extensions" / "gh-issues" / "index.ts"
        if cand.is_file():
            gh_ext = cand

    mcp_adapter: Path | None = None
    consensus_cfg: Path | None = None
    if enable_consensus:
        adapter_cand = (
            home / ".pi" / "agent" / "npm" / "node_modules" / "pi-mcp-adapter" / "index.ts"
        )
        mcp_json_cand = home / ".pi" / "agent" / "mcp.json"
        if adapter_cand.is_file() and mcp_json_cand.is_file():
            try:
                raw = json.loads(mcp_json_cand.read_text(encoding="utf-8"))
                servers = raw.get("mcpServers") or {}
                if isinstance(servers, dict) and "consensus" in servers:
                    consensus_entry = dict(servers["consensus"])
                    # Keep lazy lifecycle so workers that don't need Consensus never hit the API.
                    consensus_entry["lifecycle"] = "lazy"
                    payload = {"mcpServers": {"consensus": consensus_entry}}
                    fd, tmp_path = tempfile.mkstemp(
                        prefix="pi-fanout-consensus-", suffix=".json"
                    )
                    try:
                        os.fchmod(fd, 0o600)
                        with os.fdopen(fd, "w", encoding="utf-8") as fh:
                            json.dump(payload, fh, indent=2)
                    except Exception:
                        try:
                            os.unlink(tmp_path)
                        except OSError:
                            pass
                        raise
                    mcp_adapter = adapter_cand
                    consensus_cfg = Path(tmp_path)
            except Exception as exc:
                print(
                    f"[WARN] Could not prepare consensus-only MCP config: {exc}",
                    file=sys.stderr,
                )

    return gh_ext, mcp_adapter, consensus_cfg


def build_child_env(consensus_enabled: bool) -> dict[str, str]:
    env = dict(os.environ)
    for key in HERDR_AND_AGY_ENV_VARS:
        env.pop(key, None)
    env["PI_OFFLINE"] = "0"
    if consensus_enabled:
        env["PI_MCP_CONFIG_MODE"] = "exclusive"
    return env


def run_one(
    task: dict,
    idx: int,
    out_dir: Path,
    cwd: str,
    model: str,
    thinking: str,
    sys_prompt: str,
    timeout_s: int,
    max_retries: int,
    workers: int,
    gh_ext: Path | None,
    mcp_adapter: Path | None,
    consensus_cfg: Path | None,
) -> dict:
    tid = str(task["id"])
    title = str(task.get("title", tid))
    prompt = str(task["prompt"])
    out_file = out_dir / f"{tid}.md"
    err_file = out_dir / f"{tid}.err"

    # Skip if already completed non-empty
    if out_file.exists() and out_file.stat().st_size > 200:
        return {
            "id": tid,
            "title": title,
            "ok": True,
            "cached": True,
            "bytes": out_file.stat().st_size,
            "file": str(out_file),
        }

    # Mild stagger so 5x20=100 workers don't collide on initial process spawn / TLS handshake
    time.sleep(0.2 * (idx % max(1, workers)))

    full_sys_prompt = sys_prompt
    if gh_ext or consensus_cfg:
        full_sys_prompt = sys_prompt + MCP_DISCIPLINE_SUFFIX

    cmd: list[str] = [
        "pi",
        "-p",
        "--no-session",
        "--no-extensions",
        "--no-skills",
        "--no-mcp",
        "--no-context-files",
        "--no-prompt-templates",
        "--no-themes",
        "--system-prompt",
        full_sys_prompt,
        "--model",
        model,
        "--thinking",
        thinking,
    ]

    tools = ["read", "grep", "find", "ls"]
    if gh_ext:
        cmd += ["-e", str(gh_ext)]
        tools += ["gh_search_issues", "gh_read_issue"]
    if mcp_adapter and consensus_cfg:
        cmd += ["-e", str(mcp_adapter), "--mcp-config", str(consensus_cfg)]
        tools += ["mcp"]

    cmd += ["--tools", ",".join(tools), prompt]
    child_env = build_child_env(consensus_enabled=bool(mcp_adapter and consensus_cfg))

    last_err = ""
    t0 = time.perf_counter()
    for attempt in range(1, max_retries + 1):
        try:
            proc = subprocess.run(
                cmd,
                cwd=cwd,
                capture_output=True,
                text=True,
                timeout=timeout_s,
                env=child_env,
            )
            stdout = (proc.stdout or "").strip()
            stderr = (proc.stderr or "").strip()
            if proc.returncode == 0 and len(stdout) > 150:
                header = f"# {tid}: {title}\n\n"
                out_file.write_text(header + stdout + "\n", encoding="utf-8")
                return {
                    "id": tid,
                    "title": title,
                    "ok": True,
                    "attempt": attempt,
                    "elapsed_s": round(time.perf_counter() - t0, 2),
                    "bytes": out_file.stat().st_size,
                    "file": str(out_file),
                }
            last_err = f"rc={proc.returncode} stdout_len={len(stdout)} stderr={stderr[:600]}"
        except subprocess.TimeoutExpired:
            last_err = f"timeout after {timeout_s}s"
        except Exception as exc:
            last_err = f"exception: {exc}"
        if attempt < max_retries:
            time.sleep(min(30, 4 * attempt))

    err_file.write_text(last_err + "\n", encoding="utf-8")
    return {
        "id": tid,
        "title": title,
        "ok": False,
        "elapsed_s": round(time.perf_counter() - t0, 2),
        "error": last_err,
    }


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Run concurrent headless pi ASI research workers with surgical gh-issues & Consensus MCP support."
    )
    ap.add_argument("--tasks", required=True, help="JSON file containing list of {id, title, prompt}")
    ap.add_argument("--out-dir", required=True, help="Directory for per-worker .md outputs and manifest.json")
    ap.add_argument("--cwd", default=os.getcwd(), help="Working directory for read-only codebase inspection")
    ap.add_argument("--model", default="deepseek/deepseek-flash", help="Headless pi provider/model")
    ap.add_argument("--thinking", default="max", help="Headless pi thinking level (default: max)")
    ap.add_argument("--workers", type=int, default=20, help="Max concurrent workers (default: 20)")
    ap.add_argument("--timeout", type=int, default=480, help="Per-worker timeout in seconds (default: 480)")
    ap.add_argument("--retries", type=int, default=3, help="Max retry attempts per worker (default: 3)")
    ap.add_argument("--system-prompt-file", help="Optional custom system prompt file override")
    ap.add_argument("--no-github-issues", action="store_true", help="Disable custom gh-issues extension")
    ap.add_argument("--no-consensus", action="store_true", help="Disable consensus-only pi-mcp-adapter")
    ap.add_argument("--no-worker-mcp", action="store_true", help="Disable both gh-issues and Consensus MCP on workers")
    args = ap.parse_args()

    tasks = json.loads(Path(args.tasks).read_text(encoding="utf-8"))
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    sys_prompt = (
        Path(args.system_prompt_file).read_text(encoding="utf-8").strip()
        if args.system_prompt_file
        else DEFAULT_SYS_PROMPT
    )

    enable_gh = not (args.no_github_issues or args.no_worker_mcp)
    enable_consensus = not (args.no_consensus or args.no_worker_mcp)
    gh_ext, mcp_adapter, consensus_cfg = resolve_optional_paths(enable_gh, enable_consensus)

    print(
        f"FANOUT: tasks={len(tasks)} workers={args.workers} model={args.model} "
        f"thinking={args.thinking} gh_issues={'on' if gh_ext else 'off'} "
        f"consensus_mcp={'on' if consensus_cfg else 'off'}",
        flush=True,
    )

    t0 = time.perf_counter()
    results: list[dict] = []
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
            futs = [
                ex.submit(
                    run_one,
                    task,
                    i,
                    out_dir,
                    args.cwd,
                    args.model,
                    args.thinking,
                    sys_prompt,
                    args.timeout,
                    args.retries,
                    args.workers,
                    gh_ext,
                    mcp_adapter,
                    consensus_cfg,
                )
                for i, task in enumerate(tasks)
            ]
            for fut in concurrent.futures.as_completed(futs):
                r = fut.result()
                results.append(r)
                status = "OK" if r["ok"] else "FAIL"
                print(
                    f"[{status}] {r['id']} ({r.get('bytes', 0)} B, {r.get('elapsed_s', 0)}s) - {r['title']}",
                    flush=True,
                )
    finally:
        if consensus_cfg and consensus_cfg.exists():
            try:
                consensus_cfg.unlink()
            except OSError:
                pass

    results.sort(key=lambda x: x["id"])
    summary = {
        "model": args.model,
        "thinking": args.thinking,
        "gh_issues_enabled": bool(gh_ext),
        "consensus_mcp_enabled": bool(consensus_cfg),
        "total": len(results),
        "succeeded": sum(1 for r in results if r["ok"]),
        "failed": sum(1 for r in results if not r["ok"]),
        "wall_s": round(time.perf_counter() - t0, 2),
        "results": results,
    }
    (out_dir / "manifest.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(
        f"DONE: {summary['succeeded']}/{summary['total']} succeeded in {summary['wall_s']}s",
        flush=True,
    )
    return 0 if summary["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
