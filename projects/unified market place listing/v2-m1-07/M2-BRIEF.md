# M2 brief: code checks and category packs

You are implementing three tasks from the KUINN V2 Week 1 plan, in the `mkos-pipeline` repo at
`/home/laksh/work/mkos-m2`, branch `feat/v2-m2-checks`. Read this file completely before you start.

The plan document is not in the repo. Everything you need is in `docs/v2/`, which is the written
outcome of the planning task that precedes this one:

- `docs/v2/TEST-PLAN.md` — the test levels, and **the formula for every check you are writing**.
- `docs/v2/check-registry.seed.json` — all 34 check definitions with weights, inputs, owners,
  `owns`/`delegates` and applicability. This is the source of truth for what a check reads and
  which finding classes it owns.
- `docs/v2/CHECK-DEFINITIONS.md` — how to read the seed, the hard gate reading, the dedupe rules.
- `docs/v2/market-patterns/README.md` — a real scan of top-ranked listings on Amazon and Flipkart.

## The engine you are plugging into

Read these before writing anything, in this order:

1. `src/mkos_pipeline/health/types.py` — `CheckOutcome`, `CheckSpec`, `CodeFn`, `FindingRef`. The
   module docstring explains the contract. Follow it exactly.
2. `src/mkos_pipeline/health/registry.py` — the composition point. Its docstring lists who builds
   which check. Your entries go here with `CheckSpec(code=...)`. A check with both parts gets
   `CheckSpec(code=..., judge=...)`; the judge is already registered by `JUDGES`, so merge, do not
   overwrite.
3. `src/mkos_pipeline/health/checks/list_judge.py` and `judges.py` — the pattern the judges
   follow. Match their style, their evidence handling and their docstrings.
4. `src/mkos_pipeline/health/scoring.py` and `config.py` — how an outcome becomes a `CheckResult`,
   and the check names the config already carries.
5. The schemas package: `python -c "import mkos_schemas.health as h; print(h.__file__)"` then read
   `CheckDef`, `EvaluateRequest`, `EvidenceItem`, `MAX_EVIDENCE_ITEMS`, `MAX_EVIDENCE_TEXT`,
   `HealthListing`. Field names matter; do not guess them.

## Ground rules

- **Pure and synchronous.** A `code` check reads only `EvaluateRequest` and `CheckDef`. No I/O, no
  network, no clock reads beyond what the request carries, no randomness.
- **No marketplace names.** Not in `mkos_pipeline/health/`, in any file, not even in a comment or a
  docstring. `tests/test_health_purity.py` enforces it. Marketplace-specific behaviour must come
  from `EvaluateRequest` or from the category pack, never from `if marketplace == ...`.
- **Never invent a threshold.** Every number a check uses is either in `CheckDef`, in the category
  pack, or is a documented constant at the top of the module with a one-line reason.
- **no_data over a guess.** If an input is missing, return `kind="no_data"` with a plain-words
  `reason`. If a check does not apply, return `kind="not_applicable"`. Never score a check you
  could not evaluate.
- **Deductions, not just scores.** Where a finding belongs to another check (`owns`/`delegates` in
  the seed), report it with its `finding_key` and put the points in `deductions`, keyed by
  `(finding_key, field_path)`. The engine gives those points back. This is the no-double-penalty
  rule; getting it wrong double-counts a seller's problem.
- **Evidence carries provenance.** Every `EvidenceItem` needs the field path, the quote or value,
  and the source type the schema expects.
- Style: ruff, line length 120, py313, full type hints, docstrings that say *why* the rule exists,
  not what the code does line by line. No em dashes in prose.
- **Do not commit. Do not push. Do not create branches. Do not touch files outside your task.**

## Task 1 — M2-07 Category packs

Deliverable: the one pack structure every category uses, a generator that fills the mechanical
parts, and the seven packs, in `src/mkos_pipeline/health/knowledge/`.

- Structure, one file per category, versioned. Fields: identity (category id, product types, the
  vocabulary the listing must use), attributes (mandatory, recommended, valid values, marketplace
  mappings), title targets (min and max words), description targets (min and max words, minimum
  bullets, maximum words per bullet), keyword clusters (primary and secondary, each a list of
  phrases), benefits (fact to permitted wording to permitted benefit), and `version`.
- A loader that validates the packs (unknown keys rejected, targets present, every mandatory
  attribute also has a valid-values rule) and returns a typed object. A released pack never
  changes in place; a change is a new version.
