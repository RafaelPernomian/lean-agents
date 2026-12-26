# AGENTS.md

This repository uses its own system. If you are an agent working here,
this file is the core; skills load on trigger.

## Project
- Goal: a lean AGENTS.md plus modular skills for coding agents, with a
  quality gate against generic output.
- Stack: Markdown, Python 3.9+ standard library only, GitHub Actions.
- Entry points: README.md, templates/, skills/, tools/validate.py.

## Commands
- Validate structure: `python3 tools/validate.py .`
- Run tests: `python3 -m unittest discover -s tests`
- Triage scorer demo: `python3 tools/triage.py examples/triage-input.csv`
- Asset checker demo: `python3 tools/check_assets.py examples/assets --frame 32x32`

## Rules
- Honesty over polish: never claim tested, real or proven what is not.
  Synthetic data is labeled synthetic, in the file and in the README.
- Every skill keeps the anatomy the validator enforces. Detail goes in
  skills, never in this file beyond the 100 line budget.
- New tools are standard library only, with unit tests, or they do not land.
- Examples must run or compute correctly. Check the arithmetic.
- No new dependency, badge, metric or user claim without evidence.

## Quality gate
If missing context or a weak approach would likely produce a mediocre or
generic result, stop. Say plainly what is missing or risky, propose the
better path, or ask first. Research and preparation that do not lock in
weak assumptions are always fine.

## Done criterion
Validator and tests pass, README claims match files that exist, and the
change can be explained in two sentences with how it was verified.

## Skills
- `skills/spec-first/SKILL.md` before building anything new or vague.
- `skills/triage/SKILL.md` to rank a list against criteria.
- `skills/spreadsheet-data/SKILL.md` to clean, reconcile or validate tabular data.
- `skills/executive-writing/SKILL.md` to draft follow-ups and talking points.
- `skills/code-review/SKILL.md` to review a change adversarially.
- `skills/research-brief/SKILL.md` to evaluate a claim with evidence.
- `skills/debugging/SKILL.md` when something is broken, cause unknown.
- `skills/testing/SKILL.md` to add or repair automated tests.
- `skills/delegation/SKILL.md` to hand work to another agent or model.
- `skills/godot-asset-check/SKILL.md` to validate pixel art assets.
