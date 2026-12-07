---
tags: [kuinn, v2, week-1, reference]
source: "KUINN V2 · Week 1 Plan (Google Doc, v1.1)"
snapshot: 2026-12-07
---

# Kuinn V2 Week 1 · Lakshya's brief

Board: [[v2-week1-kanban-lakshya]]. Source doc: [KUINN V2 · Week 1 Plan](https://docs.google.com/document/d/1d1X7BXUH6wGM_cTUyncGJA2Qyvju1kzxYJO6hJUbS6g/edit). Snapshot taken Mon 7 Dec 2026, doc version v1.1 after the founder review of 5 Dec. The doc is the truth for V2 unless something is verified against another source.

## What I own

Code checks for Title, Description and Search relevance. Category packs and support levels. Benchmark request, labelling rubric and golden sets. The founder's 8 test cases. The eval gate in pipeline CI. Benchmark and calibration reporting per category and per marketplace. The acceptance run. QA at every module gate. Pair review for Krishna.

Ashish writes the engine and the scoring framework. Yash does the database, adapters, snapshots, scan APIs, bulk and the fix endpoint. Krishna does the judges, keyword clusters, creation gate, propose_fix and fix validation.

## Dates and gates

| Module | Days | What is ready at the gate |
|---|---|---|
| M1 Foundation and contract | Mon 7 to Wed 9 Dec | Security audit signed off, contract 3.0.0 frozen, tables, check registry with real seed data, stubs, judge and test designs |
| M2 Engine core and checks | Thu 10 to Mon 14 Dec | A live listing on the test brand scored, Content Quality and Compliance and Status reported apart. Demo 1 |
| M3 Understanding and bulk | Tue 15 to Wed 16 Dec | All four dimensions scored, 7 category packs, a 200-row XLSX drafting on the server |
| M4 Diagnosis, scan, creation gate | Thu 17 to Fri 18 Dec | Ordered fix list, scan APIs and bulk scan on their own queue, drafts pass the quality gate. Demo 2 |
| M5 Fix loop, acceptance, release | Mon 21 to Tue 22 Dec | Fix with Kuinn through four checks, acceptance with the seller journey, release to the test tenant behind the flag, sign-off |

Week 2 starts Wed 23 Dec. A red gate does not get skipped. The failed item becomes the first task the next morning with an owner.

## Scoring rules I have to implement against

These are fixed in the doc and every check must behave the same way. Copy them from the engine, never retype a threshold.

- Check status from a score: pass at 80 or above, warn from 50 to 79, fail below 50.
- Rule engine results become scores 100 for pass, 50 for warning, 0 for error. This covers the A and C checks that arrive from the backend.
- On the five code plus judge checks, T02, T08, S05, A05 and K04: code runs first. A code hard fail scores 0 and the judge is not called. Otherwise the score is the lower of the two and the evidence carries both results.
- Dimension score is the weighted average over scored checks only. Dimension coverage is the scored weight divided by scored plus no_data weight.
- Content Quality is the weighted average over the dimensions that have at least one scored check, renormalised. Weights are Title 20, Description 20, Attributes 20, Search relevance 40.
- Compliance and Status has its own score and state, Clear, Issues or Blocked. It is not part of the Content Quality number.
- Report confidence: High when coverage is 0.85 or more and judge checks are 40 percent or less of scored weight. Low when coverage is under 0.6, or judge is over 70 percent, or data is stale. Otherwise Medium.
- Issue confidence is 1.0 for code or marketplace-observed evidence and 0.7 for a judge. It is used once, in priority.
- No double penalty. Each finding has exactly one owner check that takes the penalty and other checks may show it as evidence for free. C03 owns rule violations, so T07 scores only soft length targets and links to C03. T06 owns title claims, S07 owns description claims, A05 owns cross field contradictions. The dedupe key is the finding id plus the field path.
- Stale data. Status and issue data older than 24 hours gives no_data on C01 and C02 and caps confidence at Medium. Content older than 7 days gets "data as of" in the report.
- Hard gates: C01, C02, C03, A01, a claim fail on T06 or S07, and A06. Only code results or marketplace-observed data can trigger one. no_data and stale data never gate, they show as unknown and lower confidence. A gate forces Critical and puts the issue first, but takes nothing extra off the score.
- Bands: Healthy at 80 or above, Needs work from 60 to 79, At risk below 60. Critical is any hard gate whatever the score.
- Creation gate: a component fails when its dimension is under 70 or one of its checks is a hard gate fail. At most 2 fix rounds.
- Judge calls run at temperature 0 and cache by content digest, so the same snapshot with the same checks_version gives the same report.

## What a check returns

Every check returns exactly one of three things.

A score from 0 to 100. Or not_applicable, which leaves the check out of both the score and the coverage. Or no_data, which leaves it out of the score but lowers coverage.

Every result carries evidence with a provenance label and a timestamp. The labels are marketplace_observed, kuinn_draft, seller_entered, kuinn_inferred for a judge, and unavailable.

Marketplace errors arrive already normalised. Never surface a raw marketplace code.

## The checks I build

Title, dimension weight 20. T02 main keyword placement, 20, code plus Krishna's judge. T03 category attributes covered, 15, code. T06 accuracy against the facts and brand voice, 10, code. T07 soft length targets, 10, code. T08 no redundancy, 5, code plus judge. T01, T04 and T05 are Krishna's judges.

Description, weight 20. S02 attributes that matter for the category, 20, code. S05 readable structure, 15, code plus judge. S06 keywords used naturally with no stuffing, 10, code. S07 accurate and consistent with title and attributes, 10, code. S01, S03 and S04 are Krishna's.

Attributes, weight 20. A02 recommended attributes filled, 10, code. A04 values match the verified facts, 15, code. A05 code half on cross field agreement, 10. A06 right category and product type, 15, code. A07 variant family, 5, code. A01, A03 and A08 arrive mapped from backend results, so I do not write those.

Search relevance, weight 40. K01 main cluster covered in title and bullets, 30, code. K02 secondary clusters, 20, code. K05 no stuffing, 10, code. K06 backend search terms, 10, code and Amazon only. K03 and the judge half of K04 are Krishna's.

Compliance and Status is code only and computed by the backend. C01 live and buyable 30, C02 no open marketplace errors 25, C03 no rule violations 20, C04 category and brand approval 10, C05 marketplace schema 15. I do not build these, but my checks must not penalise the same finding again.

## V1 code I wrap

`checks/copy.py` for the main keyword in the title, LENGTH_TARGETS and stuffing issues. `checks/claims.py` for fact contradictions, unbacked claims and voice issues. Plus description issues, keyword density, `template.requirement_levels()`, `fact_backed.keep_attribute`, the category gate and Pdf product type, and the family rules in ADR-0007.

Two hard rules on this. Import V1 thresholds, never copy the numbers into my files. And the V1 eval gates G-gen, G-claims and G-voice stay green on every PR.

## Test levels I run

Unit and property tests per check on every PR, with pass, warn, fail and no_data cases. The founder's 8 cases: clean, one defect, multiple defects, duplicate defect, missing data, category mismatch, critical issue, stale data. Determinism, where code checks score identically over 3 runs and judges stay within 3 points over 5 runs with the cache off. Golden sets and the eval gate in pipeline CI from M4. Acceptance at M5. QA on every module.

## Acceptance targets

Check accuracy 85 percent or more. False positives 10 percent or less. False negatives 15 percent or less. Fixes resolve the issue on re-score 80 percent or more. A fix creates a new Medium or worse issue 5 percent or less. Good listings left alone 80 percent or more. Zero unsupported claims or invented attributes in fixes. Cost per text-only scan under 0.001 USD. Every slice with at least 5 labelled listings reported, and any slice under 75 percent listed as a miss with its reason.

Week 1 is measured on our 40 labelled listings plus G-health-dev, and the report has to say so.

## What "done" means for one of my tasks

The "Done when" line is proven with evidence, test names or output. Tests are in and green in CI. It runs behind LISTING_HEALTH_ENABLED. Every score shows evidence and provenance. Model calls are schema-checked, fail closed and logged in agent_runs with their cost. docs/v2 is updated. Ashish has tested it and merged it.

## PR rules

Branch like `feat/v2-m2-03-title-description-checks`. One task per PR, under about 400 changed lines. Tests first. Backend needs the 11 CI checks green, pipeline needs make lint, make test and the eval gates. Every PR states the task ID and its proof, contract impact as none, additive or major, the risk and rollback, and "How I tested" with the exact commands. Commit messages show only the author, no AI attribution.

Review order is my pair reviewer first, then Ashish. PRs opened before 15:00 get reviewed the same day, later ones by 11:00 the next day, and only Ashish merges.

## Things that can block me

A1 is the final weights and the hard gate reading, needed by Wed 9 Dec because the registry seeds with it. If approval is late, Ashish seeds the proposal and the change becomes one data row.

A3 is the category support levels, needed by Tue 15 Dec for M3-03.

T03 and S02 return no_data until M3-03 ships the category packs, so dimension A and dimension S are partly blind until then. That is expected, not a bug.

K still needs Krishna's clusters from M2-06 and M3-01. My K checks score against whatever clusters exist, and the labels for G-keywords are mine to produce.

The benchmark is 40 labelled listings in week 1. Slices thinner than 5 listings cannot be reported as meaningful, only noted.

V1 regex checks were tuned on apparel. New categories can break them, which is why the V1 gates must stay green on every PR.

## Open questions in the doc

Section 2.12 still has a placeholder for the nine additional categories, written as "names to be added from the agreed V2 list". Nobody has filled it in, so the 16 category scope is not final.

Decision D8 says first party APIs only and no scraping, but it is marked Proposed, and the last footnote in the doc asks Krishna for a doc on the scraping approach he suggested in the last meeting. That contradicts the no scraping constraint we have been designing against.

Branch protection on main cannot be enabled on the private mkos-pipeline repo without a paid GitHub plan, so it falls back to convention, which is that only Ashish merges.

Four founder approvals are pending: A1 weights and hard gates by 9 Dec, A3 support levels by 15 Dec, A2 priority formula by 17 Dec, A4 test environment by 21 Dec.