- A generator script under `evals/tools/` that fills the mechanical parts from the V1 category
  template data where it exists, so a human only writes the judgement parts. V1 templates live in
  the backend repo, not here, so if they are unreachable, say so in the docstring and generate
  from the pack schema with the mechanical parts left as explicit TODOs rather than invented.
- The seven categories: tshirts, ethnic_wear_kurta_sets, jeans, trousers, track_pants, shorts,
  skirts. Lamps is deliberately out of scope.
- Title targets must be grounded, not invented. For tshirts, use the scan in
  `docs/v2/market-patterns/`: Amazon top results have a median of 25.5 title words (range 9 to 29),
  Flipkart's have a median of 8 (range 8 to 14). Set per-marketplace targets from that evidence and
  cite the file in a comment. For the other six categories there is no scan, so set provisional
  targets, mark them `provisional: true`, and say what would replace them.
- Done when: the structure and loader are merged-quality, seven packs exist and load, a test
  asserts every pack validates, every target is present, every mandatory attribute has allowed
  values, and the tshirt targets match the scan.

## Task 2 — M2-03 Title and description code checks

Seven checks: T02 code part, T06, T07, T08 code part, S05 code part, S06, S07.

Implement each to the formula in `docs/v2/TEST-PLAN.md` for that check id, and to the `inputs`,
`owns` and `delegates` the seed gives it. Where the plan's formula is ambiguous, write down the
reading you chose in a comment above the function and be conservative (a check that under-scores
is better than one that invents a finding).

Constraints specific to this task:

- T02 scores the best-placed phrase in the primary cluster only, presence times placement, capped
  when a wrong-intent term appears. It does not score cluster coverage; that is K01.
- T07 scores soft length targets from the category pack only, and links to C03 for hard rule
  breaks. It must never report a hard limit as its own finding.
- T06 owns title claims. S07 owns description claims. A05 owns cross-field contradictions. Each
  may show the others' findings as evidence for free, with the deduction key set correctly.
- T03 and S02 are not yours. Leave them unregistered so they return no_data.
- If the category pack has no entry for a listing's category, T07 and S02-dependent behaviour
  returns no_data with a reason, not a guessed score.

Done when: all seven are registered, each has pass, warn, fail and no_data tests, the checks score
G-health-dev end to end, and scores are identical across three runs.

## Task 3 — M2-04 Attribute code checks

Five checks: A02, A04, A06, A07, and the code part of A05.

- A01, A03 and A08 are backend results. They never get a registry entry.
- A06 is a hard gate: it fires when the listing's product type contradicts its category.
- A05's code part covers cross-field contradictions between title, description and attributes, and
  A05 owns that finding class for everyone else.
- Attribute coverage for T03 and S02 comes from the pack; A02 is the check you write here.

Done when: all five are registered, with pass, warn, fail and no_data tests, and dimension A scores
on G-health-dev.

## Testing

- One test file per task, named for it: `tests/test_health_code_checks.py`,
  `tests/test_health_attribute_checks.py`, `tests/test_category_packs.py`.
- Every check gets a table of cases: pass, warn, fail, and no_data, plus the deduction case where
  another check owns the finding.
- Determinism: run the same request three times, assert identical scores.
- Purity: `tests/test_health_purity.py` must stay green. If it needs a new rule to cover the
  knowledge package, add it.
- Run `uv run pytest -q` and `uv run ruff check .` before you finish. Both must be clean.

## Decision D1 — facts, attributes and the contract

`HealthListing` has no `facts` field. This is not a mistake to fix by changing the contract. The
seller's verified facts ARE the attribute truth, and a listing's own `attributes` are what it
currently claims. So:

- A harness converter builds `HealthListing.attributes` from a fixture's `facts` block. The listing
  copy (title, bullets, description) stays what was published.
- A value in the copy that contradicts the fact set is a finding. A claim with no matching fact is
  a finding. That is what T06, S07, A04 and A05 code against.
- Do not add a field to `mkos_schemas.health`. Do not edit the fixtures. Put the converter in
  `tests/health_support.py` or a new helper next to it, and use it everywhere a check is scored
  against `evals/sets/G-health-dev.jsonl` or `evals/health/founder-8.jsonl`.

## Decision D2 — pack keying, known and deliberate

The packs key marketplace data with `_A, _B = ADAPTER_MARKETPLACES` to satisfy the no-marketplace-
names purity rule. That is positional, so a reordering of the enum would silently swap targets.
Leave it as it is for now and write it into the progress note as a review question; do not redesign
the packs in this pass.

## When you finish a task

Write a short section in `M2-PROGRESS.md`: what you built, the decisions you had to make, anything
in the plan that contradicted the code, and what you deliberately left out. Do not commit.
