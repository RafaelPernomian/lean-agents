# Triage example

Worked example of the [triage skill](../skills/triage/SKILL.md) on a
partnerships operations list. Based on a real workflow; names and values
are synthetic. The table below is the exact output of the scorer on
[triage-input.csv](triage-input.csv), so you can reproduce it:

```bash
python3 tools/triage.py examples/triage-input.csv --weights deadline=3,value=3,blocker=2,visibility=1 --capacity 3
```

## Criteria, anchors and weights

| Criterion | Weight | 0 | 5 | 10 |
|---|---|---|---|---|
| Deadline pressure | 3 | No date | Due this month | Due today or overdue |
| Value at risk | 3 | No money attached | Under US$ 10k | US$ 50k or more |
| Blocker | 2 | Waiting on me | Waiting on a peer | Waiting on a client or partner |
| Leadership visibility | 1 | Nobody tracking | Manager aware | Director or client escalated |

## Scored list

```text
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

Unknown cells score at the midpoint, 5, and are flagged, never treated
as zero. Partner event swag has no deadline recorded; it ranks fifth
provisionally, and the flag is the reminder to go get the date before
trusting that position. The capacity cut says the top three are this
week's work; below the line waits without guilt or ambiguity.

## What the ranking protects

The invoice consent wins not because it is interesting but because money,
deadline and an external blocker coincide. The dashboard is visible and
pleasant, and correctly last. That is the difference between triage and
preference.
