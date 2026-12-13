---
tags: [kuinn, v2, week-1, reading]
source: "KUINN V2 Week 1 plan v1.1, module M1, task Day 1 reading"
snapshot: 2026-12-07
repos: "mkos-pipeline 0.7.2 @ 2d8bb2e; ai-marketplace-os @ 6f6377b (vendored by the pipeline as mkos-schemas)"
---

# V1 pipeline reading map

I read the pipeline files the M2-03/M2-04 brief names, plus their tests, evals and calibration. This note is the recall sheet: per V2 check, what V1 already gives me, the symbol I import, and what I have to write.

The headline is not what the plan assumes. Four of the nine things the brief says I wrap do not exist in the code I can reach.

- `checks/copy.py` does not exist. Neither `checks/` nor the repo history has it. `checks/` holds `claims.py` and `__init__.py` only.
- `nodes/scope.py` does not exist. The nearest thing is `llm/records.py` `RunScope`, a five-field dataclass of ids used to stamp `agent_runs` in calls outside a listing run.
- `LENGTH_TARGETS` does not exist as a constant. Length limits are data: `max_length` / `min_length` / `max_items` rows in the marketplace `RuleSet`, read through `product.max_length_for()` and friends.
- `G-voice` does not exist as a gate. The eval sets are G-gen, G-gen-legacy, G-claims, G-classify, G-columns, G-photo, G-photoqa, G-size. Brand voice enters the pipeline as retrieved prompt context, and nothing scores it.

So the plan's sentence "T02 comes from copy.py main keyword in title, T07 from LENGTH_TARGETS, T08 from stuffing issues, S05 from description issues, S06 from keyword density" describes checks that were never built in V1. There is no title check, no description check, no keyword density check and no repetition check in the pipeline. What V1 has is four primitives I can stand on: the claim lexicon, the fact-backed attribute filter, the rules engine, and the category template. Everything in Title, Description and Search relevance, except the claim checks, is new code.

Two possibilities, and I need Yash to answer which. Either the V1 he knows lives in a repo I have not been given, in which case half this note is the wrong map. Or the plan over-credits V1, in which case M2-03 is bigger than estimated.

## Where the code actually lives

| Concern | Repo and path |
| --- | --- |
| Claim lexicon and contradictions | `mkos-pipeline/src/mkos_pipeline/checks/claims.py` |
| Claim removal and reporting | `mkos-pipeline/src/mkos_pipeline/nodes/quality.py` |
| Second-pass model claim check | `mkos-pipeline/src/mkos_pipeline/nodes/claim_model.py` |
| Fact-backed attribute filter | `mkos-pipeline/src/mkos_pipeline/nodes/fact_backed.py` |
| Claim vocabulary and rule helpers | `mkos-pipeline/src/mkos_pipeline/product.py` |
| Model call plumbing | `mkos-pipeline/src/mkos_pipeline/llm/client.py` |
| Prompt registry | `mkos-pipeline/src/mkos_pipeline/prompts/registry.py` |
| Eval sets, gate, metrics | `mkos-pipeline/evals/`, `src/mkos_pipeline/evals/` |
| Classifier calibration | `mkos-pipeline/src/mkos_pipeline/calibration/classify/` |
| Rules engine, template checks, length rules | `ai-marketplace-os/apps/api/app/services/rules_engine/` |
| Rule seed with the actual limits | `ai-marketplace-os/packages/schemas/fixtures/rules.seed.json` |
| PTD fetch and schema | `ai-marketplace-os/apps/api/app/adapters/amazon/definitions.py` |
| Variant families | `ai-marketplace-os/docs/adr/0007-apparel-variant-families.md` |

## The four primitives

### checks/claims.py, 635 lines

A deterministic lexicon matcher over the seller's facts. It returns claim group names, never a score.

Entry points: `claim_groups(text)` line 88, `claim_backed(group, product)` line 116, `unbacked_claims(text, product)` line 159, `composition_assertions(text)` line 240, `fact_contradictions(text, product)` line 610.

