# Labelling rubric for listing health

Version 1.0, 2026-12-09. Applies to `evals/sets/G-health-dev.jsonl`, the 40-listing `G-health`
set, and the benchmark set the partner brands return.

A label is a person's judgment of one listing. We measure the engine against labels, so the
rubric has to work for an operator who has never read our code. If two labellers cannot agree
using this page, the rubric is wrong and we fix it here.

## Who labels, and what it costs

Marketplace operators, not engineers. An operator who sells in the category, because the
question the label answers is "would I put this live".

About five minutes per listing for someone who knows the category, so 100 listings is a day and
a bit of work. Split a set across two operators and the per-person load halves, which is how the
benchmark is meant to run.

## What the labeller sees

- The listing as a shopper sees it: title, bullets, description, attribute values, and the
  backend search terms where the marketplace has that field.
- The facts the seller gave us. These are the only source of truth about the product.
- The marketplace and the category the listing sits in.
- For a live listing, the status line and any open marketplace errors, with the date they were
  read.

The labeller does not see the engine's score, its findings, or any earlier label. Labels are
blind, or they measure how well a person agrees with a machine instead of how good the listing
is.

## The four dimension scores

Score each dimension from 0 to 100. Use the anchor that fits, then move a few points inside the
band if the listing sits between two. A score without an anchor is a guess, and a set of guesses
cannot be compared.

### Title

| Score | What it looks like |
| --- | --- |
| 90 to 100 | Says what the product is and who it is for, in the words a shopper would type, early. Every attribute a shopper needs to choose is there. Nothing repeated or padded. |
| 70 to 89 | Works, but one attribute a shopper needs is missing (fit, material, length), or the main phrase sits late in the title. |
| 50 to 69 | Names the product, but a shopper would have to open the listing to know what it is. A required word is absent, or the title carries filler that pushes the useful words down. |
| Below 50 | Does not name the product, repeats one phrase to fill space, or says something the facts do not support. |

### Description

| Score | What it looks like |
| --- | --- |
| 90 to 100 | Reads as three short paragraphs or four bullets of plain sentences. Covers the attributes that decide the purchase, says what the product is for, and adds no claim the facts do not carry. |
| 70 to 89 | Covers the product but is thin on one of those things, or has a sentence that needs a second read. |
| 50 to 69 | A wall of text, repeated openings, or missing a fact a shopper needs. Reads like a keyword list with commas. |
| Below 50 | Missing, or contradicts the title or the attributes, or makes claims the facts do not support. |

### Attributes

| Score | What it looks like |
| --- | --- |
| 90 to 100 | Every required attribute is filled, every value matches a fact, and the recommended attributes that shoppers filter on are there. |
| 70 to 89 | Required attributes are filled, but one recommended attribute is empty, or one value uses a phrasing the marketplace may not accept. |
| 50 to 69 | A required attribute is missing, or one value cannot be traced to a fact. |
| Below 50 | Several required values are missing or invented, or the variant family is broken (duplicate children, no parent, mismatched axes). |

### Search relevance

| Score | What it looks like |
| --- | --- |
| 90 to 100 | The main phrase a shopper would use is in the title and the bullets. Material, fit and style words appear once, naturally. Nothing targets a different product. Backend terms (Amazon) are used and not wasted. |
| 70 to 89 | The main phrase is there but the supporting words are thin, or one natural word is repeated enough to look padded. |
| 50 to 69 | A main phrase is absent, or the copy carries words for a product this is not, or the same phrase is repeated across the title and the bullets to the point of stuffing. |
| Below 50 | Most of the query language a buyer would use is absent, or the copy is a keyword dump. |

Do not score images, price, reviews or sales. V2 does not measure them, and a label that scores
them cannot be compared with the engine.

## Blocking problems

Some problems are not a matter of degree. Mark `critical: true` and name the reason when you see
one of these, whatever the four scores say:

- the listing is suppressed, blocked or inactive;
- a required attribute has no value at all;
- the copy makes a restricted or certification claim the facts do not back (organic, GOTS,
  anti-bacterial, medical, and the like);
- the listing sells a different product type than its category (a kurti dress in a kurta set
  category);
- an open marketplace error or rejection that stops the listing selling.

A blocked listing is still labelled. Record what is wrong, because the failure mode is part of
what we are measuring.

## The top three fixes

Rank the fixes by what would improve the listing most, not by which check would catch them.
Three is a maximum, not a target. A listing with one problem gets one fix. A good listing gets an
empty list.

Each fix has three parts:

- `field`: one of `title`, `bullets`, `description`, `attributes.<key>`, `search_terms`,
  `category`, `status`.
- `action`: what to do, in one sentence. "Add the verified oversized fit to the title." Not
  "improve the title".
- `reason`: the fact or rule that makes it a fix. "The seller's facts say oversized and the
  title does not."

Do not propose a fix that needs a fact the seller has not given. That is a question for the
seller, and it belongs in `reason` as "ask the seller for the fit".

## The verdict

One of two values.

`no_change_needed` when all four scores are 80 or above, nothing is critical, and you would not
rewrite a sentence. This is the verdict the acceptance run measures at 80 percent or better on
good listings, so use it deliberately: leaving a good listing alone is the product working.

`fixes_needed` otherwise.

The four scores and the fixes are the evidence behind the verdict. If you cannot get the scores
to agree with the verdict, say so in `notes` and let the adjudicator settle it.

## Recording a label

One JSON object per listing, one per line, in `evals/labels/<set>-<rubric_version>.jsonl`:

```json
{
  "case_id": "ghd-002",
  "labeler": "AS",
  "labeled_at": "2026-12-09",
  "rubric_version": "1.0",
  "dimensions": { "T": 55, "S": 40, "A": 80, "K": 45 },
  "top_fixes": [
    {
      "rank": 1,
      "field": "title",
      "action": "Write the title once, with the main phrase early and no repeated words.",
      "reason": "The title repeats 'white t shirt women' three times and pushes the fit out."
    }
  ],
  "critical": false,
  "critical_reasons": [],
  "verdict": "fixes_needed",
  "notes": "Bullets 1 to 3 say the same thing."
}
```

`case_id` and `rubric_version` must match the set and this page. A label recorded against an
older rubric is not comparable and does not go in the same report.

## Calibration

Two operators label every benchmark listing. A third settles disagreements, and the settled
label is recorded once.

Before a labelling session, both operators label the same five development cases and discuss
every disagreement. During the session, track agreement per dimension. Below about 80 percent
agreement on a dimension, stop and fix this page before trusting that dimension's numbers.

The 8 founder cases are written by us, not labelled by operators. They test the engine's
arithmetic and its gates, not copy quality.

## What not to change

Do not edit a listing while labelling it. The label is the signal. If the listing is broken,
that is the finding.

Do not copy an engine finding into a label. If the engine is wrong, the disagreement is the
useful result.

Do not add a dimension. Four is what the engine scores. An extra observation belongs in `notes`.

## Changing this rubric

Bump the version and add a line at the bottom saying what changed. A rule change invalidates
labels recorded against the old version for the affected dimension, so relabel those cases
rather than mixing versions in one report.

- 1.0 (2026-12-09): first version. Four dimensions, top three fixes, the two verdicts.
