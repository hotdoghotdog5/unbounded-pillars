#!/usr/bin/env python3
"""Roster validator, live catalog inspector, and role launcher for Unbounded Pillars v3.0.0.

Supports three sub-modes:
  1. --list-catalog:
       Queries installed `agy models` and `pi --list-models` catalogs so Phase 0
       can verify the user's natural-English model & reasoning choices against
       real available IDs before locking `PREFERENCES_LOCKED_*.md`.
  2. --validate-roster <PREFERENCES_LOCKED_*.md> [--offline] [--allow-unlocked]:
       Verifies POSIX 0444 + macOS UF_IMMUTABLE (uchg), prints SHA-256, checks
       that every defined role has explicit (runner, model, reasoning), and
       optionally checks model IDs against live `agy`/`pi` catalogs.
  3. --run --roster-lockfile <file> --role <role> --prompt-file <p> --out-file <o>:
       Launches a single subagent role (e.g., domain_architects,
       red_team_1_architects, red_team_2_architects, implementation_workers,
       deviation_auditor) on its exact locked `(runner, model, reasoning)` with
       Herdr/AGY parent env stripping and zero silent model substitution.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

# Reuse shared helpers from run_pi_fanout.py in the same scripts/ directory.
SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from run_pi_fanout import (  # noqa: E402
    HERDR_AND_AGY_ENV_VARS,
    check_lockfile_immutability,
    load_roster_from_lockfile,
    resolve_optional_paths,
)

VALID_RUNNERS = {
    "current_session",
    "agy_subagent",
    "agy_cli",
    "pi_cli",
    "pi_fanout",
    "custom_cli",
}
EFFORT_SUFFIXES = ("-none", "-minimal", "-low", "-medium", "-high", "-xhigh", "-max")


def find_bin(name: str, extra_paths: tuple[str, ...] = ()) -> str | None:
    found = shutil.which(name)
    if found:
        return found
    for cand in extra_paths:
        p = Path(cand).expanduser()
        if p.is_file() and os.access(p, os.X_OK):
            return str(p)
    return None


def fetch_agy_models(timeout: int = 25) -> list[tuple[str, str]]:
    agy = find_bin("agy", ("~/.local/bin/agy",))
    if not agy:
        return []
    try:
        proc = subprocess.run(
            [agy, "models"],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except Exception:
        return []
    out: list[tuple[str, str]] = []
    for line in (proc.stdout or "").splitlines():
        line = line.strip()
        if not line or line.lower().startswith("fetching"):
            continue
        if "\t" in line:
            mid, label = line.split("\t", 1)
            out.append((mid.strip(), label.strip()))
        else:
            parts = line.split(None, 1)
            out.append((parts[0], parts[1] if len(parts) > 1 else parts[0]))
    return out


def fetch_pi_models(timeout: int = 20) -> list[str]:
    pi_bin = find_bin("pi", ("~/bin/pi",))
    if not pi_bin:
        return []
    try:
        proc = subprocess.run(
            [pi_bin, "--list-models"],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except Exception:
        return []
    out: list[str] = []
    for line in (proc.stdout or "").splitlines():
        s = line.strip()
        if not s or s.lower().startswith("provider"):
            continue
        cols = re.split(r"\s+", s)
        if len(cols) >= 2:
            out.append(f"{cols[0]}/{cols[1]}")
    return out


def cmd_list_catalog() -> int:
    agy_models = fetch_agy_models()
    pi_models = fetch_pi_models()
    print("=== AGY MODELS (agy models) ===")
    if agy_models:
        for mid, label in agy_models:
            print(f"  {mid}\t{label}")
    else:
        print("  (agy not found or returned no models)")
    print("\n=== PI MODELS (pi --list-models) ===")
    if pi_models:
        for entry in pi_models:
            print(f"  {entry}")
    else:
        print("  (pi not found or returned no models)")
    return 0


def cmd_validate_roster(lockfile: Path, offline: bool, allow_unlocked: bool) -> int:
    if not lockfile.is_file():
        print(f"ERROR: Lockfile not found: {lockfile}", file=sys.stderr)
        return 2
    is_imm, detail, digest = check_lockfile_immutability(lockfile)
    try:
        roster = load_roster_from_lockfile(lockfile)
    except Exception as exc:
        print(f"ERROR: Invalid roster JSON in {lockfile}: {exc}", file=sys.stderr)
        return 2

    errors: list[str] = []
    if not is_imm and not allow_unlocked:
        errors.append(f"Lockfile is not OS-immutable ({detail})")

    roles = roster.get("roles")
    if not isinstance(roles, dict) or not roles:
        errors.append("Missing or empty 'roles' object")
        roles = {}

    agy_ids: set[str] = set()
    pi_ids: set[str] = set()
    if not offline:
        agy_ids = {m[0] for m in fetch_agy_models()}
        pi_ids = set(fetch_pi_models())

    for role_name, cfg in roles.items():
        if not isinstance(cfg, dict):
            errors.append(f"Role '{role_name}' must be a JSON object")
            continue
        runner = cfg.get("runner")
        model = cfg.get("model")
        reasoning = cfg.get("reasoning") or cfg.get("thinking")
        if runner not in VALID_RUNNERS:
            errors.append(f"Role '{role_name}' has invalid runner={runner!r} (valid: {sorted(VALID_RUNNERS)})")
        if not model or not isinstance(model, str):
            errors.append(f"Role '{role_name}' is missing explicit 'model'")
        if not reasoning or not isinstance(reasoning, str):
            errors.append(f"Role '{role_name}' is missing explicit 'reasoning' / thinking level")
        if not offline and isinstance(model, str):
            if runner in ("agy_cli", "agy_subagent") and agy_ids and model not in agy_ids:
                errors.append(f"Role '{role_name}' agy model {model!r} not found in live `agy models`")
            if runner in ("pi_cli", "pi_fanout") and pi_ids and model not in pi_ids:
                errors.append(f"Role '{role_name}' pi model {model!r} not found in live `pi --list-models`")

    da = roster.get("deviation_audit")
    if isinstance(da, dict) and da.get("enabled"):
        if not da.get("model") or not (da.get("reasoning") or da.get("thinking")):
            errors.append("deviation_audit.enabled=true requires explicit 'model' and 'reasoning'")

    print(f"ROSTER_LOCKFILE={lockfile.resolve()}")
    print(f"ROSTER_IMMUTABILITY={detail} (ok={is_imm})")
    print(f"ROSTER_SHA256={digest}")
    print(f"ROLES={len(roles)} ({', '.join(sorted(roles.keys()))})")
    if errors:
        print("VALIDATION=FAILED", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("VALIDATION=OK")
    return 0


def cmd_verify_lockchain(lock_dir: Path) -> int:
    if not lock_dir.is_dir():
        print(f"ERROR: Lockfile directory not found: {lock_dir}", file=sys.stderr)
        return 2
    files = sorted(
        p for p in lock_dir.glob("*.md")
        if re.match(r"^(PREFERENCES_LOCKED|BASELINE_LOCKED|PILLARS_LOCKED)_", p.name, re.I)
    )
    if not files:
        print(f"ERROR: No lockfiles found under {lock_dir}", file=sys.stderr)
        return 2
    bad = 0
    print(f"LOCKCHAIN_DIR={lock_dir.resolve()} COUNT={len(files)}")
    for p in files:
        is_imm, detail, digest = check_lockfile_immutability(p)
        head = p.read_text(encoding="utf-8", errors="replace")[:800]
        has_banner = "NO EDITS ALLOWED" in head
        ok = is_imm and has_banner
        if not ok:
            bad += 1
        print(f"  [{'OK' if ok else 'FAIL'}] {p.name} | {detail} | banner={has_banner} | sha256={digest}")
    return 0 if bad == 0 else 1


def build_clean_env(consensus_enabled: bool = False) -> dict[str, str]:
    env = dict(os.environ)
    for key in HERDR_AND_AGY_ENV_VARS:
        env.pop(key, None)
    if consensus_enabled:
        env["PI_OFFLINE"] = "0"
        env["PI_MCP_CONFIG_MODE"] = "exclusive"
    return env


def cmd_run_role(args: argparse.Namespace) -> int:
    lockfile = Path(args.roster_lockfile).resolve()
    if not lockfile.is_file():
        print(f"ERROR: Roster lockfile not found: {lockfile}", file=sys.stderr)
        return 2
    is_imm, detail, digest = check_lockfile_immutability(lockfile)
    if not is_imm and not args.allow_unlocked:
        print(
            f"ERROR: Roster lockfile is NOT OS-immutable ({detail}): {lockfile}",
            file=sys.stderr,
        )
        return 2

    roster = load_roster_from_lockfile(lockfile)
    if args.role == "deviation_auditor" and "deviation_auditor" not in (roster.get("roles") or {}):
        entry = roster.get("deviation_audit") or {}
        if not entry.get("enabled"):
            print("ERROR: deviation_audit is disabled in locked preferences.", file=sys.stderr)
            return 2
    else:
        roles = roster.get("roles") or {}
        if args.role not in roles:
            print(f"ERROR: Role '{args.role}' not found in {lockfile}", file=sys.stderr)
            return 2
        entry = roles[args.role]

    runner = str(entry.get("runner", ""))
    model = str(entry.get("model", ""))
    reasoning = str(entry.get("reasoning") or entry.get("thinking") or "")
    if not model or not reasoning:
        print(f"ERROR: Role '{args.role}' lacks explicit model or reasoning in {lockfile}", file=sys.stderr)
        return 2

    prompt_path = Path(args.prompt_file).resolve()
    if not prompt_path.is_file():
        print(f"ERROR: Prompt file not found: {prompt_path}", file=sys.stderr)
        return 2
    prompt_text = prompt_path.read_text(encoding="utf-8")

    out_path = Path(args.out_file).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cwd = str(Path(args.cwd).resolve()) if args.cwd else os.getcwd()

    if runner in ("current_session", "agy_subagent"):
        print(
            f"INFO: Role '{args.role}' is locked to runner={runner!r} "
            f"(model={model!r}, reasoning={reasoning!r}, roster_sha256={digest}).\n"
            "Invoke it via native invoke_subagent(Model='inherit') inside the matching parent session "
            "or change its runner to 'agy_cli'/'pi_cli' in a new versioned preferences lockfile.",
            file=sys.stderr,
        )
        return 3

    if runner == "agy_cli":
        agy = find_bin("agy", ("~/.local/bin/agy",))
        if not agy:
            print("ERROR: agy binary not found; refusing silent model substitution.", file=sys.stderr)
            return 2
        cmd = [agy, "--model", model]
        if not any(model.endswith(sfx) for sfx in EFFORT_SUFFIXES):
            cmd += ["--effort", reasoning]
        cmd += [
            "--disable-slash-commands",
            "--dangerously-skip-permissions",
            f"--print={prompt_text}",
        ]
        env = build_clean_env(consensus_enabled=False)
        proc = subprocess.run(
            cmd,
            cwd=cwd,
            env=env,
            capture_output=True,
            text=True,
            timeout=args.timeout if args.timeout > 0 else None,
            check=False,
        )
        out_path.write_text(proc.stdout or "", encoding="utf-8")
        if proc.stderr:
            (out_path.with_suffix(out_path.suffix + ".stderr")).write_text(proc.stderr, encoding="utf-8")
        print(f"ROLE_RUN role={args.role} runner=agy_cli model={model} reasoning={reasoning} rc={proc.returncode} out={out_path}")
        return proc.returncode

    if runner in ("pi_cli", "pi_fanout"):
        pi_bin = find_bin("pi", ("~/bin/pi",))
        if not pi_bin:
            print("ERROR: pi binary not found; refusing silent model substitution.", file=sys.stderr)
            return 2
        gh_ext, mcp_adapter, consensus_cfg = resolve_optional_paths(
            enable_github_issues=not args.no_worker_mcp,
            enable_consensus=not args.no_worker_mcp,
        )
        tools = ["read", "bash", "edit", "write", "grep", "find", "ls"] if args.allow_write else ["read", "grep", "find", "ls"]
        cmd = [
            pi_bin,
            "-p",
            "--no-session",
            "--no-extensions",
            "--no-skills",
            "--no-mcp",
            "--no-context-files",
            "--no-prompt-templates",
            "--no-themes",
            "--model",
            model,
            "--thinking",
            reasoning,
        ]
        if gh_ext:
            cmd += ["-e", str(gh_ext)]
            tools += ["gh_search_issues", "gh_read_issue"]
        if mcp_adapter and consensus_cfg:
            cmd += ["-e", str(mcp_adapter), "--mcp-config", str(consensus_cfg)]
            tools += ["mcp"]
        cmd += ["--tools", ",".join(tools), prompt_text]
        env = build_clean_env(consensus_enabled=bool(mcp_adapter and consensus_cfg))
        try:
            proc = subprocess.run(
                cmd,
                cwd=cwd,
                env=env,
                capture_output=True,
                text=True,
                timeout=args.timeout if args.timeout > 0 else None,
                check=False,
            )
        finally:
            if consensus_cfg and consensus_cfg.exists():
                try:
                    consensus_cfg.unlink()
                except OSError:
                    pass
        out_path.write_text(proc.stdout or "", encoding="utf-8")
        if proc.stderr:
            (out_path.with_suffix(out_path.suffix + ".stderr")).write_text(proc.stderr, encoding="utf-8")
        print(f"ROLE_RUN role={args.role} runner={runner} model={model} reasoning={reasoning} rc={proc.returncode} out={out_path}")
        return proc.returncode

    print(f"ERROR: Unsupported runner {runner!r} for role '{args.role}'", file=sys.stderr)
    return 2


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Unbounded Pillars v3.0.0 live catalog inspector, roster validator, and role launcher."
    )
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--list-catalog", action="store_true", help="List available agy and pi models")
    group.add_argument("--validate-roster", metavar="LOCKFILE", help="Validate a PREFERENCES_LOCKED_*.md file")
    group.add_argument("--verify-lockchain", metavar="DIR", help="Verify immutability, banner, and SHA-256 of all lockfiles in .unbounded-pillars/")
    group.add_argument("--run", action="store_true", help="Run a single locked role from --roster-lockfile")

    ap.add_argument("--offline", action="store_true", help="Skip live CLI catalog checks during --validate-roster")
    ap.add_argument("--allow-unlocked", action="store_true", help="Allow unlocked roster file (testing only)")
    ap.add_argument("--roster-lockfile", help="Path to PREFERENCES_LOCKED_*.md (for --run)")
    ap.add_argument("--role", help="Role ID to run (for --run)")
    ap.add_argument("--prompt-file", help="Path to prompt file (for --run)")
    ap.add_argument("--out-file", help="Path to save stdout report (for --run)")
    ap.add_argument("--cwd", help="Working directory for the role process")
    ap.add_argument("--timeout", type=int, default=0, help="Optional timeout in seconds (0 = unlimited)")
    ap.add_argument("--allow-write", action="store_true", help="Grant edit/write/bash tools on pi_cli (for isolated probes/coders)")
    ap.add_argument("--no-worker-mcp", action="store_true", help="Disable gh-issues and Consensus MCP on pi_cli")
    args = ap.parse_args()

    if args.list_catalog:
        return cmd_list_catalog()
    if args.validate_roster:
        return cmd_validate_roster(Path(args.validate_roster), offline=args.offline, allow_unlocked=args.allow_unlocked)
    if args.verify_lockchain:
        return cmd_verify_lockchain(Path(args.verify_lockchain))
    for req in ("roster_lockfile", "role", "prompt_file", "out_file"):
        if not getattr(args, req):
            ap.error(f"--run requires --{req.replace('_', '-')}")
    return cmd_run_role(args)


if __name__ == "__main__":
    raise SystemExit(main())
