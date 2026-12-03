# Keyword data: where the numbers come from, and how we decide a word is worth using

Short answer to the two questions. The numbers exist in a handful of official places, and only some of them are open to every seller. The decision about whether a keyword is worth using does not need a volume number at all, and that is the part we should build first.

I checked this against Amazon's own documentation today, not from memory. Several things in our earlier notes need correcting, so start there.

## What changed

Amazon moved keyword reporting into Data Kiosk, a GraphQL reporting API that sits beside the old Reports API. The seller analytics dataset inside it exposes a search group with one row per keyword: `queryKeyword` plus impressions, clicks, cart adds and purchases. You can ask for two years of history, at day, week or month granularity, in one query. Data lands about 34 hours after the day ends.

That is better than the report we planned on, with one exception. The old Search Query Performance report carries a field named `searchQueryVolume`, a demand number attached to the query. The Data Kiosk version does not have that field. It gives counts of impressions and clicks for your own ASINs instead. So if we want a volume number, the report is still the only place it exists. If we want to know how a keyword performed for us over time, Data Kiosk is the better feed.

Amazon also states that Reports API reports will be deprecated once they are onboarded to Data Kiosk. We should not build a new integration on the Reports API today unless we specifically need `searchQueryVolume`.

And Product Opportunity Explorer, which is Amazon's own free keyword research screen for sellers, is not an API. It shows search volume, click share and conversion rate per search term inside a niche, refreshed weekly. Amazon's Seller Central announcement lists India among the stores that got it. A seller can read it. We cannot, and there is no documented export. Keep that in mind, because it means the seller may already have a better number than we can produce, for free.

## Where a keyword number can legally come from

| Source | What it gives | Who can use it | India |
| :--- | :--- | :--- | :--- |
| Data Kiosk, seller analytics, search group | Per keyword, for your own ASINs: impressions, clicks, cart adds, purchases, two years back | Any seller who authorises our app, subject to the access level below | Yes |
| Search Query Performance report | Per keyword for named ASINs, including `searchQueryVolume` | Sellers with Brand Registry and the Brand Analytics role | Yes |
| Search Terms report | Top search terms by department, search frequency rank, top three clicked ASINs with click and conversion share | Brand registered sellers who are a brand representative | Yes |
| Product Opportunity Explorer | Search volume, click share, conversion rate per term, per niche | Sellers, in the browser, free, no export | Yes |
| Ads search term report | Queries that triggered spend and converted | Sellers running ads | Yes |
| Google Ads keyword planning API | Average monthly searches, twelve months of monthly values, competition index, bid range, per keyword, geo targeted | Us, from our own Google Ads account, no seller access needed | Yes, geo target 2356 |
| Product type definitions | The attribute names and allowed values Amazon matches on | Every seller | Yes |
| Catalog Items keyword search | Whether a phrase is in use, how crowded it is | Every seller | Yes |
| Jungle Scout API | Monthly search volume, competition counts, keyword lists per ASIN | Enterprise contract | Yes, IN is a supported store |
| Helium 10 API | Similar keyword data | Enterprise plan only | Not stated per store |
| Flipkart | Nothing on keywords, no matter which route you take | Nobody outside Flipkart's own extension | Not available |

Two rows deserve a warning. The third party APIs are not a product dependency. They are licensed to us as a subscriber, priced per seat or per contract, and using them to produce numbers we then hand to our own customers puts someone else's data in our product. Buy one seat to sanity check our output during build. Do not wire it in.

And Flipkart is unchanged from our October check. Its seller API covers listings, orders and settlement reports, and none of the report types we reviewed carry keyword, impression or traffic data. Seller Lens, its own browser extension, does show query demand, but it is for the seller sitting at the browser, not for a service.

## The gate nobody should assume

The Reports version of this data requires Brand Registry. The Data Kiosk version documents no such requirement. Its guide describes two access levels, and the one that covers the search group is called sales and traffic access, which is the same role an ordinary seller already grants for basic sales and traffic reporting. The schema file confirms it: the entire analytics view is guarded by one right, `analytics_sales_and_traffic_view_pa`, and the search fields carry no separate permission.

I am not going to claim the gate is gone, because the obvious test has not been run. But if it is gone, the single biggest limitation in our keyword plan disappears, and every seller gets per keyword impressions and purchases instead of just the brand registered ones.

