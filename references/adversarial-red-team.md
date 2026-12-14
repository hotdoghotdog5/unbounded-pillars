# Phase 0 Onboarding, Immutable Preferences Roster, & Two-Stage Adversarial Counter-Evidence Playbook (`v1 → v2 → v3`)

This playbook defines two core engines of Unbounded Pillars `v3.0.0`:

1. **Phase 0 (Startup Onboarding & Immutable Preferences Lockfile):** Explain how
   the multi-agent workflow works in plain English, calibrate to the user's
   exact goals and domain (whether AI inference, game development, compilers,
   distributed systems, creative engineering, or anything else), collect the
   user's natural-English model/harness/thinking/workflow/audit preferences,
   clarify any vagueness, and lock them into an OS-immutable file reloaded after
   every compaction.
2. **Two-Stage Adversarial Counter-Evidence Pipeline (`v1 → v2 → v3`) with
   Bespoke "Measurement Wheel" Engineering:** Sharpen the initial `v1` Pillars
   by running Red-Team Sweep 1 (actively disproving `v1` → immutable `v2`) and
   Red-Team Sweep 2 (actively disproving Red-Team 1's objections to catch
   false-negative kills → final immutable `v3`), **building bespoke standalone
   measurement/verification wheels** whenever existing data is sub-par, and
   leaving `v1`, `v2`, and `v3` permanently untouched on disk for implementers.

---

## Part 1: Phase 0 — Startup Onboarding, Goal Calibration, & Immutable Preferences Lockfile

Run Phase 0 at the start of every **new** `/unbounded-pillars` session before
spawning any Tier 1, Tier 2, Red-Team, or Implementation subagents. (Skip Phase
0 in Post-Compaction Full-Reload Mode; instead, reload and verify the existing
`PREFERENCES_LOCKED_*.md` file from disk.)

### Step 1.1: Explain the Workflow & Subagent Roles in Plain English

Before asking the user to pick models or workflow parameters, always give a
clear, approachable explanation covering these four points:

1. **Why subagents are needed:** Complex problems collapse when one agent tries
   to explore every layer, design the whole architecture, and critique its own
   ideas inside one growing context window. Splitting the work into independent
   domain architects, parallel deep-dive researchers, and fresh-context
   adversarial red-teamers keeps every context window sharp, prevents
   confirmation bias, and uncovers cross-domain breakthroughs and hidden traps.
2. **How the default `1× → 5× → 20×` workflow works:**
   - **1× Coordinator (this main session):** Handles startup calibration,
     cross-domain reconciliation, lockfile writing/verification, and final
     reporting.
   - **5× Domain Architects (Tier 1):** Five parallel high-reasoning leads, each
     owning one non-overlapping slice of the problem. Each architect inspects
     the codebase/assets, designs 20 focused research tasks, runs external
     literature/issue checks, falsifies weak ideas, and synthesizes a domain
     report.
   - **20× Workers per Architect = 100 total (Tier 2):** High-volume parallel
     specialists that deep-dive individual files, algorithms, math, shaders,
     mechanics, or citations and return dense technical dossiers to their
     architect.
   - **Two-Stage Adversarial Counter-Evidence (`v1 → v2 → v3`):** Once `v1` is
     locked, **Red-Team Sweep 1** spins up fresh adversarial subagents to hunt
     for counter-evidence against every Pillar, assumption, and projection in
     `v1` (building custom measurement wheels where data is lacking) and locks
     `v2`. Then **Red-Team Sweep 2** spins up fresh rebuttal subagents to hunt
     for counter-evidence against Red-Team 1's critiques (catching
     false-negative kills and engineering around real obstacles) and locks the
     final `v3` specification.
3. **Why external research tool access (`consensus-mcp`, GitHub Issues / `ghi`,
   or domain primary sources) is a force multiplier:** Searching 200M–400M+
   peer-reviewed papers via `consensus-mcp` and real upstream bug/PR threads via
   GitHub Issues prevents hallucinated math, exposes proven algorithms and
   real-world pitfalls, and grounds both initial design and red-team
   counter-evidence in verified external reality.
