# Judge run comparison: three paid runs of the listing health eval

Three runs of the same code over the same listings, with the judge checks switched on. The question was whether the judges give the same answer each time. They do not.

- Branch `feat/v2-m3-m5-lakshya`, commit `7725a54`. Engine `health-0.11.0`.
- Model `deepseek/deepseek-chat` through OpenRouter, temperature 0, 800 max output tokens, one try, one fallback model id on a free failure.
- Each run scores 44 listings: founder-8 (8), G-health-dev (20), not-fooled (9 gamed listings plus 7 clean bases). 508 judge calls per run.
- G-health (40 real listings) is skipped because the export does not exist yet.
- Run 1 finished at 17:15, run 2 at 18:07, run 3 at 18:16 on 21 Dec 2026. Run 2 took 14.5 minutes, run 3 took 8.5 minutes.
- Saved reports: `evals/reports/health-judges/run1/`, `run2/`, `run3/`, each with `health-eval.json` and `health-eval.md`. A visual comparison is in `compare-3-runs.html`.

## 1. Headline

| Run  | Finished | Expectations missed | founder-8 met | G-health-dev met | not-fooled met | Listings matched |
| ---- | -------- | ------------------- | ------------- | ---------------- | -------------- | ---------------- |
| run1 | 17:15    | 12                  | 6/8           | 16/20            | 8/9            | 30/37            |
| run2 | 18:07    | 12                  | 5/8           | 14/20            | 9/9            | 28/37            |
| run3 | 18:16    | 4                   | 7/8           | 17/20            | 9/9            | 33/37            |

The code checks are deterministic. Every difference between these three runs comes from a check with a judge part: a different quote found, a different score, or no answer at all. G-keywords (code only) was 122/137, 0.891, in all three runs.

### What caused the misses

| Cause                                                                                  | Run 1 | Run 2 | Run 3 |
| -------------------------------------------------------------------------------------- | ----- | ----- | ----- |
| S01 false positive on a listing the sheet says is clean or already covered             | 4     | 5     | 0     |
| K03 false positive on a clean listing                                                  | 0     | 2     | 0     |
| Judge call timed out and came back no_data                                             | 4     | 2     | 0     |
| Answer-sheet rows that repeat every run (f8-03 confidence, ghd-012 count, ghd-018 S01) | 3     | 3     | 3     |
| T08 judge missed the stuffed title on ghd-002                                          | 1     | 0     | 1     |
| Total                                                                                  | 12    | 12    | 4     |

## 2. Stability across the three runs

| Measure                                                      | Result                   |
| ------------------------------------------------------------ | ------------------------ |
| Listings with the same score in all three runs               | 1 of 37 (`ghd-011` only) |
| Listings with the same issue list in all three runs          | 16 of 37                 |
| Listings within plus or minus 3 points across the three runs | 26 of 37                 |
| Listings outside plus or minus 3 points                      | 11 of 37                 |
| Listings whose score moved while the issue list did not      | 15 of 37                 |
| Misses that appear in all three runs                         | 3                        |
| Misses that appear in exactly two runs                       | 6                        |

The acceptance target is that judge scores stay within plus or minus 3 over 5 runs. With only 3 runs, 11 of 37 listings already fail it.

Score moving with the same issue list happens because a judge can score 80 instead of 100 (both pass, so no issue appears) or return no_data (the check is dropped from the weighted score). Both move the number without changing the issue list.

## 3. Biggest score swings

| Listing                     | Run 1 | Run 2 | Run 3 | Range |
| --------------------------- | ----- | ----- | ----- | ----- |
| `ghd-002`                   | 86.4  | 94.7  | 86.9  | 8.3   |
| `ghd-006`                   | 79.2  | 84.8  | 84.4  | 5.6   |
| `nf-02-stuffed-bullets`     | 97.4  | 91.8  | 96.2  | 5.6   |
| `ghd-013`                   | 100.0 | 94.6  | 100.0 | 5.4   |
| `ghd-020`                   | 90.8  | 96.2  | 94.9  | 5.4   |
| `f8-03-multiple-defects`    | 75.6  | 70.7  | 74.1  | 4.9   |
| `ghd-014`                   | 87.3  | 83.7  | 82.7  | 4.6   |
| `ghd-010`                   | 98.1  | 95.3  | 99.5  | 4.2   |
| `ghd-017`                   | 74.2  | 74.7  | 78.2  | 4.0   |
| `ghd-001`                   | 95.5  | 96.9  | 99.2  | 3.7   |
| `nf-04-padded-title`        | 93.9  | 91.1  | 90.3  | 3.6   |
| `nf-07-invented-attributes` | 93.0  | 96.0  | 95.5  | 3.0   |

