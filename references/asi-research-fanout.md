# 5x20 Hierarchical ASI Research Fan-Out Playbook

Use this research architecture during the proposal phase of `unbounded-pillars`
whenever you are tackling a deep, multi-layer clean-slate optimization problem
(such as an AI inference engine, native game port, compiler, or kernel stack)
where a single agent pass would miss cross-domain breakthroughs.

This exact two-tier pattern (5 Gemini Neon Domain Architects x 20 concurrent
headless `pi` `deepseek/deepseek-flash` `--thinking max` workers = 100 parallel
researchers, grounded in Consensus MCP peer-reviewed literature and custom
GitHub Issues search) produced 100/100 completed research dossiers, 180 verbatim
peer-reviewed citations, 5 broken textbook assumptions, 6 falsified bad ideas,
and a reconciled 12-Pillar clean-slate architecture in one synthesis pass.

## Architecture overview

- **Tier 1 (5 Orthogonal Domain Architects):** Five parallel high-reasoning
  subagents (Gemini 4 Neon on `xhigh`/`inherit` via `define_subagent` with
  `EnableMCPTools: True` and `EnableWriteTools: True`). Each architect owns one
  non-overlapping layer of the stack, authors 20 laser-focused research tasks,
  runs the headless `pi` fan-out, runs targeted sequential Consensus MCP and
  GitHub Issues searches, falsifies weak ideas on first principles, and writes
  `<domain_dir>/REPORT.md`.
- **Tier 2 (20 Headless `pi` Researchers per Architect = 100 Total):**
  Cloud-hosted `deepseek/deepseek-flash` (`--thinking max`) workers launched via
  [../scripts/run_pi_fanout.py](../scripts/run_pi_fanout.py). Uses zero local
  GPU/ANE compute, so all 100 researchers can run safely alongside local
  hardware benchmarks or probes.

## Step 1: Split the stack into ~5 orthogonal domains

Avoid overlapping domains that duplicate work. Typical high-leverage splits:

**AI inference engine example:**
1. Bare-metal silicon, custom GPU/AIR ISA, ARM64/SME2 assembly, OS/driver bypass
2. Information-theoretic weight surgery, structural compression, codebooks, gauge equivalence
3. Breaking the autoregressive/bandwidth wall: hyper-speculation, early-exit/CED, algorithmic surgery
4. Memory hierarchy inversion: SLC/L2 pinning, extreme KV/indexer compression, direct NVMe DMA, native runtime daemon
5. Full-chip heterogeneous fabric: multi-die interconnect, GPU + Dual-ANE + CPU SME2 co-execution, TDP/power governors

**Native game port / graphics engine example:**
1. CPU recompiler / binary translation, TSO memory-ordering relaxation, inline-cached indirect dispatch
2. Native GPU command encoding, dependency DAGs, barrier elision, TBDR render-pass coalescing
3. Direct ISA-to-native-IR shader compilation bypassing generic wrapper layers
4. Unified-memory arena architecture, zero-copy residency, GPU-side texture detiling, direct asset streaming
5. Threading, lock-free frame pacing, audio/IO/OS bridge elimination, hardware counter profiling

## Step 2: Check tool availability and quota before fan-out

Before spawning the 5 Domain Architects:
1. Check Consensus monthly allowance once via `call_mcp_tool`
   (`ServerName: "consensus"`, `ToolName: "get_usage"`, `Arguments: {}`).
2. Confirm `pi`, `~/.pi/agent/extensions/gh-issues/index.ts`, and
   `~/.pi/agent/mcp.json` (`consensus` entry) exist if enabling worker-level
   MCP/GitHub access.
3. Create `<research_root>/` with one subfolder per domain (`domain-1-...`
   through `domain-5-...`).

## Step 3: Define and spawn the 5 Domain Architects

Create one reusable subagent type (`asi-pillar-researcher`) with
`EnableMCPTools: True`, `EnableWriteTools: True`, `EnableSubagentTools: False`,
and invoke all 5 Domain Architects in parallel (`Model: "inherit"`).

Every Domain Architect's prompt must enforce:

1. **Alien Spacecraft ASI Horizon + Question Assumed Laws:**
   Operate as an ASI with no limit on intelligence or capability on an alien
   spacecraft, infinite tokens, and until the heat death of the universe
   (lesser approaches considered only once we reach the heat death of the
   universe). Question and verify every assumed hardware, SDK, driver,
   mathematical, and textbook boundary from first principles against real files,
   SDK headers, hardware counters, and math.
2. **Zero Local GPU Usage during Research:**
   All codebase inspection is read-only; heavy reasoning runs via cloud
   `deepseek/deepseek-flash` (`--thinking max`) through `run_pi_fanout.py`.