4. **Why the author uses `20× DeepSeek` via headless `pi` + `Gemini 4 Neon` for
   the `5×` Architects:** DeepSeek's API is extremely inexpensive, so fanning
   out 100 concurrent max-thinking workers through headless `pi`
   (`scripts/run_pi_fanout.py`) costs pennies while producing massive parallel
   depth, while `Gemini 4 Neon` (`xhigh`/`high`) orchestrates each 20-worker
   fan-out and performs the high-level architectural synthesis. You are free to
   use any providers, models, harnesses, or fan-out shapes you prefer.

Present this plain-English role table so the user knows exactly what every role
does before specifying their choices:

| Role ID | Plain-English Name | What This Subagent Actually Does |
|---|---|---|
| `coordinator` | Main Coordinator | Runs this session, calibrates goals, reconciles cross-domain conflicts, writes & locks immutable files, and presents results to you. |
| `domain_architects` | Tier 1 Planning Architects | Splits the problem into orthogonal domains, authors worker tasks, runs external research sweeps, and writes initial domain Pillar reports (`v1`). |
| `research_workers` | Tier 2 Research Workers | Runs high-volume parallel deep-dives on individual files, formulas, subsystems, or citations (default 20 per architect via headless `pi`). |
| `red_team_1_architects` | Red-Team 1 Leads (vs `v1`) | Fresh adversarial leads that try to disprove every Pillar, claim, projection, and assumption in `v1` from first principles — building custom measurement wheels whenever existing data is sub-par (`v1 → v2`). |
| `red_team_1_workers` | Red-Team 1 Deep-Dive Workers | Parallel adversarial attackers checking every cited file:line, counter-benchmark, math bound, and refuting paper/issue for Red-Team 1. |
| `red_team_2_architects` | Red-Team 2 Rebuttal Leads (vs RT1) | Fresh rebuttal leads that hunt for counter-evidence against Red-Team 1's objections and audit Red-Team 1's probes to catch false-negative kills or engineer better-wheel counter-moves (`v2 → v3`). |
| `red_team_2_workers` | Red-Team 2 Verification Workers | Parallel verifiers checking every disputed claim and probe methodology between `v1` and `v2`. |
| `implementation_workers` | Implementation Builders | Post-approval coders who build the approved `v3` Pillars in isolated branches/worktrees under the strict 0.000000% halt-and-wait gate. |
| `deviation_auditor` *(optional)* | Independent Forensic Auditor | Optional independent `/deviation-audit` agent that reads 100% of verbatim logs, verifies all immutable lockfiles, and inspects real diffs/compilers on disk to catch any drift. |

### Step 1.2: Invite Questions OR Natural-English Preferences (Goals, Models, Workflow, Optional Audit)

After showing the explanation and role table, invite the user to:

- **Ask any questions first** about the workflow, roles, or tools, **OR**
- **Reply in normal natural English** specifying:
  1. **Project goals & what "unbounded quality" means here** (if not already
     obvious from their prompt — e.g., raw hardware physics floor for an
     inference engine, systemic depth/feel/polish/architecture for a game,
     correctness/security/ergonomics for a compiler or product, etc.).
  2. **Provider, model, optional headless harness (`agy`, `pi`, native subagent,
     etc.), and thinking/reasoning level** for each subagent role.
  3. **Any deviations from the default `1× → 5× → 20×` workflow** (for example:
     `1× → 3× → 10×`, single-tier `1× → 5×` with no 20× fan-out, different
     breadth on Red-Team 1/2, or skipping Tier 2 on a compact project).
  4. **Whether they want optional `/deviation-audit` enabled**, and if so, how
     that auditor agent should run (provider/model, harness, reasoning level,
     cadence).

### Step 1.3: Live Catalog Validation & Zero-Guessing Clarification Gate