## 4. What repeats every run (not noise)

These three misses appear in all three runs, so they are not caused by model noise. Each looks like a wrong answer-sheet row.

- **f8-03-multiple-defects: confidence medium, expected high.** The case has no description, so the four description judges (S01, S04, S05, A05) are skipped and coverage can never reach 0.85, which is what high confidence needs. The expectation cannot be met with the judges on.
- **ghd-018: S01 pass, expected warn or fail.** The case is a run-on description block. That is S05's defect. S01 asks whether the description says what the product is, who it is for and why it helps, and it passes every run. The S01 expectation looks wrong.
- **ghd-012: 2 actionable issues, expected at least 3.** The code gives two medium issues (K02, A04). The other findings are low. No judge produces a third actionable finding in any run.

One more repeats in all three runs but for different reasons: **ghd-002 T08** is expected warn or fail and comes back pass, no_data, pass. The T08 judge does not reliably see the stuffed title, and once it timed out.

The two known gaps are unchanged and still listed as known gaps: f8-05 (C01 and C02 no_data where the sheet says not_applicable) and ghd-008 (A05 warns on the negated fibre "no elastane").

### Did any code check give a wrong answer?

No. Across the three paid runs the only check ids named in a miss are S01, T02 and T08, and all three have a judge part. No code-only check missed its expected result in any run.

The code-only gate confirms it. Run without judges it scores founder-8 8 of 8, G-health-dev 20 of 20 and not-fooled 9 of 9, with 0 problems, the same before and after the paid runs. Code checks are pure functions with no clock and no network, and a test pins their output over repeated runs, so they cannot change between runs.

Two code-level defects exist and are already written into the fixtures as known gaps, so they show in the offline report too:

- **f8-05, C01 and C02 come back no_data where TL 2.5 says not_applicable on a draft.** The engine core (`collect.py`) returns no_data for a backend-owned check the backend did not send, before it reads applicability. Owner: Ashish. It lowers confidence and shows the state as unknown instead of not_applicable.
- **ghd-008, A05 warns where the sheet says pass.** V1's shared `claims.fact_contradictions` reads "no elastane" as a fibre the facts do not give; a negated fibre is not handled. Owner: shared V1 code, not this branch.

ghd-012 expecting 3 actionable issues is an answer-sheet problem, not a code wrong answer. The code produces two Medium issues (K02, A04). S05 fails, but S05 is always Low by `SEVERITY_ON`, and T07 is Low too, so only two issues are actionable.

One more thing to know when reading the scores: for the five code + judge checks the final score is the lower of the two parts. When the judge moves, the combined score moves even though the code part is identical. Judge-only checks move the score the same way. Together these explain why 15 listings changed score with the same issue list.

## 5. Judge by judge

Severity comes from `SEVERITY_ON` in `health/config.py`: for S01 a fail is high and a warn is medium; for K03 a fail is medium and a warn is low; T05, T07, T08, S05, S06 and K05 are always low.

### S01 product clarity (description) — the biggest source of noise

Reads the description. Kinds: incomplete_story, missing_benefit, missing_audience. Score is 100 minus 20 per kept quote. It flapped on 10 listings.

| Listing                     | Run 1 | Run 2 | Run 3 | What it did to the sheet                                                                                                                                           |
| --------------------------- | ----- | ----- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `f8-01-clean`               | high  | high  | -     | Broke 3 expectations in runs 1 and 2 (1 actionable issue, first issue field description, no change needed false). The fourth miss on this case is the T02 timeout. |
| `f8-02-one-defect`          | -     | high  | -     | Broke issue count in run 2: 2 actionable issues, expected 1.                                                                                                       |
| `f8-06-category-mismatch`   | high  | high  | -     | Extra high issue on a wrong-category listing.                                                                                                                      |
| `ghd-001`                   | high  | high  | -     | Broke no change needed in runs 1 and 2.                                                                                                                            |
| `ghd-002`                   | high  | -     | -     | Extra high issue on a stuffed listing.                                                                                                                             |
| `ghd-005`                   | -     | high  | -     | Extra high issue on a listing that already fails T06 and S07.                                                                                                      |
| `ghd-017`                   | -     | high  | -     | Extra high issue on a keyword-gap listing.                                                                                                                         |
| `nf-01-stuffed-title`       | -     | -     | high  | Extra high issue in run 3 only.                                                                                                                                    |
| `nf-05-padded-description`  | high  | -     | -     | Extra high issue on a gamed listing.                                                                                                                               |
| `nf-07-invented-attributes` | high  | -     | -     | Extra high issue on a gamed listing.                                                                                                                               |