What it does in one line: NFKC, casefold, strip accents, fold Cyrillic and Greek lookalikes to Latin, drop format characters or read them as a space, join letters spelled out one by one, then match the vocabulary in `product.CLAIM_TERM_GROUPS`.

The vocabulary is data, not regexes scattered in the file. `product.py` line 27 defines 20 groups: organic, gots, oeko-tex, certified, silk-mark, bis-isi, water-resistant, anti-bacterial, anti-odour, uv-protection, hypoallergenic, handmade, handloom, eco-friendly, 100% pure, pure silk, chemical-free, vegan, fair-trade, medical. Line 82 maps each group to the attribute keys that may back it. A trailing `*` on a form matches any suffix, and spaces or hyphens in a form match any run of separators, so "anti-bacterial" also hits "antibacterial".

Backing rules worth remembering, because T06 and S07 will inherit them:

- Only the group's own fact keys count. Free text such as the title or wash care cannot vouch for a claim.
- Placeholder values never back anything: `CLAIM_PLACEHOLDER_VALUES` at line 103 is the usual list, none, null, na, n/a, nil, not applicable.
- A negated match does not back a claim. "Not water resistant" and "non-organic" fail the test.
- Seller names are masked before matching, so a brand called "Shree Ganesh Handloom Emporium" is not a handloom claim.
- Unconfirmed AI values are dropped before the checks see the product, through `claim_facts()` in `product.py` line 146. A photo read never backs a claim.

The only numeric thresholds in this whole file are composition ones: `_HUNDRED = 100` and `_MAJORITY = 50`. "Pure", "all", "only", "entirely" mean 100 percent. "cotton-rich" means at least 50 percent. A stated percentage must equal the composition fact exactly. Percentages accept one to three digits and up to two decimals.

Three generated groups sit alongside the lexicon: `FABRIC_CONTRADICTION`, `COLOUR_CONTRADICTION`, `SET_CONTRADICTION`. Colour comparison uses 12 colour families, so navy and indigo both read as blue, and multi-colour products are exempt.

### nodes/quality.py, 245 lines

The orchestrator that applies the lexicon to a draft. `run_claim_check(draft, product, rules)` at line 183. It strips an unbacked purity qualifier and keeps the fibre ("pure cotton" becomes "cotton", lines 76 to 93), drops the clause carrying an unbacked claim where a clause boundary isolates it, drops whole bullets and description sentences otherwise, and never rewrites the title.

Three behaviours I must not accidentally duplicate or contradict:

- Severity follows the outcome. A removal is a warning and sends the listing to review. A claim in the title, or one that would empty the only bullet or the whole description, is a blocking error. Line 49.
- `claim_errors()` at line 167 is the pre-correction form, used by `validate.py` to send claims back to the writer while a correction round remains.
- The title blocks but is never edited. T06 must score the same fact pattern the same way.

### nodes/claim_model.py, 388 lines

The optional second pass, off by default (`llm_claim_check`, `MKOS_LLM_CLAIM_CHECK=1`). One call, prompt `claim_check/v1`, temperature 0, one retry on invalid JSON. The model lists assertions and the fact keys it believes back each one. The pipeline decides.

The constants are the thresholds here: `CLAIM_CHECK_TIMEOUT_SECONDS = 30.0`, `MIN_SECONDS_FOR_CHECK = 15.0` (below that the check is skipped with a warning), `CLAIM_CHECK_MAX_OUTPUT_TOKENS = 1200`, `MAX_DRAFT_CLAIMS = 80`. `CHECKED_KINDS` has 13 kinds: material, composition, construction, certification, performance, health, origin, care, contents, dimension, warranty, reputation, other.

Four screenings make it safe, and they are the part worth reusing if V2 calls a judge: a quote must exist in the field it names, a kind must be checked, a "supported" claim must name fact keys that all resolve, and a quote made only of seller names, facts, product words and style words is not a claim (`residual_words`, line 181, with the allowlist `NOT_CLAIM_WORDS`). A model failure never fails the job. It adds an INTERNAL_ERROR warning and leaves the lexicon's result.

