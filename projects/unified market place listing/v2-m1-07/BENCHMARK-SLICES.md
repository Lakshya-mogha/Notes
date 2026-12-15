# Benchmark slice plan

The benchmark is 100 to 150 labelled listings. The plan below targets 120, which gives every
category and marketplace slice enough listings to report, and leaves room to grow to 150 in the
two categories that carry the launch.

The slice rule decides the shape. A slice with fewer than 5 labelled listings cannot be reported
as a rate, only noted. With 7 categories and 2 marketplaces there are 14 slices, so the floor is
70 listings just to make every slice speakable. Anything under that is a set we cannot read.

## The target, 120 listings

| Category | Amazon | Flipkart | Total |
| --- | --- | --- | --- |
| T-shirts | 12 | 10 | 22 |
| Kurta sets | 12 | 10 | 22 |
| Jeans | 9 | 9 | 18 |
| Trousers | 9 | 9 | 18 |
| Track pants | 7 | 7 | 14 |
| Shorts | 7 | 7 | 14 |
| Skirts | 6 | 6 | 12 |
| Total | 62 | 58 | 120 |

T-shirts and kurta sets take the largest share because they are the only two apparel categories V1
holds marketplace templates for, on both Amazon and Flipkart. Lamps has templates too and stays
hidden, and the five bottomwear categories have none. So these two sets of numbers are the ones
that decide whether the engine is ready for a seller. The bottomwear categories are draft and score
only in Week 1, so their listings test the checks without testing the publish path.

The split is close to even across marketplaces. Flipkart is scored from Kuinn's stored copy until
the live read lands, so its listings test the checks against a different marketplace's attributes
and limits, which is the point. A benchmark weighted 90 percent Amazon would hide a Flipkart
regression until a seller found it.

## If only 100 arrive

Keep every slice at 5 or more and drop the surplus from the top two categories:

| Category | Amazon | Flipkart | Total |
| --- | --- | --- | --- |
| T-shirts | 9 | 9 | 18 |
| Kurta sets | 8 | 8 | 16 |
| Jeans | 8 | 8 | 16 |
| Trousers | 8 | 8 | 16 |
| Track pants | 6 | 6 | 12 |
| Shorts | 6 | 6 | 12 |
| Skirts | 5 | 5 | 10 |
| Total | 50 | 50 | 100 |

Every slice keeps at least 5, and the two marketplaces sit level at 50 each so neither is judged on
a thinner sample. The 20 listings that come off the 120 target come mostly from t-shirts, which
lose 4, and kurta sets, which lose 6. The other five rows lose 2 each.

If a partner can only cover part of a slice, take the listings and mark the slice as noted. Do
not top a thin slice up with synthetic listings: a slice that mixes real labels with invented
ones reports a number nobody can act on.

## If 150 arrive

Add to T-shirts and kurta sets first, up to 30 each, split evenly across the two marketplaces.
Add to jeans and trousers next. Do not add to skirts: past 12 the category says nothing new about
the engine and costs an operator two more hours.

## The Week 1 40 are separate

Week 1 is measured on our own 40 listings, not on the benchmark. They come from the test brand and
from our own catalogue, so we control the facts and can label them quickly.

| Category | Listings |
| --- | --- |
| T-shirts | 6 |
| Kurta sets | 6 |
| Jeans | 6 |
| Trousers | 6 |
| Track pants | 6 |
| Shorts | 5 |
| Skirts | 5 |
| Total | 40 |

Split 24 Amazon and 16 Flipkart, because Amazon is the marketplace we can read live. Label all 40
with the rubric. Ashish reviews 10 of them, spread across categories, before the M4 gate.

The 40 are not a benchmark and the acceptance report says so. They are large enough to catch a
regression and too small to prove accuracy per slice: five or six per category is a note, not a
rate.

## What counts as a usable listing

- A live listing, or a listing a partner is about to publish. Not a draft written for the test.
- The seller's facts alongside it. Without the facts, no claim check can be scored and the label
  cannot settle whether a claim is supported.
- One operator's label recorded with the rubric version, and ideally a second operator's label for
  the same listing.
- No duplicate listings across partners. Two sellers listing the same product is one listing for
  this purpose; keep the one with the richer facts.
- No customer, order or revenue data. It is not needed and it is not ours to hold.

## Labelling load

At five minutes a listing, 120 listings is 10 hours of operator time, so about a day and a quarter
for one person, or most of a day each for two. Two operators on the same 120 is 20 hours in total
and gives us an agreement number, which is worth the cost: a dimension where the two disagree more
than 20 percent of the time is a rubric problem we would otherwise blame on the engine.

Ask each partner for two operators where they can spare them. Where they cannot, one label is
still usable and the report notes that the slice has one labeller.

## Reporting

Every benchmark report carries:

- the overall check accuracy, false positive rate and false negative rate against section 9
- the same three numbers per category and per marketplace
- the label agreement rate per dimension
- a list of the slices with fewer than 5 listings, noted and not scored
- a list of the slices below 75 percent check accuracy, each with its reason

A slice that is thin stays visible in the report. Hiding it behind an overall number is how a
benchmark stops being useful.