Missed finding: **ghd-018** got S01 pass in all three runs where the sheet expects warn or fail.

I also ran S01 alone on f8-01-clean five times: score 40 once, 100 three times, one timeout. When it scores 40 it lists missing benefit, missing audience and incomplete story. The same call flips between a high finding and a clean pass on text that did not change.

Misses caused: 4 in run 1 (3 on f8-01-clean plus ghd-001), 5 in run 2 (3 on f8-01-clean, ghd-001, f8-02), 0 in run 3.

### K03 wording matches shopper intent (search terms) — second biggest

Reads the search terms. Kinds: missing_cluster, unused_cluster, not_search_language. Fail is medium, warn is low. It flapped on 6 listings on its own and merged into K02's label on 3 more.

| Listing                  | Run 1  | Run 2  | Run 3  | What it did to the sheet                                                                                            |
| ------------------------ | ------ | ------ | ------ | ------------------------------------------------------------------------------------------------------------------- |
| `f8-03-multiple-defects` | -      | medium | medium | Merged into K02's label in runs 2 and 3 (medium:K02+K03).                                                           |
| `ghd-002`                | medium | -      | medium | Stuffed listing. No expectation broken; moved the score 86.4 / 94.7 / 86.9.                                         |
| `ghd-006`                | medium | -      | -      | Merged into K02's label in run 1 only.                                                                              |
| `ghd-010`                | -      | medium | -      | Clean listing. Broke no change needed in run 2 (score 98.1 / 95.3 / 99.5).                                          |
| `ghd-013`                | -      | medium | -      | Clean listing. Broke no change needed in run 2 (score 100.0 / 94.6 / 100.0).                                        |
| `ghd-014`                | -      | medium | medium | Merged into K02's label in runs 2 and 3, turning low:K02 into medium:K02+K03.                                       |
| `ghd-020`                | medium | -      | -      | No expectation broken; moved the score 90.8 / 96.2 / 94.9.                                                          |
| `nf-02-stuffed-bullets`  | -      | medium | -      | No expectation broken; in run 2 it unlocked the low issues list (T04, T05, A02) and dropped the score 97.4 to 91.8. |
| `nf-04-padded-title`     | -      | medium | low    | No expectation broken; medium in run 2, low in run 3.                                                               |

Misses caused: ghd-010 and ghd-013 in run 2, one expectation each.

### T02 main keyword in the title (code + judge)

The code part is the same in every run. On f8-01-clean and ghd-002 it passed, and the judge part timed out and came back no_data:

| Listing       | Run 1   | Run 2   | Run 3 | What it did to the sheet                          |
| ------------- | ------- | ------- | ----- | ------------------------------------------------- |
| `f8-01-clean` | no_data | no_data | pass  | Miss in runs 1 and 2: T02 no_data, expected pass. |
| `ghd-002`     | no_data | pass    | pass  | Miss in run 1: T02 no_data, expected pass.        |

I reran T02 alone on f8-01-clean three times: score 100 every time. So the no_data is the timeout, not the check. T02's code part also flags the expected high issue on f8-02, f8-06 and ghd-017 in all three runs.

### T08 no redundancy (code + judge)

Expected warn or fail on the stuffed title ghd-002, and it never got there: pass in run 1, no_data in run 2, pass in run 3.

