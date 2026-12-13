# Parallel Pillar Execution Playbook

Use this protocol only after the user approves executing multiple orthogonal
Pillars concurrently from a locked Immutable Original Pillars document.

## 1. Verify the Immutable Pillars Lockfile and lock a clean baseline

- Confirm the active Immutable Original Pillars Lockfile exists under
  `<workspace>/.unbounded-pillars/PILLARS_LOCKED_*.md`, verify OS immutability
  (`ls -lO` showing `-r--r--r--` and `uchg` on macOS), and record its exact
  path and SHA-256 hash.
- Commit a clean baseline branch or tag (`baseline-<slug>`) in every affected
  repository before spawning workers.
- Record the exact baseline telemetry, benchmark output, and pass/fail checks
  so every Pillar and the final integration merge compare against one fixed
  reference.

## 2. Isolate branches, worktrees, and build outputs without ABI over-isolation

- Create one git branch and one git worktree per Pillar:
  `pillar-1-<slug>`, `pillar-2-<slug>`, etc.
- Give each worktree its own build/cache output directory (`CARGO_TARGET_DIR`,
  per-pillar `build/` dir, or dedicated output path) so parallel compiles never
  contend on lock files or overwrite another worker's binaries.
- Watch free disk space if multiple worktrees compile large native targets.
- **Single source of truth for shared ABIs (avoid over-isolation):**
  Never isolate workers by forbidding shared-header edits and forcing each
  branch to hand-mirror structs, byte strides, or `dlopen` shims. Commit one
  canonical shared ABI header (with unconditional `static_assert` size and
  offset checks, never `#if`-disabled) onto the baseline before fanning out,
  and require every branch to `#include` it directly. If a Pillar legitimately
  needs an ABI extension, stop and coordinate the canonical header update across
  affected branches rather than duplicating stale struct mirrors.

## 3. Spawn context-forked concurrent workers

- Spawn one worker per orthogonal Pillar using the strongest available
  reasoning model (in Antigravity: `invoke_subagent` with `Model="inherit"` or
  `/swarm`; in Pi: `subagent` / fleet panes; in Claude Code: isolated
  subagents).
- Give every worker the full diagnosis and its explicit non-negotiable contract:
  - **Mandatory first action:** Read 100% of all markdown files under
    `/Users/gube/.pi/agent/skills/unbounded-pillars/` (`SKILL.md`,
    `references/asi-research-fanout.md`, `references/parallel-execution.md`,
    `references/worked-example.md`) and read the worker's verbatim Pillar
    section from the Immutable Original Pillars Lockfile (never unlock or edit
    the lockfile).
  - Baseline commit SHA, exact worktree/branch path, and canonical shared ABI
    headers.
  - Owned files/subsystems, real production caller wiring target (no
    disconnected standalone islands or decorative `dlopen` hooks), and what is
    out of bounds.
  - Soundness invariants that must never be violated.
  - **Compile every language rule:** Every modified source language (including
    `.metal`, `.cu`, `.wgsl`, assembly, Rust, C++, Python) must be compiled and
    parsed by its real compiler before claiming clean builds. On macOS without
    `xcrun metal` CLI, verify `.metal` shaders via CPU-side
    `MTLCreateSystemDefaultDevice()->newLibraryWithSource:` (no GPU inference
    required).
  - Exact A/B verification criteria and how to submit test tickets.
  - **Alien Spacecraft ASI execution horizon:** Operate as an ASI with no limit
    on intelligence or capability aboard an alien spacecraft, infinite token
    usage that will never run out, and until the heat death of the universe to
    fully and thoroughly pull off the Pillar. Lesser approaches or alternative
    routes are considered only once we reach the heat death of the universe.
    Consult Consensus MCP and custom GitHub Issues (`gh_search_issues` / `ghi`)
    when hitting hard algorithmic or upstream technical walls.
  - **Strict 0.000000% halt-and-wait rule:** If implementing the Pillar is
    about to deviate **even a minor 0.000000%** from the originally identified
    locked Pillar for any reason, **halt immediately before proceeding** (write
    no stubs, placeholder math, `tanh()` stand-ins, discarded weight buffers,
    fallback toggles, or alternative routes) and report the exact deviation and
    reasoning to the coordinator in normal plain English that a working
    sysadmin can understand.
