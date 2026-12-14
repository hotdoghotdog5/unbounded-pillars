# Unbounded Pillars (`v3.0.0`)

An agent skill for first-principles architectural discovery, two-stage
adversarial counter-evidence sharpening (`v1 → v2 → v3`), and strict
zero-deviation execution across **any domain** where you want to turn off the
LLM's trained effort/time-cost vs. quality trade-off (AI inference engines,
game development, native ports, compilers, kernels, distributed systems,
creative engineering, research, and beyond).

Modern LLMs are trained to balance implementation time and token cost against
end quality. On ambitious engineering and creative systems, that baked-in lever
caps output at timid incremental patches, stripped-down compromises, and
unverified shortcuts.

Unbounded Pillars shuts that trade-off completely off via the **Alien Spacecraft
ASI Horizon** (no artificial intelligence limit, infinite token usage, until
the heat death of the universe — lesser approaches considered only once we
reach the heat death of the universe) while anchoring every claim in measured
reality, math, bespoke standalone measurement wheels, peer-reviewed literature
(`consensus-mcp`), and upstream issues/PRs (`github-issues` / `ghi`).

## What's new in `v3.0.0`

1. **Zero-Assumption Epistemic Law + Stage 0B `BASELINE_LOCKED` Per-Variable Matrix:**
   Assumptions are a human time-saving shortcut and are banned until the heat
   death of the universe — no training-data assumptions, no causal-attribution
   guesses without single-variable A/B, and no past-performance anchoring.
   Before changing a single line of production code, builds and locks an
   exhaustive per-variable baseline matrix (`BASELINE_LOCKED_*.md`) so every
   post-change diff pinpoints regressions immediately.
2. **General-purpose domain & goal calibration:** Adapts cleanly to whatever
   the user is building — from GPU physics floors on inference engines to
   gameplay feel, systemic depth, and zero-compromise architecture in game
   development — rather than forcing a performance-only lens.
2. **Phase 0 plain-English onboarding + Immutable Preferences Lockfile
   (`PREFERENCES_LOCKED_*.md`):** At startup, explains why subagents are needed,
   how `1× → 5× → 20×` works, why Consensus/GitHub Issues tool access matters,
   and why the author uses `20× DeepSeek` via headless `pi` + `Gemini 4 Neon`
   for the `5×` Architects. Lets the user ask questions first OR specify in
   natural English their goals, provider/model/optional harness/thinking level
   per role, workflow deviations, and whether optional `/deviation-audit` is
   enabled — clarifying any vagueness before OS-locking `PREFERENCES_LOCKED_*.md`
   and reloading it after every compaction.
3. **Two-Stage Adversarial Counter-Evidence Pipeline (`v1 → v2 → v3`) + "Build
   the Measurement Wheel":**
   - **`v1`** (Initial Pillars, OS-immutable)
   - **`v2`** (Red-Team Sweep 1: fresh adversarial subagents actively try to
     disprove every Pillar, assumption, and projection in `v1` under full ASI
     rules — zero effort-pruning! — **building bespoke isolated measurement
     wheels** whenever existing data is sub-par, leaving `v1` permanently
     untouched)
   - **`v3`** (Red-Team Sweep 2: fresh rebuttal subagents hunt for
     counter-evidence against Red-Team 1's objections and audit Red-Team 1's
     probes to catch false-negative kills and engineer better-wheel
     counter-moves, emitting the final binding OS-immutable `v3` plan while
     preserving `v1` and `v2` as implementer provenance!)
4. **Roster-enforced scripts:** `scripts/run_pi_fanout.py` (`--roster-lockfile`,
   `--role`, `--mode research|red-team-1|red-team-2`) and new
   `scripts/run_role_agent.py` (`--list-catalog`, `--validate-roster`, `--run`)
   prevent silent model substitution across `agy` and `pi`.

## What is in the skill

- [SKILL.md](./SKILL.md): Complete protocol (Phase 0 + 8 operating rules,
  domain-adaptive proposal sections, `PREFERENCES_LOCKED` & `v1 → v2 → v3`
  immutable lockfile chain, 0.000000% plain-English halt-and-wait gate,
  Post-Compaction Full-Reload Mode, and forbidden behaviors).
