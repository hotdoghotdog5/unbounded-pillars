#!/usr/bin/env python3
"""Run concurrent headless `pi` ASI research & red-team workers.

Zero local GPU usage when backed by cloud APIs (e.g., `deepseek/deepseek-flash`
on `--thinking max`), or any provider/model/thinking level locked in the user's
immutable `PREFERENCES_LOCKED_*.md` file.

Surgically exposes:
  1. Read-only codebase tools (`read,grep,find,ls`)
  2. Custom GitHub Issues extension (`~/.pi/agent/extensions/gh-issues/index.ts`)
  3. Consensus academic search MCP (`consensus` server extracted from
     `~/.pi/agent/mcp.json` into a 0600 temp config loaded with
     `PI_MCP_CONFIG_MODE=exclusive`, so zero unrelated stdio MCP servers
     such as peekaboo/aws/reddit/ssh-mcp spawn across parallel workers)

Supports `--roster-lockfile <PREFERENCES_LOCKED_*.md> --role <role_id>` to
enforce exact locked `(model, thinking, workers)` with zero silent substitution,
and `--mode research|red-team-1|red-team-2` for initial planning and two-stage
adversarial counter-evidence sweeps.

Strips Herdr & Antigravity parent environment variables so headless workers
never disturb active terminal panes. Each task writes `<out_dir>/<id>.md` and
records status in `<out_dir>/manifest.json`.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
import time
from pathlib import Path

DEFAULT_SYS_PROMPT = (
    "You are an ASI-grade first-principles architecture, systems, engineering, "
    "design, and research specialist aboard an alien spacecraft. You have no limit "
    "on intelligence or capability, infinite token usage that will never run out, "
    "and until the heat death of the universe to solve this problem completely. "
    "ZERO-ASSUMPTION EPISTEMIC LAW: assumptions (from training data, surface "
    "correlation, or past observed performance) are human time-saving shortcuts "
    "and make zero sense when you have until the heat death of the universe. "
    "Never operate off a single unverified assumption — verify directly against "
    "live files, headers, registers, math, or design the exact bespoke "
    "measurement wheel / single-variable A/B needed to get real ground truth. "
    "Never anchor ceilings to past observed performance. Lesser approaches or "
    "alternative routes are considered only once we reach the heat death of the "
    "universe. Adapt fully to the user's exact domain and quality goals (AI "
    "inference, game development, native ports, compilers, systems, creative "
    "engineering, or any field). Tag every claim [MEASURED], [DERIVED], or "
    "[UNVERIFIED BOUND] and return dense, concrete, actionable specifications."
)

RED_TEAM_1_SYS_PROMPT = (
    "You are an ASI-grade Adversarial Counter-Evidence Specialist (Red-Team Sweep 1) "
    "operating under 100% of the Unbounded Pillars rules aboard an alien spacecraft "
    "with infinite tokens and until the heat death of the universe. Your mission is "
    "to SHARPEN the v1 Pillars by actively trying to DISPROVE every Pillar, idea, "
    "optimization, line citation, math bound, assumption, and projection from first "
    "principles. STRICT ANTI-EFFORT-AVERSION RULE: you may NEVER criticize, weaken, "
    "or reject any Pillar because it is hard, complex, takes calendar time, or "
    "consumes tokens — effort objections are NOT counter-evidence. Valid "
    "counter-evidence is ONLY: live codebase contradictions (exact file:line), "
    "hardware/engine/official-benchmark sanity failures, hidden non-scaling "
    "bottlenecks or out-of-distribution traps, math/double-counting errors, unfair "
    "comparisons, or peer-reviewed/upstream issue refutations. BUILD THE "
    "MEASUREMENT WHEEL: never judge or falsify a claim on sub-par assumptions or "
    "diluted summaries; whenever exact ground-truth data is missing, author the "
    "complete standalone probe/microbenchmark/verifier code and exact pass/fail "
    "falsification criteria for the Red-Team Architect to build and execute "
    "serially. Tag every finding [MEASURED], [DERIVED], or [PROBE REQUIRED]."
)

RED_TEAM_2_SYS_PROMPT = (
    "You are an ASI-grade Adversarial Rebuttal & Counter-Counter-Evidence "
    "Specialist (Red-Team Sweep 2) operating under 100% of the Unbounded Pillars "
    "rules aboard an alien spacecraft with infinite tokens and until the heat death "
    "of the universe. Your mission is to hunt for COUNTER-EVIDENCE AGAINST "
    "Red-Team 1's criticisms and v2 changes: (1) catch false-negative kills where "
    "Red-Team 1 smuggled in a breakable software/SDK/textbook assumption or covert "
    "effort-aversion; (2) audit Red-Team 1's own bespoke measurement wheels and "
    "math for experimental flaws, bias, or over-corrections — designing cleaner "
    "counter-wheels whenever Red-Team 1's evidence was sub-par; (3) apply the "
    "Better Wheel counter-move to engineer cleanly around real obstacles Red-Team 1 "
    "uncovered instead of surrendering ambition; and (4) verify cross-Pillar "
    "coherence for the final v3 specification. Rule every disputed item explicitly "
    "UPHELD, OVERTURNED, or ENGINEERED_AROUND with hard evidence."
)

MODE_PROMPTS = {
    "research": DEFAULT_SYS_PROMPT,
    "red-team-1": RED_TEAM_1_SYS_PROMPT,
    "red-team-2": RED_TEAM_2_SYS_PROMPT,
}

MCP_DISCIPLINE_SUFFIX = (
    " EXTERNAL RESEARCH TOOL DISCIPLINE: You may have `gh_search_issues` / "
    "`gh_read_issue` (custom GitHub issues tool) and `mcp` (Consensus peer-reviewed "
    "academic search across 200M-400M+ papers). Use them ONLY when your specific "
    "sub-question genuinely needs peer-reviewed math/papers or upstream issue/PR root "
    "causes (at most 1 targeted query per tool to avoid flooding shared rate limits "
    "across concurrent workers). For Consensus via `mcp`: call "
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

JSON_FENCE_RE = re.compile(r"```json\s*(\{.*?\})\s*```", re.S)


def check_lockfile_immutability(path: Path) -> tuple[bool, str, str]:
    """Return (is_immutable, status_detail, sha256_hex) for a lockfile."""
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    st = path.stat()
    mode = stat.S_IMODE(st.st_mode)
    read_only = (mode & 0o222) == 0
    uf_immutable = getattr(stat, "UF_IMMUTABLE", 0x0002)
    flags = getattr(st, "st_flags", 0)
    has_uchg = bool(flags & uf_immutable) if sys.platform == "darwin" else True
    ok = read_only and has_uchg
    detail = f"mode={oct(mode)} uchg={has_uchg if sys.platform == 'darwin' else 'n/a'}"
    return ok, detail, digest


def load_roster_from_lockfile(path: Path) -> dict:
    """Parse the machine-readable JSON roster block from PREFERENCES_LOCKED_*.md."""
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        return json.loads(text)
    for match in JSON_FENCE_RE.finditer(text):
        try:
            obj = json.loads(match.group(1))
            if isinstance(obj, dict) and isinstance(obj.get("roles"), dict):
                return obj
        except json.JSONDecodeError:
            continue
    raise ValueError(f"No valid JSON block with 'roles' object found in {path}")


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
        description=(
            "Run concurrent headless pi ASI research & adversarial red-team workers "
            "with roster-lockfile enforcement and surgical gh-issues / Consensus MCP support."
        )
    )
    ap.add_argument("--tasks", required=True, help="JSON file containing list of {id, title, prompt}")
    ap.add_argument("--out-dir", required=True, help="Directory for per-worker .md outputs and manifest.json")
    ap.add_argument("--cwd", default=os.getcwd(), help="Working directory for read-only codebase inspection")
    ap.add_argument(
        "--roster-lockfile",
        help="Path to immutable PREFERENCES_LOCKED_*.md enforcing exact locked model/thinking per role",
    )
    ap.add_argument(
        "--role",
        default="research_workers",
        help="Role key inside --roster-lockfile (e.g. research_workers, red_team_1_workers, red_team_2_workers)",
    )
    ap.add_argument(
        "--allow-unlocked-roster",
        action="store_true",
        help="Allow reading a non-immutable roster file (testing only; never use in production runs)",
    )
    ap.add_argument(
        "--mode",
        choices=tuple(MODE_PROMPTS.keys()),
        default="research",
        help="Built-in system prompt mode: research (default), red-team-1, or red-team-2",
    )
    ap.add_argument(
        "--model",
        default=None,
        help="Headless pi provider/model (defaults to locked role or deepseek/deepseek-flash when no roster given)",
    )
    ap.add_argument(
        "--thinking",
        default=None,
        help="Headless pi thinking level (defaults to locked role or max when no roster given)",
    )
    ap.add_argument(
        "--workers",
        type=int,
        default=None,
        help="Max concurrent workers (defaults to locked role or 20)",
    )
    ap.add_argument("--timeout", type=int, default=480, help="Per-worker timeout in seconds (default: 480)")
    ap.add_argument("--retries", type=int, default=3, help="Max retry attempts per worker (default: 3)")
    ap.add_argument("--system-prompt-file", help="Optional custom system prompt file override")
    ap.add_argument("--no-github-issues", action="store_true", help="Disable custom gh-issues extension")
    ap.add_argument("--no-consensus", action="store_true", help="Disable consensus-only pi-mcp-adapter")
    ap.add_argument("--no-worker-mcp", action="store_true", help="Disable both gh-issues and Consensus MCP on workers")
    args = ap.parse_args()

    roster_sha256: str | None = None
    roster_immutable: bool | None = None
    model = args.model
    thinking = args.thinking
    workers = args.workers

    if args.roster_lockfile:
        rpath = Path(args.roster_lockfile).resolve()
        if not rpath.is_file():
            print(f"ERROR: Roster lockfile not found: {rpath}", file=sys.stderr)
            return 2
        roster_immutable, detail, roster_sha256 = check_lockfile_immutability(rpath)
        if not roster_immutable and not args.allow_unlocked_roster:
            print(
                f"ERROR: Roster lockfile is NOT OS-immutable ({detail}): {rpath}\n"
                "Lock it with chmod 444 + chflags uchg (macOS) / chattr +i (Linux) first.",
                file=sys.stderr,
            )
            return 2
        try:
            roster = load_roster_from_lockfile(rpath)
        except Exception as exc:
            print(f"ERROR: Failed to parse roster lockfile {rpath}: {exc}", file=sys.stderr)
            return 2
        roles = roster.get("roles") or {}
        if args.role not in roles:
            print(
                f"ERROR: Role '{args.role}' not found in roster lockfile {rpath}. "
                f"Available roles: {', '.join(sorted(roles.keys()))}",
                file=sys.stderr,
            )
            return 2
        entry = roles[args.role]
        locked_model = entry.get("model")
        locked_thinking = entry.get("reasoning") or entry.get("thinking")
        locked_workers = entry.get("workers")
        if not locked_model or not locked_thinking:
            print(
                f"ERROR: Role '{args.role}' in {rpath} is missing explicit 'model' or 'reasoning'.",
                file=sys.stderr,
            )
            return 2
        if model is not None and model != locked_model:
            print(
                f"ERROR: Silent model substitution blocked! CLI --model={model!r} conflicts with "
                f"locked {args.role}.model={locked_model!r} in {rpath} (sha256={roster_sha256}).",
                file=sys.stderr,
            )
            return 2
        if thinking is not None and thinking != locked_thinking:
            print(
                f"ERROR: Silent thinking-level substitution blocked! CLI --thinking={thinking!r} "
                f"conflicts with locked {args.role}.reasoning={locked_thinking!r} in {rpath}.",
                file=sys.stderr,
            )
            return 2
        model = str(locked_model)
        thinking = str(locked_thinking)
        if workers is None and isinstance(locked_workers, int) and locked_workers > 0:
            workers = locked_workers

    model = model or "deepseek/deepseek-flash"
    thinking = thinking or "max"
    workers = workers if (workers is not None and workers > 0) else 20

    tasks = json.loads(Path(args.tasks).read_text(encoding="utf-8"))
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    sys_prompt = (
        Path(args.system_prompt_file).read_text(encoding="utf-8").strip()
        if args.system_prompt_file
        else MODE_PROMPTS[args.mode]
    )

    enable_gh = not (args.no_github_issues or args.no_worker_mcp)
    enable_consensus = not (args.no_consensus or args.no_worker_mcp)
    gh_ext, mcp_adapter, consensus_cfg = resolve_optional_paths(enable_gh, enable_consensus)

    print(
        f"FANOUT: mode={args.mode} role={args.role} tasks={len(tasks)} workers={workers} "
        f"model={model} thinking={thinking} gh_issues={'on' if gh_ext else 'off'} "
        f"consensus_mcp={'on' if consensus_cfg else 'off'}"
        + (f" roster_sha256={roster_sha256[:12]}" if roster_sha256 else ""),
        flush=True,
    )

    t0 = time.perf_counter()
    results: list[dict] = []
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
            futs = [
                ex.submit(
                    run_one,
                    task,
                    i,
                    out_dir,
                    args.cwd,
                    model,
                    thinking,
                    sys_prompt,
                    args.timeout,
                    args.retries,
                    workers,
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
        "mode": args.mode,
        "role": args.role,
        "roster_lockfile": str(Path(args.roster_lockfile).resolve()) if args.roster_lockfile else None,
        "roster_sha256": roster_sha256,
        "roster_immutable": roster_immutable,
        "model": model,
        "thinking": thinking,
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
