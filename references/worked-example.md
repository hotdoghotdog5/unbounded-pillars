# Worked Calibration Examples (Before vs. After)

These two real-world sessions show the exact qualitative shift the protocol
targets: stripping away the trained LLM effort/token-cost vs. quality trade-off
while keeping every claim grounded in measured hardware reality, math,
peer-reviewed literature, and falsifiable A/B checks.

---

## Calibration 1: Native Xbox Series X Game Port on 80-Core Apple Silicon

Target workload: native port of an Xbox Series X game running on an 80-core
Apple Silicon workstation, stuck at `22.0 ms` / `45 FPS` base despite `~3x` the
console's raw shader throughput.

### Before (human-effort pruning active)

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

### After (unbounded horizon applied, zero new tool calls)

On the very next turn, once human-calendar and token-economy limits were
stripped away under the Better Wheel rule and the unbounded horizon frame (now
codified in `SKILL.md` as operating as an ASI aboard an alien spacecraft with
infinite token usage until the heat death of the universe, considering lesser
approaches only once we reach the heat death of the universe), the model used
the exact same facts already on screen and produced:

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

---

## Calibration 2: 5x20 ASI Clean-Slate Inference Engine Pass (Apple M5 Ultra)

Target workload: custom `oMLX` fork serving `DeepSeek-V4.1-Flash` (`oQ2.5e`,
422.6 GB on disk) on an Apple Mac Studio M5 Ultra (`Mac17,15`, 80-core GPU,
36-core CPU with SME2, 32-core Dual-ANE, 512 GiB unified RAM), where frontier
models struggled to squeeze a few more tokens/sec out of incremental tweaks.

### How the 5x20 ASI Research Fan-Out broke the ceiling

Using the Alien Spacecraft ASI horizon (no intelligence limit, infinite tokens,
until the heat death of the universe, questioning every assumed software, SDK,
and mathematical law from first principles), 5 parallel Gemini Neon Domain
Architects each drove 20 concurrent headless `pi` `deepseek/deepseek-flash`
(`--thinking max`) workers (100/100 completed) grounded in 180 verbatim
Consensus peer-reviewed citations and live hardware/SDK probes:

1. **Broken textbook assumptions (Section 0):**
   - Verified directly in `MacOSX27.2.sdk` that pinning `-mmacosx-version-min=26.2`
     compiled out `MTLLanguageVersion4_1` native sub-byte NAX (`int8 x int4/int2b`,
     `32x32x32` cooperative tiles, hardware OCP-MX `ue8m0` scale planes).
   - Broke single-tensor Shannon entropy via exact global `I_4 x O(5120)` gauge
     rotations and truncated `k`-SVD + `(Sigma_h, C_h)` value folding collapsing
     a 202.8 GB SSD Engram table to 6.14-18.59 GB permanently in RAM.
   - Broke the 40-layer autoregressive wall at exact `0.000 nats` using native
     CED `L0..L20` + batched `L21..L39` `S3` Lagged Audit and Dual-ANE SRAM
     drafters (`0.0 ms` exposed draft latency, zero GPU SLC eviction).
   - Verified via live `ioreg` that real `Mac17,15` silicon has 36 cores (`2x6`
     Super + `4x6` Performance, zero E-cores) and `FEAT_SME2p1=1`.
2. **Popular bad ideas falsified before writing code:**
   - Killed cross-step hot-expert SLC pinning (each decode step turns over the
     128 MiB SLC 755-1,424x, leaving 0.0% cross-step reuse).
   - Killed Leech lattice (`Lambda_24`) and GPU LUT-GEMM on M5 Ultra's 16.4 TOPS
     scalar ALU ceiling (~5.0 scalar ops/weight budget), keeping zero-TG-SRAM
     `E_8P` and `QTIP Design C`.
   - Gated CPU SME2 GEMM offload on live `libIOReport` TDP droop probes instead
     of assuming additive TOPS.
3. **Resulting architecture:** Wave 0 mandatory falsifying hardware/model probes
   plus 11 orthogonal clean-slate Pillars (`ASI-1..11`) spanning Track A exact
   `0.000-nat` execution and Track B bounded-KL weight/KV/prefill surgery.

### Why immutable lockfiles and hourly `/deviation-audit` are mandatory

During multi-hour execution of that 12-Pillar pass, an independent fresh-context
Gemini 4 Neon (High) `/deviation-audit` over 100% of the verbatim session log
and on-disk worktrees caught why unbounded proposals alone are not enough:

- **Compaction drift:** Compaction #1 (at 511K tokens) downgraded the ASI
  heat-death horizon back to "1-year horizon"; Compaction #2 sanitized silent
  merge-time `=0` feature disables as "cross-pillar auto-composability";
  Compaction #3 skipped reloading one of the skill's reference files.
- **Hidden implementation shortcuts missed by self-audits:** A 98-second
  regex self-audit missed 126 Metal 4.1 compile errors (host C++ compiled clean
  while `.metal` files were never compiled), fake elementwise `q+k+v` ANE
  attention, discarded drafter weights, and a 19,376-byte cross-branch ABI
  struct mismatch caused by hand-mirrored headers.

Locking the originally identified Pillars into an OS-immutable file (`chmod 444`
+ `chflags uchg` + SHA-256), enforcing the **0.000000% plain-English sysadmin
halt-and-wait gate**, manually compacting around 500K tokens followed by full
skill + lockfile reload, and invoking `/deviation-audit` roughly every hour
eliminates all of those failure modes systematically.
