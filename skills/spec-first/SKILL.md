---
name: spec-first
description: Use before building anything non-trivial: a feature, script, automation or document whose goal, user or done criterion is not yet explicit. Turns a vague request into a one-page SPEC.md with scope, milestones and observable acceptance checks.
---

# Spec first

## Use when
- The request names a solution but not the problem ("build a dashboard").
- Scope, user or success metric is ambiguous and would change the design.
- Work will span more than one session or more than one person.

## Inputs
- The request in the user's own words.
- Existing code, docs or data the work must fit.
- Hard constraints: deadline, budget, platform, hardware, compliance.

## Workflow
1. Restate the goal in one sentence: who gets what outcome.
2. Name the user and the moment of use. If there are two users, say which one wins conflicts.
3. Split scope into in and out. The out list is where quality lives: it kills generic expansion.
4. List constraints that are verified, and mark assumptions as assumptions with an owner to confirm.
5. Break the work into milestones that each end in something runnable or reviewable, never "research phase" alone.
6. Write the done criterion as observable checks: commands that pass, numbers that hold, screens that render.
7. Apply the quality gate: if a missing answer would change the design, ask one focused question before building. Research that does not lock in assumptions is always allowed.
8. Save as SPEC.md from the template and get explicit agreement before implementation.

## Output
A one-page SPEC.md: goal, users, scope in/out, stack and constraints, milestones, done criterion, open questions with owners.

## Pitfalls
- Writing a spec that restates the request in longer words.
- Acceptance checks nobody can run ("works well", "is fast").
- Hiding an unvalidated assumption inside confident formatting.
- Specifying implementation detail before the outcome is agreed.

## Done when
- SPEC.md exists and fits on one page.
- Every milestone ends in a runnable or reviewable artifact.
- Done criterion items are checkable by a person other than the author.
- Open questions name who answers them.
