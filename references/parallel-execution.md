# Parallel Pillar Execution Playbook

Use this protocol only after the user approves executing multiple orthogonal
Pillars concurrently from the final locked Immutable Pillars document (`v3`, or
the highest user-approved version).

## 1. Verify all Immutable Lockfiles (`PREFERENCES_LOCKED`, `BASELINE_LOCKED`, & `v1 → v2 → v3`) and lock a clean baseline

- Confirm the active **Immutable Preferences Lockfile** (`PREFERENCES_LOCKED_*.md`),
  the **Stage 0B Pre-Mutation Per-Variable Baseline Matrix** (`BASELINE_LOCKED_*.md`),
  and the full **Immutable Pillars version chain** (`v1`, `v2`, `v3` under
  `<workspace>/.unbounded-pillars/`) exist, verify OS immutability (`ls -lO`
  showing `-r--r--r--` and `uchg` on macOS) and SHA-256 hashes on every file via:
  ```bash
  python3 /Users/gube/.pi/agent/skills/unbounded-pillars/scripts/run_role_agent.py \
    --verify-lockchain <workspace>/.unbounded-pillars
  ```
- **Zero-Assumption Differential Rule:** Never edit production code without a
  locked `BASELINE_LOCKED_*.md`. After every Pillar or merge, re-run the exact
  same Baseline Measurement Wheel under matched conditions and diff **every
  variable** against `BASELINE_LOCKED_*.md`. If *any* variable regresses or
  shifts unexpectedly, **never guess the cause** — isolate via single-variable
  A/B before writing any fix.
- **Binding contract rule:** The latest user-approved version (`v3`) is the
  binding 0.000000% implementation specification. `v1`, `v2`, and all bespoke
  probe wheels under `probes/` remain permanently untouched as implementer
  provenance references.
- Commit a clean baseline branch or tag (`baseline-<slug>`) in every affected
  repository before spawning workers.
- Record exact baseline telemetry, benchmarks, playtest/soak metrics, or
  correctness checks so every Pillar and the final integration merge compare
  against one fixed reference.

## 2. Isolate branches, worktrees, and build outputs without ABI over-isolation

- Create one git branch and one git worktree per Pillar:
  `pillar-1-<slug>`, `pillar-2-<slug>`, etc.
- Give each worktree its own build/cache output directory (`CARGO_TARGET_DIR`,
  per-pillar `build/` dir, or dedicated output path) so parallel compiles never
  contend on lock files or overwrite another worker's binaries.
- Watch free disk space if multiple worktrees compile large native targets.
- **Single source of truth for shared ABIs/contracts (avoid over-isolation):**
  Never isolate workers by forbidding shared-header/schema edits and forcing
  each branch to hand-mirror structs, byte strides, or shims. Commit one
  canonical shared contract/header (with unconditional `static_assert` or
  schema checks, never `#if`-disabled) onto the baseline before fanning out,
  and require every branch to use it directly.

## 3. Spawn context-forked concurrent workers on the exact locked model

- Spawn one worker per orthogonal Pillar using the **exact locked
  `implementation_workers` provider, model, harness, and reasoning level** from
  `PREFERENCES_LOCKED_*.md` (via `invoke_subagent(Model="inherit")` when
  matching the parent `agy` session, or `scripts/run_role_agent.py --run
  --role implementation_workers --allow-write ...` when targeting a different
  model/effort; never silently substitute a weaker or different model).
- Give every worker the full diagnosis and its explicit non-negotiable contract:
  - **Mandatory first action:** Read 100% of all 5 markdown files under
    `/Users/gube/.pi/agent/skills/unbounded-pillars/` (`SKILL.md`,
    `references/adversarial-red-team.md`, `references/asi-research-fanout.md`,
    `references/parallel-execution.md`, `references/worked-example.md`), read
    `PREFERENCES_LOCKED_*.md`, read the worker's verbatim Pillar section from
    the **binding `v3` lockfile**, and review the relevant `v1 → v2 → v3`
    counter-evidence & rebuttal ledger entries (plus bespoke probes) so the
    worker never re-introduces a trap Red-Team 1 caught or a false kill
    Red-Team 2 overturned.
  - Baseline commit SHA, exact worktree/branch path, and canonical shared
    ABI/contract headers.
  - Owned files/subsystems, real production caller wiring target (no
    disconnected standalone islands or decorative hooks), and out-of-bounds
    files.
  - Soundness/quality invariants that must never be violated.
  - **Compile & verify every language and target:** Every modified source
    language (including `.metal`, `.cu`, `.wgsl`, GLSL/HLSL shaders, assembly,
    Rust, C++, Python, TypeScript) must be compiled/parsed by its real compiler
    before claiming clean builds. On macOS without `xcrun metal` CLI, verify
    `.metal` shaders via CPU-side
    `MTLCreateSystemDefaultDevice()->newLibraryWithSource:`.
  - Exact A/B verification criteria matching the user's confirmed goals and how
    to submit test tickets.
  - **Alien Spacecraft ASI execution horizon:** Operate as an ASI with no limit
    on intelligence or capability aboard an alien spacecraft, infinite token
    usage that will never run out, and until the heat death of the universe to
    fully and thoroughly pull off the Pillar. Lesser approaches or alternative
    routes are considered only once we reach the heat death of the universe.
    Consult Consensus MCP and custom GitHub Issues (`gh_search_issues` / `ghi`)
    when hitting hard algorithmic or upstream technical walls.
  - **Strict 0.000000% halt-and-wait rule:** If implementing the Pillar is
    about to deviate **even a minor 0.000000%** from the binding locked `v3`
    Pillar for any reason, **halt immediately before proceeding** (write no
    stubs, placeholder math, discarded buffers, fallback toggles, or
    alternative routes) and report the exact deviation and reasoning to the
    coordinator in normal plain English that a working sysadmin/practitioner
    can understand.
