---
name: triage
description: Use when ranking a list of items (tasks, tickets, leads, requests, purchases) against explicit criteria instead of gut feeling. Produces a scored, auditable ordering with the reason for each position. Do not use to compare options on evidence quality (research-brief) or to clean the underlying data first (spreadsheet-data).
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

## Commands
Score a list without mental arithmetic:

```bash
python3 tools/triage.py examples/triage-input.csv --weights deadline=3,value=3,blocker=2,visibility=1 --capacity 3
```

The scorer flags unknown cells, breaks ties deterministically and
reports whether the order survives 20 percent weight moves. If it does
not survive, say so in the output instead of presenting false precision.


## Unknowns and capacity
The scorer rates an unknown cell at the midpoint, 5, and flags it. That
is a provisional ranking, not knowledge: an unknown in a high-weight
criterion means go get the data before committing, because the item
could belong at either end. Always state capacity with the ranking, how
many items actually fit the period, and draw the cut line. A ranking
without a cut is a wish list.

Chains: evidence from research-brief feeds criteria here; the cut list goes to executive-writing.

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
- Capacity and cut line are stated with the ranking.
