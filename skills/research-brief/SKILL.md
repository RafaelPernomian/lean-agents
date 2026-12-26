---
name: research-brief
description: Use when a decision needs evidence from the web, docs or community sources: tool choices, hype checks, market or technical comparisons. Separates verified facts, claims and bait, and ends in a decision-ready brief. Do not use to rank internal tasks by deadline and value (triage); this skill weighs external evidence.
---

# Research brief

## Use when
- A post, video or vendor claims something that would change what you buy or build.
- Choosing between tools, libraries or approaches with real tradeoffs.
- You need sources a skeptic could check, not a summary of summaries.

## Inputs
- The decision the research must inform, and by when.
- The claim or options to evaluate.
- Constraints that filter options: budget, hardware, license, region, deadline.

## Workflow
1. State the decision and the criteria before searching. Research without a decision becomes trivia.
2. Go to primary sources first: official docs, release notes, pricing pages, repositories. Secondary coverage points to primaries; it does not replace them.
3. Record each fact with its source and date. Prices, limits and versions expire; undated facts are rumors.
4. Separate three layers explicitly: verified fact, source claim, and your inference. Never blend them in one sentence.
5. Look for the counterpoint: known limitations, complaints with evidence, cases where the option fails.
6. Check incentives: affiliate links, funnels, engagement bait, cherry-picked benchmarks without method.
7. End with a verdict against the criteria, the tradeoff being accepted, and what would change the conclusion.

## Output
A brief with decision, criteria, evidence table (fact, source, date), claims vs verified, counterpoints, verdict and the condition that would flip it.

## Source weighting
Official docs, pricing pages and repositories outweigh press coverage,
which outweighs creator posts, which outweigh engagement bait. A claim
that only exists in a post with a funnel link is a lead, not evidence.
When sources contradict, prefer the one with a date, a method and
something to lose if wrong, and report the contradiction instead of
averaging it away.


## Example
Claim: "students get ChatGPT Pro free for six months". Primary sources
say the six-month Pro route is a program for open source maintainers,
and the student offer was a different tier, region and deadline. Brief
verdict: claim mixes two real offers; do not enter credentials on the
third-party funnel page that packaged it. Flip condition: an OpenAI
page announcing a student Pro offer with eligibility that includes you.

Chains: findings feed triage criteria when the decision is a ranking.

## Pitfalls
- Summarizing the loudest post instead of checking the claim.
- Benchmarks without method, hardware or version.
- Treating absence of evidence as evidence of absence.
- A verdict that ignores the stated budget or hardware ceiling.

## Done when
- Every load-bearing fact has a source and date.
- Claims, facts and inferences are visibly separated.
- The verdict names the accepted tradeoff and the flip condition.