- **Coordinator governance rules (non-negotiable):**
  - **Never self-approve a worker's deviation on the user's behalf.** Halt
    affected work, present the plain-English explanation, locked `v3` Pillar
    citation, hard evidence, and optimality checks to the user, and wait for
    explicit response.
  - **Mandatory diff review before accepting or killing any worker.** Never
    accept a worker's "Zero Stubs / 0 warnings" self-report at face value.
    Inspect the actual git diff, verify real compiler checks across every
    language, check entry/middle/exit logic for hidden placeholders, and verify
    real production callers before merging or terminating the worker.

## 4. Serialize exclusive test resources with a FIFO Test Runner

When verification requires an exclusive shared resource (single GPU, Dual-ANE,
live GUI/game window, physical hardware host, single staging DB, or fixed
network port), workers must **never** launch that resource directly.

1. Create a shared queue directory with `pending/`, `running/`, `done/`, and
   `failed/` subfolders.
2. When a worker is ready to test, it writes a timestamp-prefixed ticket file
   into `pending/` (for example `<epoch_ms>_pillar-2_01.md`) containing:
   - Submitter identity, branch/worktree, and built binary/artifact path.
   - Exact test command, environment variables, and workload/playtest harness
     instructions.
   - Explicit pass/fail criteria and target metrics (matching the locked `v3`
     Pillar's original A/B bar with zero weakening).
3. Run one dedicated **Test Runner** worker that watches `pending/` in strict
   FIFO creation order:
   - Moves the oldest ticket to `running/`, executes the test under a hard
     runtime budget, and checks correctness, error counts, and target telemetry.
   - On **PASS**: moves the ticket to `done/` with full measured metrics and
     notifies the submitting worker and coordinator.
   - On **FAIL**: moves the ticket to `failed/` with concrete failure logs,
     metrics, and artifacts, and returns it to the submitter so the worker can
     fix the defect faithfully within the locked `v3` Pillar design. If fixing
     the failure would require deviating even 0.000000% from `v3`, halt and
     escalate to the user.

If tests are pure CPU unit/compile tests with no shared accelerator or port
contention, workers can run them locally inside their own worktrees without a
FIFO queue.

### Cross-session hardware mutex (multi-tab host sharing)

When two or more independent sessions/tabs share the same physical GPU, ANE, or
memory-bandwidth host, wrap every exclusive accelerator or benchmark run (as
well as Red-Team 1/2 bespoke hardware probe wheels!) in a shared atomic
directory lock script (e.g.
`~/.cache/<host>-gpu/run_exclusive.sh <session_label> -- <command...>`) with
PID-liveness stale lock recovery and `trap EXIT` cleanup, releasing the lock
between individual test suites so neither session starves.

## 5. Merge, verify end-to-end, and run optional forensic audits

1. Once each Pillar passes individually and passes coordinator diff review,
   create an integration branch from the committed baseline
   (`integrated-<slug>`).
2. Merge verified Pillar branches in dependency order (foundational memory,
   ABI, data-layout, or core architecture changes first; callers and consumers
   after).
3. Test the combined build through the same harness and fix cross-pillar
   interactions while keeping **100% of every approved locked `v3` Pillar
   active and intact**.
   - **Never silently disable one Pillar with a `=0` override or fallback to
     resolve a merge conflict.** Halt immediately, explain in plain English,
     and wait for the user's explicit response.
4. Pair long execution runs with:
   - Manual `/compact` around **500K context tokens**, followed immediately by
     re-invoking `/unbounded-pillars` in Post-Compaction Full-Reload Mode
     (reloading all 5 skill markdown files, `PREFERENCES_LOCKED_*.md`, and the
     `v1 → v2 → v3` lockfile chain).
   - If the user opted into `/deviation-audit` in `PREFERENCES_LOCKED_*.md`,
     invoke it at their chosen cadence (default hourly + pre-merge) using the
     locked auditor configuration.
5. Report a final before-vs-after table comparing the committed baseline
   against the verified integrated stack across correctness, regressions, and
   the user's confirmed goals.
