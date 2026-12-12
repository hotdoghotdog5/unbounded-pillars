 All findings below come from read-only inspection of the live serving setup (PID 64810 running dsp41-dspine/omlx-085 branch
  dsp41/v0.8.5-custom commit 769510e, MLX 0.32.5, Python 3.12.16), the serving checkpoint
  models/apetersson/DeepSeek-V4.1-Flash-1017-Abliterated-MLX/config.json (apetersson/DeepSeek-V4.1-Flash-1017-Abliterated-MLX,
  oQ2.5e), .omlx/model_settings.json, Library/LaunchAgents/com.gube.omlx.plist, the V1 matrix
  m5-ultra-deepseek-v41-benchmarks/data/full_matrix_18199.json, m5-ultra-deepseek-v41-benchmarks/data/roofline_oq25e.json, results/
  microbenchmarks, and live Dec 7-12 telemetry. No production files were modified and no GPU load was launched against the live
  server.

  1. Measured baseline and true physics floor

  Hardware and serving baseline

  Host: Apple M5 Ultra (Mac17,15, applegpu_g17d), 80-core GPU with per-core Metal 4 Neural Accelerators (NAX), 36-core CPU (12 Super +
  24 Performance), 32-core Neural Engine, 512.0 GiB unified RAM (max_recommended_working_set_size = 480.0 GiB, max_buffer_length =
  360.0 GiB), macOS 27.2.1.

  Model: DeepSeek-V4.1-Flash-1017-Abliterated-MLX (oQ2.5e, 40 layers, H=5120, 64 Q heads / 1 KV head, head_dim=512, hc_mult=4, 384
  routed experts top-6 at 2-bit/3-bit affine gs=64, 1 shared expert at 8-bit affine gs=64, 4 KV sources [2,8,14,20] at ratios
  [2,2,2,1], 8 indexer layers, 202.76 GB FP8/E8M0 Engram tables SSD-offloaded at layers 1 and 14, 8.05 GB 3-layer DSpark MTP head,
  217.91 GB non-Engram runtime weights). Active settings: deepseek_v41_ced_prefill_enabled=true, deepseek_v41_engram_ssd_offload=true,
  mtp_enabled=true, OMLX_DSPARK_PCTREE=1, OMLX_DSPARK_PCTREE_BUDGET=8, OMLX_DSV41_MAX_VERIFY_ROWS=256, a8_prefill_enabled unset
  (evaluates to False).

  Current measured performance on Wave 43 / omlx-085:

  • Prefill (cold / incremental uncached, m5-ultra-deepseek-v41-benchmarks/data/full_matrix_18199.json): 5K 3,459-3,494 tok/s, 50K
  peak 4,172-4,224 tok/s, 150K 4,005-4,025 tok/s, 250K 3,579-3,651 tok/s, 500K 3,078-3,084 tok/s, 750K 2,354-2,381 tok/s, 1M cold
  (999,928 tokens) 2,647.6 tok/s (377.67 s).
  • Warm shared-prefix TTFT at 750K with 2 uncached tokens (750K_prose_B32): 39.53 s median, 61.13 s p95 (1.25-1.91 s per slot), wired
  RAM climbs to 336.5-359.0 GiB, macOS swap grows by +18.70 GiB (2.02 -> 21.17 GiB).
  • Decode B=1: 46.9 tok/s (21.3 ms/step, R=1 no-draft ref in m5-ultra-deepseek-v41-benchmarks/data/roofline_oq25e.json); with DSpark
  PCTree, 69.4 / 88.5 / 120.8 tok/s at 5K (prose / thinking / tool) and 66.8 / 76.7 / 85.2 tok/s at 750K. Live Dec 12 telemetry at
  560K context (B=1, R=8, tool calls, tau=4.45): verify_ms = 39.76 ms, step_period_ms = 47.28 ms (7.52 ms outside verify), E_unique =
  26.2, 84-121 tok/s.
  • Aggregate decode (with_prefill_wall_agg_tps across B=8 -> 16 -> 24 -> 32):
      • 5K prose: 188.4 -> 271.0 -> 278.6 -> 328.6 tok/s (per-slot raw drops 28.4 -> 21.8 -> 14.2 -> 12.5).
      • 5K tool: 293.3 -> 397.6 -> 392.4 -> 331.2 tok/s (aggregate falls backwards past B=16).
      • 250K prose: 114.7 -> 150.0 -> 134.1 -> 132.4 tok/s.
      • 750K prose / tool: peaks at B=16 (74.4 / 78.1 tok/s) and collapses at B=32 to 54.6 / 63.8 tok/s (2.7 / 3.5 tok/s/slot, a 4.6x
      drop from 5K while B=1 only drops 3.8%).


  Derived physics floor

  Two hard silicon ceilings govern this box:

  1. DRAM bandwidth (decode and verify bound): Apple's spec is 1,200 GB/s. Prior
  m5-ultra-deepseek-v41-benchmarks/data/roofline_oq25e.json used conservative 950 / 1,024 GB/s constants, but
  dsp41-dspine/results/wave5_step10/microbench_pipelined.json on this exact unit already measured 1,039.8 GB/s on incompressible
  random 2-bit affine MoE weights and 1,028.6 GB/s on incompressible random BF16 lm_head (1,209-1,220 GB/s on mx.ones, which may
  benefit from memory compression; random-data pure memcpy is an unverified bound). We compute floors at both 1,040 GB/s (proven
  incompressible floor) and 1,200 GB/s (peak).
  2. NAX matrix compute (prefill bound): External M5 Ultra benchmarks report ~140 TFLOPS BF16/FP16 NAX (unverified bound on this unit)
  and ~280 TOPS INT8xINT8->INT32 NAX (unverified bound, matching M5's 2x INT8 tensor throughput used in
  dsp41-dspine/omlx-085/omlx/custom_kernels/quant_matmul/csrc/oq_q8_a8_nax.metal), plus idle 32-core Dual-ANE and 36-core CPU SME/AMX
  (~25-45 TFLOPS additional co-execution, unverified bound).

  Exact prefill physics math (CED L0-19 + L20 KV/index-K) from models/apetersson/DeepSeek-V4.1-Flash-1017-Abliterated-MLX/config.json:

  • Fixed CED FLOPs per token: 17.32 GFLOPs/tok (8.49 routed MoE + 5.06 dense attention + 1.54 sparse attention + 1.42 shared MoE + 0.
  63 Engram wkv + 0.18 compressor/indexer projections). Of that, 15.78 GFLOPs/tok (91.1%) is INT8-eligible linear/MoE GEMM.
  • Context-dependent sparse indexer scan across L2, L8, L14 (ratio=2): 3 * 2 * 32 * 128 * (ctx / 2) = 0.61 GFLOPs/tok marginal at 50K,
  3.07 at 250K, 9.22 at 750K, 12.29 at 1M (6.14 cold average across 0..1M). Because indexer K is FP4 E2M1 x UE8M0, 2 * E2M1 maps
  exactly into int8_t ([-12, 12]), so 100% of indexer FLOPs are INT8xINT8 NAX-eligible.
  • Weight DRAM per 8,192-token CED chunk (1x read): ~105.0 GB -> 101 ms at 1,040 GB/s (81,100 tok/s). Prefill is strongly compute-
  bound, not weight-bandwidth-bound.
  • Compute floor (GPU NAX alone, unverified bound on exact M5 Ultra TFLOPS):
      • At 50K (17.63 GFLOPs/tok cold avg): 7,942 tok/s at 140 TFLOPS BF16, 14,608 tok/s at 280 TOPS INT8 + 140 TFLOPS BF16 attention
      (~17,000-19,000 tok/s adding Dual-ANE + 36-core CPU).
      • At 1M cold avg (23.46 GFLOPs/tok): 5,967 tok/s BF16, 11,198 tok/s INT8 NAX (~13,000-14,500 tok/s with Dual-ANE + CPU).


  Exact decode and aggregate physics math (safetensors headers: 7.92 GB dense with Q4 shortlist head, 519.05 MB per unique routed
  expert across 40L, 207.2 GB hard ceiling when all 384 experts activate; 33.5 GFLOPs/tok across 40L):

  • R=1 no-draft:
      • B=1 (11.03 GB): 10.6 ms (94.3 tok/s) @ 1,040 GB/s, 9.2 ms (108.8 tok/s) @ 1,200 GB/s.
      • B=16 (E_skew=65, 41.66 GB): 40.1 ms (399.5 agg) @ 1,040 GB/s, 34.7 ms (460.9 agg) @ 1,200 GB/s.
      • B=32 (E_skew=110, 65.01 GB): 62.5 ms (511.9 agg) @ 1,040 GB/s, 54.2 ms (590.6 agg) @ 1,200 GB/s.
  • Speculative verify (M = B * R rows, tau accepted tokens/slot, skewed E_unique calibrated to live telemetry M=8->26.4, M=48->103):
      • B=1, R=8 (21.6 GB, tau=4.45 live / 5.5 improved): 20.8 ms @ 1,040 -> 214-265 tok/s (247-305 tok/s @ 1,200 GB/s).
      • B=16, M=64 (E~140, 80.6 GB, tau=3.0-3.6): 77.5 ms @ 1,040 (15.6 ms BF16 compute) -> 619-743 agg tok/s (715-858 @ 1,200).
      • B=32, M=128 (E~229, 126.8 GB, tau=3.1): 121.9 ms @ 1,040 (31.1 ms compute) -> 814 agg tok/s (939 @ 1,200).
      • The rooflines' real ridge (B=64..128, M=256..512): Once M >= 256, active weights saturate near the 207.2 GB total-model
      ceiling (199 ms @ 1,040 GB/s, 173 ms @ 1,200 GB/s) while compute does not overtake DRAM until M ~ 550-800. At B=128, M=512,
      tau=3.0, the DRAM floor hits 1,978-2,282 agg tok/s (15.5-17.8 tok/s/slot). DeepSeek-V4.1's KV+index-K is only 890 B/tok (0.226
      GB per unshared 250K slot), so 512 GiB RAM physically holds B=64..128 easily once KV duplication is removed.
  • Information-theoretic entropy check (measured directly on oQ2.5e safetensors shards on CPU):
      • Dense 8-bit affine wq_b, wo_b, shared_experts: 7.67-7.70 / 8.00 bits (96%). Per-group min-max scaling flattens these
      histograms, so lossless entropy coding cannot shrink them past ~4%. That is a hard information-theoretic bound.
      • Routed MoE BF16 scales and biases (34.8 GB total, 90.6 MB/expert, 17.5% of routed MoE bytes): scales high byte (sign+exp) has
      0.733 / 8 bits entropy (7.53 / 16 total); biases high byte has 1.439 / 8 bits (8.86 / 16 total). Nearly half of all routed
      metadata bits are redundant exponent copies.
      • wo_a BF16 (2.68 GB disk): 6.71 / 16 bits total. engram.embed.weight F8_E4M3 (196.6 GB): 6.53 / 8 bits (81.6%).


  Quantified bad-wheel gap

   Metric                          │           Current baseline │  Physics floor (1,040-1,200 GB/s, │ Bad-wheel gap
                                   │                            │       280T INT8 unverified bound) │
  ─────────────────────────────────┼────────────────────────────┼───────────────────────────────────┼─────────────────────────────────
   Prefill @ 50K                   │ 4,224 tok/s (74.4 TFLOP/s) │               14,600-19,000 tok/s │ 3.5x-4.5x (71-78% overhead)
   Prefill @ 1M cold               │                2,648 tok/s │               11,200-14,500 tok/s │ 4.2x-5.5x (76-82% overhead)
   Warm 750K B=32 TTFT (2 unc tok) │  39.53 s med / 61.13 s p95 │                     0.025-0.035 s │ ~1,100x-1,700x (99.9% overhead)
   Decode B=1 (R=1 / R=8 tool)     │        46.9 / 94-121 tok/s │            94-109 / 214-305 tok/s │ 2.0x-2.5x (50-60% overhead)
   Aggregate B=16 (5K / 750K)      │      271-398 / 74-78 tok/s │              619-858 tok/s (flat) │ 2.1x-11x
   Aggregate B=32 (5K / 750K)      │      329-338 / 55-64 tok/s │              814-939 tok/s (flat) │ 2.5x-17x
   Peak aggregate (B=64..128)      │         Blocked above B=32 │                 1,140-2,280 tok/s │ Unreached (architecture wall)

  Five missing probes needed before mutating code (do not run while PID 64810 is actively serving)

  1. Prefill per-op waterfall on one 8,192-token chunk at 50K and 750K (currently zero prefill profiling exists on disk).
  2. M5 Ultra NAX + Dual-ANE + CPU SME TFLOPS microbench ([8192, 5120] @ [5120, 5120] BF16 vs INT8xINT8->INT32 vs IOSurface
  ANE/Accelerate) to replace the [unverified bound] compute ceilings.
  3. Incompressible random-data DRAM memcpy + SLC stride-latency sweep to pin the true ceiling between 1,040 and 1,200 GB/s and
  measure SLC capacity.
  4. Wave 43 OMLX_V41_PHASE_PROFILE=1 decode waterfall at B=1 R=8, B=16 M=64, and B=32 M=128 (5K vs 750K), since only Wave 5's
  barriered waterfall is on disk.
  5. DFly2-B6-MLX M5 Ultra acceptance benchmark on real code/tool/long-context prompts (currently only vendor H20 numbers exist).

  2. Full-stack indirection and compromise audit

  Ranked by measured or analytically bounded impact across aggregate decode and prefill:

  1. Hot-cache bytes deserialization + dense per-slot KV copy + 235K .tolist() syncs + 1,280 mx.eval barriers
  (dsp41-dspine/omlx-085/omlx/cache/paged_ssd_cache.py:4470-4538, dsp41-dspine/omlx-085/omlx/cache/prefix_cache.py:3929-3944,
  dsp41-dspine/omlx-085/omlx/cache/deepseek_v41_delta.py:87-159, dsp41-dspine/omlx-085/omlx/scheduler.py:6994-7035): _hot_cache stores
  raw Python bytes in anonymous heap (64 GB), deserializes 29.32 GB into 942,080 MLX arrays across B=32 at 750K, throws away 7.33 GiB
  of SWA windows from blocks 0..90, concatenates 20.0 GiB of duplicate dense KV, and runs serially on _mlx_executor while decode-
  fairness ignores restore time. Measured cost: 39.53 s med / 61.13 s p95 TTFT (750K_prose_B32), stalling all running decode slots and
  driving +18.70 GiB swap.
  2. MLX 0.32.5 Metal 3 command submission, per-op graph barriers, and mx.fast.metal_kernel n_bufs <= 16 wall (libmlx.dylib symbol
  audit: 0 MTL4 runtime calls in __TEXT,__text; dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/decode_fused.py:1219-1225,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/decode_fused.py:2130,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/decode_fused.py:3029,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/kernels.py:1157-1192): Forces 940-970 separate Metal 3 dispatches/step at B<=16 (2,
  500-3,400+ at B=32), CPU std::unordered_set hazard tracking per dispatch, 3.7-12+ GB/step of unfused intermediate DRAM round-trips
  (pv split-K 1.64-4.92 GB, Q 5x re-read 0.98-2.95 GB, HC 0.30-0.89 GB, MoE 0.46-1.37 GB), and hard-coded case 0..15: buffer tables
  that disable use_tail_overlay (doubling KV to 2.125x ping-pong = 42.4 GiB at B=32), use_win_split, _prepare_compressed_parts_mb, and
  Batch PCTree right at B > 16.
  3. Broken routed MoE A8 prefill + a8_prefill_enabled=False + BM=16 KS=2 decode-kernel prefill fallback
  (dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/loading.py:499,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/moe_expert_tiled.py:7206-7228,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/a8.py:42-63, dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/language.py:840-857):
  repack_v41_weights_tiled() zeroes e.w1/w3/w2.weight to 1D stubs, so routed_experts_a8's ndim == 3 check fails on all 40 layers even
  if a8_prefill_enabled is flipped on. Prefill runs decode's BM=16, KS=2 A16 BF16 kernel on ~128 tokens/expert (reading every expert
  8x instead of 1-2x, losing 2x INT8 NAX compute) and allocates a 503 MB/layer selected copy even though direct_x=False exists. Dense
  wo_a runs stock BF16 mx.einsum (dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/language.py:493-494) and L2/8/14 compressor casts x
  to FP32 twice. Impact: Caps 50K prefill at 4,224 tok/s (74.4 TFLOP/s; exact per-op split needs Probe #1).
  4. Long-context sparse indexer cliffs: prefill group < 64 at ctx > 524K and decode _INDEX_TILE_KEYS = 524,288 at B > 16
  (dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/kernels.py:1057-1094,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/kernels.py:2248-2284,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/decode_fused.py:2618-2621,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/decode_fused.py:2797-2801):
      • In prefill above 524K, _radix_index_topk's 64 MiB cap drops group to 44 (750K) and 33 (1M), kicking L2/8/14 off 2D NAX into 1-
      query/TG _nax_decode_kernel(0): 835.6 GB/chunk FP4 key reads (~1.02 s/chunk DRAM alone) + 147 GB/chunk FP32 score R/W + 747 mx.
      eval syncs/chunk. Below 524K, _index_unpack_kernel still re-unpacks all keys 13-128x per chunk.
      • In B=32, 750K decode, L20 > 524,288 returns None from _verify_prepare_nb, triggering 32 serial _verify_prepare calls with 64-
      96 blocking mx.eval stalls + 4.9-9.8 GB/step L20 index-K re-reads; meanwhile varying per-token widths shatters _INDEX_NAX_SHARED
      on L2/8/14 (4.9-7.35 GB/step).
  5. The B > 16 scheduler ejection and M > 64 / M > 128 kernel cliffs (dsp41-dspine/omlx-085/omlx/patches/mlx_lm_mtp/pctree.py:78-84,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/moe_expert_tiled.py:3512-3519,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/head.py:35, dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/decode_moe.py:1332,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/dspark.py:148, dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/mtp.py:425): Above
  B=16, Batch PCTree turns off (BatchPolicy can park DSpark onto non-NAX decode_block_nb). Above M=64, wo_a and shared_experts jump to
  tm=2 (+2.89 GB/step double weight read). Above M=128 (hit on tool mode at B=24 d=5 and B=32 d=4..5), all six custom kernels fall
  back simultaneously (full 1.32 GB BF16 lm_head, 315 MB FP32 gate, 3x mx.argsort, unfused wo_a/shared/DSpark). Bonus bug: duplicate
  @property _omlx_mtp_max_verify_rows at dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/mtp.py:425-429 silently overwrites 256 with
  16.
  6. Post-verify CPU-GPU sync bubbles and B=1 parity gaps (dsp41-dspine/omlx-085/omlx/patches/mlx_lm_mtp/batch_generator.py:5779-6110,
  dsp41-dspine/omlx-085/omlx/patches/mlx_lm_mtp/pctree.py:1224-1478, dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/dspark.py:963,
  dsp41-dspine/omlx-085/omlx/telemetry_opt210.py:250-279, dsp41-dspine/omlx-085/omlx/scheduler.py:16668-16680): Live step_period_ms -
  verify_ms is 5.4-7.5 ms at B=1 (15.9 ms at B=8 long ctx). Causes: blocking materialize_pctree waiting on prior-step DSpark + 40x mx.
  take mtp_tree_commit, missing early async_eval at B<4, missing Wave 33B zero-scatter head and Wave 33E Bitonic-512 topk at B=1,
  synchronous 40-layer e_unique mx.eval in telemetry, blocking mx.synchronize() every 1,024 tokens, and _cleanup_finished draining the
  GPU whenever any slot ends.
  7. 18-layer 6x redundant KV unpack, full-prefix growth.append copies, and inter-chunk pool teardowns in prefill
  (dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/packed_attention.py:265-271,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/growth.py:22-86, dsp41-dspine/omlx-085/omlx/scheduler.py:7804-7805,
  dsp41-dspine/omlx-085/omlx/prefill/packed.py:280-301): L2-7, L8-13, L14-19 unpack identical shared["kv"] 6 times each (9.22 GB/chunk
  at 1M); growth.append (_MAX_ROWS=64) copies the full prefix every chunk (54 GB over 1M); Scheduler._clear_cache() runs mx.
  synchronize() + mx.clear_cache() between every 8K chunk; _prefill_cache_scope clamps pool to 8 GiB on 512 GiB RAM; deepseek_v41 is
  excluded from packed multi-request prefill (for row in range(B) serial loop).
  8. SSD-offloaded Engram I/O cliffs and un-evicted 188.83 GiB OS page-cache leak
  (dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/storage.py:55-311,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/engram.py:319-325): Neither mmap nor os.pread sets F_NOCACHE/MADV_DONTNEED, so "SSD
  offload" quietly consumes up to 188.83 GiB of OS file cache anyway while still suffering 300-600 GB of random 16 KiB reads on 1M
  cold prefill, a 60-second pread penalty on a single evicted mincore page, double CPU np.unique sorts per chunk, and
  ADVISE_MAX_ROWS=4096 tripping 48-thread os.pread at B >= 24 verify (> 170 tokens).
  9. Drafter capacity ceiling and 0.44 nats quant mismatch (dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/dspark.py,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/dfly2.py:373-415,
  models/apetersson/DeepSeek-V4.1-Flash-1017-Abliterated-MLX/KL_DIVERGENCE.md): Built-in DSpark caps at depth 5, 128-token local ring,
  and rank-256 MarkovHead, and was trained on native BF16 (0.44 nats away from oQ2.5e). DFly2-B6-MLX (7.5 GB on disk) adds 646-key
  global target KV context without a drafter KV cache, but dfly2.py runs 5 serial Q4 lm_head calls, lacks PCTree, and falls off NAX
  MoE at B > 10.
  10. Host serialization on _mlx_executor and duplicate dense weight residency (dsp41-dspine/omlx-085/omlx/engine/vlm.py:5651-5657,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/moe_expert_tiled.py:7284-7399): VLMBatchedEngine renders and tokenizes 750K prompts
  on _mlx_executor, blocking scheduler.step(). Meanwhile ~10.9-12.3 GB of duplicate dense weight copies stay wired (3 copies of wo_a,
  2 copies of wq_a/wq_b/wkv/wo_b/shared).

  3. Clean-slate boundary check

  Replace outright (where the wheel is the bottleneck):

  • MLX's Python-driven Metal 3 per-op execution loop for DeepSeek-V4.1 (decode_fused.py, decode_layer.py, decode_moe.py, kernels.py,
  dspark.py, moe_expert_tiled.py dispatch glue): 43 waves of heroic kernel work hit a hard wall inside mx.fast.metal_kernel (31-buffer
  slot limit causing the B=16 cliff, mandatory DRAM round-trips between every kernel, Metal 3 CPU hazard tracking, no indirect
  dispatch, blocking host syncs). Replace the model execution loop with a native C++/ObjC++ Metal 4 engine inside omlx/custom_kernels/.
  • The bytes-serialized prefix cache and contiguous growth.py KV store for DeepSeek-V4.1 (paged_ssd_cache.py hot tier,
  deepseek_v41_delta.py concat restore, growth.py ping-pong): Patching around mx.concatenate cannot fix B=32 750K prefix restore.
  Replace with a zero-copy GPU paged radix-tree pool.
  • The prefill routed-MoE and _radix_index_topk indexer paths (a8.py stub check, BM=16 prefill MoE, 64 MiB score-materializing
  indexer): Replace with tile-major BM=64/128 INT8xINT8 NAX MoE and a fused streaming online-topK 2D INT8-NAX indexer.
  • The built-in frozen depth-5 DSpark drafter (for maximum tau): Keep lossless verification against oQ2.5e, replace the drafter with
  a self-distilled global-context deep drafter (block_size=12..16) plus Metal 4 PCTree.

  Do NOT rewrite (rewriting destroys value or hits the same silicon boundary):

  • The HTTP/OpenAI/SSE server, auth, DSML tool/thinking parser, and model registry (omlx/server.py, output_parser.py, tool_parser.
  py): Move tokenization/parsing off _mlx_executor onto worker threads, keep the protocol layer intact.
  • The oQ2.5e checkpoint weights and exact target verification math: Keep the target sampling distribution bit-exact by default (zero
  silent quality regression). Any dense weight re-quantization stays opt-in behind a multi-token KL gate.
  • The existing proven MSL 4.0 NAX inner-loop microkernels (v41_nax_mma_16x32x16 in
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/moe_expert_tiled.py:448-467, oq_q8_a8_qmm_t_nax in
  dsp41-dspine/omlx-085/omlx/custom_kernels/quant_matmul/csrc/oq_q8_a8_nax.metal, sparse_attention_nax.py): Reuse and fuse their
  register-direct NAX math inside the Metal 4 C++ engine rather than rewriting verified MMA fragment layouts from scratch.
  • CED prefill math (L0-19 encoder + 128-token L20-39 tail): Already mathematically exact for DeepSeek-V4.1's CSA2 architecture and
  already removes ~50% of bulk prefill FLOPs. Preserve it inside packed multi-request prefill.

  4. The 6-pillar "Better Wheel" architecture

  Ordered by dependency and execution leverage. Pillars 1-5 and 6A preserve exact target oQ2.5e outputs (0.000 nats KL drift); Pillar
  6B is an explicit opt-in precision tier.

  Pillar 1: Native C++/ObjC++ Metal 4 DeepSeek-V4.1 execution engine (libdsv41_metal4)

  • What is broken in the current wheel: MLX 0.32.5 has zero MTL4 runtime calls, dispatches 940-3,400+ Metal 3 kernels/step from
  Python with per-dispatch CPU hazard sets, caps multi-buffer shaders at n_bufs <= 16
  (dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/decode_fused.py:1219,
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/kernels.py:1157), spills 3.7-12+ GB/step of intermediates through DRAM (wq_b 5x re-
  read, split-K pv partials, HC partials, MoE h_r/routed_sorted), drops off 6 custom kernels above M=128 (head.py:35, decode_moe.
  py:1332, dspark.py:148), re-reads wo_a + shared_experts 2x above M=64 (+2.89 GB/step), pins ~11-12 GB of duplicate dense weights,
  and stalls 5.4-7.5 ms/step at B=1 (15.9 ms at B=8 long ctx) on host syncs (materialize_pctree, 40x mx.take, telemetry e_unique, 1,
  024-token mx.synchronize()).
  • The better wheel: Build a compiled C++/ObjC++ Metal 4 engine inside omlx/custom_kernels/dsv41_metal4/ (sharing the Metal device
  with MLX as dsp41-dspine/omlx-085/omlx/custom_kernels/quant_matmul/csrc/command_queue.cpp already does). Use MTL4CommandQueue,
  MTL4CommandBuffer, MTL4CommandAllocator, MTL4ArgumentTable with GPU device-pointer arrays (uint64_t*) for arbitrary B=1..256, a
  single load-time MTLResidencySet, and dispatchThreadgroupsWithIndirectBuffer for dynamic MoE tile counts. Macro-fuse across MLX's
  forced boundaries:
      1. Single-pass hc_post (prev) + hc_mix_proj + Sinkhorn-20 + hc_pre_norm (eliminates 80 intermediate round-trips, -297..891
      MB/step).
      2. Single-pass wq_b + RoPE + online-softmax Flash-Verify CSA2 keeping Q and running (m, l, acc) in registers/TG-SRAM (eliminates
      5x Q re-reads and 1.64-4.92 GB/step pv partial materialization).
      3. GPU prefix-sum MoE router + indirect-dispatched w13+SwiGLU -> w2 -> shared_w2+combine supporting dynamic BM={16,32,64,128}
      and M=1..512 with zero M>64 2x reads and zero M>128 fallbacks (generalizing Q4 shortlist head.py to M=1..512).
      4. GPU-autonomous verify-accept-commit-draft loop writing accepted integer token IDs into a lock-free host ring buffer polled
      asynchronously by a background detokenizer/DSML/SSE thread (zero blocking host syncs per step, deleting the 1,024-token mx.
      synchronize() and _cleanup_finished batch stall).
      5. One canonical tile-major weight layout shared by prefill and decode, freeing ~11-12 GB of redundant dense copies.
      Soundness invariant: Deterministic per-layer FP32 accumulation matching Wave 43's 10/10 greedy SHA suite and exact stochastic
      acceptance probabilities.
  • Expected impact: Cuts B=1 cycle period from 44.6-47.3 ms to ~24-27 ms (+75-90% B=1 tok/s on current DSpark alone), eliminates M>64
  and M>128 cliffs completely, and lifts short-context B=16 / B=32 decode efficiency from ~55-68% toward ~85-92% of the DRAM roofline
  (B=32 5K tool 331 -> ~580-680 agg tok/s).
  • Independent A/B verification: Run Wave 43's 10-prompt greedy SHA parity check (must match 10/10 SHAs), plus B={1,8,16,32} 5K
  decode benchmark comparing step period, verify_ms, and active DRAM GB/s against commit 769510e with identical DSpark draft inputs.

  Pillar 2: Zero-copy GPU paged radix-tree KV/index-K pool and shared-prefix streaming online-topK indexer

  • What is broken in the current wheel: Every prefix hit deserializes 916 MB from Python bytes into 29,440 MLX arrays (29.32 GB /
  942K arrays at B=32, 750K), throws away 7.33 GiB of non-terminal SWA windows, fires 235,520 .tolist() syncs and 1,280 mx.eval
  barriers, concatenates private dense copies (42.4 GiB under B>16 2.125x ping-pong), and stalls decode for 39.53 s med / 61.13 s p95
  (+18.70 GiB swap). At 750K B=32, L20 > 524,288 triggers 64-96 blocking mx.eval stalls + 4.9-9.8 GB/step index-K reads, L2/8/14
  shatters _INDEX_NAX_SHARED (4.9-7.35 GB/step), and 5-pass FP32 radix select burns 3.5-6.5 GB/step.
  • The better wheel:
      1. Zero-copy GPU paged radix-tree pool (512-token pages, replacing monolithic 8,192-token blocks so 5K prompts also get high
      prefix reuse): All slots sharing a prefix reference the exact same immutable GPU page IDs (uint32_t* page table in
      MTL4ArgumentTable). Prefix hit = refcount increment (< 0.1 ms), zero copies, zero bytes heap hot cache, zero growth.py ping-pong.
      Cold SSD cache stores page-aligned binary extents loaded by a dedicated background DMA/pread pool directly into GPU pages,
      saving SWA windows only at terminal checkpoints. Move VLMBatchedEngine._process_chat_messages() off _mlx_executor.
      2. Shared-prefix streaming online-topK 2D INT8-NAX indexer: Group all M = B * R queries sharing a radix prefix node and score
      each shared prefix page once using 2D INT8xINT8 NAX (exact 2 * E2M1 in int8_t). Maintain running top-512 (score, idx) per query
      in TG-SRAM/registers across streaming key blocks: zero [M, L] FP32 score tensor ever hits DRAM, deleting both the 524,288 decode
      cliff and the 64 MiB prefill group < 64 cliff.
      3. Exact hierarchical block-summary screening for unshared long context: Store a tiny per-64-key summary vector (component-wise
      max/min or exact Cauchy-Schwarz norm bound, ~3% memory overhead) per index-K page. For unshared 750K cohorts, first score the
      11,718 block summaries to obtain a provable exact upper bound per block, prune blocks strictly below the 512th exact score, and
      refine surviving blocks exactly.
      Soundness invariant: Immutable prefix pages guarantee zero cross-request aliasing (copy-on-write on the final partial page);
      hierarchical pruning uses mathematically sound upper bounds, guaranteeing bit-identical top-512 indices.
  • Expected impact: Collapses warm 750K B=32 TTFT from 39.53 s (61.13 s p95) to ~0.04-0.12 s (~350-900x), drops B=32 750K KV+cache
  RAM from ~102 GiB (42.4 KV + 59.6 hot cache) to < 1.5 GiB (shared) or 21.5 GiB (fully unshared, 0 B swap), and eliminates the 4.6x
  5K -> 750K decode collapse at B=32 (55-64 -> 520-680+ agg tok/s combined with Pillar 1; 4-8x indexer BW cut even on fully unshared
  750K cohorts).
  • Independent A/B verification: Exact top-512 index match against naive dense scorer across 5K-1M prompts, plus warm 750K_prose_B32
  TTFT, swap delta, and raw_med_per_slot ratio (750K / 5K must stay >= 0.90 shared, >= 0.70 unshared).

  Pillar 3: Unified INT8xINT8 NAX prefill engine, single-unpack KV, and continuous packed prefill-decode co-scheduling

  • What is broken in the current wheel: a8_prefill_enabled is off, and even if enabled routed_experts_a8
  (dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/a8.py:54) fails on all 40 layers because repack_v41_weights_tiled() zeroes e.
  w1/w3/w2.weight. Routed MoE prefill therefore runs decode's BM=16, KS=2 A16 BF16 kernel (8x weight re-reads per expert at 8K tokens +
  503 MB/layer selected copy). wo_a runs BF16 mx.einsum, L2/8/14 compressor casts to FP32 twice, Gate runs FP32 GEMM + 384-way argsort,
  engram.wkv re-converts 157 MB MXFP8->INT8 per chunk when A8 is on, nax_packed_sparse_attention unpacks identical shared["kv"] 6x
  across L2-19 (9.22 GB/chunk at 1M), growth.append copies 54 GB over 1M, Scheduler._clear_cache() drains the GPU every 8K chunk, and
  deepseek_v41 has no multi-request packed prefill.
  • The better wheel:
      1. Tile-major BM=64/128, BN=64 INT8xINT8->INT32 NAX routed MoE prefill reading Pillar 1's canonical Q2/Q3 tile-major weights
      directly via row_map (direct_x=False, killing the 503 MB/layer selected copy and KS=2 split-K) for both fused w13+SwiGLU and w2
      (with GS64 activation scales on w2 to handle SwiGLU outliers, as dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/a8.py:268
      notes). Cuts routed expert weight reads 4-8x and targets M5 Ultra's ~280 TOPS INT8 NAX (unverified bound).
      2. All-dense shared Stage-A INT8xINT8 NAX: Pre-convert wo_a and engram.wkv to INT8 once at load; share Stage-A across wq_a+wkv,
      attn.wq_b+indexer.wq_b, and shared_experts.w1+w3; move compressor and Gate off FP32 into INT8/BF16 NAX + top-6 selection (no
      384-way sort).
      3. Zero-copy / single-unpack NAX attention: Unpack shared["kv"] once per KV source layer (L2, L8, L14 -> 6x reduction, 9.22 ->
      1.54 GB/chunk at 1M), or unpack FP4 KV on-the-fly in NAX registers (0 GB intermediate); add NAX local attention for L0-1 and
      direct-packed NAX for L20 > 65K. Combine with Pillar 2's streaming online-topK INT8-NAX indexer (removing 835.6 + 147 GB/chunk
      and 747 syncs at 1M).
      4. Continuous packed prefill + chunked prefill-decode piggybacking: Add ragged cu_seqlens packed prefill for deepseek_v41
      preserving per-request CED, allow active decode rows to piggyback on prefill weight sweeps (amortizing the 105 GB CED sweep
      across concurrent decode tokens), and remove inter-chunk mx.synchronize() + mx.clear_cache() and the 8 GiB pool clamp.
      Soundness invariant: Verify multi-token teacher-forced KL (<= 0.005 nats vs A16 BF16 prefill) and 18/18 multi-depth 1M NIAH
      exact needle recall.
  • Expected impact: Lifts 50K prefill from 4,224 tok/s to ~10,500-13,000 tok/s (2.5-3.1x), and 1M cold prefill from 2,648 tok/s to
  ~8,000-10,500 tok/s (3.0-4.0x, dropping 1M TTFT from 378 s to ~95-125 s; exact ceiling depends on Probe #2's measured M5 Ultra INT8
  NAX TOPS).
  • Independent A/B verification: Cold 50K, 250K, and 1M NIAH prefill runs on real non-repetitive source code measuring sustained
  tok/s, 3/3 needle accuracy at 10%/50%/90% depth, and teacher-forced KL vs A16 reference.

  Pillar 4: Unified-RAM GPU-native Engram and heterogeneous M5 Ultra co-execution (80-core GPU + 32-core Dual-ANE + 36-core CPU
  SME/AMX)

  • What is broken in the current wheel: SSD-offloaded Engram (202.76 GB on disk) runs 24 lookups/token through CPU np.unique (twice
  per chunk!), mincore (60s os.pread cliff on 1 evicted page), 48-thread os.pread (300-600 GB random SSD reads on 1M cold prefill;
  trips at B >= 24 verify via ADVISE_MAX_ROWS=4096), and silently leaks up to 188.83 GiB into OS file cache anyway because F_NOCACHE
  is unset. Meanwhile, the 32-core Dual-ANE and 36-core CPU sit at 0% utilization during compute-bound prefill even though
  dsp41-dspine/omlx-085/omlx/custom_kernels/quant_matmul/csrc/ane/ane_hybrid.mm already implements zero-copy IOSurface Dual-ANE + CPU +
  GPU split execution in this exact repo.
  • The better wheel:
      1. RAM-resident GPU-native Engram: With Pillars 1 and 2 freeing ~110+ GiB (duplicate weights + ping-pong KV + anonymous
      hot_cache), non-Engram model weights take only ~203 GiB out of 512 GiB. Keep Engram in unified memory using one of two clean
      modes:
          • Bit-exact mode (0.000 nats KL): Bit-pack the FP8 E4M3 weights using their measured 6.53 / 8 bits entropy (~152 GiB in
          pageable/shared unified RAM, or 188.83 GiB raw FP8/E8M0 leaving ~120 GiB free for KV + OS).
          • High-headroom mode: Affine-4 Engram (94.4 GiB, leaving ~214 GiB free), already verified on this exact checkpoint in
          models/apetersson/DeepSeek-V4.1-Flash-1017-Abliterated-MLX/KL_DIVERGENCE.md:141-148 at +0.0017 nats over 11,583 tokens (95%
          CI [-0.00012, +0.00385], indistinguishable from zero).
          Move the 24-head n-gram hash, deduplication, and FP8/E8M0 row decode onto a single Metal 4 GPU kernel reading directly from
          unified memory (zero np.asarray(ids) sync, zero np.unique, zero SSD I/O, zero B>=24 pread cliff).
      2. Heterogeneous Dual-ANE + 36-core CPU SME/AMX prefill co-execution: Extend
      dsp41-dspine/omlx-085/omlx/custom_kernels/quant_matmul/csrc/ane/ane_hybrid.mm to DeepSeek-V4.1 CED prefill only (explicitly off
      during bandwidth-bound decode so GPU DRAM bandwidth is never contended). While GPU NAX runs routed MoE (8.49 GFLOPs/tok),
      dispatch the strictly parallel shared_experts (1.42 GFLOPs/tok), engram.wkv (0.63 GFLOPs/tok), and column slices of wq_b/wo_b
      concurrently across the 32-core Dual-ANE (via IOSurface zero-copy) and 36-core CPU SME/AMX.
      Soundness invariant: GPU-side n-gram hash verified bit-exact against EngramHasher across 1M token IDs; ANE FP16/CPU BF16 outputs
      validated within <= 0.003 nats KL against GPU-only prefill.
  • Expected impact: Eliminates all Engram SSD stalls (-0.5..26 ms jitter in decode, eliminates cold 1M SSD bottleneck and 188.83 GiB
  un-evicted file-cache pressure), and adds ~15-25% incremental prefill throughput (50K: ~10.5-13K -> ~12.5-16K tok/s; 1M: ~8-10.5K ->
  ~9.5-12.5K tok/s, subject to Probe #2 Dual-ANE/CPU TFLOPS measurement).
  • Independent A/B verification: Cold-boot (purged disk cache) 1M prefill and B=32 verify latency with GPU-RAM Engram vs SSD Engram,
  plus GPU-only vs GPU+Dual-ANE+CPU 50K prefill throughput and power/DRAM-contention check.

  Pillar 5: Unbounded-concurrency (B=1..128+) water-fill PCTree and self-distilled global-context deep drafter

  • What is broken in the current wheel: OMLX_V41_BATCH_PCTREE_MAX_B=16 (dsp41-dspine/omlx-085/omlx/patches/mlx_lm_mtp/pctree.py:79)
  and batch_pctree_min_b=5 cut off both B=2..4 and B=17..128+; duplicate _omlx_mtp_max_verify_rows
  (dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/mtp.py:425) returns 16 instead of 256; OMLX_DSPARK_SAM_COPY (Suffix Automaton +
  cross-session _SharedSuffixPool) is off by default; B=1 misses 6 fast-paths already built for B=8..16. More fundamentally, built-in
  DSpark is capped at depth 5, 128-token local context, and rank-256 MarkovHead, and suffers a 0.44 nats distribution shift against
  oQ2.5e (models/apetersson/DeepSeek-V4.1-Flash-1017-Abliterated-MLX/KL_DIVERGENCE.md:29). DFly2-B6-MLX (already on disk) has 646-key
  target L20 global KV context (+0.53..+0.71 higher tau on 32K-128K/agentic H20 benchmarks), but
  dsp41-dspine/omlx-085/omlx/patches/deepseek_v41/dfly2.py:373-415 runs 5 serial Q4 lm_head calls, lacks PCTree, and hits a B>10 MoE
  cliff.
  • The better wheel:
      1. Unified GPU-native water-filling PCTree across B=1..128+ (up to M=512 verify rows, fixing mtp.py:425, enabling SAM +
      _SharedSuffixPool by default, bringing Q3 MoE + Q4 dense drafter shadows, Bitonic-512 topk, and zero-scatter shortlist head to
      all B >= 1). Dynamically solves the global (R_1..R_B) water-fill problem on GPU using calibrated ConfidenceHead survival curves
      against the true E_unique(M) DRAM cost curve, scaling smoothly up to the 207 GB roofline ridge at B=64..128.
      2. Stage 5a (Immediate): Metal 4 DFly2-PCTree: Port AngelSlim/DS-V4.1-Flash-DFly2-B6-MLX into Pillar 1's Metal 4 engine with 1x
      batched Q4 lm_head (replacing 5 serial calls), zero-copy reads of target L20's paged KV, tile-major Q3 MoE for B=1..128, and
      PCTree branching.
      3. Stage 5b (Unbounded ASI horizon): Self-distilled global-context deep drafter for oQ2.5e: Distill and train a dedicated 3-
      layer block-parallel drafter (block_size=12..16, reading target L20 top-512 + 128 local KV plus L37-39 hidden states, replacing
      rank-256 MarkovHead with a lightweight multi-head cross-token block attention head) directly against this exact oQ2.5e
      checkpoint's own logits on coding, reasoning, prose, and DSML tool-call traces, quantized to Q3/Q4 tile-major NAX (< 1.2 ms
      draft latency). Overlap step t+1 predrafting on the top-1/top-2 likely leaves behind step t verification (zero exposed draft
      latency).
      Soundness invariant: Lossless SpecInfer / tree rejection sampling verifies every drafted token against the exact oQ2.5e target
      logits (0.000 nats KL drift regardless of drafter architecture or depth).
  • Expected impact: Raises mean accepted tokens tau from 2.3-4.4 to ~3.8-7.5 (especially on 50K-1M long-context and multi-agent
  coding/tool workloads) while scaling B cleanly from 16 to 64..128: lifts B=1 to ~180-280+ tok/s, B=16 to ~580-760 agg tok/s, B=32 to
  ~740-960 agg tok/s, and unlocks B=64..128 at ~1,400-2,100+ agg tok/s.
  • Independent A/B verification: Exact distribution parity (10/10 greedy SHAs + statistical KS test on T=1.0 token histograms), tau
  and wall-clock tok/s comparison across B={1, 8, 16, 32, 64, 128} at 5K and 250K on real code, prose, thinking, and DSML tool suites.

  Pillar 6: Bit-exact routed metadata compression and routing-affinity expert co-scheduling (plus opt-in KL-gated dense tier)

  • What is broken in the current wheel: Across 40 layers, oQ2.5e's routed MoE BF16 scales and biases occupy 34.8 GB (90.6 MB/expert,
  17.5% of all routed MoE DRAM bytes), yet our direct safetensors entropy scan measured only 0.733 / 8 bits in scales high bytes and
  1.439 / 8 bits in biases high bytes. hc_*_fn (157 MB) is streamed in FP32 and ffn.gate (157 MB) in BF16. At high B, unrelated
  requests in different generation phases (<think>, DSML tool calls, prose, code) are mixed arbitrarily, inflating E_unique(M) toward
  uniform i.i.d.
  • The better wheel:
      1. Part A (100% bit-exact, 0.000 nats KL):
          • Shared-exponent metadata packing: Within each expert's tile-major weight block, hoist the dominant 8-bit exponent per
          row/tile and store (mantissa + sign + 1-bit outlier escape) in 1 byte instead of 2 bytes BF16. Reconstruct exact BF16 in 2
          ALU ops inside registers right before matmul2d, cutting routed metadata by ~45% (-15.7 GB total, -41 MB/expert, -7.9% of all
          routed MoE DRAM traffic) with zero bit loss. Apply matching lossless packing to wo_a (6.71/16 bits entropy -> -19% bytes)
          and compact hc_*_fn / ffn.gate.
          • Routing-affinity cohort scheduling (B >= 16): Partition or align concurrent decode cohorts by generation phase and running
          top-expert Bloom/sketch affinity so co-verified tokens share routed experts more often, reducing E_unique(M) by an estimated
          10-20% at B=16..64 (empirical gain depends on live traffic diversity).
      2. Part B (Strictly opt-in, KL-gated): Because empirical entropy proved affine-8 wq_b/wo_b/shared are incompressible losslessly
      (7.68/8.00 bits), offer an opt-in Hadamard-rotated mixed Q5/Q6 re-quantization of the 6.84 GB dense 8-bit slab (8.25 -> ~5.1 GB,
      -38% dense bytes), gated strictly on <= 0.01 nats multi-token teacher-forced KL vs stock oQ2.5e.
      Soundness invariant: Part A reconstructs bit-for-bit identical dequantized BF16 scales/biases (checked exhaustively across all
      40 layers x 384 experts); Part B is disabled unless explicitly selected and passes the KL gate.
  • Expected impact: Part A lowers the effective routed-MoE DRAM floor by ~8% across every concurrency level plus ~10-20% from
  affinity cohorting at B >= 16 (+12-25% aggregate decode throughput on top of Pillars 1-5). Opt-in Part B pushes B=1 speculative
  decode from ~180-280 tok/s to ~240-350+ tok/s.
  • Independent A/B verification: Exhaustive bit-equality test on unpacked scales/biases across all 40 layers, E_unique and DRAM
  bytes/step measurement before/after affinity scheduling on mixed-workload B=32/64 runs, and 11,583-position multi-token KL test for
  opt-in Part B.

  5. Staged end-state projection

  All projections assume oQ2.5e on this 80-core M5 Ultra (512 GiB), bit-exact target distribution (Pillar 6A; Pillar 6B opt-in noted
  in parentheses), and 1,040-1,200 GB/s DRAM. Prefill projections rely on the ~280 TOPS INT8 NAX and Dual-ANE/CPU unverified bound
  ceilings pending Probe #2.

   Workload / Metric          │      Current baseline │         After Wave 1 │  After all 6 Pillars (bit- │ Theoretical silicon floor
                              │        (omlx-085 W43) │  (Pillars 1 + 2 + 3) │                exact core) │
  ────────────────────────────┼───────────────────────┼──────────────────────┼────────────────────────────┼───────────────────────────
   Prefill @ 50K              │     4,172-4,224 tok/s │ ~10,500-13,000 tok/s │       ~12,500-16,000 tok/s │      ~14,600-19,000 tok/s
                              │                       │                      │                            │          unverified bound
   Prefill @ 1M cold (avg)    │   2,648 tok/s (378 s) │  ~8,000-10,500 tok/s │  ~9,500-12,500 tok/s (~80- │      ~11,200-14,500 tok/s
                              │                       │          (~95-125 s) │                     105 s) │          unverified bound
   Warm 750K B=32 TTFT (2 unc │ 39.53 s med / 61.13 s │    ~0.05-0.12 s (0 B │    ~0.04-0.08 s (0 B swap) │ ~0.025-0.035 s (0 B swap)
   tok)                       │  p95 (+18.7 GiB swap) │                swap) │                            │
   Decode B=1 (prose / tool)  │    69.4 / 120.8 tok/s │     ~115 / 195 tok/s │   ~180 / 280+ tok/s (~240- │  94-109 (R=1) / ~280-350+
                              │            (46.9 R=1) │            (~82 R=1) │                350+ w/ 6B) │                    (spec)
   Aggregate B=16 (5K / 750K  │ 271-398 / 74-78 tok/s │  ~440-580 / ~410-540 │  ~580-760 / ~540-720 tok/s │      619-858 tok/s (M=64,
   wall)                      │                       │                tok/s │                            │                  tau=3.6)
   Aggregate B=32 (5K / 750K  │ 329-338 / 55-64 tok/s │  ~560-720 / ~520-680 │  ~740-960 / ~690-900 tok/s │     814-939 tok/s (M=128,
   wall)                      │                       │                tok/s │                            │                  tau=3.1)
   Peak aggregate (B=64..128, │    Blocked above B=32 │     ~900-1,450 tok/s │        ~1,400-2,100+ tok/s │        1,978-2,282+ tok/s
   5K-250K)                   │                       │                      │                            │          (M=512, tau=3.0)

  There is one practical sequencing note: PID 64810 is actively serving 560K-context requests right now, so the five baseline micro-
  probes (and any GPU A/B verification runs) will need either a brief idle window or a serialized FIFO test runner scheduled around
  live traffic.

  Which Pillars (or all 6, plus whether you want opt-in Pillar 6B and/or the 5 hardware/profile probes first) do you want to execute,
  and should we run independent Pillars concurrently on isolated git worktrees with a serialized GPU test runner?