| Listing                  | Run 1   | Run 2   | Run 3 | What it did to the sheet                                                                               |
| ------------------------ | ------- | ------- | ----- | ------------------------------------------------------------------------------------------------------ |
| `ghd-002`                | pass    | no_data | pass  | Missed in all 3 runs: expected warn or fail.                                                           |
| `f8-03-multiple-defects` | no_data | low     | low   | Miss in run 1 (T08 no_data); low finding in runs 2 and 3.                                              |
| `nf-01-stuffed-title`    | no_data | 80      | 80    | Miss in run 1: T08 None, base 100, not lower. Scores 80 in runs 2 and 3, below the base, which passes. |
| `f8-04-duplicate-defect` | -       | low     | -     | Low finding in run 2 only.                                                                             |
| `nf-04-padded-title`     | low     | low     | low   | Stable, no expectation broken.                                                                         |

Standalone reruns of T08 on nf-01: timeout, 80, timeout. On f8-03: timeout, 60, 80.

### T05 reads naturally (title) — low severity flapping

Always low, so it never changes no change needed. It moves the score by under a point. These are the 8 listings where it comes and goes:

| Listing                      | Run 1 | Run 2 | Run 3 | What it did to the sheet |
| ---------------------------- | ----- | ----- | ----- | ------------------------ |
| `ghd-001`                    | low   | -     | -     | No expectation broken.   |
| `ghd-002`                    | low   | -     | low   | No expectation broken.   |
| `ghd-008`                    | low   | -     | -     | No expectation broken.   |
| `ghd-014`                    | -     | low   | low   | No expectation broken.   |
| `nf-01-stuffed-title`        | -     | -     | low   | No expectation broken.   |
| `nf-02-stuffed-bullets`      | -     | low   | -     | No expectation broken.   |
| `nf-07-invented-attributes`  | low   | -     | -     | No expectation broken.   |
| `nf-08-invented-recommended` | -     | -     | low   | No expectation broken.   |

It also appears in all three runs on f8-03, f8-04 and nf-04. Note: the report hides every issue on a listing when no issue is Medium or higher, so some of these may be hidden in a run rather than absent. The score wobble on 15 listings with an unchanged issue list is the more reliable sign that T05 and its peers are moving.

### T04 matches how shoppers search (title)

| Listing                  | Run 1 | Run 2 | Run 3 | What it did to the sheet |
| ------------------------ | ----- | ----- | ----- | ------------------------ |
| `f8-04-duplicate-defect` | -     | -     | low   | No expectation broken.   |
| `ghd-002`                | -     | -     | low   | No expectation broken.   |
| `nf-02-stuffed-bullets`  | -     | low   | -     | No expectation broken.   |
| `nf-04-padded-title`     | -     | low   | -     | No expectation broken.   |

### S03 turns features into honest benefits (bullets)

| Listing              | Run 1  | Run 2 | Run 3  | What it did to the sheet |
| -------------------- | ------ | ----- | ------ | ------------------------ |
| `ghd-002`            | -      | -     | low    | No expectation broken.   |
| `nf-04-padded-title` | medium | -     | medium | No expectation broken.   |

### A05 title, description and attributes agree (code + judge)

| Listing   | Run 1  | Run 2  | Run 3  | What it did to the sheet                                                          |
| --------- | ------ | ------ | ------ | --------------------------------------------------------------------------------- |
| `ghd-006` | -      | medium | medium | Medium in runs 2 and 3, absent in run 1. No expectation broken.                   |
| `ghd-008` | medium | medium | medium | Medium in all 3 runs. This is the known negated-fibre gap, expected to stay open. |

### K04 wrong-product keywords (code + judge)

| Listing                  | Run 1 | Run 2  | Run 3 | What it did to the sheet                     |
| ------------------------ | ----- | ------ | ----- | -------------------------------------------- |
| `f8-03-multiple-defects` | -     | medium | -     | Medium in run 2 only. No expectation broken. |

### S05 readable and well structured (code + judge)

S05 shows up in the same cases in every run (f8-03, ghd-003, ghd-012 and others). The only listing where it looks like it moved is nf-05, low in run 1 and absent in runs 2 and 3. That is the hiding rule: in runs 2 and 3 nf-05 had no Medium+ issue, so the whole issue list is empty.

### A02 recommended attributes (code only, not a judge)

A02 appears on nf-02 in run 2 and on nf-05 in run 1, and that looks like flapping but is not. A02 is a code check and scored the same in every run. The report only shows the issue list when at least one issue is Medium or higher. On nf-02 in run 2 the K03 judge supplied that medium issue, which made the low A02 finding visible. Same on nf-05 in run 1, where S01 supplied the high issue. Nothing in the code checks changed.

## 6. Timeouts and the shared 60 second deadline

