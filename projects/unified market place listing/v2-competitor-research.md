# V2 competitor research

## The short version

We can name a seller's competitors, track their prices, discounts, content, sales rank and rating counts on every marketplace we connect, and on Amazon we can also show which search terms a competitor is taking clicks on. What we cannot do is produce query volume for Flipkart, Myntra or Nykaa. Flipkart does show its own sellers query demand, keywords, traffic and sales rank, but only inside Flipkart's browser extension, and that data is not available to us.

The way we beat Helium 10 on trust is not by estimating better. It is by never adding an estimate of our own. On Amazon we sit inside the seller's account, so we read the reports that Helium 10's numbers are checked against. Everywhere else we show only what we can point at on a page.

## Why Helium 10 is trusted, in their own words

This matters because it tells us what we have to match.

Bradley Sutton, their VP of Education and Strategy, wrote it out in April 2022 and the article is still on their site. Amazon used to expose a search volume figure that Helium 10 pulled directly, and that sellers could not see on the front end of Amazon. In 2018 Amazon closed it off. Helium 10 rebuilt the number as an algorithm that takes the most recent week's velocity and projects it out to a thirty day estimate, built on the historical data Amazon had previously made available plus newer data points Amazon released.

In their words, it was never meant to claim these are the exact searches in the last thirty days. It is an estimation. Amazon's own Brand Analytics is the best way to check whether they are in the ballpark, and they say plainly that week by week it will not line up exactly.

So the product sellers trust is a projection. It is trusted for two reasons. It is consistent week to week, so movement is comparable. And it covers far more terms than any single Amazon report can, because Helium 10 maintains its own keyword index.

Accuracy in their case means close enough to Amazon's own numbers to make the same decisions. It does not mean correct.

We cannot copy the index. But we can take a stronger position on accuracy, because the seller's authorisation gets us the original reports, and Amazon publishes the competitive part alongside them. See the next section.

## What Amazon gives us that sellers pay Helium 10 for

Two reports, both through the SP-API under the seller's existing authorisation, both requiring Brand Registry, both available in India.

The Search Terms report gives, for the most popular search terms in a department, the three products that took the most clicks, each product's click share, each product's conversion share, and the term's search frequency rank. Amazon's help page for India describes it as showing how customers find the seller's own and their competitors' products. It is not restricted to our ASINs. It refreshes weekly. It also lists products that dropped out of the top three since the previous week, with their previous click rank.

That is the question Cerebro charges for, answered by the marketplace itself. Three limits go on the screen. It names the top three clicked products, not the top thirty. It covers the most popular terms rather than the whole index, and the API caps the dataset at roughly twelve million rows. And it requires the Brand Representative role, which is a person inside the brand, so a seller who outsources everything to an agency may not be able to grant it.

The Search Query Performance report gives, per query, total impressions, clicks, cart adds and purchases for the market, next to the seller's own count and share of each. That is how we say this query produced 4,200 clicks and you took 130 of them, with a number we did not invent. It runs weekly, monthly and quarterly, and the monthly variant carries seventeen months of history, so a brand can be given a year of context the day it connects.

Everything else about a competitor on Amazon is a plain catalogue read. The Catalog Items API returns title, images, attributes including bullet points, and sales rank for any ASIN. The Pricing API returns the competitive price, the number of offers and the sales rank for up to twenty ASINs per call, at half a request per second. So price, content and rank tracking needs no scraping and no third party.

## What each marketplace gives us

| | Competitor identity | Price and discount | Content and attributes | Rating count | Query demand | Access |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Amazon.in | API, catalogue wide | API | API, plus sales rank | API | Real, brand gated | SP-API, seller authorisation |
| Flipkart | None through the API | Page read, or seller input | Page read, or seller input | Page only | Flipkart's own extension, not ours | Seller API covers our own listings and orders |
| Myntra | Seller supplies the names | Page read | Page read | Page only | None | PPMP API v4, our own listings and orders |
| Nykaa | Seller supplies the names | Page read | Page read | Page only | None | Fynd extension over the seller panel |

The Flipkart row used to be our open question. It is now closed, and not in our favour. We checked three routes.

