# AGENTS.md

## Project
- Goal: <one sentence, what this project is and for whom>
- Stack: <languages, frameworks, runtime versions>
- Entry points: <main files or folders>

## Commands
- Install: <command>
- Run: <command>
- Test: <command>
- Lint or format: <command>

## Rules
- Read the relevant files before changing anything. Do not guess APIs.
- Prefer the smallest change that solves the problem. No drive-by refactors.
- Match the existing code style. Do not introduce new dependencies without asking.
- Never commit secrets, tokens or personal data.
- When a task is ambiguous in a way that changes the result, ask one focused question before executing.

## Quality gate
If missing context or a weak approach would likely produce a mediocre or generic result, stop. Say plainly what is missing or risky, propose the better path, or ask first. Research and preparation that do not lock in weak assumptions are always fine.

## Done criterion
A task is done when the change works, tests pass, and you can state in one or two sentences what changed and how you verified it.

## Skills
Load a skill only when its trigger matches the task:
- `skills/spec-first/SKILL.md` before building anything new or vague.
- `skills/triage/SKILL.md` to rank a list against criteria.
- `skills/spreadsheet-data/SKILL.md` to clean or reconcile tabular data.
- `skills/executive-writing/SKILL.md` to draft follow-ups that get answers.
- `skills/code-review/SKILL.md` to review a change adversarially.
- `skills/research-brief/SKILL.md` to evaluate a claim or choose between options with evidence.
- `skills/debugging/SKILL.md` when something is broken and the cause is unknown.
- `skills/testing/SKILL.md` to add or repair automated tests.
- `skills/delegation/SKILL.md` to hand work to another agent or model.
- `skills/godot-asset-check/SKILL.md` to validate pixel art assets for Godot.
