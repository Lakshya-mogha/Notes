# Check definitions seed for the registry

`docs/v2/check-registry.seed.json` is the seed content for M1-04. It holds the 34 check
definitions, the four dimension weights, the compliance weights, the status thresholds and the
hard gate reading, so the registry starts with the values from section 2.5 instead of placeholder
weights.

The loader reads this file, expands each definition across the marketplaces and categories its
`applies` block allows, and writes the rows for `checks_version` 1.

## Where the content comes from

- Section 2.5 holds the check ids, names, weights, types, owners and V1 sources.
- Section 2.4 holds the status thresholds, the rule score map, the bands, the code plus judge
  rule, the hard gate reading and the stale data rule.
- Section 2.7 holds the columns the table needs: id, dimension, weight, type, required inputs,
  severity rule, hard gate flag, owner check, evidence required, remediation route, applicability,
  effective_from and checks_version.

Nothing here is invented except two fields the plan implies but does not name: `computed_by` and
`owns`. They exist so the loader and the dedupe logic have something to read.

## Fields

| Field | Meaning |
| --- | --- |
| `id` | The check id from 2.5. Stable, never reused. |
| `dimension` | T, S, A, K or C. C is the compliance group, scored apart. |
| `name` | The check's name from 2.5, unchanged. |
| `weight` | Within its dimension. Each dimension sums to 100. |
| `type` | `code`, `judge`, or `code+judge`. Only the five checks 2.4 names are `code+judge`. |
| `computed_by` | `pipeline`, `backend` or `marketplace`. A backend check arrives as a result, not as a call. |
| `owner` | Who writes it. For a `code+judge` check, `judge_owner` names the judge's owner. |
| `hard_gate` | True for the seven check ids section 2.4 names. |
| `gate_condition` | The condition that fires the gate. A gate needs a fail, not a low score. |
| `inputs` | What the check reads. A missing input is the no_data reason, so this doubles as the coverage explanation. |
| `evidence` | The fields every result must carry. Evidence also carries `source_type` and `fetched_at`. |
| `fix` | The field the fix targets and the route that produces it. Routes match the five root causes in 2.6. |
| `applies` | Marketplaces and categories. `*` means all. K06 is `["amazon"]` and nothing else. |
| `owns` | Finding classes this check takes the penalty for. |
| `delegates` | Finding classes owned by another check, with that check's id. |
| `v1_source` | What to reuse, or that there is nothing to reuse. Several entries correct the plan, because the V1 file it names does not exist. |

## Weights

| Dimension | Weight in Content Quality |
| --- | --- |
| T, Title | 20 |
| S, Description | 20 |
| A, Attributes and catalog | 20 |
| K, Search relevance | 40 |

Inside each dimension the checks sum to 100. T: T01 15, T02 20, T03 15, T04 15, T05 10, T06 10,
T07 10, T08 5. S: S01 15, S02 20, S03 15, S04 15, S05 15, S06 10, S07 10. A: A01 25, A02 10,
A03 15, A04 15, A05 10, A06 15, A07 5, A08 5. K: K01 30, K02 20, K03 15, K04 15, K05 10, K06 10.
C: C01 30, C02 25, C03 20, C04 10, C05 15, inside its own score.

`tests/test_health_dev_sets.py` asserts every one of those sums, so a typo in the seed fails CI
before it reaches the database.

## Applicability, and how many rows

Two marketplaces in Week 1, seven categories, 34 definitions. A definition that applies to both
marketplaces in all seven categories gives 14 rows. K06 applies to Amazon only, so it gives 7.

That is 33 definitions at 14 rows plus K06 at 7, which is 469 rows for `checks_version` 1. The
loader should derive the count rather than trust this paragraph, and a test should assert it.

## Hard gates

| Check | Fires when |
| --- | --- |
| C01 | the listing is suppressed, blocked or inactive |
| C02 | an open marketplace error or rejection is classed as blocking |
| C03 | a blocking rule is broken |
| A01 | a required attribute has no value |
| T06 | the title carries an unbacked or restricted claim |
| S07 | the description carries an unbacked or restricted claim |
| A06 | the listing sells a different product type than its category |

The reading from 2.4, which the engine implements and the tests pin:

1. Only a code result or marketplace-observed data can fire a gate. A judge alone never does.
2. no_data and stale data never fire a gate. They show as unknown and lower confidence.
3. A gate sets the status to Critical and puts the issue first. It takes nothing extra off the
   score, because the failing check already scored low.
4. A suspected policy issue that is not confirmed is a High issue, not a gate.
5. On a draft, any gate keeps the draft out of "ready" until it is fixed or the seller answers.

## Owner checks and dedupe

Each finding has one owner. Four moves are encoded in the seed:

| Finding | Owner | The check that shows it as evidence only |
| --- | --- | --- |
| a rule break | C03 | T07, S05 |
| a title claim | T06 | S07, A05 |
| a description claim | S07 | T06, A05 |
| a contradiction between fields | A05 | T06, S07 |
| a value the marketplace does not allow | A03 | A04 |

The dedupe key is the finding id plus the field path, so the same problem seen twice by the same
check at the same field is one issue, while a genuinely second gap at another field is its own
issue and shares a root cause and a fix in the diagnosis step.

## A1, and what happens if approval is late

The file is marked `status: proposal`. A1 covers the dimension weights and the hard gate reading
and it was due on 9 Dec, the day M1-04 seeds.

If approval lands after the seed, nothing is rewritten. The values are rows. A change is a new
`checks_version` with one changed row, which is the path section 2.5 describes. If approval
changes a weight, the old reports keep explaining themselves because every report records the
`checks_version` it ran under.

## What M1-04 has to prove

- `python -m app.cli checks load` runs twice on the same file without duplicating a row.
- A weight change loads as `checks_version` 2 without a deploy.
- Every row has an owner, an applicability and at least one required input.
- The engine can tell a backend check from a pipeline check, so A01 and C01 are never called.

## What is not in this file

Judge prompts and their output schemas belong to M1-06. Category packs, including the soft length
targets T07 reads, belong to M2-07 and M3-03. The launch and support levels belong to M1-05 and
A3. Marketplace rule rows stay in the backend's `rules.seed.json`, and this file only points at
them through `inputs`.

## Two things to confirm when reviewing

The `type` values stay inside the plan's vocabulary, `code`, `judge` and `code+judge`, and
`computed_by` carries the pipeline, backend or marketplace distinction. If the loader would rather
read that from the evidence's `source_type` per result, drop the field and say so; the distinction
still has to exist somewhere.

C03 is seeded as `computed_by: backend` because the rules engine lives in the backend, and it
owns rule findings for every content check. If the loader expects C03 in the marketplace group
instead, that is a one-field change.
