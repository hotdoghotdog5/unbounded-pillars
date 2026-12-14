# Hierarchical ASI Research Fan-Out Playbook (Default `1× → 5× → 20×`, User-Configurable)

Use this research architecture during Stage 1 (`v1`), Stage 2 (Red-Team 1 → `v2`),
and Stage 3 (Red-Team 2 → `v3`) of `unbounded-pillars` whenever you are tackling
a deep, multi-layer problem — whether an AI inference engine, game development
architecture, native game port, compiler, kernel, distributed system, or any
domain where a single agent pass would miss cross-domain breakthroughs or hidden
flaws.

**Always obey the user's locked `PREFERENCES_LOCKED_*.md` file** created in
Phase 0 ([adversarial-red-team.md](./adversarial-red-team.md)). Every role's
provider, model, headless harness, thinking/reasoning level, and workflow shape
(default `1× → 5× → 20×`, or any user-specified deviation such as `1× → 3× → 10×`
or single-tier `1× → 5×`) comes strictly from that immutable preferences file.

## Author's reference configuration (why `5× Neon` + `20× DeepSeek`)

The author's default reference pattern pairs:
- **Tier 1 (`5×` Domain Architects):** High-reasoning orchestration leads (e.g.,
  `Gemini 4 Neon` on `xhigh`/`high`) — each owning one orthogonal domain,
  authoring 20 laser-focused worker tasks, executing external Consensus MCP and
  GitHub Issues searches, building/running serialized bespoke measurement
  wheels, falsifying weak ideas on first principles, and writing
  `<domain_dir>/REPORT.md`.
- **Tier 2 (`20×` Headless `pi` Workers per Architect = `100` Total):**
  Cloud-hosted `deepseek/deepseek-flash` (`--thinking max`) launched via
  [../scripts/run_pi_fanout.py](../scripts/run_pi_fanout.py). DeepSeek's API is
  extremely inexpensive (so 100 concurrent max-thinking workers cost pennies)
  and uses zero local GPU compute, allowing massive parallel depth safely
  alongside local probes.

In real runs, this 5×20 pattern produced 100/100 completed research dossiers,
125–180 verbatim peer-reviewed citations, broken textbook assumptions, falsified
popular ideas, and reconciled multi-Pillar architectures in a single synthesis
pass. You can swap any provider, model, harness, thinking level, or worker
count during Phase 0.

## Step 1: Split the problem into orthogonal domains (adapted to the user's goals)

Avoid overlapping domains that duplicate work. Adapt the split to the user's
confirmed goal and domain from `PREFERENCES_LOCKED_*.md`:

**AI inference engine example:**
1. Bare-metal silicon, custom GPU/AIR ISA, ARM64/SME2/PTX kernels, OS/driver bypass
2. Information-theoretic weight surgery, structural compression, codebooks, gauge equivalence
3. Breaking the autoregressive/bandwidth wall: hyper-speculation, trees, algorithmic surgery
4. Memory hierarchy inversion: L2/SLC pinning, KV/indexer management, direct NVMe DMA
5. Full-chip heterogeneous fabric: multi-GPU/ANE/CPU co-execution, prefill, power/OS governors

**Game development example (beyond raw performance — gameplay, depth, & polish):**
1. Core gameplay feel, controls, combat/interaction loop, responsiveness, and tactile juice
2. Systemic simulation, world state, emergent AI/NPC behavior, economy, and procedural depth
3. Rendering, lighting, shaders, art pipeline, audio spatialization, and visual identity
4. Engine architecture, data-oriented entities/saves, deterministic replay, modding/tooling
5. Automated playtest/soak harnesses, invariant fuzzing, frame-pacing, and zero-compromise polish

**Native game port / graphics engine example:**
1. CPU recompiler / binary translation, memory-ordering relaxation, indirect dispatch
2. Native GPU command encoding, dependency DAGs, barrier elision, render-pass coalescing
3. Direct ISA-to-native-IR shader compilation bypassing generic wrapper layers
4. Unified-memory arena architecture, zero-copy residency, GPU detiling, asset streaming
5. Threading, lock-free frame pacing, audio/IO/OS bridge elimination, hardware profiling

*(For compilers, security, scientific computing, product engineering, or any
other domain, derive the exact orthogonal layers that govern the user's
confirmed quality ceiling.)*

## Step 2: Check locked preferences, tool availability, and quota before fan-out

Before spawning Tier 1 Architects:
1. Verify `<workspace>/.unbounded-pillars/PREFERENCES_LOCKED_*.md` via:
   ```bash
   python3 /Users/gube/.pi/agent/skills/unbounded-pillars/scripts/run_role_agent.py \
     --validate-roster <PREFERENCES_LOCKED_FILE>
   ```
   Also confirm `BASELINE_LOCKED_*.md` exists (if Stage 0B was already captured) or
   schedule Stage 0B exhaustive pre-mutation baseline capture before any mutation.
2. Check `quota_posture` in `PREFERENCES_LOCKED_*.md` and check Consensus monthly
   allowance once via `call_mcp_tool`
   (`ServerName: "consensus"`, `ToolName: "get_usage"`, `Arguments: {}`) when
   academic literature is relevant.
3. Confirm `pi`, `~/.pi/agent/extensions/gh-issues/index.ts`, and
   `~/.pi/agent/mcp.json` (`consensus` entry) exist if Tier 2 workers use
   `pi_fanout`.
