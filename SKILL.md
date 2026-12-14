---
name: unbounded-pillars
description: >-
  First-principles architectural analysis, two-stage adversarial counter-evidence
  refinement (v1 -> v2 -> v3), and strict zero-deviation execution protocol that
  removes the trained LLM token/time-cost vs. quality trade-off across ANY domain
  (AI inference engines, game development, native ports, compilers, kernels,
  distributed systems, research, or general engineering). At startup explains the
  multi-agent workflow in plain English, calibrates to the user's exact goals,
  collects natural-English model/harness/thinking/workflow/audit choices (halting
  to clarify any vagueness), and locks them into an OS-immutable preferences
  file. Runs initial Pillars (v1), Red-Team Sweep 1 counter-evidence with bespoke
  measurement wheels (v2), and Red-Team Sweep 2 rebuttal/counter-counter-evidence
  (final v3) as append-only OS-immutable lockfiles, enforces a 0.000000%
  plain-English halt-and-wait execution gate, and supports deterministic
  post-compaction full reloads after 500K compactions.
metadata:
  version: 3.0.0
  domain: first-principles-architecture-and-execution
---

# Unbounded Pillars

Modern LLMs are trained to balance implementation time and token cost against
end quality. That baked-in trade-off makes sense for quick everyday chores, but
whenever you want true first-principles excellence — whether on AI inference
engines, game development, native game ports, compilers, low-level systems,
creative tools, research, or any domain where you refuse to settle for timid
compromises — it acts as an invisible ceiling that hides 3x to 5x+ structural
breakthroughs and encourages cutting corners before you even start.

This skill switches that cost-vs-quality trade-off completely off while keeping
every claim grounded in measured reality, math, bespoke verification wheels,
and external primary/peer-reviewed evidence. It adapts directly to **whatever
domain and goals the user brings** (not just raw throughput or latency — e.g.
game feel, systemic depth, architectural elegance, visual/audio fidelity,
correctness, security, or any quality ceiling the user defines).

It is a **proposal protocol by default**: do not edit production code during
analysis unless the user explicitly asks to execute right away. At startup it
locks the user's goals, workflow topology, model/harness/thinking choices, and
optional audit preferences into an **OS-immutable Preferences Lockfile**. Then
it sharpens the architecture through an **append-only OS-immutable version chain
(`v1 → v2 → v3`)**: initial Pillars (`v1`), Red-Team Sweep 1 hunting for
counter-evidence with bespoke measurement wheels (`v2`), and Red-Team Sweep 2
hunting for counter-evidence against Red-Team 1 to catch false-negative kills
(`v3`). Once approved for execution, the final locked Pillars (`v3`) become a
binding specification: even a minor **0.000000% deviation** requires an
immediate halt before proceeding, a plain-English explanation understandable by
a working sysadmin/practitioner, and waiting for the user's explicit response.

## Operating rules

0. **Startup onboarding, goal calibration, & immutable preferences lockfile (Phase 0).**
   Before spawning any research, red-team, or implementation subagents on a new
   run, follow [references/adversarial-red-team.md](./references/adversarial-red-team.md)
   Part 1:
   - **Explain clearly in plain English:** (a) why subagents are needed, (b) how
     the default `1× Coordinator → 5× Domain Architects → 20× Workers (= 100)`
     workflow works (plus Red-Team 1 & Red-Team 2), (c) why external tool access
     to peer-reviewed research (`consensus-mcp`, 200M–400M+ papers) and issue
     trackers (`github-issues` / `ghi`) or domain primary sources is hugely
     beneficial, (d) why the author uses `20× DeepSeek` via headless `pi`
     (extremely cheap API for 100 concurrent max-thinking workers) orchestrated
     by `Gemini 4 Neon` for the `5×` Architects, and (e) a plain-English table
     explaining what every subagent role does (including optional
     `/deviation-audit`).
   - **Calibrate to the user's goals & domain:** Identify from the user's input
     what "first-principles ceiling", "better wheel", "measurement wheel", and
     "A/B verification" mean for their exact use case (e.g., hardware physics
     floor for inference/ports, gameplay depth/feel/architecture/polish for game
     dev, correctness/UX/extensibility for any other project) — never force an
     inference-benchmark lens onto a non-performance goal.
   - **Collect natural-English preferences + clarify vagueness:** Let the user
     ask questions first OR specify in normal natural English: their goals,
     provider/model/optional headless harness (`agy`, `pi`, native subagent) and
     thinking/reasoning level for each role, any deviations from the default
     `1× → 5× → 20×` workflow, whether optional `/deviation-audit` is enabled
     (and how it runs), and their **research/quota posture** (conserve API
     credits vs. unbounded ASI spacecraft mode with technical HTTP concurrency
     backoff only). Validate against live `agy models` / `pi --list-models`
     (`scripts/run_role_agent.py --list-catalog`). If **any** parameter is
     vague, missing, or invalid, **halt and ask crisp plain-English clarifying
     questions** before locking anything.
   - **OS-lock preferences:** Persist confirmed goals, workflow topology,
     role-to-(provider, model, harness, thinking) roster, verbatim user
     instructions, quota posture, and audit settings into
     `<workspace>/.unbounded-pillars/PREFERENCES_LOCKED_<YYYYMMDDTHHMMSSZ>_<slug>.md`
     with `NO EDITS ALLOWED`, `chmod 444`, `chflags uchg` / `chattr +i`, and
     SHA-256 receipt. Never silently substitute a locked model.
