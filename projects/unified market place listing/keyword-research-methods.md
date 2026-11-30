# Keyword Research: Ways to Source Trendy Keywords

Methods doc for the keyword agent. Covers every channel available to us for Amazon.in and Flipkart, what each one is actually good for, how to tell a real trend from noise, and the smallest version we can ship first.

> **For v1, read [[keyword-mvp]] instead.** This note is the reference menu and the v2 path. Version 1 uses none of the channels below: it builds keywords from the seller's own product data plus Amazon's product type definitions and catalog keyword search. Everything here is background for later, and the scraping sections conflict with v1 by design.

Companion notes: [[v1]], [[architecture]], [[product_spec]].

---

## 1. What "trendy" means here

A trendy keyword is a query whose demand is *rising over a measured window*, not a phrase that sounds current.

Three usable definitions, in order of strength:

| Signal | Source | Threshold |
| :--- | :--- | :--- |
| Search Frequency Rank improving week over week | Amazon Brand Analytics, Top Search Terms | Two consecutive weeks up |
| Slope of Google Trends interest, 90-day window, geo=IN | Google Trends | Positive, and sustained over 8-12 weeks |
| Term newly appearing in marketplace autosuggest, then still present the following week | Amazon / Flipkart autosuggest snapshots | Survival past one refresh cycle |

Anything that fails all three is a hunch. Do not put a hunch in a title.

India's demand calendar bounds all of this. Terms have to be indexed *before* the window opens, not during it:

| Window | When to have keywords live |
| :--- | :--- |
| Great Indian Festival / Big Billion Days | Late Sep (live now, through Oct) |
| Diwali | 4-6 weeks before the Diwali week |
| Wedding season (Nov-Feb) | Mid Oct |
| End of Season Sale | Dec |
| Republic Day sale, summer | Early Jan, Mar |

A listing needs roughly two to four weeks to index and accumulate signal. Festive modifier keywords added during the sale are paying for traffic you cannot rank for.

---

## 2. The channels

| Channel | Gives you | Needs | Weakness |
| :--- | :--- | :--- | :--- |
| Amazon autosuggest | Real shopper phrasing, current | Nothing | No volume numbers |
| Flipkart autosuggest | Same, plus category and attribute hints | Nothing | No volume numbers |
| Amazon SERP harvest | Related searches, competitor titles and bullets | Nothing | Brittle markup, ToS exposure |
| Flipkart SERP attributes | Its own attribute vocabulary per category | Nothing | Attributes, not queries |
| Brand Analytics (Amazon) | Queries that *converted*, with SFR | Brand Registry, export | No API, no Flipkart equivalent |
| Ads search-term report | Queries that converted, with spend and ACOS | Live ad spend | Only exists post-spend |
| Reverse-ASIN tools | Indexed keyword list per competitor ASIN | Subscription | Strong on Amazon, thin on Flipkart |
| Google Trends / Keyword Planner | Demand sizing, slope, seasonality | Nothing (Planner needs Ads account) | Google demand ≠ marketplace demand |
| Own corpus | Language buyers actually use, complaints they search on | Sellers willing to share | Manual, unstructured |
| Market movement pages | Which attributes are selling right now | Nothing | Products, not keywords |

### 2.1 Marketplace autosuggest (the workhorse)

Type the seed into the live search box and read the dropdown. The standard expansion is **alphabet soup**: seed plus each letter a-z, collecting ten suggestions per keystroke, then deduplicating. One seed yields 100-250 real queries. Run it on multiple seeds and modifiers (`under 500`, `latest design`, `plus size`, `cotton`) and the set compounds fast.

What it gives you that nothing else does: the exact phrasing, in the exact order shoppers type it. Suggest position 1 outranked position 8 for a reason. That ordering is a free popularity ranking, and it is the cheapest trend signal we have, because diffing it weekly shows movement.

What it cannot give you: any volume number. Never infer volume from position. It is ordinal, not cardinal.

**Flipkart is not just a second autosuggest.** Its dropdown also surfaces the category path the query maps to (`in Women's Ethnic Sets`) and, on the results page, the attribute facets it considers relevant (`Fabric: Pure Cotton`, `Occasion: Festive & Party`, `Pattern: Printed, Floral Print`). That is Flipkart telling you its own vocabulary for the category. It belongs in the keyword output as attribute values, not as search terms, and it is the single easiest thing to get right that most tools miss.

### 2.2 SERP harvest

Amazon's results page carries a *Related searches* block of real adjacent queries. Harvesting the top ~20 results per query also gives you competitor titles and bullets, which is where high-value modifiers hide (`with dupatta`, `pocket`, `3/4 sleeve`, `below knee`).

Flipkart has no equivalent related-searches block. Its results page instead exposes structured attributes per listing, so the harvest there is attribute extraction rather than query discovery.

This channel is the most brittle and the most legally exposed. See §7.

### 2.3 Amazon Brand Analytics (the quality ceiling)

Three reports matter:

