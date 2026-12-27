# Field sessions

Dated records of this structure being used on real work, including
where it failed. A session counts only if the task, the result and
the evidence can be checked. Synthetic examples live in
[examples/](../examples/README.md) and are labeled as synthetic;
nothing here is.

## 2026-12-26: building this repository under its own rules

**Task.** Publish a first public version of lean-agents that a
skeptical senior developer could review without finding generic
advice dressed as a system. The repository had to use its own
structure: a lean core file, modular skills, and the quality gate
from [quality-gate.md](quality-gate.md) applied to its own launch.

**What happened.** The first public version failed that bar. It had
eight skills, no executable tool beyond the validator, and claims
the files did not back. It was already on GitHub when the audit loop
rejected it, and the final version replaced it the same day, before
the v0.1.0 release. The loop ran six adversarial audit rounds,
starting across five angles: README and
positioning, skill usefulness, code and edge cases, docs and
examples, and credibility signals. Every round could reject the
release, and the first rounds did.

**What the audits caught, and what changed because of it**

- Skills that read as advice any model already knows. Each skill
  gained a negative trigger (when not to load it) and a done
  criterion that names a checkable artifact. Most gained a worked
  example; code-review and godot-asset-check gained a severity
  rubric and asset profiles instead, which fit their domain better. Two skills
  came from the maintainer's daily work rather than generic coding:
  spreadsheet reconciliation without leaking corporate data, and
  executive follow-up writing.
- A triage example whose totals did not match its own formula. The
  example is now the literal output of `tools/triage.py` on
  `examples/triage-input.csv`, reproducible with the command in the
  README.
- Terminal output in the README that had been trimmed without
  marking the cut. In a repository whose thesis is exact evidence,
  that is a release blocker. The outputs are now byte for byte.
- Tools that crashed with tracebacks on malformed input: ragged
  CSV rows, NaN weights, truncated PNG files, zero-frame sprites.
  Each failure became a regression test. The suite grew from 8 to
  40 tests during the audit loop.
- Compatibility claimed for five agent tools without a tested
  matrix. The README now states the tested status of each tool
  plainly, including untested where that is the truth.

**Result.** [v0.1.0](https://github.com/RafaelPernomian/lean-agents/releases/tag/v0.1.0)
published the same day: 46 files, 10 skills,
3 dependency-free tools, 40 tests, CI green on Windows and Ubuntu.
The release notes stated the stage plainly at publication: early,
no field proof yet. This document is the start of that proof, not
a substitute for it.

**Limits of this session, stated plainly**

- The audits were adversarial reviews inside the same agent system
  that built the draft, directed by the maintainer. That catches
  inconsistency and edge cases; it is not independent user
  validation, and it does not prove the skills help anyone else.
- Nothing here was tested in a second agent tool yet. Tools not
  yet field-tested stay marked as such in the compatibility table
  until a dated session replaces the mark with evidence.
- One day of maintenance is not a maintenance record. The next
  entries in this file matter more than this one: a real task, in
  a real project, where the gate or a skill changed the outcome,
  recorded with the failure included when there is one.

**Next session to record.** First use of the structure outside
this repository, with the tool, version and date named, and the
before and after kept.

## 2026-12-27: Triage Board in Antigravity, first use outside this repository

**Task.** Build and publish a public web version of the triage tool
inside Google Antigravity, using this structure, on the no-cost
Antigravity Apps starter tier. The agent was told to read AGENTS.md
and the spec-first, triage and testing skills from this repository
first, and to apply the quality gate before building.

**What happened.** The agent reported reading AGENTS.md and the
spec-first skill; whether it read triage and testing was asked
and never confirmed in the record. It restated the spec in
five lines, listed three ambiguities with defaults that did not
change the acceptance test, then stopped at the quality gate:
publishing required connecting Google Cloud, and it asked instead
of scaffolding around the blocker. After connection and explicit
terms acceptance by the maintainer, it built the page, ran the
acceptance test, and matched the golden numbers on the first try:
94.4, 75.6, 57.8, capacity cut after 3, 30.0, 28.9 with unknown
deadline, 5.6 with unknown visibility, sensitivity stable. It
published to https://triage-board.cloud.run with no billing account
or card. Model: Gemini Neon Médio, remote execution, outside any project.
The Antigravity version was not recorded, which the previous
session's criterion asked for; tool and date are named, version
is a gap in this record.

**What the maintainer rejected, and what changed because of it**

- Round one was correct and unusable as a showcase: a visitor
  could not tell what the page was for, and it looked like a test
  spreadsheet. The specification had locked the numbers and left
  clarity and design out of the done criterion. That was a spec
  failure, not an agent failure.
- Round two explained itself but looked like a generic SaaS
  template, with an editing flow that forced scroll down, edit,
  scroll back. Over-specification produced fidelity without
  judgment.
- Round three gave objective, audience and quality bar without
  dictating layout. The result had its own identity, a live
  decision ledger beside the editor, and an unmistakable capacity
  cut. Audit independent of the builder, inside the same directing
agent system, still found three holes: unlabeled score
  inputs, an audit contract promising golden values it did not
  show, and no visible connection to this method beyond a footer
  signature. A short correction round closed all three, including
  a How this was built section on the page itself.

**Result.** Live demonstration at https://triage-board.cloud.run,
checked against the golden numbers after each publish by audits
inside the same agent system. Antigravity moves from untested to field-tested in the
compatibility table, with this session as the evidence.

**Limits of this session, stated plainly**

- The page is a public demonstration with synthetic data, not the
  maintainer's daily tool. Typing every item by hand each morning
  would cost more time than the prioritization saves. Daily use
  belongs inside his personal agent system, where items arrive
  extracted and scored and he only reviews. Claiming otherwise
  would be exactly the generic overclaim this repo exists to stop.
- One session in one tool, directed by the maintainer and audited
  inside the same agent system. It shows the structure can be followed outside this repository
when an agent is pointed at it; it does not prove it helps
anyone else.
- Known minor defects remain, recorded instead of polished away:
  Clear deletes all items without confirmation, and renaming a
  criterion does not update its 0/5/10 anchors. Nothing is saved
  or exported, by design and stated on the page.

**Next session to record.** A real work task where a skill or the
gate changed the outcome, with the before and after kept.