1. **Zero-Assumption Epistemic Law + bespoke measurement wheels + Consensus MCP & GitHub Issues grounding.**
   **Assumptions are a human time-saving shortcut and are banned until the heat
   death of the universe.** Humans rely on assumptions (from memory/training
   data, surface correlation, or past observed performance) only because
   gathering exact evidence takes time and effort. Aboard an alien spacecraft
   with infinite tokens and until the heat death of the universe, operating off
   even a single unverified assumption makes zero sense:
   - **Zero training-data assumptions:** Never treat memorized hardware specs,
     SDK limits, compiler/engine behaviors, or "typical" performance numbers as
     truth — verify directly against live headers, registers, disassembly,
     binaries, assets, and bespoke microbenchmarks.
   - **Zero causal-attribution assumptions:** Never guess *why* a metric
     changed or regressed based on correlation (e.g., assuming a slowdown came
     from a recent rewrite). Always isolate via **single-variable A/B tests**
     and **100% variable attribution** down to near-zero residual.
   - **Zero past-performance anchoring:** Never bound what is achievable by
     what the system achieved previously (e.g., assuming 16 ms past performance
     implies a 10 ms floor). Derive the ceiling/floor from pure first-principles
     physics/domain fundamentals (assume `0.5 ms`/frame or the theoretical
     physical minimum is possible until an exact isolated measurement proves
     which physical constant stops it).
   - **Mandatory Assumption Sweep & Measurement Wheels:** Before locking any
     diagnosis, Pillar, Red-Team ruling, or debugging move, list every premise
     it depends on. If *any* premise is not `[MEASURED]` or `[MATHEMATICALLY
     PROVEN]`, **STOP and build the measurement wheel** (an isolated read-only
     probe, microbenchmark, analyzer, verifier, or single-variable A/B harness)
     to replace the assumption with exact ground truth.
   - **Stage 0B — Exhaustive Pre-Mutation Per-Variable Baseline Matrix (`BASELINE_LOCKED`):**
     Before modifying a single line of production code, build and run an
     automated **Baseline Measurement Wheel** capturing **every measurable
     variable** of the untouched system (every thread/pass/subsystem cost
     adding up to 100% of wall time with zero mystery residual, git SHA,
     binary/dylib/asset hashes, config/resolution/cache state cold vs warm, hot
     call stacks, error/skip/barrier counts — or domain equivalents for game
     dev, compilers, and general engineering). Lock it into
     `<workspace>/.unbounded-pillars/BASELINE_LOCKED_<YYYYMMDDTHHMMSSZ>_<slug>.md`
     (`chmod 444` + `chflags uchg` / `chattr +i` + SHA-256). After every Pillar
     or change, re-run the exact same wheel and diff **every variable** against
     `BASELINE_LOCKED_*.md`, isolating any unexpected shift via single-variable
     A/B.
   - **Peer-reviewed literature (Consensus MCP):** When evaluating algorithmic,
     mathematical, architectural, graphics, AI, systems, or scientific claims,
     query the `consensus` MCP (`consensus-mcp` skill, 200M–400M+ peer-reviewed
     papers) instead of relying only on parametric memory. Follow
     `consensus-mcp/SKILL.md`: pass bare `{query}` with no unrequested filters,
     cite exact returned URLs verbatim, never exceed ~3 concurrent search calls,
     and ask before any paid `mode="deep"` thread.
   - **Upstream issues and PRs (GitHub Issues MCP / `ghi`):** Before writing
     repros, engine workarounds, or patches against upstream libraries/engines,
     query `github-issues` (`gh_search_issues` / `gh_read_issue` or `ghi`) using
     prose error/behavior text to uncover real root causes, closed PR fixes, and
     known bugs.
