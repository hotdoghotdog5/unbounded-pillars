# Worked Calibration Example (Before vs. After)

This note shows the exact qualitative shift the protocol targets, distilled
from a real systems-optimization session (native port of an Xbox Series X game
running on an 80-core Apple Silicon workstation, stuck at `22.0 ms` / `45 FPS`
base despite `~3x` the console's raw shader throughput).

## Before (human-effort pruning active)

When asked "what if we write our own renderer?", the model anchored on human
timelines ("would take weeks", "multi-month clean-room rewrite", "medium /
large effort"):

- Proposed only **3 incremental levers** (barrier elision, parallel command
  encoding, direct shader backend).
- Projected stopping at `14-15.5 ms` (`65-72 FPS`).
- Closed by narrowing scope to the smallest single next step ("Want me to start
  on #1 right now?").
- **Missed 3 major whole-layer eliminations** even though every fact needed to
  design them was already in context (`360 GiB` max single GPU buffer, 441K
  recompiled functions carrying thread-private stack/`.rdata` TSO fences, and
  512 GB unified RAM sitting behind CPU `mprotect` write-watch detiling).

## After (unbounded horizon applied, zero new tool calls)

On the very next turn, given the Better Wheel rule and the unbounded horizon
frame (1 year of continuous work, no sleep, no token limits), the model used
the exact same facts already in context and produced:

1. **Physics floor vs. bad-wheel gap:** Derived a `7-9 ms` silicon floor and
   flagged `~13 ms` (`60-65%` of frame time) as bad-wheel overhead.
2. **Clean-slate boundary kept sane:** Kept non-bottleneck domain assets (the
   game's proprietary lighting/art shaders) untouched instead of proposing a
   fantasy engine rewrite.
3. **6 orthogonal, A/B-verifiable Pillars:**
   - **Pillar 1:** Single contiguous 24 GiB zero-copy GPU arena (`va + DELTA`),
     eliminating ~100K per-page wrappers and the software GPU page-table MMU.
   - **Pillar 2:** Per-command-list dependency DAG, per-resource barrier
     elision, tiny-dispatch wave batching, and TBDR render-pass coalescing.
   - **Pillar 3:** Direct multi-threaded command encoding into native command
     buffers (eliminating double-recording through a single-threaded lock).
   - **Pillar 4:** Direct ISA-to-native-IR shader compiler bypassing a generic
     bindless middleman wrapper.
   - **Pillar 5:** Whole-program relaxation of mathematically race-free stack
     and `.rdata` TSO barriers across all 441,640 functions plus inline-cached
     indirect dispatch.
   - **Pillar 6:** GPU-side compute texture detiling over unified memory with
     persistent RAM residency, eliminating CPU write-watch faults.

Executed concurrently across 6 isolated git worktrees with a serialized FIFO
hardware Test Runner and merged onto an integration branch, all 6 pillars
verified active together with `0` GPU errors, taking Stock Ultra RT ON base FPS
to `51.80` (`+52.4%` over the initial `34.0 FPS` native baseline) and Frame
Generation past `102 FPS`.

## What to calibrate on

The difference between the before and after turns was not more data or a bigger
wish list. Every fact was already on screen. Removing human-effort pruning
forced a scan of every layer in context for whole-layer eliminations while
holding firm on soundness and measurable A/B checks.
