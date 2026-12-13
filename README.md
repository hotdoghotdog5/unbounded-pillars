# Unbounded Pillars

An agent skill for first-principles architectural discovery and strict
zero-deviation execution on physics-floor workloads (AI inference engines,
native game ports, compilers, kernels, and low-level systems).

Modern LLMs are trained to balance implementation time and token cost against
end quality. That trade-off makes sense for everyday software (nobody wants a
scheduling app written in hand-tuned assembly with custom math libraries), but
on inference engines and game ports it acts as an invisible ceiling that keeps
frontier models pitching tiny incremental tweaks instead of 3x to 5x+
structural breakthroughs.

Unbounded Pillars removes that baked-in cost-vs-quality trade-off completely
by operating under the **Alien Spacecraft ASI Horizon**: assume you are an ASI
with no limit on intelligence or capability aboard an alien spacecraft, with
infinite token usage that will never run out, and until the heat death of the
universe (every single day from now until the heat death of the universe) to
design and fully, thoroughly pull off implementing the Pillars. Only once we
reach the heat death of the universe may we consider a lesser approach or
alternative route.

At the same time, every claim stays anchored in measured hardware reality,
first-principles math, peer-reviewed literature (Consensus MCP), upstream
issues/PRs (custom GitHub Issues MCP / `ghi`), and falsifiable A/B checks.

It runs as a proposal protocol by default. Once Pillars are determined, they
are saved into an **OS-immutable markdown lockfile** (`chmod 444` + `chflags
uchg` on macOS, explicit `NO EDITS ALLOWED` header, SHA-256 receipt in chat).
Once you approve execution, **even a minor 0.000000% deviation requires an
immediate halt before proceeding**, an explanation of the exact deviation and
reasoning in normal plain English that a working sysadmin can understand, and
waiting for your explicit response.

## What is in the skill

- [SKILL.md](./SKILL.md) defines the 8 operating rules, the Section 0 + 5-section
  proposal format, the **Immutable Pillars Lockfile Protocol**, the **0.000000%
  Sysadmin-Readable Halt-and-Wait Gate**, **Post-Compaction Full-Reload Mode**
  (after 500K manual compactions), anti-drift implementation guardrails, and
  forbidden behaviors.
- [references/asi-research-fanout.md](./references/asi-research-fanout.md)
  codifies the two-tier **5x20 Hierarchical ASI Research Fan-Out** (5 Gemini
  Neon Domain Architects each orchestrating 20 concurrent headless `pi`
  `deepseek/deepseek-flash` `--thinking max` researchers = 100 workers,
  grounded in Consensus MCP peer-reviewed literature and custom GitHub Issues
  search).
- [scripts/run_pi_fanout.py](./scripts/run_pi_fanout.py) is a reusable
  concurrent headless `pi` worker runner with surgical `gh-issues` and
  consensus-only `pi-mcp-adapter` wiring, Herdr environment isolation, stagger,
  caching, retries, and `manifest.json` output.
- [references/parallel-execution.md](./references/parallel-execution.md) covers
  post-approval execution: verifying the Immutable Pillars Lockfile, locking a
  clean baseline, single-ABI worktree isolation, mandatory coordinator diff
  review, compiling every language (including GPU shaders), a serialized FIFO
  test runner, cross-session hardware mutex coordination, and hourly
  `/deviation-audit` checks.
- [references/worked-example.md](./references/worked-example.md) provides two
  real-world calibrations: a 6-Pillar Xbox Series X native port pass (`+52.4%`
  base FPS, zero GPU errors) and Herdr Tab 7's 5x20 ASI clean-slate M5 Ultra
  `oMLX` pass (100/100 workers, 180 Consensus citations, plus lessons from its
  forensic deviation audit).

## Recommended closed-loop setup

For maximum throughput on inference engine and game port optimization, pair
this skill with:

1. **High-reasoning orchestration + 5x20 research fan-out:** Gemini 4 Neon
   (`xhigh`/`high`) subagents for architecture and implementation, plus
   headless `pi` `deepseek/deepseek-flash` (`--thinking max`) concurrent
   researchers via `scripts/run_pi_fanout.py`.
2. **External research MCPs on both `agy` and `pi`:**
   - **Consensus MCP** (`consensus-mcp` skill) to pull from 200M-400M+
     peer-reviewed papers.
   - **Custom GitHub Issues MCP / extension** (`github-issues` / `gh-issues` /
     `ghi`) to search upstream repos, closed PRs, and compiler/driver root
     causes.
3. **Immutable Original Pillars Lockfile:** Automatically created under
   `<workspace>/.unbounded-pillars/PILLARS_LOCKED_<timestamp>_<slug>.md` with
   `NO EDITS ALLOWED`, `chmod 444`, `chflags uchg`, and SHA-256 receipt.
4. **Manual compaction around 500K tokens + full reload:** Compact manually at
   ~500K tokens and immediately run:
   `/unbounded-pillars now that the session has been compacted, read the entirety of all the contents of the unbounded pillars skill into memory`
5. **Hourly independent forensic audits (`/deviation-audit` / `/audit-deviations`):**
   Invoke roughly every hour so a fresh-context Gemini 4 Neon (High) auditor
   reads 100% of the verbatim session log (never compacted context), verifies
   the Immutable Pillars Lockfile (`uchg` + SHA-256), checks actual on-disk
   files and compilers, and hands back a sysadmin-readable list of even slight
   deviations with root-cause analysis and zero-compromise recommendations.
6. **Operator dig-in on every halted deviation:** Whenever the agent halts with
   a deviation and reason, dig into its plain-English explanation and
   optimality checks to confirm there is no more optimal route before approving
   any compromise.

## Install

Clone the repository into your agent's skills directory.

For Pi:

```bash
git clone https://github.com/hotdoghotdog5/unbounded-pillars.git ~/.pi/agent/skills/unbounded-pillars
```

For Claude Code (or symlink to your Pi skills folder):

```bash
git clone https://github.com/hotdoghotdog5/unbounded-pillars.git ~/.claude/skills/unbounded-pillars
```

For other agents that follow the `SKILL.md` layout (such as Antigravity or
Codex), clone the repo into whichever skills folder your client loads.

## Usage

Invoke directly with `/unbounded-pillars`, `/unbound-pillars`, or
`/skill:unbounded-pillars`, or trigger in a prompt by asking the agent to find
the physics floor, question assumed laws from first principles, build a better
wheel, or operate as an ASI with infinite tokens until the heat death of the
universe.

You will get back a structured report saved into an OS-immutable lockfile:

0. Assumed laws broken vs. popular ideas falsified on first principles.
1. Measured baseline and verified physics floor(s).
2. Ranked audit of remaining wrappers, locks, and translation layers.
3. Clean-slate boundary check stating what to replace and what to leave alone.
4. Orthogonal Pillars ordered by dependency leverage (plus Wave 0 falsifying
   probes when needed), each with invariants and an isolated A/B test.
5. Non-double-counted staged projection table.
6. Verbatim numbered Consensus paper and GitHub issue references (when run).

Pick which Pillars to build (or all of them) and whether to run them in
parallel branches. During execution, even a 0.000000% deviation triggers an
immediate halt with a plain-English sysadmin explanation so you can dig in and
decide how to proceed.