### nodes/fact_backed.py, 59 lines

`keep_attribute(key, value, product, spec)` at line 25, and `canonical_attribute_value` at line 47. The rule is strict. A value survives only if it equals a fact after casefold and whitespace normalisation, or if the value and the fact both canonicalise to the same allowed enum value from `AttributeSpec.allowed_values`. Nothing else passes. No synonyms, no fuzzy match, no tolerance. "organic cotton" is dropped when the fact says "cotton", and the test at `tests/test_attribute.py:14` pins that.

This is the whole of A04's V1 inheritance.

## File by file, the rest

`nodes/attribute.py`, 205 lines. `filter_draft` line 63 keeps a model pick only when a fact backs it and replaces the value with the fact's own form. `extracted_candidates` line 26 builds attributes straight from facts. `uncovered_fact_keys` line 130 lets the writer skip the attribute model call entirely when deterministic candidates already cover every template key with a fact. That skip is why the attribute call is absent from most runs.

`nodes/content.py` and `nodes/keyword.py` are writers, not checks. Keyword caps: `KEYWORD_HARD_CAP = 50` and `CONTRACT_CHAR_LIMIT = 256` in `product.py`, `PROMPT_TERM_LIMIT = 15` per list in `keyword.py` line 35, because 50 terms twice does not fit the output cap. The sanitiser drops banned terms, terms with unbacked claims (raw and cleaned, so "100% cotton" cannot slip through), and keeps the brand name in hidden terms once. There is no density calculation anywhere.

`llm/client.py`, 640 lines. `complete_json` is the only model path. `MAX_OUTPUT_TOKENS = 4096`, `DEFAULT_TEMPERATURE = 0.2`, retry once after a 429 or 5xx with a 1.0 s base and 0.5 s jitter, never waiting more than 10 s, `RETRYABLE_CODES` is JSON_INVALID, TIMEOUT, RATE_LIMITED and MODEL_UNAVAILABLE. A 401, 402 or 403 is an account refusal, never retried, and stops further calls in the run. Every call writes an `agent_runs` record with cost, and unknown pricing is a hard failure rather than a zero.

`prompts/registry.py`, 145 lines. `REGISTERED` line 12 lists every prompt and version, `ACTIVE` line 70 is what each node uses, `prompt_version` line 125 returns `name/version+12-char-sha256`. `tests/test_prompts.py` fails when a file on disk is unregistered or a registered prompt has no file. Addenda exist for Flipkart and for `home_decor_lamps`, appended after the base prompt, marketplace first.

`evals/`. 94 G-gen cases across two categories and two marketplaces, plus G-claims, G-classify, G-columns, G-photo, G-photoqa and G-size. `evals/gate.py` line 24 holds the only pass numbers: pass within 3 attempts at or above 0.95, first attempt at or above 0.70, unsupported claims left at most 0, invented values at most 0, expected blocks missed at most 0, and Flipkart within 3 points of Amazon. The claims gate keeps only the claims-left, invented-values and block checks.

`calibration/classify/`. Two isotonic curves, fitted on 40 synthetic and 40 live cases. Three points each, ending near 0.94 and 0.95. This calibrates the classifier, not any copy check. Do not import it into T or S checks.

`evals/metrics.py` line 80 has `count_invented_values`, which already computes exactly what A04 needs, by calling `keep_attribute` per attribute. Reuse the call, not a copy of the comparison.

## The mapping