Make that the first thing we test with a real connected account. Create the Data Kiosk query for last month, ask for the search group, and see whether a non brand registered seller gets rows or an error. Everything downstream depends on the answer.

## Data Kiosk in plain terms, and who it works for

Data Kiosk is a reporting endpoint on Amazon's seller API. Instead of asking for one of forty fixed report types and downloading a file, we send one GraphQL query describing exactly the fields and date range we want, and Amazon hands back a document in JSON Lines format. Three calls: create the query, check whether it finished, download the document.

It is always about one seller, the one who authorised our app. The seller grants a role, we send the query on their behalf, and the rows describe their own catalogue. Two access levels exist. Sales and traffic covers sales, traffic, promotions, account health, search, reviews, defects and returns. Sales and lending adds money movement.

Region is not a problem. Data Kiosk runs in every seller API region, and Amazon India sits in the Europe region, so one integration covers it.

Some hard edges worth designing around. Documents expire after 30 days, so we store what we pull. Only one request can be in flight per query, per seller, per application at a time. There is no scheduling and no queue, so we drive the cadence ourselves. Data for a day is ready about 34 hours later. And if our app is not authorised for a store, the query fails with an unauthorised marketplace error rather than returning empty.

## We cannot get category wide trending keywords from it

This is the limit to say out loud before anyone promises a trending keyword feature.

The search group returns a row for each keyword where that seller's own ASINs received impressions. Rows exist because the seller appeared on that query. If a seller has never shown up for a term, the term is not in the data, no matter how many people search it. So the trend we can show is the seller's own trend: this keyword gained impressions for you, this one lost purchases. Useful, and honest, and not the same thing as what the category is searching for.

What we can build from it, without overreaching: rank keywords by purchases per keyword for that seller, compare week over week or year over year using the built in benchmarking, and flag terms where impressions are high and purchases are zero. That last one is a good alert. It usually means the listing did not match what the shopper typed.

Category wide discovery is a different source with its own gate. The next section covers it.

Product Opportunity Explorer is the other route. It shows search volume, click share and conversion rate per search term inside a niche, refreshed every week, and it covers India. It is a browser screen with no API and no documented export, so the seller can read it and we cannot.

There is one more path, and it is the only one that ends in an asset we own. Every connected seller's search rows are per seller. Fifty sellers in one category, each pulled weekly, add up to a view of what that category searched for, built from data Amazon gave us legitimately, with no scraping and no third party. That takes time and customers, which is why we lean on the Search Terms report first.

## Market wide trending keywords, and the one source that has them

There is a source for what a whole category searches for. It is not Data Kiosk. It is the Brand Analytics Search Terms report, and as far as I can find it is the only official feed of market level search demand that a seller can pull through an API.

One row of that report is a search term, a department, and one clicked ASIN. The same term appears up to three times, once for each of the top three clicked products. Each row carries four things that matter:

- `searchFrequencyRank`, which is where the term sits by search count inside that department.
- `clickShare` and `clickShareRank` for that ASIN, meaning the fraction of the term's clicks that product took.
- `conversionShare` for that ASIN, meaning the fraction of the term's purchases that product took.

`departmentName` is Amazon's own grouping. Rows come both for the whole store as "Amazon.com" and for named departments such as Beauty or Clothing. Filter to the department your product belongs to and you are looking at that category's search demand, not the seller's own catalogue.

Trend is a comparison, not a field. Pull the report weekly with `reportPeriod` set to WEEK, store every row, and diff two pulls. A term whose rank number went down is a term gaining demand. A term present this week and absent last week is new. A term where click share moved to a different ASIN is a competitor gaining. That is the whole trend engine, and its input is Amazon's own ranking, so we never invent a volume number.

What it needs: Brand Registry, the Brand Analytics role, and brand representative status. The last one is the tight gate. Ask during connect, then confirm by requesting the report and reading the error, because asking the seller is unreliable.

So the segments are not equal, and the product should say so:

| Seller has | Market trending keywords | Own keyword performance | Attribute vocabulary |
| :--- | :--- | :--- | :--- |
| Brand Registry plus brand representative | Yes, weekly rank movement by department | Yes | Yes |
| Brand Registry only | No | Yes, if the Data Kiosk gate is open | Yes |
| Neither | No | No | Yes |

