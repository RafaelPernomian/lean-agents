---
name: debugging
description: Use when something is broken and the cause is unknown: failing tests, crashes, wrong output, flaky behavior. Reproduce first, isolate, fix the cause, and prove the fix with a regression test. Do not use to review a finished diff (code-review) or to add coverage for known behavior (testing).
---

# Debugging

## Use when
- A test, build or runtime behavior fails and the cause is not obvious.
- The bug is intermittent or environment-dependent.
- A previous fix made the symptom move instead of disappear.

## Inputs
- Exact error message, stack trace or wrong output.
- Steps to reproduce, environment and versions.
- Recent changes: diff, deploys, config, data.

## Workflow
1. Reproduce before theorizing. If you cannot reproduce it, say so and gather better evidence instead of guessing.
2. Shrink the reproduction: smallest input, fewest steps, one variable at a time.
3. Read the error literally. The message usually names the failing assumption; check that assumption in code before inventing new ones.
4. Form one hypothesis at a time and design the cheapest test that could kill it.
5. Bisect when history is available: find the change that introduced the behavior instead of auditing everything.
6. Fix the cause, not the symptom. If the fix is a workaround, label it as one with the condition to revisit.
7. Add a regression test that fails without the fix and passes with it.
8. Check siblings: the same pattern elsewhere in the codebase probably has the same bug.

## Output
Root cause in one paragraph, the fix, the regression test, and any sibling spots checked or fixed.

## Commands
```bash
git log --oneline -20                 # what changed recently
git bisect start HEAD HEAD~20         # find the breaking change
git bisect run <test-command>         # automate the verdict
```
Keep a hypothesis log in the issue or notes: hypothesis, cheapest test,
result. A discarded hypothesis written down is progress; the same one
retried next week is waste. For flaky failures, run the failing test
20 times and report the failure rate before changing anything.


## Example
A validator passed a template full of placeholders. Reproduction: copy
the template, run the checker, exit 0. Hypothesis: the checker verifies
structure, not content. Cheapest test: grep the template for markers.
Fix at the cause: the checker now rejects leftover placeholders, with a
regression test. Sibling check: the same blindness applied to skill
references, which are now verified to exist.

Chains: cause found and fixed, code-review judges the diff; testing locks it in. Visual asset symptoms go to godot-asset-check first.

## Pitfalls
- Changing three things at once and not knowing which one mattered.
- Fixing the stack trace line instead of the broken assumption.
- Declaring victory on one green run of a flaky test.
- No regression test, so the bug returns silently.

## Done when
- The bug reproduces on demand before the fix and not after.
- A regression test covers it.
- Root cause is stated, not just the change made.
