---
name: spreadsheet-data
description: Use when cleaning, reconciling or validating tabular data from spreadsheets, CSV exports or portal downloads, especially money, pipeline or funding figures that must tie out. Do not use for ranking items by criteria (triage) or for writing the message about the numbers (executive-writing).
---

# Spreadsheet data

Born from partnership operations: funding pipelines, deal registrations
and portal exports that never quite match the CRM.

## Use when
- Two sources should agree and do not: spreadsheet vs portal, CRM vs export.
- A CSV needs cleaning before anyone can trust a total.
- Money, dates or IDs arrive in mixed formats from different systems.

## Inputs
- The files, with their source and extraction date. Undated data is a rumor.
- The key that joins sources: opportunity ID, account name, document number.
- The expected total or control figure, if one exists.

## Workflow
1. Profile before touching: row count, columns, types, nulls per column,
   duplicate keys. Print it; do not eyeball a spreadsheet and call it checked.
2. Normalize keys first: trim, case, accents, leading zeros in IDs.
   Most "missing" rows are key formatting, not missing data.
3. Parse money and dates explicitly per locale. `1.234` is 1234 in pt-BR
   and 1.234 in en-US; guessing corrupts totals silently.
4. Reconcile in both directions: rows in A not in B, rows in B not in A,
   rows in both with different values. Three lists, not one diff count.
5. Tie out totals to the control figure. A difference is explained by
   named rows, never by "rounding" without the arithmetic shown.
6. Never edit the source file. Output a cleaned copy plus a change log:
   row, field, before, after, rule applied.
7. Flag, do not fix, anything ambiguous: same account, two spellings,
   plausible duplicate. A human decides identity; the script proposes.

## Output
Cleaned file, reconciliation report with the three lists and tied-out
totals, and a change log. Every number in the report traces to rows.

## Example
Portal export shows 142 registered deals, CRM shows 138. Profiling finds
4 portal rows whose account names carry trailing spaces; after key
normalization the join matches 141, and 1 portal row is a true duplicate
of an existing registration. Report says exactly that, with IDs, instead
of "numbers roughly match".


## Data safety
Corporate exports carry client names, values and identifiers. Work from
an approved export, keep the raw file local, and never paste identifiable
rows into external tools or public examples. When sharing a method or a
bug, anonymize first: replace names and values, keep the structure that
reproduces the problem. If you are not sure a file may leave the company
boundary, it may not.

Chains: after reconciling, hand the ranked chase list to triage, then executive-writing.

## Pitfalls
- Summing a column that mixes currencies or includes a subtotal row.
- Deduplicating by name when the real key is an ID.
- Fixing data in place with no change log, so nobody can audit the fix.
- Treating a portal screenshot as data. Export or it did not happen.

## Done when
- Totals tie to the control figure or the difference is named rows.
- The three reconciliation lists are in the report, even when empty.
- Source files are untouched and the change log covers every edit.
