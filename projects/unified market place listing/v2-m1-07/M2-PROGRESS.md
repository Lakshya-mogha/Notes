# M2 progress

## Task 1 — M2-07 category packs

### What I built

- `src/mkos_pipeline/health/knowledge/models.py`: the pack structure as frozen pydantic models that
  refuse unknown keys. `CategoryPack` holds a `version`, `Identity` (category id, per-marketplace
  product types, vocabulary), the attribute rules, `TitleTargets`, `DescriptionTargets`,
  `KeywordClusters` and `Benefit`s. Validators enforce the rules a check later depends on: a
  mandatory attribute must carry allowed values, a target's max cannot sit below its min, a
  provisional target must say what would replace it, and an attribute name cannot repeat.
- `knowledge/loader.py` plus `knowledge/registry.py`: `load_pack(category, version=None)` returns a
  validated, cached `CategoryPack`, latest version by default, and raises `UnknownCategory` or
  `UnknownPackVersion` rather than guessing. The registry lists the seven pack modules explicitly,
  because the engine is pure and cannot scan a directory. A released pack is a version keyed in the
  registry, and the models are frozen, so a change is a new version, never an edit in place.
- `knowledge/{tshirts,ethnic_wear_kurta_sets,jeans,trousers,track_pants,shorts,skirts}.py`: the
  seven packs. Lamps is out of scope and has no pack, though a V1 template exists for it.
- `evals/tools/make_category_packs.py`: the generator. It fills the mechanical parts from the V1
  platform templates and the tshirt title band from the market scan, and leaves the judgement parts
  provisional for a human. Rerunning it is a no-op against the committed packs.
- `tests/test_category_packs.py`: 57 tests. Every pack loads and is typed; the categories are the
  seven in scope; unknown keys are rejected; every title and description target is present; every
  mandatory attribute has allowed values; the tshirt title band is read back from the scan file and
  asserted to match; the other six title bands and all description bands are provisional with a
  note; packs are immutable and load deterministically. The model validators have their own tests.

### Decisions I had to make

- **Packs are Python, not JSON.** `tests/test_health_purity.py` forbids `open` and non-stdlib
  imports anywhere under `health/`, and the knowledge package sits there. So a pack is a module the
  loader imports, and the loader does no file I/O.
- **No marketplace name reaches a specific marketplace by literal.** The purity test greps every
  file under `health/` for the `Marketplace` enum values, and `Marketplace.AMAZON` would match
  `amazon`. A pack reaches a specific marketplace only through `ADAPTER_MARKETPLACES`: each module
  binds `_A, _B = ADAPTER_MARKETPLACES` and keys per-marketplace data by those. This relies on the
  contract's declared adapter order (first entry is the keyword-dense marketplace the scan found,
  second is the category-vocabulary one). The tshirt scan test pins that order: it reads the raw
  scan, which does name marketplaces, and asserts `by_marketplace[Marketplace("amazon")]` carries
  amazon's word range, so a reordering of the enum would fail the test rather than pass silently.
- **tshirt title band is the observed range, not a tighter band around the median.** The scan
  records a median and a range but no quartiles, so the only non-invented soft band is the observed
  min and max per marketplace (amazon 9 to 29, flipkart 8 to 14). This under-penalises rather than
  invents, which the brief prefers. A tighter band needs the quartiles the scan does not hold.
- **The V1 templates were reachable, so the mechanical parts are grounded, not TODO.** The brief
  allowed for them being unreachable. They were found at the pinned commit (the same commit
  `mkos-schemas` pins), so the identity, the mandatory/recommended split, the allowed values and the
  per-marketplace field names all come from that file. The generator refuses to invent them if the
  file is absent and says so instead.

### Where the plan and the data disagreed

- The brief says to "set per-marketplace targets" for tshirts and cite the file in a comment. A pack
  is generated data, so the citation lives in the module docstring and the default target's `note`,
  not an inline comment on the literal. The grounding itself is in the generator, which reads the
  scan, so the number is reproducible rather than copied by hand.
- The brief lists description targets as a structural field, but the market scan recorded titles
  only. Every description band is therefore provisional with a note, including the tshirt one. Only
  the tshirt title band is grounded.

### What I deliberately left out

- **Benefits are empty in every pack.** The `Benefit` model (fact to permitted wording to permitted
  benefit) exists and is tested, but the per-category benefit lists are judgement content with no
  grounded source yet, so I left them empty rather than invent claims. They are a human's to fill.
