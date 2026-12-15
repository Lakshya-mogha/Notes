# Benchmark request: 100 to 150 labelled listings

We need 100 to 150 real listings with an operator's label on each. The label is what tells us
whether our scoring agrees with someone who sells in the category, so it is the only way to know
if the engine is right before a seller sees it.

Week 1 runs on our own 40 listings. The benchmark is for the wider rollout, and starting the
request now is what makes it arrive in time.

## The message

Send from the founder's or Ashish's address, to each partner brand's operator contact. Attach
`docs/v2/LABELLING-RUBRIC.md` as a one-page PDF or send the link.

```text
Subject: Help us test listing scoring: 100 to 150 listings with an operator label

Hello <name>,

We are building a listing health scorer for Amazon and Flipkart. It reads a listing and says
what is weak, in the order worth fixing. Before we show it to any seller, we want to know whether
its judgment matches an operator's.

Could you share 100 to 150 of your live listings, each with a short label from someone on your
team who works in that category?

What we need for each listing:
- marketplace and category
- the listing as it appears: title, bullets, description, attribute values
- for Amazon, the backend search terms if you have them
- the facts the product actually has: fibre and composition, fit, colour, care, pieces in the
  set, and anything else the listing claims
- the label: a score out of 100 for title, description, attributes and search relevance, the
  top three fixes you would make, and a verdict of "no change needed" or "fixes needed"

The attached rubric has the anchors for each score and the label format. It takes about five
minutes a listing for someone who knows the category, so 100 listings is a bit over a day of
work. Two people labelling the same listings is better, and we will help settle any disagreement.

We do not need sales, traffic, customer or order data. The listings and their labels are used
only to measure our scoring, are not shown to anyone outside the team, and we delete them on
request.

Five working days would be ideal, or let us know what is realistic.

Thank you,
<name>
```

## What we do not ask for

No credentials, no API access, no seller account. The listing text and the facts are enough. A
label set that needs access is a request that stalls.

No customer data, no order data, no revenue. We are scoring the listing, not the business.

## Format they return

A spreadsheet, one row per listing:

`marketplace, category, listing_id_or_url, title, bullets, description, attributes, facts,
labeler, labeled_at, title_score, description_score, attributes_score, search_score, fix_1_field,
fix_1_action, fix_1_reason, fix_2_..., fix_3_..., critical, verdict, notes`

If they would rather send the labels as JSON lines, the rubric's label object is the shape we
read. A spreadsheet is easier for an operator, so that is the default ask.

## Who sends it

The founder or Ashish, to the partner contacts, because the list of partner brands is theirs and
we do not have an operator contact list in the repo. Krishna's partner conversations are the
likely source for the first three or four brands.

The message above is ready to send. Nothing in this task sent it, because the recipients are
not known yet.

## Timeline

Nothing has been sent. The recipients are partner brands, the list belongs to the founder and
Ashish, and the plan asked for the request to go out on Day 1, Mon 7 Dec.

| Day | What |
| --- | --- |
| Not yet | Message sent, list of brands agreed. This is the only open item in M1-07. |
| Plus 5 working days | Partners label, we answer questions and settle disagreements |
| After it arrives | Data checked for completeness against the slice plan, loaded as `G-health` |
| From M5 | The benchmark is reported per category and per marketplace with the acceptance run |

## What we do when it arrives

Check the return against `docs/v2/BENCHMARK-SLICES.md`. A slice with fewer than 5 labelled
listings is noted, not reported. Then load the rows as `G-health.jsonl` and run the eval gate.

The labels stay in the repo under `evals/labels/` with the rubric version and the labeller's
initials. They are not edited after the fact. A label that disagrees with the engine is the
result we are looking for, not a mistake to correct.
