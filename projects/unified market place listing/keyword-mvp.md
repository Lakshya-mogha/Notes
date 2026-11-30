# Keyword MVP

How we build a keyword block using only the seller's own data and Amazon's own product APIs. No scraping, no third-party data, no ad account.

> **Data sources and the "is this keyword worth using" question have their own note: [[keyword-data-and-worth]] (30 November 2026).** It supersedes step 5 below in one respect. Amazon is moving keyword reporting into Data Kiosk and will retire the Reports API versions once they are onboarded.

## The job

A shopper types words into Amazon. If those words are not in our seller's listing, the listing does not show up. So we need two things: words that describe the product truthfully, and words that already exist in that category.

## Where the words come from

Three places, all of them authorized, none of them scraped.

1. The row the seller gives us. Brand, product, material, colour, occasion, sleeve, fit.
2. Amazon's product type definitions. Their official field names and allowed values, per product type.
3. Amazon's catalog keyword search. Tells us whether a phrase is in use in that category, and roughly how many products carry it.
4. For sellers with Brand Registry, Amazon's Brand Analytics reports. Real query volume, clicks and purchases, per query.

Everything below is from the published Amazon SP-API specs, which I read directly rather than working from memory.

## Step 1. Find the product type

```
GET /definitions/2020-09-01/productTypes
    ?itemName=<listing title>
    &marketplaceIds=A21TJRUUN4KGV
```

Give it the title and it returns the product type Amazon would assign. You can also pass `keywords` to search product types by name, but not both in the same call, the spec says they are mutually exclusive.

Rate limit on this endpoint is 5 requests a second with a burst of 10. That matters for batch CSV imports, not for single products.

## Step 2. Read the attribute schema for that product type

```
GET /definitions/2020-09-01/productTypes/{productType}
    ?marketplaceIds=A21TJRUUN4KGV
    &requirements=LISTING
```

What comes back is the schema: every attribute name for that product type, which are required, which are recommended, and the allowed values for each.

For a kurta you get fields like fabric type, sleeve length, pattern, occasion, fit, and neck style, each with its legal values. This is the vocabulary we were about to scrape for. Amazon publishes it.

It is also the thing Amazon matches on, which means filling these attributes correctly and doing keyword work well are the same job, not two jobs.

## Step 3. Turn attribute values into candidate phrases

Mostly templates, because templates cannot be wrong. For a cotton kurta set with three-quarter sleeves, festive occasion, straight fit:

| Template | Resulting phrase |
| :--- | :--- |
| product type | cotton kurta set |
| product type + gender | cotton kurta set for women |
| material + product type + gender | cotton kurta set for women |
| sleeve + product type | three quarter sleeve kurta set |
| occasion + product type | festive kurta set |
| fit + product type | straight fit cotton kurta set |

Then the model does two things templates cannot. It rewrites each one the way a person would actually type it, and it proposes a few phrasings from its own knowledge of that category.

One rule on the model output: every phrase has to map back to an attribute value the row actually has. If it cannot point at the attribute, it does not get in. That kills the invented-keyword problem without needing a validation service.

## Step 4. Check the phrase exists in the category

```
GET /catalog/2022-04-01/items
    ?marketplaceIds=A21TJRUUN4KGV
    &keywords=<candidate phrase>
```

Read `totalResults` from the response.

| Result | Meaning | Action |
| :--- | :--- | :--- |
| Some results | Sellers in this category use these words | Keep |
| Zero | Nobody lists this. Usually dead phrasing or a typo | Flag unverified |

This is the step that makes the whole thing reliable, and it is an official endpoint with a countable answer, not a page that changes shape under us.

One exception, and it matters. A festival or new-season phrase will return zero on its first sighting because nobody has listed it yet. Those get kept as unverified rather than dropped, otherwise we would filter out exactly the terms that are about to matter.

## What this proves, and what it does not

On its own, the catalog check proves the phrase is real and in use in that category. It does not prove that buyers type it.

That gap closes in step 5, but only for sellers who have Brand Registry. For everyone else the output is labelled honestly: phrases matched to your product's attributes and already in use in your category, not high-volume keywords.

## Step 5. Pull the seller's own query data, when they have Brand Registry

Amazon does expose buyer query data through the same SP-API authorization. Not through a special keyword endpoint, but through the Reports API. I checked their published report type list and the report schemas behind it.