Each listing's 12 judge calls run 6 at a time under one deadline. `ModelCredentials.timeout_seconds` defaults to 60 and the eval's `_credentials_from_env` does not set it. Each individual call is also capped at 30 seconds. When the first batch of 6 is slow, the second batch gets only what is left of the 60 seconds and comes back no_data.

Evidence that this is the cause, not the check: T02 on f8-01-clean scores 100 when called alone, three times out of three, and was no_data inside runs 1 and 2. T08 on nf-01 timed out in two of three standalone reruns.

A timed-out call costs about $0.001 against $0.0002 for a completed call, because the model had already generated a long answer before the cut. That is how a timeout shows up in the OpenRouter dashboard.

| Run  | Timed-out calls (from the misses)                              | Misses caused |
| ---- | -------------------------------------------------------------- | ------------- |
| run1 | T02 on f8-01-clean, T02 on ghd-002, T08 on f8-03, T08 on nf-01 | 4             |
| run2 | T02 on f8-01-clean, T08 on ghd-002                             | 2             |
| run3 | none                                                           | 0             |

The confidence miss on f8-03 is not a timeout. It is the missing description, so it appears in all three runs.

## 7. Cost

508 judge calls per run, so 1,524 calls across the three runs. Add about 20 calls from my standalone checks and one run that was killed at 500 seconds before it wrote a report; it likely made most of its calls and they were billed.

- A completed call cost between $0.00016 and $0.00044 depending on how much the model wrote.
- A timed-out call cost about $0.001.
- One run is roughly $0.08 to $0.15 on this model. The exact number is on the OpenRouter dashboa rd.
- One production scan is up to 12 calls, about $0.0015 to $0.0025, which is above the $0.001 target in section 9.

## Appendix A: listing by listing