- **Search Query Performance** — per query, for the seller's own ASINs: impressions, clicks, carts, purchases, and the seller's share of each. This is the only public-to-seller source that says which queries *convert*, not just which exist.
- **Search Catalog Performance** — same funnel at ASIN level.
- **Top Search Terms** — ranked query list with Search Frequency Rank, i.e. the closest thing to a volume proxy on Amazon.

Limits: Brand Registry required, and every report is scoped to that seller's catalogue, so a query outside their ASINs shows no funnel data. Flipkart has no equivalent, so this tier exists on one platform only.

Correction, checked against Amazon's published report type list: these are available through the Reports API after all, not exports only. The report types are `GET_BRAND_ANALYTICS_SEARCH_QUERY_PERFORMANCE_REPORT`, `GET_BRAND_ANALYTICS_SEARCH_TERMS_REPORT` and `GET_BRAND_ANALYTICS_SEARCH_CATALOG_PERFORMANCE_REPORT`. See [[keyword-mvp]] step 5 for the fields.

### 2.4 Ads search-term reports

Amazon Ads and Flipkart PLA both report the actual queries that triggered and converted, with spend. It is first-party truth about demand, but it only covers sellers already spending, and it only describes the past. Good for validation and for rescue: a query with high impressions and zero clicks on a listing is usually a relevance mismatch or a bad main image, not a bad keyword.

### 2.5 Reverse-ASIN tooling

Helium 10 Cerebro, SellerApp, Jungle Scout. Indexed keyword lists per competitor ASIN. Honest assessment: strong and fast on Amazon, thin to useless on Flipkart, and per-seat pricing that does not scale across customers. Buy one seat for validation during build, not as a product dependency.

### 2.6 Google surfaces

- **Autosuggest** — free, fast, no auth, and returns India-specific phrasing. Good for vocabulary and for Hinglish and regional transliterations.
- **Trends** — real slope and seasonality, geo-restricted to India. This is the honest way to say "trendy" with a number attached.
- **Keyword Planner** — Google search volumes. Publicly available range buckets with an Ads account.

The trap: Google volume does not map to Amazon or Flipkart search. A term with healthy Google volume and no marketplace autosuggest presence is almost always a browse or off-platform query. Use Google to size and direction, never to select the term.

### 2.7 Own corpus

Reviews, Q&A, support tickets, WhatsApp enquiries, and the seller's own site search logs. Unstructured, but it is the only place you learn what buyers call a defect (`colour bleeding`, `see through`) and what they call the thing when they do not know the category word. Feeds the negative-keyword list and the attribute values.

### 2.8 Market movement pages

Amazon Movers & Shakers, Hot New Releases, and Flipkart's In-demand and Best-picks blocks show products gaining sales rank fast. These are products, not keywords, but they tell you *which attribute* is hot this month (a specific fabric, a sleeve length, a print). Cross-reference with the autosuggest set to find the query carrying it.

---

## 3. How to tell a trend from noise

The whole method is one loop: **snapshot the vocabulary weekly, diff it, and gate what passes.**

1. **Harvest** weekly, on a fixed day, for the seed set. Store every term with its source, seed, suggest position, and timestamp.
2. **Diff** against the previous run. Three outputs only: terms that are new, terms whose suggest position moved up, terms that disappeared.
3. **Survive-or-drop.** A new term is held for one cycle. It enters the approved set only if it is still present next week. This one rule removes most seasonal noise and spelling junk.
4. **Trend-check** the survivors on Google Trends, 90-day window, geo=IN: mean interest and slope. Reject flat or negative slope unless the term is a festival modifier with a known calendar position.
5. **Attribute-match.** Reject any term that does not correspond to a real product attribute or variant the seller actually has. `cotton kurta with pockets` is only valid if the SKU has pockets. This is a hard gate, not a preference — mismatched keywords buy impressions that do not convert, and the resulting click-through and conversion decay drags the listing's rank down afterwards.
6. **Re-check after publish** from Brand Analytics or the ads search-term report, and feed the result back.

Cadence: harvest weekly, promote monthly, refresh published listings monthly or on a festival window boundary. Never inside the create path — this belongs on the scheduled optimisation job.

---

## 4. Scoring and slotting

Score against demand *and* fit, then place by slot. Raw volume ranking is the failure mode.

Composite, deliberately simple:

```
score = relevance(product attributes, term)      # gate, not a weight
      × (0.4·demand + 0.3·trend_slope + 0.2·suggest_rank + 0.1·conversion_signal)
```

`conversion_signal` only exists when Brand Analytics or ads data is available; when absent the weights renormalise rather than the term scoring zero. Relevance is a pass/fail judgement against real attributes, made by the model. Volume never overrides it.

Then map by slot, because each slot does a different job:

| Slot | Job | Content |
| :--- | :--- | :--- |
| Title | Indexation, strongest signal on both platforms | Two or three exact high-demand phrases, front-loaded |
| Bullets | Long-tail intent, use cases, objection handling | Modifier-rich phrasing, not the title repeated |
| Amazon backend field | Terms not already in the title | Synonyms, misspellings, transliterations, regional variants |
| Flipkart | No hidden keyword field exists | Title, brand, category, and attribute completeness carry the weight |