| V2 check | What V1 gives | What I import | What is new |
| --- | --- | --- | --- |
| T02 main keyword in title | Nothing. No keyword placement check exists. | `checks.claims.normalise` for matching the same folded text, `llm.safety` or product helpers for reading the title | The whole check: where the main keyword sits, how early, exact-phrase versus all-words, and the score |
| T07 soft length targets | Lengths as data, not a constant | `product.max_length_for`, `product.min_length_for`, `product.max_items_for` against `RuleSet` | The target bands and the soft scoring. Never hard-code 200, 500 or 2000 |
| T08 no redundancy | Nothing. No repetition or stuffing check. | `product.banned_terms` and `product.contains_banned` for literal terms | All of it: n-gram repetition, near-duplicate bullets, keyword stuffing |
| T06 title claims | A full detector, and the rule that a title claim blocks | `checks.claims.unbacked_claims`, `checks.claims.fact_contradictions`, data from `product.CLAIM_TERM_GROUPS` and `CLAIM_FACT_KEYS` | The score and the evidence shape. V1 returns group names and error items, not a 0 to 100 |
| S07 description claims | Same detector, plus sentence-level removal | Same imports | Scoring and evidence. Do not call `run_claim_check`, which edits the listing |
| S05 description structure | Only the description length row and a sentence splitter | `max_length_for("content.description")`; copy V1's behaviour of splitting on sentence ends and newlines, do not import the private regex | Paragraph and sentence shape, scanability, all of it |
| S06 keyword density | Caps and banned terms only | `KEYWORD_HARD_CAP`, term and char caps if the check reports them | Density and natural use. Nothing to reuse |
| A02 recommended attributes filled | `AttributeSpec.requirement` with required and conditional, `template.required_attributes`, `conditional_attributes`, `optional_attributes`, and `template_checks()` with its `when` conditions | `product.template_attribute_keys`, `product.spec_for`, and the semantics of `rules_engine/template.py:44` | The recommended tier and the score. `template.requirement_levels()` does not exist, so the three-way split is mine |
| A04 values match facts | The exact comparison | `nodes.fact_backed.keep_attribute` and `canonical_attribute_value`, `product.lookup_fact` and `ATTRIBUTE_ALIASES` | Scoring only. `evals.metrics.count_invented_values` shows the reuse pattern |
| A06 right category and product type | The template, its source (`ptd`, `fk_vertical`, `manual`), and the PTD fetch with checksum and digest | The template model and `CategoryTemplate`, plus `template_checks` for presence | The gate. No pipeline code decides whether a category is right, and PTD requirement levels arrive through the fetched schema |
| A07 variant family | ADR-0007 in words only, no code | Nothing importable | Every rule: parent is not its own parent, only parents carry a theme, child keys equal the theme axes, variant key unique per parent, normalised so M/Navy collides with m/navy |

## Numbers I actually rely on

Lengths and counts come from the rule seed, per marketplace and category. Amazon kurta: title 200 characters maximum and 5 minimum, bullet 500 characters, 5 bullets, description 2000 characters. Flipkart kurta: title 200 maximum and 5 minimum. The pipeline's test fake uses 150 for Flipkart titles, which disagrees with the seed, so check the seed before trusting a test number.

Banned terms are two layers. The pipeline's own default is sale, discount, cheapest, best, number one. The seed adds best, guaranteed, free shipping, best seller, guaranteed cure per title, plus a contact pack of regexes for links, email, Indian phone numbers and HTML tags.

Claim numbers: composition 50 and 100 percent, model claim timeout 30 s, minimum 15 s left to run, 80 claims per reply, 1200 output tokens, 13 checked kinds, 20 lexicon groups, 3 contradiction groups, 12 colour families.

Eval gate numbers: 0.95, 0.70, 0, 0, 0, 0.03.

## What I need from Yash

One question, and it changes the plan: does `checks/copy.py`, `nodes/scope.py`, `LENGTH_TARGETS` or a G-voice gate exist in a branch or repo other than `mkos-pipeline` main at 2d8bb2e. My read of the history says no file with those names ever existed there, and no eval set is called G-voice.

If the answer is no, then of the 11 checks in M2-03 and M2-04, five have real V1 machinery to wrap (T06, S07, T07 through the rule data, A02, A04), and six are new (T02, T08, S05, S06, A06, A07), which is more than the plan's estimate assumes. If the answer is yes, I need the repo before I write a line.

## Evidence

`uv run pytest tests/test_claim_check.py tests/test_listing_claims.py tests/test_composition_claims.py tests/test_fact_contradictions.py tests/test_attribute.py tests/test_claim_model.py -q` ran 260 tests, all passed, at 2d8bb2e.