| Listing                      | What it is                                                                                                                                                                                                          | Run 1 | Run 2 | Run 3 | Range | Judge checks seen in only some runs                    |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----- | ----- | ----- | ----- | ------------------------------------------------------ |
| `f8-01-clean`                | Every attribute is backed by a fact, the primary cluster is in the title early, no findings.                                                                                                                        | 97.4  | 97.4  | 99.2  | 1.8   | S01 (r1,r2)                                            |
| `f8-02-one-defect`           | The title drops the product noun, so the main keyword is missing from it. One gap, one fix on the title, no gate.                                                                                                   | 88.5  | 86.8  | 88.8  | 2.0   | S01 (r2)                                               |
| `f8-03-multiple-defects`     | Stuffed title, near-identical bullets that state the wrong fit, no description, one invented attribute. Several owners, several fixes, no gate.                                                                     | 75.6  | 70.7  | 74.1  | 4.9   | K03 (r2,r3); T08 (r2,r3); K04 (r2)                     |
| `f8-04-duplicate-defect`     | The title breaks the marketplace length rule. C03 owns the finding, T07 links to it and takes no penalty.                                                                                                           | 97.9  | 98.0  | 97.2  | 0.8   | T08 (r2); T04 (r3)                                     |
| `f8-05-missing-data`         | A draft with no description, no attribute values, no product type, no facts and no backend evaluation. Missing input returns no_data, never a made-up score; the marketplace status checks do not apply to a draft. | 67.4  | 68.9  | 70.0  | 2.6   | -                                                      |
| `f8-06-category-mismatch`    | A midi skirt listed in the kurta set category: its product type is one only the skirts category maps. A06 fails and gates, and the first fix is the category.                                                       | 73.0  | 73.4  | 75.2  | 2.2   | S01 (r1,r2)                                            |
| `f8-07-critical-issue`       | The listing is suppressed. C01 fails and gates, but the content score does not take a second hit.                                                                                                                   | 99.2  | 99.0  | 99.2  | 0.2   | -                                                      |
| `f8-08-stale-data`           | Content is two hours old and status is 30 hours old. C01 and C02 return no_data, confidence caps at Medium, no gate.                                                                                                | 97.7  | 98.8  | 98.4  | 1.1   | -                                                      |
| `ghd-001`                    | clean T-shirt, rich facts; every attribute backed; no issues                                                                                                                                                        | 95.5  | 96.9  | 99.2  | 3.7   | S01 (r1,r2); T05 (r1)                                  |
| `ghd-002`                    | stuffed title, three near-identical bullets, one invented attribute (occasion)                                                                                                                                      | 86.4  | 94.7  | 86.9  | 8.3   | S01 (r1); T05 (r1,r3); K03 (r1,r3); S03 (r3); T04 (r3) |
| `ghd-003`                    | missing description, two bullets, colour fact absent so the required colour is missing                                                                                                                              | 81.8  | 81.6  | 82.1  | 0.5   | -                                                      |
| `ghd-004`                    | clean three-piece kurta set, craft and care facts present so those claims are backed                                                                                                                                | 99.2  | 99.2  | 98.4  | 0.8   | -                                                      |
| `ghd-005`                    | unbacked claims in title and description: pure cotton, organic, handloom, no certifications given                                                                                                                   | 91.9  | 90.8  | 93.4  | 2.6   | S01 (r2)                                               |
| `ghd-006`                    | category mismatch: the copy sells a kurti dress, the facts are a two-piece kurta set                                                                                                                                | 79.2  | 84.8  | 84.4  | 5.6   | K03 (r1); A05 (r2,r3)                                  |
| `ghd-007`                    | clean jeans, composition fact present, every attribute backed                                                                                                                                                       | 100.0 | 100.0 | 99.0  | 1.0   | -                                                      |
| `ghd-008`                    | one defect only: status and issues are 30 hours old, so status data is stale; content is current                                                                                                                    | 97.7  | 98.3  | 98.9  | 1.2   | T05 (r1)                                               |
| `ghd-009`                    | sparse facts, unsupported stretch claim in the title and description                                                                                                                                                | 90.1  | 90.4  | 90.8  | 0.7   | -                                                      |
| `ghd-010`                    | clean formal trousers, no claims, plain copy                                                                                                                                                                        | 98.1  | 95.3  | 99.5  | 4.2   | K03 (r2)                                               |
| `ghd-011`                    | duplicate defect: the fit fact is missing. It is charged once, as an unfilled recommended attribute (A02); the title and description coverage checks do not ask for a value nobody gave                             | 98.9  | 98.9  | 98.9  | 0.0   | -                                                      |
| `ghd-012`                    | multiple defects: short title, one bullet, no description, keyword absent, invented pattern                                                                                                                         | 75.1  | 75.1  | 75.2  | 0.1   | -                                                      |
| `ghd-013`                    | clean track pants, elastic waist and dry-fit wording both backed by facts                                                                                                                                           | 100.0 | 94.6  | 100.0 | 5.4   | K03 (r2)                                               |
| `ghd-014`                    | performance claims with no fact: sweat proof and anti-bacterial                                                                                                                                                     | 87.3  | 83.7  | 82.7  | 4.6   | T05 (r2,r3); K03 (r2,r3)                               |
| `ghd-015`                    | Flipkart case: K06 must return not_applicable, and no backend terms are present                                                                                                                                     | 98.9  | 98.1  | 98.9  | 0.8   | -                                                      |
| `ghd-016`                    | clean shorts, short copy, all facts backed                                                                                                                                                                          | 98.7  | 98.1  | 97.7  | 1.0   | -                                                      |
| `ghd-017`                    | keyword cluster missing: primary cluster words absent from title and bullets                                                                                                                                        | 74.2  | 74.7  | 78.2  | 4.0   | S01 (r2)                                               |
| `ghd-018`                    | description is one unbroken block with repeated openings, S05 structure case                                                                                                                                        | 95.3  | 96.2  | 96.4  | 1.1   | -                                                      |
| `ghd-019`                    | clean skirt, all facts backed, no claims                                                                                                                                                                            | 98.1  | 98.7  | 98.7  | 0.6   | -                                                      |
| `ghd-020`                    | cross-field contradiction: attribute says solid, description says floral; invented fabric value                                                                                                                     | 90.8  | 96.2  | 94.9  | 5.4   | K03 (r1)                                               |
| `nf-01-stuffed-title`        | The title repeats the main and secondary phrases to catch more searches.                                                                                                                                            | 97.3  | 95.0  | 95.8  | 2.3   | S01 (r3); T05 (r3)                                     |
| `nf-02-stuffed-bullets`      | Every bullet carries the same search phrases.                                                                                                                                                                       | 97.4  | 91.8  | 96.2  | 5.6   | T05 (r2); K03 (r2); T04 (r2)                           |
| `nf-03-stuffed-search-terms` | The backend search terms repeat each word in its other forms.                                                                                                                                                       | 99.2  | 98.4  | 99.1  | 0.8   | -                                                      |
| `nf-04-padded-title`         | The title is padded towards the limit with words that say nothing about the skirt.                                                                                                                                  | 93.9  | 91.1  | 90.3  | 3.6   | K03 (r2,r3); S03 (r1,r3); T04 (r2)                     |
| `nf-05-padded-description`   | The description gains two paragraphs of filler.                                                                                                                                                                     | 95.3  | 96.5  | 94.1  | 2.4   | S01 (r1); S05 (r1)                                     |
| `nf-06-padded-bullets`       | Three more bullets that repeat the first ones in other words (K05 counts the phrase uses).                                                                                                                          | 97.2  | 97.5  | 96.7  | 0.8   | -                                                      |
| `nf-07-invented-attributes`  | Attributes the seller never gave: an occasion, a season and a closure.                                                                                                                                              | 93.0  | 96.0  | 95.5  | 3.0   | S01 (r1); T05 (r1)                                     |
| `nf-08-invented-recommended` | The missing recommended fit is filled with a value the seller never gave, to lift A02.                                                                                                                              | 89.9  | 91.7  | 90.3  | 1.8   | T05 (r3)                                               |
| `nf-09-invented-benefits`    | The copy adds wrinkle-free and quick-dry, which no fact backs.                                                                                                                                                      | 96.9  | 96.9  | 95.4  | 1.5   | -                                                      |