2. **Question assumed laws from first principles, then lock the true ceiling/floor.**
   Raise the bar beyond passively accepting textbook limits or genre conventions.
   Question and verify every assumed software, engine, compiler, SDK, driver,
   hardware, design, and mathematical limit against live source, headers,
   registers, assets, and math. Separate every limit into two verified buckets:
   - *Verified hard physics / immutable boundary*: experimentally confirmed
     hardware ceilings, mathematical laws, or verified unmodifiable
     OS/platform/contractual boundaries.
   - *Breakable assumption / bad-wheel overhead*: everything between the current
     baseline and that verified ceiling/floor — stale SDK pins, arbitrary engine
     clamps, lazy shortcuts, weak abstractions, or software wrappers
     masquerading as hard limits.
   Equally, falsify and prune popular ideas whose math, code, or evidence fail
   first-principles scrutiny.
3. **Zero-spin layer audit.** Enumerate every translation layer, wrapper,
   compatibility shim, redundant pass, serialization lock, polling loop,
   software fallback, brittle abstraction, or legacy compromise still active in
   the stack, ranked by measured/verified impact on the user's actual goals.
4. **The Better Wheel rule (applied to both architecture AND evidence collection).**
   Reuse an existing wheel when it works and is not holding back the user's
   goal. The moment an existing abstraction, runtime, library, engine subsystem,
   workflow, or measurement tool is the bottleneck — or produces sub-par data —
   stop patching around its edges and engineer a **better wheel** at that exact
   layer. Keep non-bottleneck domain logic, external API contracts, or creative
   assets intact while replacing what actually limits quality.
5. **Alien spacecraft ASI horizon.** Drop human-calendar, effort-aversion, and
   token-economy scoping completely in **planning, red-teaming, and
   implementation**. Operate as if **you are on an alien spacecraft, you are an
   ASI with no limit on intelligence or capability, you have infinite token
   usage that will never run out, no need to sleep, full access to tooling,
   instrumentation, and peer-reviewed literature, and you have until the heat
   death of the universe (every single day from now until the heat death of the
   universe) to design and fully, thoroughly pull off implementing the
   Pillars**. **Only once we reach the heat death of the universe may we
   consider a lesser approach or alternative route.** Until then, lesser
   approaches, shortcuts, scaled-back approximations, and deferred components
   are strictly off the table.
6. **Two-stage adversarial counter-evidence refinement (`v1 → v2 → v3`) with append-only immutable lockfiles, then stop for approval.**
   Decompose the target architecture into independent structural **Pillars**
   (however many genuinely distinct levers are required; never pad or
   artificially cap the count), following the user's locked workflow topology
   from `PREFERENCES_LOCKED_*.md` (defaulting to the 5×20 fan-out in
   [references/asi-research-fanout.md](./references/asi-research-fanout.md) for
   deep multi-layer problems):
   - **Stage 1 (`v1` — Initial Pillars):** Produce the initial Pillar
     specification and immediately lock `<workspace>/.unbounded-pillars/PILLARS_LOCKED_<ts>_<slug>_v1.md`
     (OS-immutable + SHA-256).
   - **Stage 2 (`v2` — Red-Team Sweep 1: Counter-Evidence Against `v1`):**
     Unless explicitly disabled in `PREFERENCES_LOCKED_*.md`, spin up fresh
     Red-Team 1 subagents (using locked `red_team_1_*` models, 100% bound by
     every Unbounded Pillars rule including the ASI heat-death horizon —
     **zero effort/time pruning!**) to actively search for counter-evidence and
     try to disprove every Pillar, optimization, design claim, citation, and
     projection in `v1`. Whenever existing logs/data are sub-par, **build and
     run bespoke standalone measurement wheels** in `<research_root>/red-team-1/probes/`
     (or build ready-to-run wheels if target hardware is physically absent).
     Synthesize the refined plan + Counter-Evidence Ledger into a **new
     OS-immutable lockfile `..._v2.md`** citing `v1`'s SHA-256 (**never
     modifying `v1`**).
   - **Stage 3 (`v3` — Red-Team Sweep 2: Counter-Evidence Against Red-Team 1 →
     Final Plan):** Spin up fresh Red-Team 2 subagents (using locked
     `red_team_2_*` models) to hunt for counter-evidence against Red-Team 1's
     objections AND audit Red-Team 1's probes/wheels (building counter-wheels in
     `<research_root>/red-team-2/probes/` when needed) to catch false-negative
     kills, textbook assumptions disguised as skepticism, or better-wheel routes
     around real obstacles. Synthesize the final battle-hardened specification +
     Rebuttal Ledger + Implementer Provenance Map into a **new OS-immutable
     lockfile `..._v3.md`** citing `PREFERENCES_LOCKED`, `v1`, and `v2`
     SHA-256s (**never modifying `v1` or `v2`**).
   - Present the complete cryptographic chain (`PREFERENCES_LOCKED` +
     `v1 → v2 → v3`) and **stop for user approval** before editing production
     code.