That table is a product decision, not a footnote. If marketing keywords are the thing we sell, then brand representative status is a qualification at signup, not a nice to have.

## How a trending term turns into a listing edit

Three moves, in this order.

A term that is rising and matches a real attribute is a candidate for the title this cycle. Give it lead time. A listing needs a few weeks to index, so a festive term added during the festive week is money spent on traffic we cannot rank for.

A term that is rising but does not match any attribute is not a keyword. It is a product idea, or a content idea. Putting it in the title buys impressions for something we do not sell, and the click-through decay afterwards costs more than the impressions were worth.

A term where a competitor holds the click share and we sell the same thing is the gap worth attacking. That is the row to show a seller first, because the action is a specific listing edit and the expected effect is their own click share moving on the next pull.

The order matters. Attribute fit filters, then trend orders. Reversing it fills the title with popular words that describe someone else's product.

## What "worth using" actually means

Forget volume for a moment. A keyword is worth using if four things are true, and we can check three of them without any special data.

**One. We can claim it honestly.** The phrase must map to an attribute the product actually has: fabric, occasion, sleeve, fit, pattern, colour, pack size, gender. If we cannot point at the attribute, the phrase does not go in. This is the rule that stops the whole feature from becoming a keyword generator that buys impressions for things we do not sell. It is also free, because the product type definition tells us the legal attribute values and the seller's row tells us which ones are true.

**Two. Somebody already lists it.** Amazon's catalog search answers this in one call. A phrase that returns results means sellers in that category use those words. A phrase that returns nothing is either dead phrasing or a season modifier nobody has listed yet. Both are useful answers, and they lead to different action. Dead phrasing is dropped. A season modifier is kept and marked unverified, because dropping it would remove exactly the terms that are about to matter.

**Three. The shelf matches our price.** This is the check almost nobody does, and it is the one that decides whether a keyword makes money. Take the top results for the phrase, look at their selling prices, and compare with our price. A shopper typing "cotton kurta set under 500" is buying at a price point. If our product is 1,400, that phrase will take clicks and return nothing. The check is cheap: catalog search gives us the ASINs, the pricing API gives us their featured offer prices, and we compare medians. I have not yet confirmed that the pricing call works for ASINs we do not sell, but repricing tools depend on exactly that, so it is worth one test call.

**Four. It converts for us.** This is the only check that needs measured data, and it only exists after the listing has been live. Read the search group in Data Kiosk, look at impressions and purchases per keyword, and keep the terms that bought something. This is also the check that closes the loop, and it is worth more than any estimate we could produce before publishing.

Order the output by what we actually know. Measured conversions first. Then phrases with more specific attributes, because a longer phrase with three true attributes is a smaller, safer bet than a two word category term. Then price fit.

## The honest position for sellers with no measured data

Most sellers we will onboard will not have keyword numbers we can read. We should say so in the product rather than dress up a substitute.

What we can honestly tell them: these phrases describe your product truthfully, they are in use in your category, and the products ranking for them sell near your price. What we cannot tell them: how many people search each phrase. We should not put a score on it either, because a score implies a measurement. Label the block as matched to your attributes, not as high volume.

That is still a real improvement over what most of these sellers do today, which is copy a competitor's title.

## The cheapest version, in build order

1. Seeds from the seller's own row. Product type, product type plus gender, material plus product type, occasion plus product type.
2. Attribute map. Every candidate phrase must point at a real attribute value, or it is rejected before it reaches the rules engine.
3. Catalog presence check. One call per phrase, three outcomes: crowded, empty, thin but on category.
4. Price band check on the top results for the surviving phrases.
5. Output three title phrases, the rest into the backend field, deduped, under the byte limit.
6. Data Kiosk connector, as soon as we know whether the gate applies. This turns the block from a guess into a measured set for whoever has data.
7. Search Terms report pull, weekly, for sellers with brand representative status. This is the marketing layer: category terms, their rank, and who is taking the clicks. The trend appears on the second pull.

Steps one to five are the listing. Steps six and seven are what makes the keyword set current instead of one shot. Do not build seven before five ships, because a trend table with no listing edit attached is a dashboard nobody uses.