4. Create `<research_root>/` with one subfolder per domain (`domain-1-...`
   through `domain-N-...`).

## Step 3: Spawn Tier 1 Domain Architects using the locked roster

Route each Architect strictly according to `roles.domain_architects` in
`PREFERENCES_LOCKED_*.md`:
- If `runner` is `agy_subagent` (matching the current `agy` session's exact
  model + effort), define one reusable subagent type (`asi-pillar-researcher`,
  `EnableMCPTools: True`, `EnableWriteTools: True`, `EnableSubagentTools: False`)
  and invoke all Domain Architects in parallel with `Model: "inherit"`.
- If `runner` is `agy_cli` or `pi_cli` (a different model/effort than the
  current session), invoke each Architect in parallel via
  [../scripts/run_role_agent.py](../scripts/run_role_agent.py) (`--run
  --roster-lockfile <PREFERENCES_LOCKED_FILE> --role domain_architects ...`).

Every Domain Architect's prompt must enforce:

1. **Alien Spacecraft ASI Horizon + User's Confirmed Goals:**
   Operate as an ASI with no limit on intelligence or capability aboard an alien
   spacecraft, infinite tokens, and until the heat death of the universe (lesser
   approaches considered only once we reach the heat death of the universe),
   calibrated to the exact goals and quality ceiling in `PREFERENCES_LOCKED_*.md`.
2. **Build the Measurement Wheel When Data Is Sub-Par:**
   All production codebase inspection is read-only. Whenever existing metrics,
   logs, or traces lack exact discriminating ground truth, build and run
   isolated bespoke measurement/verification wheels inside
   `<domain_dir>/probes/` (serializing any shared GPU/hardware runs through the
   hardware mutex; if remote target hardware is absent, emit ready-to-run probe
   wheels and execute all host-independent static/math/log wheels locally).
3. **Orthogonal Tier 2 Worker Tasks (`<domain_dir>/tasks.json`):**
   When Tier 2 workers are enabled in `PREFERENCES_LOCKED_*.md`, author `W`
   non-overlapping tasks (`{ "id": "w01", "title": "...", "prompt": "..." }`)
   and run:
   ```bash
   python3 /Users/gube/.pi/agent/skills/unbounded-pillars/scripts/run_pi_fanout.py \
     --roster-lockfile <PREFERENCES_LOCKED_FILE> \
     --role research_workers \
     --mode research \
     --tasks <domain_dir>/tasks.json \
     --out-dir <domain_dir>/workers \
     --cwd <target_repo_path> \
     --timeout 480
   ```
   Read all worker outputs (`w01.md` .. `w<W>.md`) and verify
   `workers/manifest.json` reports `W/W` (re-running only failed IDs if needed,
   since `run_pi_fanout.py` skips completed cached files).
4. **Consensus MCP & GitHub Issues Discipline:**
   - **On Tier 1 Architects:** Call `consensus` `search` sequentially (1 call at
     a time per architect, 2–3 targeted queries with bare `{query}` and
     `page_size: 20..25`, NEVER setting unrequested filters and NEVER running
     `mode="deep"` threads without explicit user approval). Call `github-issues`
     (`gh_search_issues` / `gh_read_issue`) with prose behavior/error phrases
     against relevant upstream repos. Cite every URL verbatim in Section 7.
   - **On Tier 2 Workers (`run_pi_fanout.py`):** Instruct workers to invoke
     `mcp` (Consensus) or `gh_search_issues` **only when their specific
     sub-question genuinely requires a peer-reviewed paper or upstream issue**
     (at most 1 targeted query per worker to respect shared rate limits). Pass
     `--no-worker-mcp` if pure local-codebase workers are desired.
5. **Deliverable (`<domain_dir>/REPORT.md`):**
   Follow the exact `unbounded-pillars` sections (`0..5` + `7`), tagging every
   claim `[MEASURED]`, `[MEASURED via bespoke wheel: <path>]`, `[DERIVED]`,
   `[READY-TO-RUN WHEEL BUILT: <path>]`, or `[UNVERIFIED BOUND]`.

## Step 4: Lock `v1`, then run Stage 2 (Red-Team 1 → `v2`) & Stage 3 (Red-Team 2 → `v3`)

Once all Tier 1 Domain Architects report back:
1. Read all `<domain_dir>/REPORT.md` files, reconcile cross-domain interactions,
   and consolidate remaining `[UNVERIFIED BOUND]` gates into Wave 0.
2. Ensure Stage 0B (`<workspace>/.unbounded-pillars/BASELINE_LOCKED_<ts>_<slug>.md`)
   is locked (or explicitly documented in Wave 0 if target hardware is offline).
3. Write and OS-lock **Stage 1 initial Pillars**:
   `<workspace>/.unbounded-pillars/PILLARS_LOCKED_<ts>_<slug>_v1.md`
   (`chmod 444` + `chflags uchg` / `chattr +i` + `ls -lO` + `shasum -a 256`).
4. Immediately proceed to **Stage 2 (Red-Team Sweep 1 → immutable `v2`)** and
   **Stage 3 (Red-Team Sweep 2 Rebuttal → final immutable `v3`)** following
   [adversarial-red-team.md](./adversarial-red-team.md) Parts 2–4, then present
   the complete `PREFERENCES_LOCKED` + `BASELINE_LOCKED` + `v1 → v2 → v3`
   cryptographic chain and stop for user approval.
