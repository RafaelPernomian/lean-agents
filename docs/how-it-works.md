# How it works

lean-agents has three layers.

```mermaid
flowchart LR
    A[AGENTS.md core<br/>under 100 lines] --> B{Task matches<br/>a skill trigger?}
    B -->|yes| C[Load that SKILL.md<br/>workflow, pitfalls, done criterion]
    B -->|no| D[Work from the core rules]
    C --> E[Quality gate check<br/>before executing]
    D --> E
    E --> F[Deliverable with<br/>observable done criterion]
    G[tools/validate.py in CI] -.->|enforces budget and anatomy| A
    G -.-> C
```

## 1. Core: AGENTS.md

One short file with what always applies: goal, stack, commands, rules,
[quality gate](quality-gate.md), done criterion, and pointers to skills.
This repository's own [AGENTS.md](../AGENTS.md) is a working example;
[templates/AGENTS.md](../templates/AGENTS.md) is the blank version.

## 2. Skills: loaded on trigger

Each skill is a folder with a `SKILL.md`: frontmatter with `name` and a
`description` that says when to use it and when not to, then Use when,
Inputs, Workflow, Output, Pitfalls and Done when. The negative trigger
matters as much as the positive one: it is what stops debugging,
testing and code-review from all firing on the same failing test.

## 3. Validation: tools/validate.py

A dependency-free checker, run locally and in CI, that enforces the core
line budget, required sections as real headings, skill frontmatter,
description length, leftover template placeholders and references to
skills that exist. Two companion tools make skills executable:
[tools/triage.py](../tools/triage.py) scores lists for the
[triage skill](../skills/triage/SKILL.md), and
[tools/check_assets.py](../tools/check_assets.py) checks PNG sprites for
[godot-asset-check](../skills/godot-asset-check/SKILL.md).

## Design principles

- Lean core, modular detail.
- Done criteria are observable and checkable by a third person.
- Claims match evidence. Synthetic data is labeled synthetic.
- Examples are worked and arithmetically correct, or they do not ship.
- No dependency you do not need.