3. **20 Non-Overlapping Research Tasks (`<domain_dir>/tasks.json`):**
   Author a JSON array of 20 `{ "id": "w01", "title": "...", "prompt": "..." }`
   items covering radical clean-slate angles, concrete file paths, and real
   measured baseline numbers. Execute them via:
   ```bash
   python3 /Users/gube/.pi/agent/skills/unbounded-pillars/scripts/run_pi_fanout.py \
     --tasks <domain_dir>/tasks.json \
     --out-dir <domain_dir>/workers \
     --cwd <target_repo_path> \
     --workers 20 \
     --timeout 480
   ```
   Read and synthesize all 20 worker outputs (`w01.md` .. `w20.md`) and verify
   `workers/manifest.json` reports `20/20` (re-running only failed IDs if
   needed, since `run_pi_fanout.py` automatically skips completed cached files).
4. **Consensus MCP & Custom GitHub Issues Discipline:**
   - **On the 5 Gemini Neon Domain Architects (`agy` MCP):**
     - Call `consensus` `search` sequentially (1 call at a time per architect,
       2 to 3 targeted queries with bare `{query}` and `page_size: 25`, NEVER
       setting unrequested filters like `year_min`, `study_types`, `domain`,
       `sjr_max`, `citation_min`, or `open_access`, and NEVER running
       `mode="deep"` threads without explicit user approval).
     - Call `github-issues` (`gh_search_issues` / `gh_read_issue`) using prose
       error/behavior queries (not snake_case identifiers) against relevant
       upstream repos (MLX, LLVM, Metal tools, compilers, runtime forks) to
       check real bugs, fixes, and known hardware limits.
     - Cite every paper and issue inline (`[1]`, `[2]`) with verbatim URLs in
       Section 6 of `<domain_dir>/REPORT.md`. Never alter or fabricate URLs.
   - **On the 100 Headless `pi` DeepSeek Workers (`run_pi_fanout.py`):**
     - By default, `run_pi_fanout.py` surgically loads ONLY:
       - `-e ~/.pi/agent/extensions/gh-issues/index.ts` (`gh_search_issues`,
         `gh_read_issue` over `ghi`)
       - `-e ~/.pi/agent/npm/node_modules/pi-mcp-adapter/index.ts --mcp-config <0600-consensus-only.json>`
         (exposing ONLY the remote HTTP `consensus` server extracted from
         `~/.pi/agent/mcp.json`, never spawning local stdio servers like
         `peekaboo`, `aws`, `reddit`, or `ssh-mcp`, and stripping Herdr/AGY env
         vars so parent panes are never disturbed).
     - **Rate-limit guardrail across 100 workers:** Because `ghi` has a 30
       search req/min GitHub API budget and `consensus` shares a monthly pool
       with ~3 concurrent search limits, instruct workers to invoke `mcp`
       (Consensus) or `gh_search_issues` **only when their specific sub-question
       genuinely requires a peer-reviewed formula/paper or upstream issue check**
       (at most 1 targeted query per worker), leaving broader literature sweeps
       to the 5 sequential Gemini Neon architects. Pass `--no-worker-mcp` if
       you want pure local-codebase workers for a run.
5. **Deliverable (`<domain_dir>/REPORT.md`):**
   Follow the exact `unbounded-pillars` format:
   - **Section 0:** Assumed laws broken vs. popular ideas falsified on first
     principles.
   - **Sections 1 to 5:** Measured baseline & physics floor, indirection audit,
     clean-slate boundary check, proposed Pillars (with exact file paths,
     invariants, A/B verification, and mandatory Wave 0 falsifying probes), and
     staged projection tagged `[MEASURED]`, `[DERIVED]`, or `[UNVERIFIED BOUND]`.
   - **Section 6:** Verbatim numbered Consensus paper and GitHub issue
     bibliography.

## Step 4: Master synthesis, Wave 0 probes, and Immutable Pillars Lockfile

Once all 5 Domain Architects report back:
1. Read all 5 `<domain_dir>/REPORT.md` files and reconcile every cross-domain
   interaction (memory budgets, thermal/TDP power sharing across accelerators,
   ABI layouts, and non-double-counted end-state projections).
2. Consolidate every `[UNVERIFIED BOUND]` that gates major architectural choices
   into **Wave 0: Mandatory Falsification Probe Suite** so reality decides the
   uncertain bounds before Wave 1 code is written.
3. Write the complete master proposal into the **Immutable Original Pillars
   Lockfile** (`<workspace>/.unbounded-pillars/PILLARS_LOCKED_<ts>_<slug>.md`),
   enforce `chmod 444` + `chflags uchg` (macOS) / `chattr +i` (Linux), verify
   with `ls -lO` + `shasum -a 256`, present the lockfile receipt and executive
   summary to the user, and stop for approval.