There is one optional insert. For sellers who will never reach step seven, stages A and B below give a vocabulary and a direction signal. They slot in between steps three and four, and they add ordering, not truth.

## The dataset and web trend route, assessed

I checked this instead of assuming. There is no Amazon keyword dataset on Hugging Face or GitHub that we could use for listing work.

On Hugging Face, searching datasets for amazon, keyword, search terms and ecommerce keywords returns review corpora and NLP test sets. The largest relevant one is `McAuley-Lab/Amazon-Reviews-2023` with about 229,000 downloads: review text, star ratings and product metadata, mostly US. Nothing carries search volume per term. That corpus is useful for one thing only, which is how buyers describe a product in their own words, and it describes American buyers.

On GitHub, searching for Amazon keyword datasets returns tools rather than data. The popular repositories are agent skills, listing optimisers, and scrapers that call someone else's paid API. Using one means inheriting both the scraping and the subscription.

On Kaggle, searching for amazon keywords dataset returns 26 results, and every one is a product or review sample from a data vendor. Datafiniti and PromptCloud put a sample of their paid catalogue on Kaggle and sell the rest. Nothing there holds queries or volumes either.

There are two research datasets worth knowing, both released by Amazon science, and neither has volume. The Shopping Queries dataset, `amazon-science/esci-data`, contains 48,300 unique real Amazon queries in its reduced version and 130,652 in its full version, each paired with products and a relevance label of Exact, Substitute, Complement or Irrelevant. It is English, Japanese and Spanish, so no India. Its value is different from what we wanted: it is labelled data for testing whether a phrase actually matches a product, which is the check we were going to do by hand. The other is `McAuley-Lab/Amazon-Reviews-2023`, review text and metadata, useful for how buyers describe a product and for defect language.

So the dataset half of the idea does not exist in the form we hoped. Nothing public holds Amazon search volume, and the public query corpora stop at the US, Japan and Spain. The trend half does exist, but each source measures something different from what we need. Here is what each one actually returns.

| Source | What it returns | What it is not |
| :--- | :--- | :--- |
| Google autosuggest, `gl=in` | Real phrasing shoppers type, India locale, free over plain HTTP | No volume, no marketplace context. Amazon shoppers phrase things differently |
| Google Trends, `geo=IN` | Relative interest, 0 to 100, sampled, slope over a window | Not a search count, not Amazon demand, no official API, rate limited |
| GA4 `searchTerm` | Terms typed into the seller's own website search, if they have it switched on | The seller's site, not Amazon. Small volumes, brand biased |
| GA4 `sessionGoogleAdsQuery`, `firstUserGoogleAdsQuery` | Google Ads queries that converted for that seller | Only exists if the seller runs Google Ads, which we assume they do not |
| GA4 organic | Nothing. GA4 has no organic query dimension | Google stopped passing query data years ago |
| Amazon catalog search | Whether a phrase is in use in the category, and how crowded | No demand, and the count is an estimate |

GA4 needs a second OAuth from the seller and read access to their Google account, which for a D2C brand is often held by their agency. That is a real consent surface for a signal that describes their website rather than the marketplace.

## What GA4 actually provides, field by field

GA4 is event level analytics on the seller's own website or app. It has nothing to do with a marketplace, and it is keyed to a Google Analytics property that the seller owns.

The dimensions that matter to keyword work, with what each one really holds:

- `searchTerm`, the term typed into the site's own search box. Google's own description says it is populated by the `search_term` event parameter and is automatically populated when Enhanced Measurement is on. If the store has no working site search, this dimension is empty.
- `sessionGoogleAdsQuery`, `firstUserGoogleAdsQuery` and `firstUserGoogleAdsKeyword`, the Google Ads query and keyword that produced a session. Paid traffic only.
- `sessionSource`, `sessionMedium`, `pagePath` and `landingPage`, what brought the session and which page it landed on. Traffic from Amazon arrives as a plain referral. Amazon does not pass the search query in the outbound link, so no GA4 field can tell us which Amazon keyword produced a visit.
- Key events, so we can see which landing pages actually convert.

There is no organic query dimension. The only organic search data in GA4 is `organicGoogleSearchClicks` and `organicGoogleSearchImpressions`, two metrics that require the property to be linked to Search Console. Google stopped passing query strings for organic search years ago, so no setting brings them back.

