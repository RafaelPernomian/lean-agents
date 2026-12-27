# lean-agents

[![validate](https://github.com/RafaelPernomian/lean-agents/actions/workflows/validate.yml/badge.svg)](https://github.com/RafaelPernomian/lean-agents/actions/workflows/validate.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[Leia em português](README.pt-BR.md)

A lean `AGENTS.md` plus modular skills for coding agents. One short file
with the rules that always apply, and small skills written to load only
when the task matches their trigger, where the tool supports it.

Status: v0.1, early. I use this structure in my own agent workflows;
[field sessions](docs/field-sessions.md) record real use with dates
and limits, starting with building this repository itself.

## See it work

The validator rejects a template you did not edit, instead of blessing
generic output:

```text
$ python3 tools/validate.py your-project
FAIL: AGENTS.md still has template placeholders: <command>, <languages, frameworks, runtime versions>, <main files or folders>, <one sentence, what this project is and for whom>. Edit them before validating.
```

The triage scorer ranks with unknowns flagged and a capacity cut:

```text
$ python3 tools/triage.py examples/triage-input.csv --weights deadline=3,value=3,blocker=2,visibility=1 --capacity 3
#   total   item                                    unknown
1   94.4    Invoice consent client A                -
2   75.6    Funding proof of execution              -
3   57.8    Deal registration refused               -
            --- capacity cut: below this line waits ---
4   30.0    Certification campaign                  -
5   28.9    Partner event swag                      deadline
6   5.6     Dashboard polish                        visibility

Sensitivity: order is stable under 20 percent weight moves.
```

## Why I built this

In December 2026 my personal agent built me a complete production
pipeline for my indie game from a two-line profile summary, because I
had tapped an option by accident and it executed instead of asking.
The kit was polished and useless: no design document, no sprite size,
no milestone. The same week it curated a gift shortlist by price and
freight, including a series the recipient already owned in full. Both
times the agent had enough skill and not enough context, and chose
activity over asking. The correction I gave it became the quality
gate. The full story is in [docs/quality-gate.md](docs/quality-gate.md).

## What's inside

| Path | What it is |
| --- | --- |
| [AGENTS.md](AGENTS.md) | This repo's own core file. It uses its own system. |
| [templates/AGENTS.md](templates/AGENTS.md) | The lean core template, under 100 lines. |
| [templates/SPEC.md](templates/SPEC.md) | Spec template: goal, users, scope, milestones, done criterion. |
| [skills/spec-first](skills/spec-first/SKILL.md) | Turn a vague request into a one-page spec before building. |
| [skills/triage](skills/triage/SKILL.md) | Score a list against weighted criteria, with reasons. |
| [skills/spreadsheet-data](skills/spreadsheet-data/SKILL.md) | Clean, reconcile and validate tabular data until totals tie out. |
| [skills/executive-writing](skills/executive-writing/SKILL.md) | Follow-ups and talking points that get answers. |
| [skills/code-review](skills/code-review/SKILL.md) | Severity-ordered findings with failure scenario and fix. |
| [skills/research-brief](skills/research-brief/SKILL.md) | Evidence with sources and dates, claims separated from facts. |
| [skills/debugging](skills/debugging/SKILL.md) | Reproduce, isolate, fix the cause, prove it with a test. |
| [skills/testing](skills/testing/SKILL.md) | Tests that fail for the right reason. |
| [skills/delegation](skills/delegation/SKILL.md) | Briefs for other agents: goal, done criterion, exclusions. |
| [skills/godot-asset-check](skills/godot-asset-check/SKILL.md) | Example domain skill: validate pixel art assets for Godot. |
| [tools/validate.py](tools/validate.py) | Enforces core budget and skill anatomy. No dependencies. |
| [tools/triage.py](tools/triage.py) | Weighted scorer for the triage skill, CSV in, ranking out. |
| [tools/check_assets.py](tools/check_assets.py) | PNG sprite checker for the Godot skill. |
| [docs/](docs/README.md) | How the layers work, and the quality gate rationale. |
| [examples/](examples/README.md) | Worked examples based on real workflows; data is synthetic and labeled as such. |

The Godot skill is deliberately domain-specific: it shows how to
specialize the format for your own work. Delete it if you do not make
games; nothing else depends on it.

## Quick start

Requires Python 3.9+ for the tools. The Markdown works without it.

```bash
git clone https://github.com/RafaelPernomian/lean-agents.git
mkdir -p your-project
cp lean-agents/templates/AGENTS.md your-project/AGENTS.md
cp -r lean-agents/skills your-project/skills
```

If `your-project/skills` already exists, merge deliberately instead:
copying over it nests a second `skills/` folder on some systems.
Delete skills you will not use, and delete their routing lines in the
`## Skills` section too, before validating. The validator rejects both
installed skills that the core file does not route and routing lines
that point at deleted folders.

Windows PowerShell:

```powershell
git clone https://github.com/RafaelPernomian/lean-agents.git
New-Item -ItemType Directory -Force your-project
Copy-Item lean-agents\templates\AGENTS.md your-project\AGENTS.md
Copy-Item -Recurse lean-agents\skills your-project\skills
```

Then edit `your-project/AGENTS.md`: goal, stack, real commands, what not
to do. The validator rejects leftover `<placeholder>` markers, so a
template you did not edit will not pass:

```bash
python3 lean-agents/tools/validate.py your-project
```

First use: open your agent in the project and ask for something vague,
like "build a dashboard". With the quality gate in place it should ask
who reads it and which decision it changes, instead of scaffolding one.

## Tool compatibility, honestly

`AGENTS.md` is read natively by Codex and a growing list of tools.
Skills here are plain Markdown with frontmatter; how each tool discovers
them differs, and I will not claim tested what I have not tested.

| Tool | AGENTS.md | Skills | Status |
| --- | --- | --- | --- |
| Codex | Native | Reference from AGENTS.md | Format follows the convention; not yet field-tested by me |
| Claude Code | Via CLAUDE.md import or copy | `.claude/skills/` convention | Adapt paths, not yet field-tested by me |
| Antigravity | Project rules | Reference from core file | Field-tested 2026-12-27 via prompt-referenced files, outside a project: built and published the [Triage Board demo](https://triage-board.cloud.run); native project-rules discovery not yet tested; see [field sessions](docs/field-sessions.md) |
| Cursor, Cline | Own rules files | Reference from core file | Untested; Markdown travels, triggers may not |

If you test a tool and it works or breaks, an issue with the version
and what happened is the most useful contribution right now.

## The quality gate

If missing context or a weak approach would likely produce a mediocre
or generic result, stop. Say plainly what is missing or risky, propose
the better path, or ask first. Preparation that does not lock in weak
assumptions is always fine. Rationale and calibration:
[docs/quality-gate.md](docs/quality-gate.md).

## Why not just...

- **One giant instruction file?** Agents skim it, rules contradict each
  other over time, and every session pays the context cost. The 100 line
  budget is an attention and maintenance budget, not a performance law:
  if a rule does not fit, it probably belongs in a skill loaded on demand.
- **Official or community skill packs?** Use them. They are broader.
  This repo is the lean core, the gate, the validator and skills shaped
  by one person's real workflows, which is exactly what a pack cannot be.
- **Loose prompts in a notes app?** They do not travel with the repo,
  do not get reviewed, and do not fail CI when they rot.

## Limitations

- Skills are instructions, not guarantees. Triggering depends on the tool.
- The quality gate can over-ask if calibrated badly. The doc covers when
  to proceed with a stated assumption instead.
- Two documented field sessions so far, building this repository and
  the Triage Board demo in Antigravity; no independent evaluation yet.

## Contributing

Issues and pull requests welcome. A good skill has a clear trigger with
a negative case, concrete steps, a worked example and a done criterion
a third person can check. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE).