- **Keyword clusters are provisional**, seeded from the category name only. Search-grounded clusters
  are the keyword task's (M3-01).
- **Only mandatory and recommended attributes are carried**, not the full optional set from V1, and
  the V1 `value_map` (synonym to canonical) is not carried. A04's remapping in Task 3 may want it; if
  so, that is a new pack version, not an edit to these.
- Tasks 2 and 3 were not started, as instructed.

### Verification

`uv run pytest -q` passes (1337 tests, 57 new). `uv run ruff check .` is clean. Not committed.

## Task 2 — M2-03 title and description code checks

### What I built

- `src/mkos_pipeline/health/checks/content_rules.py`: the claim logic T06 and S07 share, since
  both compare the copy against the facts. It exposes tokenising and slug helpers, a `product_view`
  that treats `listing.attributes` as the facts, an `unbacked_claims` scan over the claim lexicon
  and fibre composition, and `accuracy_outcome`, which builds the hard-gate outcome.
- `checks/title.py`: `t02`, `t06`, `t07`, `t08`. T02 scores the best-placed primary phrase
  (presence times placement, wrong-intent cap guarded for a future cluster source). T06 is the
  title accuracy gate. T07 reads the soft word band from the category pack. T08 penalises repeated
  4-grams and repeated words.
- `checks/description.py`: `s05`, `s06`, `s07`. S05 scores paragraph shape and sentence length and
  owns the missing-description finding. S06 penalises over-used terms and stuffed runs of cluster
  words. S07 is the description accuracy gate.
- `checks/code_checks.py` and the `registry.py` `_compose()` merge: the seven code parts land next
  to the twelve judges, and T02/T08/S05 (code + judge) keep both parts rather than overwriting.
- `tests/test_health_code_checks.py`: 50 tests. Pass, fail and no_data per check (plus warn where a
  check can reach it), the deduction case, the status-threshold boundaries, and a three-run
  determinism assertion over all 20 G-health-dev listings. Test names follow the TEST-PLAN so its
  "Done when" is checkable, inside the single per-task file the brief names.

### Decisions I had to make

- **`listing.attributes` are the facts.** The V2 health contract (`HealthListing`) carries no
  `facts` field, unlike the G-health-dev fixture rows. The attributes are the only structured truth
  the engine holds, so they are the claim-backing source, and an empty `attributes` is the "facts
  empty" no_data case for T06 and S07.
- **T06 and S07 hard-fail on any unbacked claim.** The seed makes both hard gates whose condition is
  "fail on an unbacked or restricted claim", and the engine only gates on a code `fail`. So the
  "100 minus 40 per claim" formula collapses: one claim already has to fail, so the field scores 0
  whenever a claim is present. That leaves `warn` unreachable for these two by design, which is why
  their tables are pass / fail / no_data plus the contradiction case, not a four-way table.
- **T06/S07 score the lexicon and composition only, not the full `unbacked_claims` surface.** The
  set, brand, care, craft and unstated-attribute parts of `claims.unbacked_claims` lean on the
  seller's own title and identity, which the health input does not carry, so they would invent
  findings. The lexicon (`product.CLAIM_TERM_GROUPS`) and fibre composition are exactly what the
  seed names and what the G-health-dev cases exercise, so I scoped to those and documented it.
- **Contradictions are evidence only.** `fact_contradiction` is A05's (the seed delegates it), so
  T06/S07 show it with `penalised` false and never take a point for it. The no-double-penalty rule
  then holds even though A05 is unbuilt (Task 3): nobody double-counts, and the conservative result
  is an under-score, never an invented finding.
- **T07 counts words, never characters, and never reads the hard limit.** The soft band is the
  pack's word range; the hard length limit is C03's (a backend result). So a title inside the word
  band passes however long its characters run, which is the `does_not_score_a_hard_length_break`
  case and the duplicate-defect contract (T07 stays pass while C03 fails). The `rule_violation`
  delegation to C03 is the seed's declaration, so T07's code does not read backend findings.
- **Clusters come from `inferred_clusters`.** T02 and S06 need keyword clusters; the request has no
  cluster field, so they use the same deterministic `inferred_clusters` the judges use. Its
  `wrong_intent` list is empty today (a judge finding), so T02's wrong-intent cap is written but
  does not fire until a cluster source supplies those terms.

