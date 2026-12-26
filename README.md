# lean-agents

A lean `AGENTS.md` plus modular skills for coding agents that read files and run commands: Antigravity, Claude Code, Codex, Cline, Cursor and similar tools.

The idea is simple. One short file with the rules that always apply, and small skills the agent loads only when the task needs them. No giant prompt, no generic output.

## Why

Most agent setups fail in one of two ways:

1. A huge instruction file the agent skims and ignores.
2. No instructions at all, so every session starts from zero and the agent fills gaps with guesses.

lean-agents splits the difference: a core file under 100 lines, plus focused skills with a clear trigger, steps and a done criterion.

## What's inside

| Path | What it is |
| --- | --- |
| `templates/AGENTS.md` | The lean core template. Copy it to your project root and edit. |
| `templates/SPEC.md` | Spec template: goal, users, stack, milestones, done criterion. |
| `skills/spec-first/` | Turn a vague request into a one-page spec before building. |
| `skills/triage/` | Score a list against fixed criteria and return a ranking with reasons. |
| `skills/code-review/` | Severity-ordered findings with failure scenario and concrete fix. |
| `skills/research-brief/` | Evidence with sources and dates, claims separated from facts, verdict with flip condition. |
| `skills/debugging/` | Reproduce, isolate, fix the cause, prove it with a regression test. |
| `skills/testing/` | Tests that fail for the right reason and a suite people trust. |
| `skills/delegation/` | Briefs for other agents: goal, done criterion, exclusions, escalation. |
| `skills/godot-asset-check/` | Validate pixel art assets for Godot: grid, palette, alpha, import settings. |
| `tools/validate.py` | Enforces the core line budget and skill structure. No dependencies, unit tested, runs in CI. |
| `docs/` | The quality gate rationale and how the three layers work. |
| `examples/` | Filled AGENTS.md, SPEC.md and a worked triage from real workflows. |

Every skill has the same anatomy: when to use it, inputs, workflow, output,
pitfalls and a done criterion. The validator enforces that anatomy, so a
skill cannot quietly rot into a vague prompt.

## Quick start

```bash
git clone https://github.com/RafaelPernomian/lean-agents.git
cp lean-agents/templates/AGENTS.md your-project/AGENTS.md
cp -r lean-agents/skills your-project/skills
python3 lean-agents/tools/validate.py your-project
```

Then edit `AGENTS.md`: project goal, stack, commands, what not to do, and when the agent must ask before acting.

## The quality gate

Every skill here carries the same rule: if missing context would likely produce a mediocre or generic result, stop, say what is missing, and ask or propose a better path. Useful preparation that does not lock in weak assumptions is always allowed. Activity alone is not progress.

## Contributing

Issues and pull requests are welcome. A good skill contribution has a clear trigger, concrete steps, a done criterion, and one real example. See `CONTRIBUTING.md`.

## License

MIT. Use it, fork it, ship it.
