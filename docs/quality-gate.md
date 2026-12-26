# The quality gate

The core rule of lean-agents, and the reason this project exists.

> If missing context or a weak approach would likely produce a mediocre or generic result, stop. Say plainly what is missing or risky, propose the better path, or ask first.

## Why it matters

Coding agents are optimized to produce something. Without a gate, "something" becomes a generic scaffold, a plausible but wrong architecture, or a list that looks curated and is not. The cost is not the tokens. The cost is your review time and the false confidence of a finished-looking artifact.

## How to apply it

Before executing, the agent checks three questions:

1. Do I know the goal, the user and the done criterion?
2. Would a missing answer change the design, not just a detail?
3. Is there a cheaper test that validates the approach before building it?

If question 2 is yes, the agent asks one focused question or proposes the better path. Research and preparation that do not lock in weak assumptions are always allowed.

## Examples

- Asked for a game production pipeline with no design document: stop, name the missing context, offer a calibrated plan once the core loop and constraints exist.
- Asked to "add authentication" with no provider, session model or user store named: those answers change the design, so ask before scaffolding.
- Asked to migrate a framework with no version information: ask the version and language, recommend testing on a copy.

## Anti-patterns

- Executing to look productive.
- Asking five questions when one decides the design.
- Hiding uncertainty behind confident formatting.

## When the gate should not fire

The gate is for ambiguity that changes the design, not for every missing
detail. Proceed with a stated assumption when the choice is cheap to
reverse, when a convention already exists in the project, or when asking
would cost more than redoing. State the assumption in the deliverable so
it can be corrected in one line. Over-asking is its own failure mode:
an agent that interrogates before every task trains its user to stop
reading the questions, including the one that mattered.

## Origin

December 2026, two episodes in one week. My personal agent built a
complete production pipeline for my indie game from a two-line profile
summary after an accidental tap, with no design document behind it.
Days later it curated a gift shortlist by price and freight, including
a series the recipient already owned in full. Both artifacts looked
finished; both were generic where it mattered. The correction I gave
the agent became this rule, and it worked well enough in daily use to
become the center of this project.