| Report type | Fields that matter to us |
| :--- | :--- |
| `GET_BRAND_ANALYTICS_SEARCH_QUERY_PERFORMANCE_REPORT` | `searchQuery`, `searchQueryVolume`, `searchQueryScore`, plus impressions, clicks, cart adds and purchases, each with the seller's own count and share |
| `GET_BRAND_ANALYTICS_SEARCH_TERMS_REPORT` | `departmentName`, `searchTerm`, `searchFrequencyRank`, `clickedAsin`, `clickShare`, `conversionShare` |
| `GET_BRAND_ANALYTICS_SEARCH_CATALOG_PERFORMANCE_REPORT` | The same funnel at ASIN level |
| `GET_SALES_AND_TRAFFIC_REPORT` | Sessions and page views per ASIN. Works without Brand Registry |

`searchQueryVolume` is the important one. It is an official demand number attached to a real query string, and it arrives with clicks and purchases beside it, so we learn which queries convert and not just which exist.

This turns the keyword block from "phrases that exist" into "phrases that exist, with the seller's own volume and conversion behind them."

**Trend, defined properly.** Pull the search terms report weekly and compare `searchFrequencyRank` week over week. A rank that improves two weeks running is a term gaining demand in that department. Same comparison works on `searchQueryVolume`. That is what "trending right now" means from here on, and Amazon supplies it rather than us inferring it.

**The gate.** These are Brand Analytics reports, so the seller must have Brand Registry. A seller without it gets an error or an empty report. The connect flow needs to record brand registration status at OAuth time and route accordingly.

**Verified how.** Against Amazon's published report type list and their published report schemas on GitHub. Not against a live report, since we have no seller credentials yet. The first real pull should confirm how granular `searchQueryVolume` actually is, because Amazon sometimes buckets volume figures.

**Worth noticing.** These reports are per seller. Fifty connected sellers in one category, each pulling top search terms weekly, becomes our own cross-brand view of what is being searched in that category. That is the compounding data asset, and it costs nothing extra because the seller has already connected.

## Where the output goes

**Amazon.** Two or three phrases for the title, front loaded, since the title carries the most indexation weight. Everything else that is not already in the title goes into the backend search term field, which is a single field around 249 bytes. The rules engine enforces the byte limit and rejects title words repeated there, because repetition wastes budget without adding indexation.

**Flipkart.** No hidden keyword field exists. Weight sits in title, brand, category, and structured attributes. So the Flipkart output is a clean title plus every attribute filled from their category schema. We have not verified a Flipkart keyword search endpoint, so we cannot check phrases there. Title phrases for Flipkart come from the Amazon-validated set for now, and that gap should be written down rather than quietly assumed.

## Cost of a product

One product type lookup. One schema read, cacheable per product type, so free after the first product in that type. One catalog check per candidate phrase, roughly eight to twelve phrases. Call it a dozen API calls per product, all under the seller's own authorization.

Cache the product type schemas. They change when Amazon changes them, not per product, so a weekly refresh is plenty and it removes most of the call volume.

Reports are per seller, not per product, so they do not scale with catalogue size. Three report requests a week per brand-registered seller, each one a create, a poll, and a download. That is cheaper than the per-product work by an order of magnitude, which is the argument for preferring them wherever they are available.

## What we are not building

| Not now | Build it when |
| :--- | :--- |
| Third-party keyword data | A customer asks for competitor keyword matching, and pays for it |
| Ad account and sponsored ads search term reports | A customer is running ads. Brand Analytics above covers most of what we need without it |
| Browser scraping of any kind | Never as a runtime dependency |
| Cross-seller trend aggregation | Several sellers in the same category are connected and their reports overlap |

## Open questions

- Do we detect the product type from the title automatically, or ask the seller to pick from a short list? Automatic is free but can misclassify an unusual item.
- Do recommended attributes go into the phrase set, or only required ones? More phrases means better coverage, but a higher chance of describing something the product is not.
- Flipkart title phrases: generated from their category schema, or reused from the Amazon set until we have something better?
- How does the connect flow establish Brand Registry status? Asking the seller is unreliable. Pulling the search terms report and seeing whether it errors is the honest test, and it needs handling either way.
- What is the SEO score built from? Attribute coverage, phrase placement, and now `searchQueryVolume` where it exists. Three different weightings depending on whether the seller is brand registered, or one score that ignores volume entirely?
- Does the keyword block get regenerated when new weekly report data lands, or only when the seller asks? Regenerating silently would mean the listing drifts without the seller knowing.

laub-3aem-m7jo-bgh4-rwmq-kyvk-ua

7xhv-phcw-x77t-hkl5-yt37-v4ll-34

yor3-vffs-jjet-qbwf-vjcm-brdm-z4

ykha-b52a-rrkn-ko55-sfmm-axez-gi

54aq-ppjr-whl4-u2im-u5yy-rd67-je

m6vo-ltlx-dntq-6bmb-ilsq-wfo6-3i

oz26-44mm-mv7u-scm2-244a-urbo-tu