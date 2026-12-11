# Parallel Pillar Execution Playbook

Use this protocol only after the user approves executing multiple orthogonal
Pillars concurrently.

## 1. Lock a clean baseline first

- Commit a clean baseline branch or tag (`baseline-<slug>`) in every affected
  repository before spawning workers.
- Record the exact baseline telemetry, benchmark output, and pass/fail checks
  so every Pillar and the final integration merge compare against one fixed
  reference.

## 2. Isolate branches, worktrees, and build outputs

- Create one git branch and one git worktree per Pillar:
  `pillar-1-<slug>`, `pillar-2-<slug>`, etc.
- Give each worktree its own build/cache output directory (`CARGO_TARGET_DIR`,
  per-pillar `build/` dir, or dedicated output path) so parallel compiles never
  contend on lock files or overwrite another worker's binaries.
- Watch free disk space if multiple worktrees compile large native targets.

## 3. Spawn context-forked concurrent workers

- Spawn one worker per orthogonal Pillar using the strongest available
  reasoning model (in Antigravity: `invoke_subagent` or `/swarm`; in Pi:
  `subagent` / fleet panes; in Claude Code: isolated subagents).
- Give every worker the full diagnosis and its explicit contract:
  - Baseline commit SHA and exact worktree/branch path.
  - Owned files/subsystems and what is out of bounds.
  - Soundness invariants that must never be violated.
  - Exact A/B verification criteria and how to submit tests.

## 4. Serialize exclusive test resources with a FIFO Test Runner

When verification requires an exclusive shared resource (single GPU, live
GUI/game window, physical hardware host, single staging DB, or fixed network
port), workers must **never** launch that resource directly.

1. Create a shared queue directory with `pending/`, `running/`, `done/`, and
   `failed/` subfolders.
2. When a worker is ready to test, it writes a timestamp-prefixed ticket file
   into `pending/` (for example `<epoch_ms>_pillar-2_01.md`) containing:
   - Submitter identity, branch/worktree, and built binary/artifact path.
   - Exact test command, environment variables, and workload instructions.
   - Explicit pass/fail criteria and target metrics.
3. Run one dedicated **Test Runner** worker that watches `pending/` in strict
   FIFO creation order:
   - Moves the oldest ticket to `running/`, executes the test under a hard
     runtime budget (for example, max 2 minutes of active workload execution),
     and checks correctness, error counts, and target telemetry.
   - On **PASS**: moves the ticket to `done/` with full measured metrics and
     notifies the submitting worker and coordinator.
   - On **FAIL**: moves the ticket to `failed/` with concrete failure logs,
     metrics, and artifacts, and returns it to the submitter so the worker can
     fix the defect and resubmit a new ticket.

If tests are pure unit/CPU tests with no shared hardware or port contention,
workers can run them locally inside their own worktrees without a FIFO queue.

## 5. Merge, debug cross-pillar boundaries, and verify end-to-end

1. Once each Pillar passes individually, create an integration branch from the
   committed baseline (`integrated-<slug>`).
2. Merge verified Pillar branches in dependency order (foundational memory,
   data-layout, or IR changes first; callers and consumers after).
3. Test the combined build through the same harness and fix cross-pillar
   interactions (for example, shared cache invalidation, barrier assumptions,
   or allocation lifetime mismatches).
4. Report a final before-vs-after table comparing the committed baseline
   against the verified integrated stack across correctness, regressions, and
   target metrics.
