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
