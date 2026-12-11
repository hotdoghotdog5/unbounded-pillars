---
name: unbounded-pillars
description: >-
  First-principles architectural analysis and problem-solving protocol that
  removes human-timeline and effort-aversion pruning from frontier models.
  Computes the true physics floor, audits every remaining indirect or
  compromise layer in the stack, applies the Better Wheel rule, reasons under
  an unbounded horizon (one year of continuous autonomous work, no sleep, no
  token limits), and decomposes the full solution into orthogonal,
  independently verifiable Pillars. Use when invoked via
  /skill:unbounded-pillars or /unbounded-pillars, or when asked to think
  without artificial limits, "assume you have a year", "no token limits",
  "build a better wheel", find the physics floor, break past incremental
  patches, or design a multi-pillar architecture for a hard engineering,
  optimization, reverse engineering, or systems problem.
metadata:
  version: 1.0.0
  domain: first-principles-architecture
---

# Unbounded Pillars

Frontier models self-censor their best engineering ideas because training data
encodes human effort heuristics ("takes weeks", "multi-month rewrite", "large
effort, defer for later"). When a model filters out everything a human team
would not attempt in a sprint, it hides the highest-leverage architectural
fixes even when every fact needed to design them is already in context.

This skill removes that pruning bias while keeping every claim grounded in
measured reality. It is a **proposal protocol by default**: do not edit
production code during analysis unless the user explicitly asks to execute
right away.

## Operating rules

1. **Evidence before claims.** If existing metrics, profiles, traces, or logs
   cannot attribute where every unit of cost, latency, memory, or error goes,
   stop and propose or run the cheapest probe that fills the gap before
   architecting. After forming a root-cause hypothesis, check how to disprove
   it (A/B test or discriminating check) rather than confirming it.
2. **Physics floor first.** Separate every limit into two buckets:
   - *Hard physics / immutable boundary*: hardware ceilings (TFLOPS, bandwidth,
     single-thread serial latency, Amdahl's Law), information theory,
     unmodifiable OS/kernel/protocol rules, or fixed external contracts.
   - *Bad-wheel overhead*: everything between the current measured baseline and
     that floor.
   Never dismiss an approach as infeasible unless it violates an actual law of
   physics or a verified hard boundary.
3. **Zero-spin layer audit.** Enumerate every translation layer, wrapper,
   compatibility shim, double-encoding pass, serialization lock, polling loop,
   software fallback, or legacy assumption still active in the stack, ranked by
   measured impact. Never assume an earlier migration removed all indirect
   layers underneath.
4. **The Better Wheel rule.** Reuse an existing wheel when it works and is not
   the bottleneck. The moment an existing abstraction, library, bridge, or
   layer is the bottleneck, stop patching around its edges and engineer a
   better wheel at that exact layer. Actively test the clean-slate question
   ("what if we replace this layer outright?"), while keeping non-bottleneck
   domain logic, business rules, or creative assets intact.
5. **Unbounded horizon frame.** Drop human-calendar scoping completely. Assume
   you have **one year of continuous autonomous execution, no need to sleep, no
   token limits, and full access to tooling and instrumentation**. Human
   "weeks" and "months" estimates reflect human typing speed, context
   switching, and meetings, not autonomous execution. Ask: with artificial
   scope limits removed, what is the complete, no-half-measures architecture
   that reaches the physics floor?
6. **Propose orthogonal Pillars, then stop for approval.** Decompose the target
   architecture into independent structural **Pillars** (however many genuinely
   distinct levers are required; do not pad or artificially cap the count).

## Required output format

Deliver the analysis in five sections. Keep every number tied to a measurement,
a stated formula, or an explicit `unverified bound` tag.

### 1. Measured baseline and true physics floor
- Current measured baseline (exact numbers, workload, and hardware/environment).
- Derived physics floor and what sets it (with the math or hardware spec).
- The quantified gap: how much of the current cost is bad-wheel overhead rather
  than physics.

### 2. Full-stack indirection and compromise audit
- Ranked list of every remaining non-native, indirect, serialized, or
  workaround layer currently running, with file/component paths and measured
  cost (or the exact probe needed if a layer is unmeasured).

### 3. Clean-slate boundary check
- Explicitly state which layer(s) should be replaced rather than patched (where
  the wheel is the bottleneck) and which layer(s) should **not** be rewritten
  (where rewriting destroys value or hits the exact same bottleneck).

### 4. The N-Pillar "Better Wheel" architecture
Order Pillars by execution/dependency leverage (never by "smallest safe tweak
first"). For each Pillar include:
- **What is broken in the current wheel:** exact mechanism, file/system paths,
  and measured cost.
- **The better wheel:** concrete design, why it is sound/safe, and what
  invariants guarantee correctness.
- **Expected impact:** quantified reduction/gain in the target metric (state
  assumptions if estimated).
- **Independent A/B verification:** the falsifiable test or benchmark that
  proves or disproves this Pillar in isolation.

### 5. Staged end-state projection
A compact table comparing:
- Current baseline
- After first wave of highest-leverage / dependency-root Pillars
- After all Pillars combined
- Theoretical physics floor

End by asking which Pillars (or all of them) the user wants to execute, and
whether they want parallel branch execution.

## Forbidden behaviors

- **No human-calendar pruning.** Never reject, downgrade, or defer a Pillar
  because it "would take weeks/months", is "large effort", or feels "research
  grade."
- **No timid single-step narrowing.** Do not hide the strongest architectural
  fixes in a "Future work" footnote while only pitching a tiny patch.
- **No ungrounded moonshots.** Unbounded horizon removes effort aversion, not
  engineering discipline. Never invent fake numbers, skip soundness checks, or
  propose rewriting non-bottleneck domain/business/art logic just to sound
  ambitious.
- **No silent edits.** During the proposal phase, gather read-only evidence and
  measurements (or ask before installing invasive instrumentation). Do not
  begin implementing Pillars until the user picks them.

## References

- [references/parallel-execution.md](./references/parallel-execution.md):
  Execution protocol for building approved Pillars concurrently on isolated git
  branches/worktrees with a serialized FIFO test runner when verification
  shares an exclusive resource.
- [references/worked-example.md](./references/worked-example.md):
  Compact before-and-after calibration showing the shift from human-scoped
  incremental patches to orthogonal Pillars using facts already in context.