First, the listing API. `POST /listings/v3/product/search` takes a batch number, a mandatory `internalState` filter and an optional `searchText`, and returns up to twenty listings plus a total count. The allowed `internalState` values are ACTIVE, INACTIVE, READY_FOR_ACTIVATION, ARCHIVED and INACTIVATED_BY_FLIPKART. Those are states of a seller's own listings, including the state of being deactivated by Flipkart, which no seller can see on someone else's catalogue. So the endpoint filters our own catalogue, not the marketplace. A call with a live token would confirm it in an afternoon, but nothing should be planned on the hope that it behaves differently.

Second, reports. The Reports API has fifteen report types and we read all fifteen. They cover warehouse inventory and reconciliation, settlement, GST, sales, orders, returns, commission invoices and profit and loss. The words keyword, impression, traffic and competitor do not appear anywhere in that documentation. There is no competitor feed.

Third, the Affiliate API, which is the interesting one. It still documents a keyword search returning up to ten products with MRP, selling price and stock, and a full product feed and delta feed by category in batches of five hundred. That would have been a genuine competitor catalogue. But the search endpoint carries a deprecation notice, and the registration and FAQ pages both return 404 with no signup path anywhere on the site. It is documented and closed.

What Flipkart does have is its own extension, Seller Lens. It is free to install, Flipkart says over one lakh sellers use it, and it is rated 4.1. Flipkart's own page says it shows search query demand, the top products for a query, seasonal demand trends, sales rank, traffic, conversion, ratings, returns, keywords, buy now ranking, price history and expected settlement for any product on Flipkart, and estimates Flipkart selling potential for an image on Amazon, Meesho, Instagram and Pinterest. Our sellers tell us the free tier is too thin to be useful and the usable tier has to be bought. Either way it is first party, it lives in a browser, and it is not ours to pull or resell.

That is the shape of Flipkart. The seller will never have a data gap there. We will always have one.

Myntra is a different situation and we should stop implying otherwise. Their partner API v4 does four things. It accepts catalogue uploaded manually through their own portal, with one price across all sizes of a style. It accepts discount pushes with a six month date window and no past dates. It accepts facility wise inventory pushes, ten per call and a hundred calls a minute. And it carries orders, cancellations and returns. The words keyword, insight, report, analytics and traffic do not appear in that documentation at all.

Nykaa is not an API first marketplace. Onboarding runs through Fynd. Fynd drafts an introduction between the brand and Nykaa, Nykaa approves the brand, sends the agreement, and catalogs the products itself over twenty five to thirty days. Nykaa then issues a parent code and password, child vendor codes and a SKU dump. Fynd adds the Nykaa extension, logs into the seller panel with those credentials, maps the SKUs and pushes inventory. Nobody in that chain gets an analytics feed, and no third party has one.

## Where the competitor data comes from when the API has nothing

Flipkart, Myntra and Nykaa now share one problem, so they should share one answer. There are three possible sources, and we should choose one deliberately rather than drift into it.

The seller tells us the competitor set, as brand names or product URLs, and their own sense of the current price. This costs nothing, needs no permission, and works today. It is also the weakest, because a seller who already tracks their rivals closely would not need us.

We read the exact product pages the seller named, once a day, at low volume. Five rivals per SKU, a fixed URL list, no category crawling and no search results harvesting. This is the same act as a human opening five tabs, and it is what makes price history possible on those three marketplaces. It is still a page read, so it is a business decision rather than a technical one. My read is that a fixed list of seller named URLs at daily cadence is a different risk posture from the harvesting the earlier notes ruled out, and it is worth doing for these three marketplaces only, with the seller's written consent on the connect screen. If that is too much, they ship without price history and the screen says so.

We ask each marketplace for partner analytics access. Worth one email each, in parallel with the build. Flipkart has shown it will put demand data in front of sellers, so the question is not absurd.

Do not zero fill the missing cells. A Nykaa price tile showing zero, or an empty keyword table, reads as a broken product. The tile should say the marketplace does not publish this and stop.

## The competitor set, per marketplace

The first job is knowing who to watch, and this is the part most tools get wrong by asking the seller to type ASINs.