Mechanically, we call the Data API `runReport` with a bearer token from the seller's OAuth grant. Quotas per property are 200,000 core tokens a day, 40,000 an hour, 14,000 per project per property per hour, and 10 concurrent requests. Thresholding, where Google withholds rows to protect small groups, applies to `userAgeBracket`, `userGender`, `brandingInterest`, `audienceId` and `audienceName`, and not to `searchTerm`.

History is short. Event and user data retention is 2 or 14 months on a standard property, and property size L and XL are capped at 2 months. Aggregated reports survive longer, but anything row level beyond the retention window is gone unless the seller exports to BigQuery, which exports raw events unsampled into their own project at their own cost.

If we are going to ask a seller for a Google connection, the better first ask is Search Console, not Analytics. The Search Console API returns actual query strings, one row per query with clicks, impressions, click through rate and average position, paginated. That answers "what do people type and what do they click" for their website. GA4 answers "what do they do once they arrive".

## The one place a real volume number is available to us

Google Ads has an official keyword planning API, and I checked the message definition rather than the marketing pages. `KeywordPlanIdeaService` has two calls we would use: `GenerateKeywordIdeas`, which takes seeds and returns related keywords, and `GenerateKeywordHistoricalMetrics`, which takes a list of keywords we already have and returns metrics for each.

Per keyword it returns:

- `avg_monthly_searches`, the approximate monthly searches averaged over the past twelve months.
- `monthly_search_volumes`, twelve monthly entries, so a year of history in one call.
- `competition` and `competition_index`, the index being 0 to 100.
- `low_top_of_page_bid_micros`, `high_top_of_page_bid_micros` and `average_cpc_micros`.

Geography is a request parameter. Google publishes the geo target list as a CSV, and India is criteria ID 2356, country level, active. Language is a separate constant.

Two things make this the most practical source we have found. First, the numbers are absolute enough to rank terms, not a 0 to 100 relative curve. Second, and more important, we call it with our own Google Ads account. The seller does not connect anything, does not grant a role, and does not see a consent screen. That is the opposite of every Amazon keyword source, where the gate is per seller.

What it does not tell us: whether anyone searches this on Amazon, whether it converts there, or whether the phrase suits our product. It is Google demand for the same words. The numbers are also approximations that Google rounds, so treat small values as a band rather than a count.

Getting access is an application, not a purchase. A Google Ads developer token with Basic access, an OAuth client, a manager account and an Ads account, all of which we can hold ourselves. No spend is required to read keyword planning data.

That changes stage B. Where we have a Google Ads account, use `GenerateKeywordHistoricalMetrics` on the candidate list and rank by `avg_monthly_searches`, with the twelve month series for slope. Where we do not, fall back to Trends with the anchor term. Label either one as Google search volume for India, never as Amazon volume.

## Trending keywords with no extra connection from the seller

This is the shape that works when the only things the seller grants are the marketplace connections they already have to make the listing at all.

The split is between the trend, which needs nothing from the user, and the fit, which comes from the marketplace they are listing on.

The trend comes from our own Google Ads account. `GenerateKeywordHistoricalMetrics` accepts up to 10,000 keywords in a single request, with a geo target and a language. India is geo target 2356. Each keyword comes back with an average monthly volume and twelve monthly values, which means the slope exists on the first call. We do not have to wait two weeks for a second snapshot to know whether a term is rising. That is the whole reason this fits the listing flow: a brand new user with no history and no analytics connection still gets a trend.

Access is Basic level, 15,000 operations a day against production accounts, granted by application. One call covers a category's entire candidate list, so the quota is not the constraint.

The fit comes from the marketplace connection the seller already gives us:

- Amazon. The product type definitions give the legal attribute values, the catalog search tells us whether a phrase is in use and what the shelf costs. If the seller also has Brand Analytics, the Search Terms report replaces our Google numbers with Amazon's own ranking, and that requires no new connection, only account status.
- Flipkart. The category schema gives attribute names and allowed values. There is no keyword field and no query data, so the output is a title plus filled attributes.
- Myntra and Nykaa. Attribute-only catalogue uploads. Same treatment as Flipkart.

