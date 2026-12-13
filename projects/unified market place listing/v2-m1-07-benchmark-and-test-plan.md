---
tags: [kuinn, v2, week-1, benchmark, testing]
source: "KUINN V2 Week 1 plan v1.1, sections 2.5, 2.12, 6 (M1-07), 8.6, 9"
date: 2026-12-13
repo: "mkos-pipeline, branch feat/v2-m1-07-benchmark-test-plan"
---

# M1-07 benchmark and test plan

Everything the gate asks for is written and pushed on one branch. The full plan is in the repo
under `docs/v2/`, because that is where the M1 gate checklist looks for it. This note is the map
and the decisions, so I do not have to open the repo to answer a question about it.

Related: [[v1-pipeline-reading-map]], [[v2-week1-lakshya-brief]], [[v2-week1-kanban-lakshya]].

## Where things are

| What | Path |
| --- | --- |
| The rubric an operator labels with | `docs/v2/LABELLING-RUBRIC.md` |
| Test levels, the 8 cases, the T/S wrapper contract | `docs/v2/TEST-PLAN.md` |
| How to load the registry seed, and what M1-04 must prove | `docs/v2/CHECK-DEFINITIONS.md` |
| The 34 check definitions, weights and hard gates | `docs/v2/check-registry.seed.json` |
| The message asking partner brands for listings | `docs/v2/BENCHMARK-REQUEST.md` |
| 120 listings by category and marketplace | `docs/v2/BENCHMARK-SLICES.md` |
| 20 dev listings, 7 categories, no labels yet | `evals/sets/G-health-dev.jsonl` |
| The founder's 8 cases as engine fixtures | `evals/health/founder-8.jsonl` |
| Generators, so both files are reviewable | `evals/tools/make_g_health_dev.py`, `make_health_founder8.py` |
| The test that pins all of it | `tests/test_health_dev_sets.py` |

Branch `feat/v2-m1-07-benchmark-test-plan`, head `4365a9f`, pushed. There is no `gh` on this
machine, so the PR is not opened: `https://github.com/maniacultasset/mkos-pipeline/pull/new/feat/v2-m1-07-benchmark-test-plan`.

`uv run pytest` gives 788 passed and ruff is clean. I had to run `uv sync --extra dev` first,
because this checkout did not have Pillow and the image-edit test could not import.

## Round 2, the two review corrections

**The 100-listing table now sums to 100.** The first draft said 100 in the heading and added to
104. T-shirts are 9 and 9, kurta sets 8 and 8, and every other row is unchanged, so the total is
50 Amazon, 50 Flipkart, 100. No slice falls below 5, which is the rule the whole page is built on.
`tests/test_health_dev_sets.py` now parses the tables in `BENCHMARK-SLICES.md` and fails if a
column does not add to its own total or a slice drops under 5, so this class of error cannot come
back quietly.

**T02 no longer scores cluster coverage.** The first draft scored 60 percent cluster coverage and
40 percent placement, which is K01's job, and one missing term would have cost the seller points
in both Title and Search relevance. T02 now scores the best-placed phrase in
`keyword_clusters.primary` only: presence times placement, capped at 40 when a `wrong_intent`
term appears. Phrases the title does not carry belong to K01's coverage rate and do not move T02.
The T02 and K01 pair is written into the no-double-penalty table with the reason, because both
checks do see the primary phrase and M2-03 needs the split in writing.

That correction had a consequence in the fixtures. `f8-03-multiple-defects` expected T02 to fail
on a stuffed title, which only works if T02 also polices stuffing, and stuffing is T08's finding.
The case now expects T02 pass and T08 fail, and a test asserts the pair so nobody re-adds the
overlap. The case still carries three findings and still lands At risk.

## Decisions I made, so they are argued once

**The 7 categories, from 2.12:** T-shirts, kurta sets, jeans, trousers, track pants, shorts,
skirts. Lamps stays hidden. Five of the seven are bottomwear, which is why the dev set has 3 cases
per category and 2 for skirts.

**34 checks, not 33.** T has eight, not seven. The weights still sum to 100 in every dimension,
and the test enforces that.

**469 registry rows.** The seed holds 34 definitions, not 469 rows. The loader expands each one
across its `applies` block: 33 definitions times 2 marketplaces times 7 categories, plus K06 on
Amazon only, which is 469.

**Benchmark at 120.** 62 Amazon and 58 Flipkart, every category and marketplace slice at 6 or
more. The slice rule says fewer than 5 cannot be reported, so 14 slices need at least 70 before
anything is readable. 120 leaves room to grow to 150 in T-shirts and kurta sets, the two
categories we can publish in on Amazon today.

**The dev set carries no labels and no backend results.** Labels are M4-05 work. The A01, A03,
A08 and C01 to C05 results arrive from the backend, and the stub `evaluate_listing` that would
produce them lands after this task, so those checks return no_data until then. That is the shape
of a skeleton, not a hole I forgot.

**The 8 founder cases do carry backend results**, because M2-01's job is to map them, and a
fixture without them would not test the thing it exists to test.

## What I found while doing it

The five bottomwear categories have no marketplace rule rows in the V1 seed. The seed covers
T-shirts, kurta sets and lamps only. So T07 and C03 return no_data on jeans, trousers, track
pants, shorts and skirts until M3-03 ships the packs. That is the pack dependency arriving early,
and it is worth saying out loud at the gate: the plan's "7 categories" is really 2 categories
with rules and 5 without.

T07 has no source of soft length targets at all right now. V1 holds hard limits as rule data,
not soft bands, and the brief's `LENGTH_TARGETS` does not exist. The soft bands have to come out
of the category packs.

The registry needs a field the plan does not name. Section 2.5 has only code, judge and
code+judge, but A01 and C01 are not calls we make, they are results we receive. I added
`computed_by` with pipeline, backend or marketplace, and left a note asking Ashish whether the
loader would rather read that from the evidence.

A missing description is a finding, not missing input. I gave that finding to S05, so the engine
returns fail rather than no_data and the report says what is wrong. Every other description
check goes no_data in that case, which is the difference the missing data fixture pins.

## Open, and each one needs a person

A1 covers the weights and the hard gate reading and is still unapproved. The seed is marked
`proposal` and the file says what happens if approval changes a number: one row, a new
`checks_version`, no deploy, no rewritten history.

The benchmark request is written and ready, but it is not sent. There is no recipient list and no
mail client on this machine, and the partners are the founder's and Ashish's contacts. The
message, the format and the five-day timeline are all in `BENCHMARK-REQUEST.md`.

The PR is 3972 lines, well over the 400-line rule. About 2450 of those are generated JSON and
1080 are the case generator. The reviewable surface is the six docs, the seed and the test, so I
would review by file rather than by diff. If Ashish would rather split it, the docs are one PR
and the data plus test are another.

Ashish reviews the rubric, the test plan, the seed and the slice plan. That is the review the
gate names.

## What starts next

M2-03 needs the engine core and contract 3.0.0 before a wrapper can be written. The test plan
lists the seven T/S checks with a proposed formula and a test name each, so M2-03 opens at a test
list instead of a blank file. If a formula there is wrong, the argument is about the formula, not
about what to build.
