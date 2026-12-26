---
name: code-review
description: Use when reviewing a diff, pull request or AI-generated code before it lands. Finds correctness, security and maintainability problems in severity order, with evidence and a concrete fix for each finding. Do not use when the cause of a failure is still unknown (debugging) or when there is no diff yet, only an idea (spec-first).
---

# Code review

## Use when
- A pull request, diff or generated patch is about to merge.
- Code was written by an agent and nobody has read it critically yet.
- A change touches auth, money, data deletion or external input.

## Inputs
- The diff and the issue or spec it claims to implement.
- Test results and how to run them.
- The project rules from AGENTS.md.

## Workflow
1. Read the spec or issue first. Review against intent, not taste.
2. Read the diff top to bottom once without commenting, building a model of what changed and what did not.
3. Check correctness: edge cases, error paths, empty and null inputs, concurrency, off-by-one, silent failures.
4. Check security: untrusted input, injection, secrets in code or logs, auth checks on every new path, unsafe deserialization.
5. Check data safety: migrations reversible, deletes scoped, backups or dry-run for destructive work.
6. Check tests: do they fail without the change and pass with it? Do they cover the error path, not only the happy path?
7. Check maintainability last: naming, duplication, dead code, comments that explain why.
8. Report findings in severity order. Each finding cites file and line, explains the failure scenario, and proposes a concrete fix. Separate blocking findings from suggestions.

## Output
Findings grouped as blocking, should-fix and suggestion, each with location, failure scenario and proposed fix, plus a verdict: approve, request changes or block (blocking finding means block;
should-fix means request changes; suggestions only means approve).

## Severity rubric
- Blocking: wrong result, data loss, security hole, broken contract.
  Must name the input or state that triggers it.
- Should-fix: real risk with a workaround, missing test on a risky path,
  error swallowed silently.
- Suggestion: naming, structure, style. Never let suggestions outnumber
  blocking findings in the report; it buries the signal.

## Commands
```bash
git diff --stat main...HEAD   # size the review before reading
git diff main...HEAD          # the actual change
```
For a diff over roughly 400 changed lines, review file by file and say
so. Run the test command from AGENTS.md yourself; a review that only
read code must state that it did not execute anything.

Chains: failing CI with unknown cause goes to debugging before review.

## Pitfalls
- Reviewing style while missing the bug.
- Approving because tests pass, when tests do not cover the change.
- Vague findings ("this looks risky") with no failure scenario.
- Rewriting the author's design instead of reviewing it.

## Done when
- Findings table exists with severity, file and line for each item.
- Test command run and result pasted, or non-execution declared.
- Verdict stated as approve, request changes or block, matching the
  highest severity in the table.