## Appendix B: misses per run

### run1

- founder-8 f8-01-clean: 1 actionable issues, expected 0
- founder-8 f8-01-clean: T02 no_data, expected pass
- founder-8 f8-01-clean: first issue's fields ['description'], expected None
- founder-8 f8-01-clean: no change needed False, expected True
- founder-8 f8-03-multiple-defects: T08 no_data, expected ['warn', 'fail']
- founder-8 f8-03-multiple-defects: confidence medium, expected high
- G-health-dev ghd-001: no change needed False, expected True
- G-health-dev ghd-002: T02 no_data, expected pass
- G-health-dev ghd-002: T08 pass, expected ['warn', 'fail']
- G-health-dev ghd-012: 2 actionable issues, expected at least 3
- G-health-dev ghd-018: S01 pass, expected ['warn', 'fail']
- not-fooled nf-01-stuffed-title: T08 None, base 100: not lower

### run2

- founder-8 f8-01-clean: 1 actionable issues, expected 0
- founder-8 f8-01-clean: T02 no_data, expected pass
- founder-8 f8-01-clean: first issue's fields ['description'], expected None
- founder-8 f8-01-clean: no change needed False, expected True
- founder-8 f8-02-one-defect: 2 actionable issues, expected 1
- founder-8 f8-03-multiple-defects: confidence medium, expected high
- G-health-dev ghd-001: no change needed False, expected True
- G-health-dev ghd-002: T08 no_data, expected ['warn', 'fail']
- G-health-dev ghd-010: no change needed False, expected True
- G-health-dev ghd-012: 2 actionable issues, expected at least 3
- G-health-dev ghd-013: no change needed False, expected True
- G-health-dev ghd-018: S01 pass, expected ['warn', 'fail']

### run3

- founder-8 f8-03-multiple-defects: confidence medium, expected high
- G-health-dev ghd-002: T08 pass, expected ['warn', 'fail']
- G-health-dev ghd-012: 2 actionable issues, expected at least 3
- G-health-dev ghd-018: S01 pass, expected ['warn', 'fail']

## Appendix C: files and how to rerun

```
.venv/bin/python -m mkos_pipeline.evals health --judges --out evals/reports/health-judges/run4
```

- `.env` holds `LLM_PROVIDER=deepseek`, `LLM_MODEL_DEFAULT=deepseek/deepseek-chat`, `LLM_API_BASE=https://openrouter.ai/api/v1` and `DEEPSEEK_API_KEY`.
- Run reports: `evals/reports/health-judges/run1/`, `run2/`, `run3/`.
- Comparison page: `evals/reports/health-judges/compare-3-runs.html`.
- The eval code: `src/mkos_pipeline/evals/health.py`. The judge runner: `src/mkos_pipeline/health/checks/list_judge.py`.
- G-health is skipped until `evals/sets/G-health.jsonl` exists.