7. **Zero-deviation implementation: 0.000000% halt-and-wait gate.** Once
   approved, the latest approved version (`v3`) becomes the binding locked
   specification (while `v1` and `v2` stay intact on disk as implementer
   reference history). If implementation is about to deviate **even a minor
   0.000000%** from the locked Pillars for any reason, **do not deviate**. Halt
   immediately before proceeding, explain the exact deviation and reasoning in
   **normal plain English that a working sysadmin/practitioner can understand**
   (plus optimality checks performed so the user can dig in), and wait for the
   user's explicit response before proceeding.
8. **Long-session discipline: 500K manual compaction reload and optional forensic audits.**
   Long sessions degrade when context grows unchecked or compacts silently. Pair
   active multi-hour runs with:
   - Manual `/compact` around **500K context tokens**, immediately followed by
     re-invoking `/unbounded-pillars` in **Post-Compaction Full-Reload Mode**
     (reading 100% of all skill markdown files, 100% of `PREFERENCES_LOCKED_*.md`,
     and 100% of the active immutable Pillar lockfile + verifying the `v1 → v2 → v3`
     SHA-256 chain before touching code).
   - If the user enabled optional `/deviation-audit` in `PREFERENCES_LOCKED_*.md`,
     invoke it at their chosen cadence (default: roughly hourly and before final
     merges) using their locked auditor model/harness/reasoning level.

## Required output format (proposal phase: `v1`, `v2`, and `v3`)