On Amazon we build the set ourselves. The Catalog Items search endpoint takes up to twenty phrases and returns matching items with brand and attributes, plus a total count. One caution, and it matters because we are selling accuracy. For a keyword search that count is described by Amazon as an estimated total, and paging stops at a thousand ASINs. So it is Amazon's estimate, not ours, it must be labelled as such, and it is only good enough to say how crowded a phrase is. The set itself comes from the brands that actually appear across the first few pages of results for the seller's own title phrases, ranked by how often they appear, not by opinion.

On Flipkart, Myntra and Nykaa the seller names five brands or five product URLs per SKU. Cap it at five. A competitor list of twenty is a research project, and research projects do not get used.

One judgement call to make once and keep. Competitors should be per SKU, not per brand, because a kurta set and a dupatta set have different rivals on the same shelf. Recomputing the set monthly is enough. Recomputing it daily makes the history useless, because the median price moves every time the membership moves.

## What we track, and what each field is worth

| Signal                    | What it tells the seller                                       | Amazon            | Flipkart                  | Myntra, Nykaa             |
| :------------------------ | :------------------------------------------------------------- | :---------------- | :------------------------ | :------------------------ |
| Price and discount depth  | Whether they are being undercut, and by how much               | API               | Page read or seller input | Page read or seller input |
| Availability              | Whether a rival runout is an opening                           | API               | Page read                 | Page read                 |
| Title, images, attributes | What rivals say that we do not                                 | API               | Page read                 | Page read                 |
| Sales rank                | How the category is moving, from the marketplace's own ranking | API               | Not published to us       | Not published to us       |
| Rating count movement     | A demand proxy where no rank exists                            | API               | Page read                 | Page read                 |
| Query share               | Which searches the money is on                                 | Real, brand gated | None                      | None                      |

Sales rank is the best demand signal on Amazon and it arrives in an API call, which removes most of the guesswork there. On the other three it does not exist, so rating count is the fallback. It is a cumulative counter shown on the page, so week over week change is a rough proxy for units.

Never convert it into a sales estimate. The moment we multiply reviews by a review rate we are inventing a number, and a seller who knows their own numbers will catch us. Treat the direction as the signal.

## Keywords, honestly

Three different products live under that one word, and mixing them is how a competitor research feature becomes a feature full of fiction.

Reverse lookup for a competitor. On Amazon, the Search Terms report gives this. Enter a rival ASIN and we return the terms where it appears among the three clicked products, with its click share and conversion share. It is real, it is first party, and it is limited to the most popular terms in that department. Show those limits on the screen.

Discovery from a seed phrase. On Amazon the Catalog Items search tells us whether a phrase is in use in the category, and Brand Analytics tells us what the demand is. On the other three marketplaces the honest output is vocabulary and attributes, not volume. Flipkart's own facets, Myntra's taxonomy labels and Nykaa's category structure are the words the marketplace itself uses, and getting a title to match them is a real improvement with no number attached.

Volume. Amazon only, and only for the seller's own queries, through Search Query Performance and the Search Terms report. Nowhere else. Not estimated, not borrowed from Google, not carried across from Amazon to Flipkart with a footnote. A seller who sees a volume figure on a Flipkart screen will believe it, and we would have made it up.

The thing to say in the pitch, in these words. On Amazon we show what the marketplace reports. On Flipkart, Myntra and Nykaa we show what is on the page. Where there is nothing, we show nothing.

## Making it useful, which is the actual hard part

Helium 10 is a research tool. A seller opens it when they remember to, looks at a number, and closes it. That is a habit, not a workflow, and it is why so many subscriptions go quiet after month three. We have one advantage they do not have. We write the listing. So every finding has to end in an edit.

The screen I would build is one page per SKU with four blocks.

Price position. Our price against the set, as a chart over ninety days, with the median of the set drawn as a line. One sentence underneath, written by us, saying whether we are above or below the set and by how much, in rupees. No index numbers. Sellers think in rupees.

Content parity. Every attribute a rival fills and we leave empty, every image slot they use and we do not, title length against the set. Each row carries a button that regenerates the field. This is the block that pays for the subscription, because it is the only one that changes something.

