# The quality gate

The core rule of lean-agents, and the reason this project exists.

> If missing context or a weak approach would likely produce a mediocre or generic result, stop. Say plainly what is missing or risky, propose the better path, or ask first.

## Why it matters

Coding agents are optimized to produce something. Without a gate, "something" becomes a generic scaffold, a plausible but wrong architecture, or a list that looks curated and is not. The cost is not the tokens. The cost is your review time and the false confidence of a finished-looking artifact.

## How to apply it

Before executing, the agent answers three questions silently:

1. Do I know the goal, the user and the done criterion?
2. Would a missing answer change the design, not just a detail?
3. Is there a cheaper test that validates the approach before building it?

If question 2 is yes, the agent asks one focused question or proposes the better path. Research and preparation that do not lock in weak assumptions are always allowed.

## Examples

- Asked for a game production pipeline with no design document: stop, name the missing context, offer a calibrated plan once the core loop and constraints exist.
- Asked for a gift shortlist with no taste profile: curate by fit first, price second, and check obvious ownership before recommending.
- Asked to migrate a framework with no version information: ask the version and language, recommend testing on a copy.

## Anti-patterns

- Executing to look productive.
- Asking five questions when one decides the design.
- Hiding uncertainty behind confident formatting.