So the keyword set is shared and the rendering is not, which is the platform asymmetry we already knew about. Amazon takes title phrases plus a 249 byte backend field. Flipkart, Myntra and Nykaa take title phrases plus attribute values, and there is nowhere to hide a term.

One honest line to keep in the product. The slope is Google demand for India, so it is the same number on every marketplace. Per marketplace demand only exists on Amazon, and only for brand representatives. Do not draw a trend per marketplace, because two of the three would be invented.

## How to make it fast enough to sit in the listing flow

Do not call Google per listing.

Build a category trend index on a schedule. For each marketplace category we support, take the category name and its attribute vocabulary as seeds, expand them through Google autosuggest, send the whole candidate list to Google Ads in one request, and store the volume and the twelve monthly values. Refresh weekly. That table is what the listing flow reads.

At listing time the work is a lookup and a ranking, not a fetch. Take the product row, resolve the category, pull the candidate terms for that category from our table, gate them on attribute fit against the marketplace schema, check Amazon presence and price band where the marketplace is Amazon, order by slope and volume, then render.

Two fallbacks matter. If a term the model proposes is not in our index, call Google once and cache it. If Google is unavailable, fall back to the last stored index and mark the block as computed from a stored snapshot rather than a fresh one. Never block a publish on a trend fetch.

## The flow I would build, in stages, with labels on each

Yes, this can be built. The thing to get right is that each stage states what it measured, so a seller never reads a Google number as an Amazon number.

Stage A, vocabulary. Take three or four seeds from the product row, run them through Google autosuggest with `gl=in` and `hl=en`, expand with modifier suffixes, and dedupe. Free, no auth, fast, and it produces real shopper phrasing including Hinglish and regional transliterations.

Stage B, direction. Rank the survivors by demand. With our own Google Ads account, call `GenerateKeywordHistoricalMetrics` and use `avg_monthly_searches` for the order and the twelve monthly values for slope. Without it, fall back to Google Trends with `geo=IN` over a 90-day window, five terms per request, always including one fixed anchor term per category, because Trends normalises each request to its own maximum and the numbers are otherwise not comparable across weeks.

Stage C, reality check. For every phrase that survived, ask Amazon's catalog whether the phrase is in use and what the shelf price is. This is the stage that keeps the flow honest, because Google will happily hand us phrases that nobody lists on Amazon or that sell at a third of our price.

Stage D, optional. If the seller connects Google Analytics, read `searchTerm` to learn what their own customers type into their site. Useful vocabulary, no volume.

Stage E, only for brand representatives. The Search Terms report. This is the only stage that measures Amazon search demand, and it supersedes A and B wherever it exists.

Run A to C for every seller, no exceptions. Add D where the seller connects Google. Add E where the seller qualifies. Label the block with what was used: "matched to your attributes, direction from Google Trends" is honest, "trending keywords" is not.

One thing to decide out loud, because it is the same question we already answered for Amazon. Stages A and B read Google endpoints that were built for browsers, not for programs. There is no official Trends API, the suggest endpoint is undocumented, and both throttle. It is a different risk from scraping a marketplace we have a seller contract with, since we have no such relationship with Google, but it is still automated access at volume. Keep it rate limited, keep it seed scoped, and write the posture down so nobody expands it quietly.

## One official source that looked perfect until I checked the store list

The Customer Feedback API returns review and return topics per browse node, with month on month trends and customer snippets, and it maps an ASIN to its browse node. It is exactly the category language source we would want, and it is official.

Then the page lists the stores: United States, United Kingdom, France, Italy, Germany, Spain and Japan. India is not one of them. It is also English only.

That is the general lesson worth keeping in the design review. Check the store list on every endpoint before it goes into a plan, because an API that covers seven stores reads as available in a summary table.

## What we should not do

Do not scrape Amazon or Flipkart. It conflicts with the constraint we already agreed on, and it puts the whole product at risk for a number we can get officially.

Do not buy third party keyword data as a dependency. One validation seat, no more.

Do not ask the model for search volume. It will answer confidently and the number will be invented. Let it propose and classify phrases, and let it never produce a quantity.

Do not promise Flipkart keyword data. There is none, and the only route is a seller tool we cannot reach.