Query position, Amazon only. The terms where the market took clicks and we took a small share, sorted by the size of the gap rather than the size of the query. Plus the terms where a named competitor is in the top three. Each row offers a title or backend keyword edit.

What changed this week. Three items maximum. A rival undercut us by more than ten percent. A rival changed their main image or title. A rival went out of stock. A rival's rating count grew faster than ours for three weeks. Anything beyond three is a feed, and feeds get ignored.

Two rules keep this from becoming noise. Group by SKU and marketplace, so one incident is one row, not six alerts about the same thing. And rank by money at risk, which we can compute because we already hold units and order value on every marketplace. A price gap on the seller's bestseller outranks a content gap on a slow mover without anyone setting a threshold.

The weekly digest is the retention feature. One message, WhatsApp or email, three findings, each with the fix attached. The seller does not have to log in to get value, and logging in is only for the ones they want to act on.

## How we stay accurate, as a written policy

Seven rules. They are cheap to follow now and expensive to retrofit.

Every number carries its source. Amazon first party, page read on a date, or seller supplied. The UI shows which. There is no fourth category, and our model's opinion is not one of them.

We never create an estimate. This is the whole strategy. Helium 10 asks the seller to trust a projection built from velocity. We show the report, or we show nothing. When a seller asks why our number differs from Helium 10's, the answer is that theirs is a projection and ours is the report the projection is checked against. That is a good conversation.

Where the marketplace itself estimates, we say so. Amazon's keyword search count is an estimate, and its own name goes on it. A marketplace estimate is quoted, labelled and never blended with an observed number or turned into a score of our own.

Movement over level. Week over week change survives small errors in level. A rating count delta and a price change are more reliable than the same values read once, which is also why we snapshot nightly from the first day and treat the first two weeks as a baseline rather than as data.

One definition per metric, forever. If median competitor price means the median of five named rivals, it stays that. When the set changes, the history restarts and the chart draws a break rather than pretending the line is continuous.

Sample size and window are visible. A query with eleven impressions is not evidence. Show the count and let the seller decide, instead of hiding it behind a score.

Prefer the marketplace's own judgement where it exists. If Flipkart says an attribute value is invalid for a category, we do not argue. Our rules engine enforces their schema and our own opinion stays out of it.

The check before launch is a comparison, not a demo. Take ten SKUs across three categories, pull our numbers next to the seller's own Seller Central view for the same week, and reconcile every cell. For Amazon that test is about our parsing and aggregation, since the source is identical. For the other three the test is about coverage, and the expected result of missing data is an absent cell, not a guess.

## What to build, in order

Amazon competitor tracking first, because nothing is blocking it. Competitor set from catalogue search, nightly snapshot of price, discount, availability, images, attributes, sales rank and rating count, and the price position and content parity blocks. It works for every seller today.

Then Amazon query position, for brand registered sellers only. Pull the Search Terms and Search Query Performance reports weekly, parse the top three clicked ASINs, backfill the seventeen months of monthly history, and build the reverse lookup. This is the block that makes us a keyword tool rather than a price watcher, and it needs no third party.

Then the page read decision. Settle it once, because Flipkart, Myntra and Nykaa all depend on the same answer. If it is approved, the Flipkart work is a page reader for seller named URLs, not an API integration. If it is refused, Flipkart competitor tracking in V2 is seller input only.

Then Myntra and Nykaa. Seller supplied competitor sets, the same page reader, and the content parity block from day one, since that one needs no marketplace data at all.

Then the aggregate, which is the long game. Every connected seller hands us weekly query demand for their category. Fifty sellers in ethnic wear becomes a view of what India searches for in that category, and it is the one asset no competitor can buy cheaply. It can eventually give a Flipkart only or Nykaa only seller the query vocabulary of their category, labelled as Amazon derived vocabulary and never as their marketplace's volume. Build the storage for it from day one even if the UI comes much later, because history cannot be recovered after the fact.

## What we are not building

A search rank tracker for any marketplace. Rank needs repeated search result reads, which is the harvesting we ruled out, and Helium 10 already does it better for Amazon. Reading Amazon's sales rank is different, and it is the only rank we will show.