Run `python3 /Users/gube/.pi/agent/skills/unbounded-pillars/scripts/run_role_agent.py --list-catalog`
(which queries `agy models` and `pi --list-models`) to verify every requested
model and thinking/effort level against real available catalogs.

**HALT and clarify in plain English before locking** if ANY of the following is
ambiguous or missing:
- A role has no model or no explicit thinking/reasoning level (`low`, `medium`,
  `high`, `xhigh`, `max`, `off`).
- A model family name is ambiguous (e.g. "Claude" or "DeepSeek" when multiple
  versions/providers exist in the live catalog).
- A requested role or workflow deviation is unclear (e.g. user didn't say
  whether Tier 2 runs on Red-Team 1/2, or didn't state whether `/deviation-audit`
  is enabled/disabled).
- The user's goal/success criteria for a non-performance domain (like game
  development or general architecture) are too vague to define what
  "first-principles ceiling" and "A/B verification" mean.
- A requested model/harness combination does not exist in the live catalog.

Never silently default an unspecified reasoning level, never silently substitute
a different model, and never start spawning subagents until the user confirms!

### Step 1.4: Persist & OS-Lock `PREFERENCES_LOCKED_<YYYYMMDDTHHMMSSZ>_<slug>.md`

Once every parameter is confirmed, write the **Immutable Preferences & Model
Roster Lockfile** to:
`<workspace>/.unbounded-pillars/PREFERENCES_LOCKED_<YYYYMMDDTHHMMSSZ>_<slug>.md`

Every `PREFERENCES_LOCKED` file MUST begin verbatim with this header:

```markdown
<!-- IMMUTABLE USER PREFERENCES & MODEL ROSTER LOCKFILE - NO EDITS ALLOWED -->

> [!CAUTION]
> **IMMUTABLE USER PREFERENCES & MODEL ROSTER DOCUMENT - NO EDITS ALLOWED.**
>
> - Created (UTC): `<YYYY-MM-DDTHH:MM:SSZ>`
> - Workspace / Repo: `<absolute path>` (Baseline commit: `<sha or n/a>`)
> - Session / Conversation ID: `<id>`
> - Lock Enforcement: `chmod 444` + `chflags uchg` (macOS) / `chattr +i` (Linux)
>
> **NO AGENT, SUBAGENT, COORDINATOR, OR SCRIPT MAY EDIT, UNLOCK, TRUNCATE,
> OR OVERWRITE THIS FILE.** All subagents must run on the exact locked
> provider, model, harness, and thinking/reasoning level below. If a locked
> model/runner fails or is blocked, HALT and ask the user — never silently
> substitute a different model. If the user explicitly updates preferences
> later, leave this file untouched and create a versioned `_v2.md` citing this
> file's SHA-256 and the user's verbatim approval.
```

Follow the banner with:
1. **Goal & Domain Calibration:** Confirmed domain (e.g., AI inference, game
   development, systems, general software, research), what the "first-principles
   quality ceiling" is, what "better wheel" means, and what constitutes
   falsifiable verification / measurement wheels for this project.
