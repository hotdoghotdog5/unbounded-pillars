# Unbounded Pillars

An agent skill for first-principles architectural analysis. It stops coding agents from filtering out structural fixes just because a human team would call them a multi-week rewrite.

Most frontier models self-censor their best engineering designs. Their training data is full of human sprint scoping ("large effort, defer for later"), so even when every fact needed for a real fix is already in context, the model pitches a tiny patch and buries the actual solution in a footnote. Unbounded Pillars drops that calendar filter while keeping the engineering constraints intact: measurements before claims, hard physics vs. bad-wheel overhead, and falsifiable A/B checks for every proposed change.

It runs as a proposal protocol by default. The agent gathers read-only evidence, writes the plan, and stops for your approval before editing production code.

## What is in the skill

- [SKILL.md](./SKILL.md) defines the six operating rules, the five-section output format, and the forbidden behaviors (no human-calendar pruning, no ungrounded moonshots, no silent edits).
- [references/parallel-execution.md](./references/parallel-execution.md) covers what happens after you approve the plan: locking a clean baseline tag, splitting each approved Pillar onto its own git worktree and build directory, running concurrent workers, and using a serialized FIFO test runner whenever verification touches a single GPU, GUI window, or fixed port.
- [references/worked-example.md](./references/worked-example.md) shows a before-and-after calibration from a real systems-optimization session (an Xbox Series X game port on an 80-core Apple Silicon workstation stuck at 22.0 ms / 45 FPS). Using the exact same facts already on screen, the unbounded pass moved from three incremental patches to six orthogonal Pillars, reaching 51.80 base FPS (+52.4% over the initial 34.0 FPS baseline) with zero GPU errors.

## Install

Clone the repository into your agent's skills directory.

For Pi:

```bash
git clone https://github.com/hotdoghotdog5/unbounded-pillars.git ~/.pi/agent/skills/unbounded-pillars
```

For Claude Code:

```bash
git clone https://github.com/hotdoghotdog5/unbounded-pillars.git ~/.claude/skills/unbounded-pillars
```

For other agents that follow the `SKILL.md` layout (such as Antigravity or Codex), clone the repo into whichever skills folder your client loads.

## Usage

Invoke it directly with `/skill:unbounded-pillars` or `/unbounded-pillars`, or trigger it in a prompt by asking the agent to find the physics floor, audit indirect layers, build a better wheel, or drop human timeline limits on a hard systems or optimization problem.

You will get back a five-part report:

1. Measured baseline and derived physics floor.
2. Ranked audit of remaining wrappers, locks, and translation layers.
3. Clean-slate boundary check stating what to replace and what to leave alone.
4. Orthogonal Pillars ordered by dependency leverage, each with an isolated A/B test.
5. A staged projection table comparing baseline, first wave, all Pillars combined, and the physics floor.

From there, pick which Pillars to build (or all of them) and whether to run them in parallel branches.