Keyword volume outside Amazon. It does not exist in our hands, and any number there is a fabrication we would have to defend.

Anything that reads Flipkart through Seller Lens, its internal endpoints, or a resold affiliate feed. It is Flipkart's data, shown to their sellers on their terms.

A cross marketplace click through comparison. Amazon reports click share and the others do not, so any such chart compares a real number with an absent one.

A sales estimate for a competitor from review counts. The temptation is enormous and the errors are large. Direction only.

A repricer that writes prices automatically. Watching is V2. Changing a price without a human is a different product with a different risk profile.

## Decisions to settle

- [ ] The page read posture, now covering Flipkart, Myntra and Nykaa. Seller supplied only, or approved low volume daily reads of seller named URLs. My read, approve the reads, they are the difference between a chart and a form, and without them Flipkart has no competitor price feature at all.
- [ ] Does the Amazon query block ship only to brand registered sellers with the Brand Representative role, and does onboarding check that by calling the report rather than by asking the seller.
- [ ] Five competitors per SKU, or per brand. My read, per SKU, capped at five, refreshed monthly.
- [ ] Who writes the alert copy. Written by the model from the numbers, or template plus numbers. My read, template plus numbers, so the first version cannot be wrong in an interesting way.
- [ ] Whether the reverse ASIN lookup is limited to the seller's own competitors or searchable for any ASIN. The second is closer to Cerebro, and it is the same data either way.
- [ ] Whether we quote Flipkart's Seller Lens in the pitch as proof the data exists, or say nothing and let the empty tiles speak. My read, say it plainly, because a seller who already pays for Lens will find out anyway.

## Sources

All accessed 21 November 2026.

Helium 10 on how their Amazon search volume is calculated, and on Brand Analytics as the way to check it. Bradley Sutton, 26 April 2022.

https://www.helium10.com/blog/helium-10-search-volume-exposed-2/

Amazon Search Terms report, India help page. Top three clicked products, click share, conversion share, search frequency rank, weekly refresh, Brand Representative requirement.

https://sellercentral.amazon.in/help/hub/reference/external/G5NXWNY8HUD3VDCW

Amazon SP-API analytics report types. Search Terms, Search Query Performance, Brand Registry and role requirements, India availability, seventeen months of monthly history.

https://developer-docs.amazon.com/sp-api/docs/report-type-values-analytics

Amazon Catalog Items API v2022-04-01. Keyword search, estimated result count, thousand ASIN paging limit, images and attributes datasets, sales ranks.

https://developer-docs.amazon.com/sp-api/docs/catalog-items-api-v2022-04-01-reference

Amazon Product Pricing API. getCompetitivePricing, twenty ASINs per call, half a request per second, competitive price and offer counts.

https://developer-docs.amazon.com/sp-api/reference/getcompetitivepricing

Flipkart listing API reference. `POST /listings/v3/product/search`, mandatory internalState, optional searchText, twenty listings per batch.

https://seller.flipkart.com/api-docs/listing-api-docs/LMAPIRef.html

Flipkart report types. Fifteen report types, none carrying keywords, impressions, traffic or competitor data.

https://seller.flipkart.com/api-docs/reports-api-docs/ReportTypes.html

Flipkart Affiliate API product reference. Keyword search capped at ten results with a deprecation notice, category feeds and delta feeds. Registration and FAQ pages return 404.

https://affiliate.flipkart.com/api-docs/af_prod_ref.html

Seller Lens by Flipkart. Over one lakh sellers, 4.1 rating, search query demand, keywords, traffic, conversion, sales rank, price history, settlement.

https://seller.flipkart.com/seller-lens

Myntra partner API v4. Catalogue through the DIY portal, discount and inventory pushes, orders and returns. No analytics surface.

https://mmip.myntrainfo.com/documentation/myntra-ppmp-api-v4

Nykaa onboarding through Fynd. Brand approval, Nykaa managed cataloging at twenty five to thirty days, parent code and child vendor codes, seller panel credentials.

https://documentation.fynd.com/commerce/docs/openapi/new-seller-onboarding/nykaa/nykaa