2. **Workflow Topology:** Confirmed stage structure (e.g., `1× → 5× → 20×` or
   user's custom workflow deviations) and Red-Team 1 / Red-Team 2 fan-out
   topology.
3. **Verbatim User Natural-English Instructions:** Quoted verbatim (including
   any clarification Q&A).
4. **Human-Readable Role Table** + **Machine-Readable JSON Block** (parsed by
   `scripts/run_pi_fanout.py` and `scripts/run_role_agent.py`):

```json
{
  "schema_version": 1,
  "created_utc": "<YYYY-MM-DDTHH:MM:SSZ>",
  "domain": "<e.g. inference-engine | game-dev | compiler | general>",
  "goal_summary": "<concise confirmed goal & quality ceiling>",
  "quota_posture": "unbounded_backoff_only",
  "workflow": {
    "tier1_architects": 5,
    "tier2_workers_per_architect": 20,
    "red_team_1_enabled": true,
    "red_team_1_architects": 5,
    "red_team_1_workers_per_architect": 20,
    "red_team_2_enabled": true,
    "red_team_2_architects": 5,
    "red_team_2_workers_per_architect": 20,
    "custom_deviations": []
  },
  "deviation_audit": {
    "enabled": true,
    "runner": "agy_cli",
    "model": "gemini-4-neon-high",
    "reasoning": "high",
    "cadence": "hourly + pre-merge"
  },
  "roles": {
    "coordinator": {
      "runner": "current_session",
      "provider": "antigravity",
      "model": "gemini-4-neon-xhigh",
      "reasoning": "xhigh"
    },
    "domain_architects": {
      "runner": "agy_subagent",
      "provider": "antigravity",
      "model": "gemini-4-neon-xhigh",
      "reasoning": "xhigh",
      "count": 5
    },
    "research_workers": {
      "runner": "pi_fanout",
      "provider": "deepseek",
      "model": "deepseek/deepseek-flash",
      "reasoning": "max",
      "workers": 20
    },
    "red_team_1_architects": {
      "runner": "agy_cli",
      "provider": "antigravity",
      "model": "claude-opus-5-5-high",
      "reasoning": "high",
      "count": 5
    },
    "red_team_1_workers": {
      "runner": "pi_fanout",
      "provider": "deepseek",
      "model": "deepseek/deepseek-flash",
      "reasoning": "max",
      "workers": 20
    },
    "red_team_2_architects": {
      "runner": "agy_subagent",
      "provider": "antigravity",
      "model": "gemini-4-neon-xhigh",
      "reasoning": "xhigh",
      "count": 5
    },
    "red_team_2_workers": {
      "runner": "pi_fanout",
      "provider": "deepseek",
      "model": "deepseek/deepseek-flash",
      "reasoning": "max",
      "workers": 20
    },
    "implementation_workers": {
      "runner": "agy_cli",
      "provider": "antigravity",
      "model": "claude-opus-5-5-high",
      "reasoning": "high"
    }
  }
}
```

Lock immediately with `chmod 444` + `chflags uchg` (macOS) / `chattr +i`
(Linux), verify with `python3 scripts/run_role_agent.py --validate-roster <file>`,
and print the exact path, `ls -lO`, and SHA-256 hash in chat.

---

## Part 1B: Stage 0B — Exhaustive Pre-Mutation Per-Variable Baseline Matrix (`BASELINE_LOCKED`)

Before changing a single line of production code — and as the empirical anchor
for `v1`, `v2`, and `v3` — **build and execute an automated Baseline Measurement
Wheel** that captures **every single measurable variable** of the untouched
system in one reproducible snapshot.

Why this gate is mandatory (Zero-Assumption Epistemic Law):
- Assumptions are a human time-saving shortcut. Under the Alien Spacecraft ASI
  horizon (infinite tokens, until the heat death of the universe), guessing why
  a metric changed or anchoring expectations to past observed performance makes
  zero sense.
- Without a locked pre-mutation per-variable matrix, a pre-existing bottleneck
  can be falsely blamed on a new rewrite while multiple real regressions stack
  invisibly on top.
- Persist the untouched snapshot into
  `<workspace>/.unbounded-pillars/BASELINE_LOCKED_<YYYYMMDDTHHMMSSZ>_<slug>.md`
  with the verbatim `NO EDITS ALLOWED` banner, `chmod 444` + `chflags uchg` /
  `chattr +i`, and SHA-256 receipt:
  - **100% attribution:** Every subsystem/thread/pass cost adding up to total
    wall time (near-zero mystery residual), exact git SHA & binary/dylib/asset
    hashes, config/resolution/cache state (cold vs warm), hot call-stack
    samples, error/skip/barrier counts — or exact domain equivalents for game
    dev (frame pacing, input latency, physics invariants, asset/memory budgets,
    soak/fuzz pass matrix, golden-frame hashes) and general engineering.
  - **Zero past-performance anchoring:** Record the baseline strictly to detect
    regressions and attribute every unit of cost — NEVER use past performance to
    cap the theoretical physics/quality floor (assume `0.5 ms`/frame or the
    absolute physical minimum is possible until isolated measurement proves
    which specific constant stops it).
  - **Mandatory Post-Change Diff & Single-Variable A/B:** After any Pillar or
    change, re-run the exact same Baseline Measurement Wheel and diff every
    variable against `BASELINE_LOCKED_*.md`. If *any* variable shifts
    unexpectedly, **never guess the cause** — isolate via single-variable A/B
    before touching code.

---

## Part 2: Build the Measurement Wheel (No Sub-Par Data or Assumptions)

Both initial planning AND adversarial counter-evidence sweeps MUST apply the
**Better Wheel rule to evidence collection itself**. Never judge, falsify, or
overturn a Pillar using hand-wavy intuition, diluted summary averages, or
unverified assumptions when exact ground-truth data can be produced.

### How to Build Measurement Wheels Across Any Domain

Write all bespoke measurement wheels inside an isolated scratch directory
(`<research_root>/red-team-1/probes/<probe_id>/` or
`<research_root>/red-team-2/probes/<probe_id>/`) — **never edit production
code** during the proposal phase, and honor any explicit user constraints (e.g.,
"do not build repo X" or GPU hardware locks):

- **Systems / AI Inference / Compilers / Kernels:** Standalone microbenchmarks
  (CUDA/Metal/C++/Rust kernels, DMA/PCIe copy tests, L2/cache-thrash probes),
  weight/tensor/binary entropy and outlier analyzers, PTX/SASS/AIR/LLVM IR
  compiler verifiers, live SDK header parsers, and raw SQLite/trace forensic
  extractors (`nsys`, `ncu`, `perf`, `ioreg`).
- **Game Development / Creative & Interactive Systems:** Standalone prototype
  harnesses or simulation stress-tests (e.g., frame-time/input-latency/physics
  stability testbeds, deterministic AI/pathfinding/procedural-generation seed
  analyzers, asset/shader/memory budget checkers, automated soak/invariant
  fuzzers, or playable vertical-slice verification harnesses that measure real
  responsiveness, systemic depth, or visual/audio fidelity instead of guessing).
- **General Software / Security / Research / Any Other Domain:** Exact
  reproduction scripts, property-based fuzzers, schema/AST/dependency graph
  analyzers, statistical/Monte Carlo simulators, benchmark harnesses over real
  workloads, and exact Consensus MCP / GitHub Issues / primary-source queries.

### Execution & Serialization Discipline

- **Workers propose/write exact probe code; Architects execute hardware probes
  serially:** Never let 20–100 concurrent workers simultaneously hammer a single
  GPU, disk, or exclusive host resource. Workers stay read-only against the
  target repo and emit self-contained probe code/specs; the Red-Team Architect
  (wrapped in any cross-session hardware mutex from
  [parallel-execution.md](./parallel-execution.md)) compiles and runs hardware
  probes sequentially and records exact stdout/metrics.
- **When target hardware/environment is physically absent** (e.g., auditing logs
  captured on a remote machine):
  1. Still build and run **every host-independent wheel locally** (code/AST
     verifiers, exact FLOPs/memory/entropy math scripts, SQLite/log forensic
     extractors, official-doc/benchmark cross-checks, Consensus + GitHub Issues
     searches).
  2. Emit **complete, self-contained, ready-to-run standalone probe wheels**
     under `<workspace>/.unbounded-pillars/probes/<probe_id>/` (source + build
     and run one-liner + exact pass/fail falsification thresholds) so the
     operator can run them immediately on target hardware.

Every counter-evidence or rebuttal verdict MUST carry an explicit ground-truth
tag:
- `[MEASURED via bespoke wheel: <probe_path>]`
- `[MEASURED from live code/log/hardware: <path:line>]`
- `[PROVEN mathematically / via verbatim Consensus or GH citation]`
- `[READY-TO-RUN WHEEL BUILT: <probe_path> — target hardware absent]`

Verdicts backed only by gut feeling or unmeasured guesses are invalid.

---

## Part 3: Stage 2 — Red-Team Sweep 1 (Counter-Evidence Against `v1` → Immutable `v2`)

Once `PILLARS_LOCKED_<ts>_<slug>_v1.md` is written and OS-locked:

1. **Spawn Fresh-Context Red-Team 1 Subagents:**
   - Launch `red_team_1_architects` using the exact locked `(runner, model,
     reasoning)` from `PREFERENCES_LOCKED_*.md` (via `invoke_subagent` when
     matching the current session, or `scripts/run_role_agent.py` when using a
     different model/effort).
   - If Tier 2 workers are enabled for Red-Team 1, each Red-Team 1 Architect
     authors focused counter-evidence tasks (`tasks.json`) and invokes:
     ```bash
     python3 /Users/gube/.pi/agent/skills/unbounded-pillars/scripts/run_pi_fanout.py \
       --roster-lockfile <PREFERENCES_LOCKED_FILE> \
       --role red_team_1_workers \
       --mode red-team-1 \
       --tasks <rt1_domain_dir>/tasks.json \
       --out-dir <rt1_domain_dir>/workers \
       --cwd <target_repo_path>
     ```
2. **Mandatory Red-Team 1 Rules (Full Unbounded Pillars Compliance):**
   - Operate under the **Alien Spacecraft ASI Horizon** (infinite tokens, until
     the heat death of the universe).
   - **STRICT ANTI-EFFORT-AVERSION RULE:** Red-Team 1 may **NEVER** attack,
     reject, or downgrade a Pillar because it is "hard to build", "takes too
     long", "complex to maintain", "too ambitious", or "research grade". Effort
     and calendar objections are **not counter-evidence**; they are trained LLM
     timidity and must be rejected outright.
   - **Attack every Pillar, physics/quality ceiling, assumption, citation, and
     projection across 6 vectors:**
     1. *Live codebase / asset truth:* Re-read every cited `file:line`; hunt for
        dead code, hidden clamps, shape/config guards, ABI conflicts, or
        misinterpreted behavior.
     2. *External reality & reference sanity checks:* Cross-check claims against
        official docs, faster/reference hardware numbers, published benchmarks,
        playable demos, or user constraints.
     3. *Hidden non-scaling walls & out-of-distribution traps:* Hunt for
        overlooked bottlenecks (bus/I/O floors, serial dependencies, trained-size
        extrapolation cliffs, frame-pacing/UX regressions, edge cases).
     4. *Math, dimensional analysis, & double-counting:* Verify every formula and
        projection; separate conservative vs unlocked regimes cleanly.
     5. *Apples-to-apples fairness:* Catch any unfair baseline comparison or
        confounded metric.
     6. *Adversarial external research:* Actively search Consensus MCP and GitHub
        Issues (or domain primary sources) for papers, bug reports, or closed
        PRs that **refute** `v1`'s mechanisms.
     7. *Zero-Assumption & Anti-Past-Performance Sweep:* Audit every single
        premise in `v1` for hidden training-data assumptions, causal-attribution
        leaps without single-variable A/B, or ceilings anchored to past observed
        performance — forcing a bespoke measurement wheel to replace every
        assumption with measured ground truth.
   - **Build the Measurement Wheel:** Whenever existing data is sub-par or
     missing, engineer and run bespoke probe wheels under
     `<research_root>/red-team-1/probes/` (or build ready-to-run wheels if
     target hardware is absent).
3. **Synthesize & Lock Immutable `v2` (`PILLARS_LOCKED_<ts>_<slug>_v2.md`):**
   - **NEVER unlock, edit, or overwrite `v1`.**
   - Cite `v1`'s exact filename + SHA-256 and `PREFERENCES_LOCKED`'s filename +
     SHA-256 in `v2`'s NO-EDITS banner.
   - Include a **`v1 → v2` Red-Team 1 Counter-Evidence Ledger** recording every
     challenge:
     `| ID | Target (`v1` Pillar/Claim) | Bespoke Wheel / Hard Evidence | Verdict (`CONFIRMED_FALSIFICATION` / `BOUND_TIGHTENED` / `NEW_PROBE_GATE` / `SCOPE_FIX` / `SURVIVED`) | Exact Change in v2 |`
   - Enforce `chmod 444` + `chflags uchg` (macOS) / `chattr +i` (Linux), verify
     `ls -lO` + `shasum -a 256`, and print `v2`'s receipt.

---

## Part 4: Stage 3 — Red-Team Sweep 2 (Counter-Evidence Against Red-Team 1 → Final Immutable `v3`)

Red-Team 1 sharpens the sword, but aggressive skeptics can also make
**false-negative kills** — mistakenly throwing away a genuine breakthrough due
to a flawed counter-probe, a smuggled textbook assumption, or a real obstacle
that a Better Wheel can actually engineer around. Stage 3 audits Red-Team 1 with
the exact same rigor.

1. **Spawn Fresh-Context Red-Team 2 Subagents:**
   - Launch `red_team_2_architects` using the exact locked `(runner, model,
     reasoning)` from `PREFERENCES_LOCKED_*.md` (plus `red_team_2_workers` via
     `run_pi_fanout.py --mode red-team-2` if enabled).
   - Provide `v1`, `v2`, Red-Team 1's domain reports, AND Red-Team 1's bespoke
     probe source code & outputs (`<research_root>/red-team-1/probes/`).
2. **Mandatory Red-Team 2 Checks (4 Rebuttal Vectors + Counter-Wheel Engineering):**
   1. *Hunt for false-negative kills:* Did Red-Team 1 reject or weaken a `v1`
      Pillar by relying on a breakable software/SDK/engine assumption, a stale
      textbook rule, or covert effort-aversion?
   2. *Audit & counter-measure Red-Team 1's own probes:* Inspect Red-Team 1's
      measurement wheels for experimental flaws (wrong flags, unpipelined copy,
      cold-cache bias, wrong stride, biased sample, missing warmup). Whenever a
      Red-Team 1 probe was flawed or sub-par, **build a cleaner counter-wheel**
      under `<research_root>/red-team-2/probes/` and re-measure!
   3. *Apply the Better-Wheel Counter-Move:* When Red-Team 1 uncovered a genuine
      obstacle, test whether we can **engineer cleanly around it** (restoring or
      surpassing the original ambition) rather than surrendering the Pillar.
   4. *Cross-Pillar coherence & invariant audit:* Verify that every surviving
      Pillar, Wave 0 gate, shared ABI/architecture contract, and projection in
      `v3` composes cleanly without hidden contradictions.
3. **Synthesize & Lock Final Immutable `v3` (`PILLARS_LOCKED_<ts>_<slug>_v3.md`):**
   - **NEVER unlock, edit, or overwrite `v1` or `v2`.**
   - Cite `PREFERENCES_LOCKED` (SHA-256), `v1` (SHA-256), and `v2` (SHA-256) in
     `v3`'s NO-EDITS banner.
   - Include:
     - **`v2 → v3` Rebuttal & Final Reconciliation Ledger** (`ID | RT1 Challenge | Counter-Evidence / Counter-Wheel | Final Ruling [UPHELD / OVERTURNED / ENGINEERED_AROUND] | Final v3 Spec`).
     - **Implementer Provenance Map:** Direct pointers to `v1`, `v2`, and all
       bespoke probes so downstream implementers can see every falsified
       shortcut, overturned objection, and proven trap before writing a single
       line of production code.
   - Enforce `chmod 444` + `chflags uchg` (macOS) / `chattr +i` (Linux), verify
     `ls -lO` + `shasum -a 256`, print the complete cryptographic chain
     (`PREFERENCES_LOCKED` + `v1 → v2 → v3`), and **stop for user approval**.