### Ambiguities I read conservatively (noted in comments)

- **T07 fall-off**: "linear to 50 at 20% outside, 0 beyond" reads as `100 - 250 * ratio` where
  ratio is the distance outside over the band edge; it hits 50 at 20% and 0 at 40%, then floors.
- **S05 paragraph bands**: the plan names 2-4 (100), one block (50) and more than six (70); I read
  five or six as the same "too many" (70) rather than guess a 100 for them.

### Where the plan and the code disagreed

- The TEST-PLAN names the per-check tests in two files (`test_health_checks_title.py`,
  `test_health_checks_description.py`), but the brief's Testing section names one file per task
  (`tests/test_health_code_checks.py`). I followed the brief's filename and kept the plan's test
  names inside it, so both the brief and the plan's "Done when" are satisfied.
- The plan's "100 minus 40 for each unbacked claim, floor 0" formula coexists with "a claim in the
  title is the hard gate". The two cannot both decide the score, and the seed's gate_condition wins,
  so the formula never produces an intermediate score (see the hard-fail decision above).

### What I deliberately left out

- **T03 and S02 stay unregistered**, so they return no_data, as the plan says they must until M3-03.
- **The judge parts of T02, T08 and S05 are untouched** (Krishna's). I only added the code parts and
  merged them; the determinism test registers the code parts alone so it makes no model call.
- **A05's contradiction scoring is not here** (Task 3). T06/S07 only surface contradictions as
  evidence. The cross-field pattern contradiction in ghd-020 (description floral vs attribute solid)
  is A05's and is not detected by the fact-based contradiction scan, so it is left for Task 3.

### Verification

`uv run pytest -q` passes (1387 tests, 50 new; `test_health_purity.py` stays green and needed no new
rule). `uv run ruff check .` is clean. The G-health-dev listings score end to end and identically
over three runs. Not committed.

## Task 3 — M2-04 attribute code checks

### What I built

- `src/mkos_pipeline/health/checks/attribute_checks.py`: `a02`, `a04`, `a05`, `a06`, `a07`. Each is
  a pure `CodeFn`. They read the claim and contradiction logic T06/S07 already share, through
  `mkos_pipeline.checks.claims` and `content_rules` (`product_view`, `slug`, `tokens`,
  `CONTENT_SOURCE`, `NO_FACTS`), never a copy of it.
  - A02 (recommended attributes): the share of the pack's recommended attributes present in the
    listing; a missing one is `recommended_attribute_missing`. no_data with no category or no pack.
  - A04 (`invented_attribute_value`): a value the copy states that the facts are silent on
    (`claims.unstated_attributes`). no_data when the facts (attributes) are empty.
  - A05 code part (`fact_contradiction`): a value the copy states that disagrees with a fact
    (`claims.fact_contradictions`: fabric, colour and set-contents). A05 owns the finding and
    penalises it; T06/S07 keep showing it unpenalised. no_data when the facts are empty.
  - A06 (`wrong_product_type`, hard gate): the copy names a product type that belongs to a
    different category's pack and not this one's. no_data with no pack or no product-type signal.
  - A07 (`variant_family_invalid`): a size or colour value set in the attributes that is empty or
    has duplicates. no_data when no variant axis is present.
- `checks/code_checks.py`: A02, A04, A05, A06, A07 added to `CODE_CHECKS`. A05 is code + judge, so
  `registry._compose()` merges it with the existing A05 judge (Krishna's) rather than overwriting.
- `tests/health_support.py`: the decision D1 converter. `listing_from_facts` builds the
  `HealthListing` fields with `attributes` taken from the case's `facts` block and the copy left as
  published; `fixture_request` wraps it into a `kuinn_draft` `EvaluateRequest`. The fixtures are not
  edited and `mkos_schemas.health` gains no field.
- `tests/test_health_attribute_checks.py`: 43 tests. Pass, warn, fail and no_data per check (A06 is
  pass / fail / no_data, see below), the status boundaries, the deduction case, the A05-owns /
  S07-shows no-double-penalty case, and a three-run determinism assertion over all 20 G-health-dev
  listings routed through the D1 converter, asserting dimension A is present each run.

### Decisions I had to make

- **Decision D1: facts are the attributes.** `HealthListing` carries no `facts` field, so the
  converter puts the seller's verified `facts` into `listing.attributes`. The copy stays published.
  The split that falls out is clean: A04 fires only where the facts are silent on a group
  (`unstated_attributes` only runs a group when no fact names it), A05 fires only where a fact
  exists and the copy disagrees (`fact_contradictions`). The two never fall on the same group, so
  there is no double penalty between them, and neither collides with T06/S07's lexicon and
  composition findings (different finding-key prefixes).
- **A05 owns `fact_contradiction`; T06/S07 only show it.** A05 keys each contradiction group
  `fact_contradiction:<group>` and penalises it; T06/S07 emit the bare `fact_contradiction` with
  `penalised` false and no deduction (Task 2). Because only A05 penalises, the owner-check dedupe
  has nothing to resolve and the report carries the finding penalised exactly once (asserted).
- **A05 code part is the fact-anchored contradiction only.** A05 is code + judge. The deterministic
  code part does `fact_contradictions` (copy vs facts). The subtler title-vs-description
  contradiction with no fact to anchor it (`cross_field_contradiction`) is the judge's, not the
  code part's; scoring it in code would need a guess, which the brief forbids.
- **A06 reads a product-type signal, not free prose.** A06 gathers this category's product-type
  tokens and vocabulary from its pack, and every other category's from `all_packs()`. If the
  product type or title names this category's terms it passes; if it names another category's terms
  and not this one's, it hard-fails `wrong_product_type`; otherwise it is no_data. This uses only
  grounded pack data and never a product noun written into the engine.
- **One deduction constant, grounded in the seed.** A04, A05 and A07 are not hard gates, so a wrong,
  invented or contradicted value scores to the seed's `rule_score_map`: a warning (50) for one, an
  error (0) for two. The number is the seed's, documented at the top of the module, not invented.
  A02 scores by coverage share, so it needs no constant.
- **Decision D2 is left as-is, as a review question.** The packs key per-marketplace data
  positionally with `_A, _B = ADAPTER_MARKETPLACES`, so a reordering of the enum would silently
  swap targets. A06 reads those same per-marketplace product types. **Review question for the pack
  owner:** should the packs key marketplace data by an explicit, named mapping before more checks
  (A06 here, C03/T07 later) come to depend on the positional order? Not redesigned in this pass.

### Where the plan and the data disagreed

- **The category-mismatch fixtures do not gate through A06 yet.** `ghd-006` and `f8-06` describe a
  kurti dress listed as a kurta set. A06 can only gate on a grounded product-type term; the kurta
  pack names "kurta set" and "kurta", the copy says "kurti dress", and no other pack names "dress",
  so there is no term to match and A06 returns no_data. It is honest, not a gate miss: the signal to
  catch it is not in the pack data this milestone has. `founder-8` carries no `product_type` and a
  null `pack_version`, so A06 is no_data on all eight cases, consistent with the TEST-PLAN no_data
  family ("needs the category pack").
- **`ghd-020` surfaces as A04, not A05.** The fixture note calls the floral-vs-solid pattern a
  cross-field contradiction, but `claims` routes a pattern the facts do not back through
  `unstated_attributes` (there is no pattern branch in `fact_contradictions`), so A04 owns it as an
  invented pattern value. Reusing the claim logic rather than inventing a pattern-contradiction
  branch is the brief's rule, so I let the owner follow the logic and noted it here.

### What I deliberately left out

- **A01, A03 and A08 get no registry entry.** They are backend results, echoed as sent.
- **The A05 judge part is untouched** (Krishna's); I added and merged the code part only. The
  determinism run registers the code part alone, so it makes no model call.
- **The set / brand / care / craft claim groups** (`claims._specific_groups`) are not scored by any
  Task 3 check. They are unbacked-claim content that Task 2 scoped out of T06/S07 and the brief does
  not assign to an attribute check, so scoring them would invent a finding owner.
- **Fibre composition stays with T06/S07.** A composition the facts do not back is already their
  `unbacked_claim`; A05 does not re-flag it, so it is never penalised twice.
- **A02 matches attribute names directly** (casefolded), not through a synonym map. The V1
  `value_map` is not carried in the packs (Task 1 note), and the recommended attribute names match
  the fact keys for the seven categories; a synonym map would be a new pack version, not an edit.

### Verification

`uv run pytest -q` passes (1430 tests, 43 new; `test_health_purity.py` stays green and needed no new
rule). `uv run ruff check .` is clean. Dimension A scores on the G-health-dev listings and is
identical over three runs. Not committed.