- [references/adversarial-red-team.md](./references/adversarial-red-team.md):
  Phase 0 plain-English onboarding & natural-English roster interview, "Build
  the Measurement Wheel" counter-evidence mandate, Stage 2 Red-Team 1 (`v1 → v2`),
  and Stage 3 Red-Team 2 Rebuttal (`v2 → v3`).
- [references/asi-research-fanout.md](./references/asi-research-fanout.md):
  Hierarchical multi-agent research fan-out playbook (default `1× → 5× → 20×`,
  driven by `PREFERENCES_LOCKED_*.md`, with multi-domain examples including AI
  inference, game development, and native ports).
- [scripts/run_pi_fanout.py](./scripts/run_pi_fanout.py): Concurrent headless
  `pi` worker runner with `--roster-lockfile` + `--role` enforcement,
  `--mode research|red-team-1|red-team-2`, surgical `gh-issues` and
  consensus-only `pi-mcp-adapter` wiring, Herdr/AGY env isolation, caching,
  retries, and `manifest.json` output.
- [scripts/run_role_agent.py](./scripts/run_role_agent.py): Live `agy`/`pi`
  model catalog inspector, immutable roster validator, and multi-harness role
  launcher enforcing exact locked `(runner, model, reasoning)` with zero silent
  substitution.
- [references/parallel-execution.md](./references/parallel-execution.md):
  Post-approval parallel branch/worktree execution bound to `v3` (with `v1`/`v2`
  provenance), single-ABI/contract discipline, mandatory diff review, FIFO test
  runner, cross-session hardware mutex, and optional `/deviation-audit` hook.
- [references/worked-example.md](./references/worked-example.md): Three
  real-world calibrations (Xbox Series X native port, M5 Ultra 5×20 inference
  engine pass, and Basalt dual-GPU `v1 → v2` counter-evidence stress-test) plus
  a game-development / non-performance adaptation guide.

## Version branches & GitHub Releases

Every major version is preserved on its own branch and GitHub Release so users
can pin older behavior or upgrade on demand:

- `main` / `v3.0.0` (latest): Phase 0 natural-English immutable preferences &
  model roster, general-purpose domain/goal adaptation, bespoke measurement
  wheels, and two-stage adversarial `v1 → v2 → v3` counter-evidence pipeline.
- `v2.0.0`: ASI heat-death horizon, 0.000000% halt gate, single immutable
  Pillars lockfile, 5×20 `pi` fan-out.
- `v1.0.0`: Initial Unbounded Pillars skill release.

## Install

Clone the repository into your agent's skills directory (optionally pass
`-b v2.0.0` or `-b v1.0.0` to pin an older version):

```bash
# For Pi:
git clone https://github.com/hotdoghotdog5/unbounded-pillars.git ~/.pi/agent/skills/unbounded-pillars

# For Claude Code:
git clone https://github.com/hotdoghotdog5/unbounded-pillars.git ~/.claude/skills/unbounded-pillars
```

## Usage

Invoke directly with `/unbounded-pillars`, `/unbound-pillars`, or
`/skill:unbounded-pillars` (or trigger naturally by asking the agent to find the
first-principles ceiling, build a better wheel, remove effort/time compromises,
or operate as an ASI with infinite tokens until the heat death of the universe).

1. **Phase 0:** Read the plain-English role/workflow overview, ask any questions
   or reply in natural English with your goals, models/harnesses/thinking
   levels, any workflow customizations, and optional `/deviation-audit` setup.
   The agent clarifies any vagueness and locks `PREFERENCES_LOCKED_*.md`.
2. **Proposal (`v1 → v2 → v3`):** Review the initial (`v1`), Red-Team 1
   counter-evidence (`v2`), and final Red-Team 2 reconciled (`v3`) immutable
   lockfiles (plus any bespoke measurement wheels built in `probes/`).
3. **Execution:** Pick which Pillars from `v3` (or all of them) to implement.
   Even a minor `0.000000%` deviation triggers an immediate halt with a
   plain-English explanation so you can dig in and decide.
4. **Compaction hygiene:** Manually `/compact` around `500K` tokens and
   re-invoke `/unbounded-pillars` to deterministically reload all 5 skill files,
   `PREFERENCES_LOCKED_*.md`, and the `v1 → v2 → v3` lockfile chain.