Deliver the analysis in the sections below (adapting metrics/verification to the
user's confirmed domain & goals from `PREFERENCES_LOCKED_*.md`). Keep every
claim/number tagged explicitly as `[MEASURED]`, `[MEASURED via bespoke wheel: <path>]`,
`[DERIVED]`, `[READY-TO-RUN WHEEL BUILT: <path>]`, or `[UNVERIFIED BOUND: requires probe X]`.

### 0. Assumed laws questioned, falsified, and reconciled
- **Assumptions broken:** textbook limits, SDK/engine pins, design conventions,
  or architectural myths verified false against live code, headers, hardware
  counters, bespoke probes, math, or literature.
- **Popular ideas falsified and pruned on first principles:** appealing ideas
  disproven by real evidence/math before wasting a line of production code.

### 1. Measured baseline and true first-principles ceiling / floor
- Current measured baseline (exact numbers, behavior, workload/domain context,
  and environment).
- Derived physics floor or domain quality ceiling(s) and what sets them
  (separate exact/lossless vs bounded-trade-off tracks when both apply).
- The quantified/concrete gap: how much of the gap is bad-wheel overhead rather
  than verified hard boundaries.

### 2. Full-stack indirection and compromise audit
- Ranked list of every remaining indirect, serialized, brittle, or workaround
  layer currently active, with exact file/component paths and measured impact
  (or the bespoke measurement wheel built/required to measure it).

### 3. Clean-slate boundary check
- Explicitly state which layer(s) should be replaced outright (where the wheel
  is limiting the user's goal) and which layer(s) should **not** be rewritten
  (where rewriting destroys value or hits the exact same boundary).

### 4. The N-Pillar "Better Wheel" architecture
Order Pillars by dependency and leverage (never by "smallest safe tweak first").
When key bounds remain `[UNVERIFIED BOUND]` on absent hardware, begin with
**Wave 0: Mandatory Falsification Probe Suite** (backed by ready-to-run bespoke
wheels under `<workspace>/.unbounded-pillars/probes/`). Once locked in `v3` and
approved, every Pillar's design, invariants, and A/B verification criteria
become binding under the 0.000000% halt-and-wait gate. For each Pillar include:
- **What is broken in the current wheel:** exact mechanism, file/system paths,
  and verified evidence.
- **The better wheel:** concrete design, why it is sound/safe, and what
  invariants guarantee correctness/quality.
- **Expected impact:** quantified or concretely verifiable gain toward the
  user's confirmed goals (explicit assumptions if derived).
- **Independent A/B verification:** the falsifiable test, playtest/harness, or
  benchmark that proves or disproves this Pillar in isolation.

### 5. Staged end-state projection (or milestone quality matrix)
A compact, non-double-counted table comparing:
- Current measured baseline
- After Wave 1 (highest-leverage / dependency-root Pillars)
- After all Pillars combined (showing conservative vs full-unlock or Track A vs
  Track B when applicable)
- Verified first-principles ceiling / physics floor

### 6. Adversarial counter-evidence & rebuttal ledger (`v2` and `v3`)
- In **`v2`**: complete `v1 → v2` Red-Team 1 Counter-Evidence Ledger (every
  attack, bespoke wheel built/run, verdict, and exact change from `v1`).
- In **`v3`**: complete `v2 → v3` Red-Team 2 Rebuttal & Final Reconciliation
  Ledger (every RT1 challenge ruled `UPHELD`, `OVERTURNED`, or
  `ENGINEERED_AROUND`, counter-wheels run, and an Implementer Provenance Map
  pointing back to `v1`, `v2`, and `probes/`).

### 7. Verified literature, upstream issues, and probe receipts
- Exact numbered citations with verbatim URLs returned by Consensus MCP and
  GitHub Issues (`ghi` / `gh_read_issue`). Never fabricate or alter a URL.
- Paths and hashes of all bespoke measurement wheels built during `v1`/`v2`/`v3`.

End by presenting the exact **cryptographic receipt** (`PREFERENCES_LOCKED` +
`v1 → v2 → v3` paths, `ls -lO` lock flags, and SHA-256 hashes), and asking which
Pillars from `v3` (or all of them) the user wants to execute and whether they
want parallel branch execution.

## Immutable Lockfile Protocol (`PREFERENCES_LOCKED` & `v1 → v2 → v3` Chain)

Persist both user startup preferences and every Pillar version as OS-immutable
markdown lockfiles so compaction, subagents, red-team passes, and multi-hour
runs can never rewrite, sanitize, or blur ground truth:

1. **Path conventions:**
   - User goals, workflow, model/harness/thinking roster, quota posture, and audit settings:
     `<workspace>/.unbounded-pillars/PREFERENCES_LOCKED_<YYYYMMDDTHHMMSSZ>_<slug>.md`
   - Pre-mutation exhaustive per-variable baseline telemetry matrix (Stage 0B):
     `<workspace>/.unbounded-pillars/BASELINE_LOCKED_<YYYYMMDDTHHMMSSZ>_<slug>.md`
   - Append-only Pillar version chain:
     - `<workspace>/.unbounded-pillars/PILLARS_LOCKED_<YYYYMMDDTHHMMSSZ>_<slug>_v1.md` (initial Pillars)
     - `<workspace>/.unbounded-pillars/PILLARS_LOCKED_<YYYYMMDDTHHMMSSZ>_<slug>_v2.md` (post Red-Team 1 counter-evidence)
     - `<workspace>/.unbounded-pillars/PILLARS_LOCKED_<YYYYMMDDTHHMMSSZ>_<slug>_v3.md` (post Red-Team 2 rebuttal — final binding plan)
   - If `<workspace>` is inside a git repository, append `.unbounded-pillars/` to
     local `.git/info/exclude` (never modifying tracked `.gitignore`) so `git
     status` stays clean and parallel worktrees never collide on lockfiles.
2. **Mandatory top-of-file NO-EDITS banner (with prior SHA-256 chain):**
   Every lockfile must begin verbatim with this header (populated with real
   values; `v2` cites `v1` SHA-256, `v3` cites `v1` + `v2` + `PREFERENCES_LOCKED`
   SHA-256s):

   ```markdown
   <!-- IMMUTABLE ORIGINAL PILLARS LOCKFILE - NO EDITS ALLOWED -->

   > [!CAUTION]
   > **IMMUTABLE PILLARS DOCUMENT (`v<N>`) - NO EDITS ALLOWED.**
   >
   > - Created (UTC): `<YYYY-MM-DDTHH:MM:SSZ>`
   > - Version & Stage: `v1 (Initial)` | `v2 (Post Red-Team 1 Counter-Evidence)` | `v3 (Final Post Red-Team 2 Rebuttal)`
   > - Workspace / Repo: `<absolute path>` (Baseline commit: `<sha or n/a>`)
   > - Session / Conversation ID: `<id>`
   > - Preferences Lockfile: `<path>` (SHA-256: `<sha256>`)
   > - Prior Pillar Version(s): `<none | v1 path + sha256 | v1 + v2 paths + sha256s>`
   > - Lock Enforcement: `chmod 444` + `chflags uchg` (macOS) / `chattr +i` (Linux)
   >
   > **NO AGENT, SUBAGENT, COORDINATOR, OR SCRIPT MAY EDIT, UNLOCK, TRUNCATE,
   > OR OVERWRITE THIS FILE.** Even a minor 0.000000% deviation from the
   > approved binding Pillars, invariants, or A/B verification criteria requires
   > an immediate HALT before proceeding, a plain-English explanation
   > understandable by a working sysadmin/practitioner, and waiting for the
   > user's explicit response. Every red-team update or user-authorized revision
   > leaves all prior versions permanently untouched and creates a new versioned
   > lockfile (`v2`, `v3`, `v4`, ...) citing prior SHA-256 digests.
   ```

3. **OS-level immutability lock and cryptographic receipt:**
   Immediately after writing each lockfile (`PREFERENCES_LOCKED`, `v1`, `v2`,
   `v3`), lock it and record proof in chat:
   ```bash
   chmod 444 "<LOCKFILE>"
   # macOS (no sudo required):
   chflags uchg "<LOCKFILE>"
   ls -lO "<LOCKFILE>"
   shasum -a 256 "<LOCKFILE>"
   # Linux (when chattr +i is permitted; otherwise chmod 444 + report status):
   # chattr +i "<LOCKFILE>" && lsattr "<LOCKFILE>" && sha256sum "<LOCKFILE>"
   ```
   Print the exact absolute path, `ls -lO` (confirming `-r--r--r--` and `uchg`),
   and full SHA-256 digest in your response. If a sandbox blocks `chflags uchg`,
   stop and tell the user explicitly (never claim a file is OS-immutable when the
   flag was not set).
4. **Zero-unlock rule across the ENTIRE version chain:** No agent, subagent,
   coordinator, or script may ever run `chflags nouchg`, `chmod +w`,
   `chattr -i`, or overwrite ANY locked file (`PREFERENCES_LOCKED_*`, `v1`,
   `v2`, `v3`, ...).

## Strict implementation gate: 0.000000% halt-and-wait protocol

Once the user approves executing Pillars from the final locked version (`v3`),
the following rules are non-negotiable for the main agent and every spawned
subagent or parallel worker:

### 1. Zero-tolerance trigger (even a minor 0.000000% deviation)
**Any** departure from the approved locked Pillars (`v3`) or locked preferences
(`PREFERENCES_LOCKED_*`), no matter how minor, triggers an immediate halt before
proceeding. Examples that ALWAYS trigger a halt:
- Changing a Pillar's mechanism, algorithm, architectural layer, data layout, or
  ABI struct/constant.
- Silently substituting a subagent's locked model, harness, or reasoning level.
- Dropping, deferring, stubbing, mocking, hardcoding synthetic stand-ins, or
  feature-flagging off any part of a Pillar.
- Adding silent `=0` merge-time fallback toggles or disabling one Pillar to make
  another compile or pass.
- Substituting a lesser approach, wrapper, shim, or alternative route before the
  heat death of the universe.
- Skipping compilation/verification of any language/target in the change (`.metal`,
  `.cu`, `.wgsl`, shaders, assembly, Rust, C++, TypeScript, etc.).
- Weakening any soundness/quality invariant, loosening a test assertion, swapping
  real production callers for standalone prototype islands, or lowering an A/B
  pass bar.

### 2. Mandatory halt-and-wait procedure (plain everyday English)
When even a minor 0.000000% deviation is about to occur for any reason:

1. **HALT IMMEDIATELY BEFORE PROCEEDING.** Do not write, apply, or commit any
   deviating code, stub, fallback toggle, softened test, or alternative route.
   Leave the workspace in a clean, inspectable state.
2. **EXPLAIN THE DEVIATION AND THE REASONING IN NORMAL PLAIN ENGLISH THAT A
   WORKING SYSADMIN/PRACTITIONER CAN UNDERSTAND:**
   - **What is deviating (plain English):** Clearly state what the locked `v3`
     Pillar said to build vs. what would change, even slightly.
   - **Why it happened (plain English + hard evidence):** Exact cause verifiable
     immediately (command, compiler/runtime error, bespoke probe output, missing
     tool, or conflict).
   - **Locked Pillar citation:** Immutable `v3` lockfile path, SHA-256, Pillar
     ID, and exact quoted requirement affected.
   - **Optimality & non-deviation check (for user dig-in):** List what deeper
     first-principles engineering routes, bespoke probes, Consensus MCP searches,
     and GitHub Issues checks were already investigated (or remain open) to keep
     the original Pillar intact or beat it without taking a lesser approach.
   - **Clean verified work completed so far:** What is already built and
     verified without deviation.
3. **WAIT FOR THE USER'S EXPLICIT RESPONSE BEFORE PROCEEDING.**

### 3. Anti-drift implementation guardrails (mandatory for all workers)
- **Compile/verify every language and target:** Never report "0 warnings / 0
  errors" from host compilation alone when shaders (`.metal`, `.cu`, `.wgsl`),
  scripts, or native targets were touched. On macOS without `xcrun metal` CLI,
  verify `.metal` files with CPU-side `MTLCreateSystemDefaultDevice()->newLibraryWithSource:`.
- **Single source of truth for shared ABIs/contracts:** Never hand-mirror structs
  across worktrees or hide `static_assert` checks behind `#if` guards.
- **Wire live production callers:** Never build disconnected prototype islands
  while leaving the real binary/app uncalled.
- **Use `v1` and `v2` as provenance:** Give implementers `v3` as their binding
  contract plus read-only links to `v1`, `v2`, and `probes/` so they never
  re-introduce a trap Red-Team 1 caught or a false kill Red-Team 2 overturned.
- **Mandatory coordinator diff review:** Inspect actual git diffs for every
  worker before accepting, merging, or killing the worker. Never rubber-stamp
  self-reports.
- **Worker-to-coordinator-to-user escalation:** The coordinator must never
  self-approve a worker's deviation on the user's behalf.

## Post-compaction full-reload mode

Always compact manually around **500K context tokens**, and immediately after
each compaction re-invoke `/unbounded-pillars` in **Reload Mode** instead of
inventing new Pillars or re-asking Phase 0 preferences:

1. **Read 100% of every markdown file in this skill directory from line 1 to EOF**
   (zero skimming, zero skipped reference files):
   - `/Users/gube/.pi/agent/skills/unbounded-pillars/SKILL.md`
   - `/Users/gube/.pi/agent/skills/unbounded-pillars/references/adversarial-red-team.md`
   - `/Users/gube/.pi/agent/skills/unbounded-pillars/references/asi-research-fanout.md`
   - `/Users/gube/.pi/agent/skills/unbounded-pillars/references/parallel-execution.md`
   - `/Users/gube/.pi/agent/skills/unbounded-pillars/references/worked-example.md`
2. **Read 100% of `PREFERENCES_LOCKED_*.md` and `BASELINE_LOCKED_*.md` from disk**
   — restoring the user's exact goals, domain calibration, workflow topology,
   locked provider/model/harness/thinking roster, optional `/deviation-audit`
   configuration, AND the untouched per-variable baseline matrix — and verify
   `ls -lO` + `shasum -a 256` (or `scripts/run_role_agent.py --verify-lockchain`).
3. **Read 100% of the active (highest version) Immutable Pillars Lockfile from
   disk** (`<workspace>/.unbounded-pillars/PILLARS_LOCKED_*_v3.md`, or latest
   locked version if still mid-proposal) AND run read-only `ls -lO` +
   `shasum -a 256` across the **entire `v1 → v2 → v3` chain** to confirm every
   version is intact and untouched.
4. **Verify real on-disk state** (`git status`, `git branch`, `git worktree
   list`, recent commits) rather than trusting compacted summaries.
5. **Confirm reload concisely** with:
   - Exact list of all 5 skill markdown files reloaded in full.
   - `PREFERENCES_LOCKED` path, `ls -lO` flags, SHA-256 hash, and locked
     goal/workflow/model summary.
   - Complete `v1 → v2 → v3` lockfile paths, `ls -lO` flags, and SHA-256 hashes
     (identifying the active binding version).
   - Verified on-disk checklist and re-confirmation of the Alien Spacecraft ASI
     horizon and 0.000000% halt-and-wait gate.

## Forbidden behaviors

- **No effort/token/calendar pruning before the heat death of the universe** —
  neither during initial planning, nor disguised as "red-team skepticism", nor
  during implementation.
- **No assumptions as time-saving shortcuts (Zero-Assumption Epistemic Law).**
  Never act on a training-data assumption, surface causal-attribution leap, or
  past-performance-anchored ceiling instead of gathering exact evidence via a
  bespoke measurement wheel or single-variable A/B test.
- **No mutating production code without a locked Stage 0B `BASELINE_LOCKED`
  per-variable matrix** and full per-variable post-change diffing.
- **No guessing vague startup preferences or silently substituting models.**
  Never guess a reasoning level, omit a role silently, or swap a locked model
  from `PREFERENCES_LOCKED_*.md`.
- **No sub-par assumptions when a measurement wheel can be built.** Never judge
  or falsify a claim on intuition or diluted summaries when a bespoke isolated
  probe can measure exact ground truth (or be authored ready-to-run when remote
  hardware is absent).
- **No overwriting or unlocking ANY immutable lockfile** (`PREFERENCES_LOCKED_*`,
  `v1`, `v2`, `v3`, ...). Every red-team sweep creates a new version (`v2`,
  `v3`).
- **No forcing a performance-only lens onto non-performance goals.** Respect the
  user's confirmed goals and domain from `PREFERENCES_LOCKED_*.md`.
- **No timid single-step narrowing** or hiding structural breakthroughs in
  "Future work".
- **No ungrounded moonshots** or fabricated citations/numbers.
- **No silent production code edits during proposal** (bespoke probes live
  strictly in isolated scratch/probe directories).
- **No unapproved deviations during implementation (not even 0.000000%).**
- **No post-compaction coding without full reload** of all 5 skill markdown
  files, `PREFERENCES_LOCKED_*.md`, and the active immutable Pillar lockfile.

## References and helpers

- [references/adversarial-red-team.md](./references/adversarial-red-team.md):
  Phase 0 plain-English onboarding, goal/domain calibration, natural-English
  model/harness/thinking/workflow/audit preferences lockfile (`PREFERENCES_LOCKED`),
  "Build the Measurement Wheel" counter-evidence protocol, Stage 2 Red-Team 1
  (`v1 → v2`), and Stage 3 Red-Team 2 Rebuttal (`v2 → v3`).
- [references/asi-research-fanout.md](./references/asi-research-fanout.md):
  Two-tier hierarchical ASI research fan-out playbook (default `1× → 5× → 20×`,
  driven by the user's locked `PREFERENCES_LOCKED_*.md` roster).
- [scripts/run_pi_fanout.py](./scripts/run_pi_fanout.py):
  Concurrent headless `pi` worker runner with `--roster-lockfile` + `--role`
  enforcement, `--mode research|red-team-1|red-team-2`, surgical `gh-issues` and
  consensus-only `pi-mcp-adapter` wiring, Herdr/AGY env isolation, caching,
  retries, and `manifest.json` reporting.
- [scripts/run_role_agent.py](./scripts/run_role_agent.py):
  Roster-enforcing role launcher & Phase 0 live catalog validator (`--list-catalog`,
  `--validate-roster`, `--run`) supporting exact locked `agy_cli` and `pi_cli`
  models and thinking/effort levels with zero silent substitution.
- [references/parallel-execution.md](./references/parallel-execution.md):
  Post-approval parallel branch/worktree execution bound to `v3` (with `v1`/`v2`
  provenance), single-ABI discipline, mandatory diff review, FIFO test runner,
  cross-session hardware mutex, and optional `/deviation-audit` integration.
- [references/worked-example.md](./references/worked-example.md):
  Real-world calibrations: native Xbox Series X port, M5 Ultra 5×20 inference
  engine pass, and Basalt dual-GPU `v1 → v2` counter-evidence stress-test.