────────────────────────────────────────────────────────────
> implement all. have each sub agent of gemini neon on high work on a separate branch. Hav each provide a tester sub agent the criteria
  for the test, and then the tester does the test and returns the findings to the test submitter pillar sub agent. Then once all
  separate branches are functional, you merge all of them and validate and provide me how much closer we are to the theoretical limit

○ Thought for 2m 5s (Initial cluster configuration successful with seven subagents active concurrently. Roster mapping established f...)
● Explored 1 file (parallel-execution.md)
● Ran 2 commands (echo "=== Toolchain ... · echo "=== Live omlx ...)
… 3 more actions (2 reads, 1 command: 1 failed) …
● Ran 5 commands (+2 · set -euo pipefail # ...: failed · set -euo pipefail RE... · SDK=$(xcrun --show-s...)
● Spawned 9 subagents (+1 message) (ctrl+o to expand)

  Tagged baseline baseline-unbounded-pillars at 769510e, verified live Metal 4 APIs (MTL4CommandQueue, MTL4ArgumentTable,
  MTL4CommandAllocator, MTL4CommandBuffer, MTL4Compiler, MTLResidencySet) on this M5 Ultra, and created 6 isolated git worktrees under
  /Users/gube/worktrees/dsv41-pillars/ without touching the live serving directory /Users/gube/dsp41-dspine/omlx-085.

  All 7 subagents are now running:

  • FIFO GPU Tester: running the 5 baseline hardware/profile micro-probes first, then serving the serialized FIFO test queue
  (/Users/gube/worktrees/dsv41-pillars/test-queue/) and returning PASS/FAIL findings directly to each submitting Pillar subagent.
  • Pillars 1 through 6: implementing in parallel on pillar-1-metal4-engine, pillar-2-paged-kv-indexer, pillar-3-int8-nax-prefill,
  pillar-4-engram-hetero, pillar-5-unbounded-spec, and pillar-6-metadata-affinity.

  I'll report probe findings and Pillar PASS verdicts as they come in, then merge all 6 verified branches and run integrated
  validation.