Two hard constraints on the backend field: it is a single field of roughly 249 bytes, and repeating a title word inside it wastes budget without adding indexation. Dedupe, normalise, then let the rules engine enforce bytes and characters before anything reaches the seller.

**Cap the output.** Three title phrases and a filled backend field. A keyword list of sixty terms is not a deliverable, it is an unfinished decision.

---

## 5. The platform asymmetry

This is the thing to settle before anyone builds a shared keyword module.

Amazon has a hidden backend search-term field, so keyword work splits into visible copy and invisible terms. Flipkart has no equivalent. On Flipkart, discovery weight lives in title, brand, category path, and structured attributes, which is why its autosuggest and facets expose attribute vocabulary in the first place.

So the keyword agent needs one interface and two implementations:

- Amazon: `title_terms[]`, `backend_terms[]`
- Flipkart: `title_terms[]`, `attribute_terms{}` — attribute name to value, drawn from Flipkart's own facet vocabulary

One keyword block shared across both will be wrong on one of them.

---

## 6. Recommended stack

**Tier 1 — ship now, zero dependencies.** Marketplace autosuggest expansion, Amazon related searches, competitor title harvest, Flipkart attribute extraction. No volume data, but it produces the vocabulary and it works with no API approval, which matters because the CSV path ships before the connectors do.

**Tier 2 — quality, unlocked per seller.** Brand Analytics and ads search-term reports where the seller has Brand Registry and live spend. Converts the agent from "plausible keywords" to "keywords with a conversion number". Optional input, never a prerequisite — requiring it locks out most of the market.

**Tier 3 — sizing and direction.** Google Trends and Keyword Planner for slope and seasonality, own corpus for language.

The rule that keeps this honest: **the LLM generates and classifies candidates; it never produces a volume number.** It is good at expanding variants, translating Hinglish, classifying intent, and judging attribute fit. It will invent a plausible-looking search volume on request, every time. Volumes come from Brand Analytics, ads data, or Trends, or they do not exist.

---

## 7. Access reality (verified)

Checked against the live endpoints rather than the documentation:

| Endpoint | Status | Consequence |
| :--- | :--- | :--- |
| Google autosuggest (`suggestqueries.google.com/complete/search`) | Works over plain HTTP, no auth | Cheapest reliable expansion channel |
| Amazon search-box suggestions | Works in a real browser | Requires a headless browser, not a plain HTTP call |
| Amazon completion API (`completion.amazon.in/api/2017/suggestions`) | CloudFront 502 from server and from browser | Do not build on the documented endpoint |
| Flipkart autosuggest | Works in a real browser | Its old autosuggest API path returns 410 Gone |
| Google Trends, geo=IN, 90-day | Works | Needs a Trends client, expect rate limiting |
| Amazon Related searches | Present on results page | Fragile, ToS exposure |
| Flipkart Related searches | Does not exist | Use attributes instead |

Both marketplaces discriminate against non-browser traffic, so any autosuggest channel needs a real browser session and probably residential egress at volume. That is a build cost to price in, not a detail.

**The ToS question is a business call, not a technical one.** Harvesting Amazon and Flipkart search pages at scale is against their terms. Reading a page a human could read is a different risk posture from hourly automated harvesting across thousands of seeds. Decide the posture deliberately, in writing, and keep the harvester rate-limited and seed-scoped accordingly.

---

## 8. How to start

1. Pick the seller's top five SKUs by revenue. Five, not fifty.
2. For each, define three to five real seed queries from the product's actual attributes.
3. Harvest autosuggest across Amazon, Flipkart, and Google for each seed. Deduplicate to one working set.
4. Trend-check the set on Google Trends, geo=IN, 90 days. Cut flat and negative.
5. Gate on attributes. Anything the SKU cannot honestly claim comes out.
6. Produce the keyword block — three title phrases plus a filled backend field — and ship it in the CSV output.
7. Snapshot the vocabulary. Next week, re-run and diff. That diff is the trend detector, and it is worth more than any single week's list.

The first week produces a keyword list. The second week produces a trend signal. Do not promise anyone trends before that second snapshot exists.

---

## 9. Anti-patterns

- Asking the model for search volume. It will answer, and the answer will be invented.
- Ranking candidate keywords by volume and cutting for relevance afterwards. Invert it: relevance gates, volume orders.
- One keyword block for both marketplaces.
- Treating a single week's new term as a trend.
- Filling the Amazon backend field with title words.
- Adding festival modifiers during the festival.
- Refreshing keywords inside the listing-creation path, where a failed harvest blocks a customer's publish.

---

## 10. Decisions to settle

- [ ] Public-side only for MVP, or require Brand Analytics exports? (my read: public-side, Brand Analytics optional)
- [ ] Buy one paid tool seat for validation, or build the harvest ourselves? (my read: build it — the harvest is our own data asset)
- [ ] Where is the line on marketplace SERP harvesting? Rate limits, seed count, user-agent posture.
- [ ] Does the keyword block and SEO score ship in CSV v1?
- [ ] Doc drift to fix: `architecture.md` and the pricing note describe a Keyword agent via LangGraph; the backend handover says there is no LangGraph at that seam. Implement as plain functions called by the generation step, and update both notes.