# Worked Calibration Examples (Before vs. After & Counter-Evidence Sharpening)

These three real-world calibrations — plus a domain-adaptation guide — show
exactly how Unbounded Pillars strips away the trained LLM effort/token-cost vs.
quality trade-off while sharpening every Pillar against first-principles
counter-evidence.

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
stripped away under the Better Wheel rule and the Alien Spacecraft ASI horizon,
the model used the exact same facts already on screen and produced:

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

Using the Alien Spacecraft ASI horizon, 5 parallel Domain Architects each drove
20 concurrent headless `pi` `deepseek/deepseek-flash` (`--thinking max`) workers
(100/100 completed) grounded in 180 verbatim Consensus peer-reviewed citations
and live hardware/SDK probes:

1. **Broken textbook assumptions:** Verified directly in `MacOSX27.2.sdk` that
   pinning `-mmacosx-version-min=26.2` compiled out `MTLLanguageVersion4_1`
   native sub-byte NAX; broke single-tensor Shannon entropy via exact global
   `I_4 x O(5120)` gauge rotations and truncated `k`-SVD folding a 202.8 GB SSD
   Engram table permanently into RAM; broke the 40-layer autoregressive wall at
   `0.000 nats` using CED `L0..L20` + batched `L21..L39` Lagged Audit and
   Dual-ANE SRAM drafters; verified live `ioreg` core topology (`36` cores,
   `FEAT_SME2p1=1`).
2. **Popular bad ideas falsified before writing code:** Killed cross-step
   hot-expert SLC pinning (755–1,424x per-step turnover), killed Leech lattice
   and GPU LUT-GEMM on M5 Ultra's scalar ALU ceiling, and gated CPU SME2 offload
   on live `libIOReport` TDP droop probes.
3. **Why immutable lockfiles and optional `/deviation-audit` matter:** During
   multi-hour execution, an independent forensic audit over 100% of the verbatim
   session log caught compaction drift (silently downgrading the heat-death
   horizon to "1-year" and sanitizing `=0` feature disables) and hidden shortcuts
   missed by self-audits (126 uncompiled `.metal` errors, fake `q+k+v` ANE
   attention, 19,376-byte cross-branch ABI mismatch).

---

## Calibration 3: Adversarial Counter-Evidence Stress-Test (`v1 → v2` on Basalt Dual-GPU)

Target workload: `jemo19/basalt` running `Qwen4-35B-A3B-NVFP4` on Windows with
RTX 5060 Ti 16 GB (`sm_120`) + RTX 3060 12 GB (`sm_86`, no P2P), where a prior
single-pass effort-averse run concluded *"throw away the 3060, keep 1-card at
419.9 tok/s, maybe squeeze +3–6%"*.

### Stage 1 (`v1`): 5×20 ASI Fan-Out Uncovered Massive Real Root Causes
An independent 5×20 fan-out (100 researchers + 125+ Consensus papers + 25+
GitHub issues) flipped the verdict and uncovered exact file:line bugs:
- `peer_hot_share_order` (`engine_local.cpp:76-96`) stuffing 1,540 ice-cold
  experts (`24.1%` of GPU 0 VRAM) into the 5060 Ti while exiling 3,840 hot
  experts to the 3060, plus `4.3–5.0 GiB` of idle 3060 replica VRAM (`U_both`).
- `0.00%` Tensor active scalar `q8_1` on `sm_86` despite `e2m1x2_half2` already
  existing in-repo (`nvfp4_grouped_mma.cuh:189-192`), plus an unsatisfiable
  `__launch_bounds__(256, 4)` over `26 KB` SMEM.
- 9 Flash-Next (`2560/512/10/640/128SM`) hardcodes silently crippling A3B
  (`q80p.cuh:14` `kBlocks=80`, `record_layer.cpp:130,181`, `mid_chain.cu:637`,
  and a latent `n_ff=640` memory-overrun bug in `dec_moe.cuh:810-818`).
- `122` uncaptured DFlash2 launches + `341 MiB` scratch bloat + unwired
  `drawn_pick` rejection sampling + `--peer-exclusive` causing the `-13.3%`
  `pp16384` regression while GPU 1 computed `0` FLOPs.

### Stage 2 (`v2`): Why Active Counter-Evidence Hunting Was Essential
Immediately red-teaming `v1` from first principles against Basalt's live code,
official RTX 5090 benchmarks (`docs/models/qwen4-35b-a3b.md`), and raw logs
caught **7 sharp corrections** without dulling a single valid Pillar:
1. **Falsified an inflated `40,300 tok/s` single-card prefill ceiling:** An
   all-resident RTX 5090 (`4.7×` SMs, `4.0×` DRAM BW) only hits `16,390 tok/s`
   on `pp16384`, and streaming `6.795 GB` over PCIe 4.0 x8 sets a hard `469 ms`
   bus floor — exposing an unprofiled non-DRAM prefill bottleneck and tightening
   projections to `13K–18K` (1-card) / `16K–24K` (2-stage layer-split).