- **Coordinator governance rules (non-negotiable):**
  - **Never self-approve a worker's deviation on the user's behalf.** On any
    reported impending deviation, halt affected work, present the plain-English
    sysadmin explanation, locked Pillar citation, hard evidence, and optimality
    checks to the user, and wait for the user's explicit response before
    instructing the worker to continue.
  - **Mandatory diff review before accepting or killing any worker.** Never
    accept a worker's "Zero Stubs / 0 warnings" self-report at face value, even
    when live hardware testing is paused. Inspect the actual git diff, verify
    real compiler checks across every language, check entry/middle/exit math
    for hidden placeholders, and verify real production callers before merging
    or terminating the worker.

## 4. Serialize exclusive test resources with a FIFO Test Runner

When verification requires an exclusive shared resource (single GPU, Dual-ANE,
live GUI/game window, physical hardware host, single staging DB, or fixed
network port), workers must **never** launch that resource directly.

1. Create a shared queue directory with `pending/`, `running/`, `done/`, and
   `failed/` subfolders.
2. When a worker is ready to test, it writes a timestamp-prefixed ticket file
   into `pending/` (for example `<epoch_ms>_pillar-2_01.md`) containing:
   - Submitter identity, branch/worktree, and built binary/artifact path.
   - Exact test command, environment variables, and workload instructions.
   - Explicit pass/fail criteria and target metrics (matching the locked
     Pillar's original A/B bar with zero weakening).
3. Run one dedicated **Test Runner** worker that watches `pending/` in strict
   FIFO creation order:
   - Moves the oldest ticket to `running/`, executes the test under a hard
     runtime budget (for example, max 2 minutes of active workload execution),
     and checks correctness, error counts, and target telemetry.
   - On **PASS**: moves the ticket to `done/` with full measured metrics and
     notifies the submitting worker and coordinator.
   - On **FAIL**: moves the ticket to `failed/` with concrete failure logs,
     metrics, and artifacts, and returns it to the submitter so the worker can
     fix the defect faithfully within the original locked Pillar design and
     resubmit a new ticket. If fixing the failure would require deviating even
     0.000000% from the locked Pillar or relaxing A/B pass criteria, the worker
     must halt and escalate to the user instead of working around it.

If tests are pure CPU unit/compile tests with no shared accelerator or port
contention, workers can run them locally inside their own worktrees without a
FIFO queue.

### Cross-session hardware mutex (multi-tab host sharing)

When two or more independent sessions/tabs share the same physical GPU, ANE, or
memory-bandwidth host (for example, two Herdr tabs running inference and game
port benchmarks on one Mac Studio), wrap every exclusive accelerator or
benchmark run in a shared atomic directory lock script (e.g.
`~/.cache/<host>-gpu/run_exclusive.sh <session_label> -- <command...>`) with
PID-liveness stale lock recovery and `trap EXIT` cleanup, releasing the lock
between individual test suites so neither session starves.

## 5. Merge, verify end-to-end, and audit against the Immutable Pillars Lockfile

1. Once each Pillar passes individually and passes coordinator diff review,
   create an integration branch from the committed baseline
   (`integrated-<slug>`).
2. Merge verified Pillar branches in dependency order (foundational memory,
   ABI, data-layout, or IR changes first; callers and consumers after).
3. Test the combined build through the same harness and fix cross-pillar
   interactions (for example, shared cache invalidation, barrier assumptions,
   or allocation lifetime mismatches) while keeping **100% of every originally
   identified Pillar active and intact**.
   - **Never silently disable one Pillar with a `=0` override or fallback to
     resolve a merge conflict.** If resolving a cross-pillar conflict would
     require altering, downgrading, or disabling any locked Pillar even
     slightly, halt immediately, explain the conflict/deviation and reasoning
     in plain sysadmin English, and wait for the user's explicit response.
4. Pair long execution runs with:
   - Manual `/compact` around **500K context tokens**, followed immediately by
     re-invoking `/unbounded-pillars` in Post-Compaction Full-Reload Mode.
   - Hourly independent `/deviation-audit` (`/audit-deviations`) checks against
     the full verbatim session log and the Immutable Original Pillars Lockfile,
     plus a final audit before declaring completion.
5. Report a final before-vs-after table comparing the committed baseline
   against the verified integrated stack across correctness, regressions, and
   target metrics.
