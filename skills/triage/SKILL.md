---
name: triage
description: Use to rank a list of items (tasks, tickets, leads, requests, purchases) against explicit criteria instead of gut feeling. Produces a scored, auditable ordering with the reason for each position.
---

# Triage by criteria

## Use when
- More items than time, and the order matters.
- Stakeholders will ask why item X came before item Y.
- The same ranking decision repeats weekly and should become a system.

## Inputs
- The list, with whatever fields exist (deadline, value, owner, blocker).
- The criteria that actually decide, in the owner's words.
- Hard constraints: fixed deadlines, dependencies, capacity.

## Workflow
1. Extract criteria before looking at items, so the ranking is not reverse-engineered from favorites.
2. Turn each criterion into a score with anchors: what 0, 5 and 10 look like in observable terms.
3. Weight criteria explicitly and write the weights down. Deadline and value at risk usually outweigh effort.
4. Score every item on every criterion. Missing data scores as unknown, never as zero by default, and is flagged.
5. Compute totals, then sanity-check the top and bottom five by hand. If the ranking surprises you, find whether the data, weights or anchors are wrong.
6. For each top item, state the next action, owner and deadline. A ranking without next actions is decoration.
7. Record the criteria and weights with the output so next week's triage is comparable.

## Output
A scored table (item, criterion scores, total, next action, owner, deadline) plus the criteria, anchors and weights used, and a list of items with unknown fields.

## Pitfalls
- Scoring with criteria invented after seeing the list.
- Treating missing data as zero, which punishes poorly documented important work.
- Precise-looking totals built on unanchored guesses.
- Ranking everything and committing to nothing.

## Done when
- Every item has a score or an explicit unknown flag.
- Criteria, anchors and weights are written with the output.
- Top items have next action, owner and deadline.
- A second person could reproduce the ranking from the inputs.