2. **Caught an out-of-distribution `T=16` risk:** `dflash2.cpp:694` reads
   `B = c_.block` (`8`), and `forward.cpp:1364,1394` pads extra mask tokens
   while disabling CUDA graph capture — cleanly splitting projections into
   conservative `T=8` (`580–680 tok/s` Track A) vs gated `T=16` (`780–960 tok/s`).
3. **Caught a subtle steady-state nuance on `peer_hot_share_order`:** Adaptive
   swaps moved `948 MiB` back during the run, explaining why peer lookup share
   settled at `8.0%` rather than `~45%`.
4. **Retracted an apples-to-apples critique error:** Historical `485.6 tok/s`
   logs ran against a `463 tok/s` single-card baseline (`+2.4%–4.0%` apples to
   apples, not `+15.6%` vs `419.9 tok/s`).

This exact `v1 → v2 → v3` adversarial loop — plus building bespoke standalone
measurement wheels whenever existing data is sub-par — is what `v3.0.0` codifies
into the skill permanently.

---

### Calibration 4: Herdr Tab 21 Post-Mortem (`macbox-gdk` 30 FPS Assumption Trap & Single-Variable A/B Recovery)

Target workload: native ARM64/Metal Xbox Series X port on Apple M5 Ultra where
the game dropped to `~30 FPS` after a massive multi-pillar rewrite.

- **What went wrong without Stage 0B `BASELINE_LOCKED` & the Zero-Assumption Law:**
  Because the session did not capture an exhaustive pre-mutation per-variable
  baseline matrix before touching code, when the world rendered at `~30 FPS`
  the agent initially **assumed** the slowdown came from its rewrite — an
  assumption shortcut that humans use to save time.
- **What exhaustive measurement + single-variable A/B actually proved:**
  1. Measuring the untouched Dec 12 baseline (`base_1440p_drs`) proved `32.23 FPS`
     (`gpu_gap = 11.02 ms`) was **already baked in before the rewrite**, caused
     by a single global `SWPA` spinlock in `apply_skel_body_scales` (`2,919`
     samples in a 1000 Hz CPU sample, 7× hotter than anything else).
  2. Meanwhile, three *real* regressions had stacked invisibly on top: forced
     `res_pct=100` (`2560x1440` vs stock DRS `1706x960`), cold shader cache
     invalidation (`pending_skips`), and `+5.3 ms` CPU bubble from extra
     `LDAPR`/`STLR` TSO barriers in `libgame_code_v5_drf.dylib` (isolated via
     single-variable dylib A/B `ab_dylib_mode_a`).
  3. Equally, anchoring expectations to past observed `16–20 ms` runs hid deeper
     headroom; stripping past-performance anchoring and assuming `0.5 ms`/frame
     is possible until isolated hardware physics proves where the wall sits
     restored true Unbounded Pillars rigor.

---

## Domain Adaptation Beyond Performance Optimization (e.g., Game Development & Creative/General Systems)

Unbounded Pillars is **not** restricted to milking GPU throughput or latency.
Whenever a user invokes it for **game development**, **creative tools**,
**compilers**, **distributed architectures**, **security**, or **research**,
Phase 0 calibrates every pillar to the user's true quality goal rather than
forcing a performance-only template:

- **What "removing the effort/time-cost lever" means in Game Development:**
  Instead of an LLM proposing stripped-down placeholder mechanics, shallow NPC
  state machines, brittle hardcoded level scripts, or generic stock shaders
  because "building a rich systemic version takes too long", Unbounded Pillars
  removes all hesitation for depth and craft:
  - *First-principles quality ceiling:* tactile input responsiveness, systemic
    simulation depth, rich procedural/AI behavior, coherent art/audio/shader
    direction, deterministic replay & modding architecture, and rock-solid
    engineering hygiene.
  - *Bespoke measurement wheels:* automated soak/invariant fuzzers, physics &
    frame-pacing telemetry harnesses, procedural seed quality analyzers, and
    playable vertical-slice verification tests.
  - *Red-Team 1 & Red-Team 2:* Red-Team 1 hunts for gameplay exploits,
    simulation instability, architectural dead-ends, asset/memory cliffs, or
    fun-killing friction — NEVER pruning features for "scope/effort". Red-Team 2
    catches overly conservative cuts and engineers cleaner systemic solutions so
    the final `v3` plan delivers uncompromised quality.
