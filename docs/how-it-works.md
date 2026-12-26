# How it works

lean-agents has three layers.

## 1. Core: AGENTS.md

One short file, under 100 lines, with what always applies: goal, stack, commands, rules, quality gate, done criterion, and pointers to skills. Short enough that the agent actually reads it every session.

## 2. Skills: loaded on trigger

Each skill is a folder with a `SKILL.md`: frontmatter with `name` and a `description` that says when to use it, concrete steps, and a `## Done when` section with observable checks. Detail lives here, not in the core, so context stays lean.

## 3. Validation: tools/validate.py

A dependency-free checker that enforces the two rules that keep the system honest: the core stays under budget, and every skill is well formed with a done criterion. Run it locally or in CI.

## Design principles

- Lean core, modular detail.
- Done criteria are observable, never vibes.
- Uncertainty is named, never formatted away.
- Examples come from real projects, not invented demos.
- No dependency you do not need.