Do not ship a downloaded corpus as if it were marketplace data. A review corpus or a scraped keyword list cannot say what anyone searched, and presenting one next to an Amazon report makes the honest numbers look equally soft.

Do not treat a Google Trends slope as a listing decision on its own. It is an input to the order of candidates, never a reason to include a phrase that fails the attribute check.

## Open questions

1. Is brand representative status a requirement at signup, or do we sell marketing keywords only to the sellers who happen to have it. This decides whether the feature exists for the customer base we are targeting.
2. Does Data Kiosk return search rows for a seller without Brand Registry. If it does, the own-catalogue layer covers everyone and the Search Terms report is only the marketing layer on top.
3. Do we keep the Reports API path at all, given it is being retired, or do we accept losing `searchQueryVolume` and move everything else to Data Kiosk.
4. Does the pricing call return offers for ASINs we do not sell. If it does, the price band check is nearly free.
5. Catalog result counts are Amazon's estimate, not a count. Do we show them as crowding, or keep them internal so nobody reads them as demand.
6. Do we open our own Google Ads account and apply for Basic developer access, so keyword volume needs nothing from the seller. If yes, that is the demand column for every seller who has no Amazon data, and it is the cheapest real number we can get.

## Sources checked today, 30 November 2026

- Report type list: https://developer-docs.amazon.com/sp-api/docs/report-type-values
- Analytics report details, including roles and India availability: https://developer-docs.amazon.com/sp-api/docs/report-type-values-analytics
- Data Kiosk API, including the deprecation note for Reports: https://developer-docs.amazon.com/sp-api/docs/data-kiosk-api
- Seller analytics dataset guide: https://developer-docs.amazon.com/sp-api/docs/seller-analytics-dataset-guide
- Seller analytics GraphQL schema: https://github.com/amzn/selling-partner-api-models/blob/main/schemas/data-kiosk/analytics_sellerAnalytics_2025_03_31.graphql
- Catalog Items OpenAPI model, for the estimated result count and the 1,000 ASIN cap: https://raw.githubusercontent.com/amzn/selling-partner-api-models/main/models/catalog-items-api-model/catalogItems_2022-04-01.json
- Search Terms report schema, for the exact field names: https://raw.githubusercontent.com/amzn/selling-partner-api-models/main/schemas/reports/sellingPartnerSearchTermsReport.json
- Jungle Scout API endpoints and supported stores: https://support.junglescout.com/hc/en-us/articles/21641823937943-API-Endpoint-Descriptions
- Product Opportunity Explorer overview, Amazon published PDF: https://m.media-amazon.com/images/G/01/sell/guides/Product_Opportunity_Explorer_Overview.pdf
- Customer Feedback API, for the store list that excludes India: https://developer-docs.amazon.com/sp-api/docs/customer-feedback-api
- GA4 dimensions reference, for `searchTerm` and the Google Ads query dimensions: https://developers.google.com/analytics/devguides/reporting/data/v1/api-schema
- Hugging Face dataset search API, queried for amazon, keyword, search terms, ecommerce keywords: https://huggingface.co/api/datasets?search=amazon
- GitHub repository search API, queried for amazon keyword datasets: https://api.github.com/search/repositories?q=amazon+keyword+research
- Kaggle dataset search, 26 results, all vendor samples: https://www.kaggle.com/search?q=amazon+keywords+dataset+in%3Adatasets
- Amazon Shopping Queries dataset, queries with ESCI relevance labels, no India: https://github.com/amazon-science/esci-data
- Google Ads API keyword metrics message, for the exact field names: https://raw.githubusercontent.com/googleads/google-ads-python/main/google/ads/googleads/v26/common/types/keyword_plan_common.py
- Google Ads geo target list, India is criteria ID 2356: https://developers.google.com/google-ads/api/data/geotargets
- GA4 Data API quotas, for the token and concurrency limits: https://developers.google.com/analytics/devguides/reporting/data/v1/quotas
- GA4 data retention, 2 or 14 months, L and XL properties capped at 2: https://support.google.com/analytics/answer/7667196
- Search Console Search Analytics query reference, the endpoint that returns query strings: https://developers.google.com/webmaster-tools/v1/searchanalytics/query

Related: [[keyword-mvp]], [[keyword-research-methods]], [[v2-competitor-research]]
