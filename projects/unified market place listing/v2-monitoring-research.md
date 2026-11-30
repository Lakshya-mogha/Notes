# V2 monitoring: what each marketplace exposes, and what a unified view can honestly show

This replaces the earlier Amazon-only version of this note. The product question is not "what does Amazon give" but "can we run the same monitoring service on every marketplace we connect". So this note maps each marketplace's seller-side data first, then says what the unified layer can and cannot promise.

Short answer. Monitoring works on every marketplace. Parity of metrics does not. Search impressions, clicks and query data exist through an API on Amazon only. Everywhere else we get orders, returns, stock, settlement and listing state. The unified dashboard is therefore real, but it is a performance and listing-health dashboard with one deep search column, not four equal traffic columns.

## Decisions taken

Everything is automated. The seller connects the marketplaces and never exports a file. No portal uploads, no spreadsheets from Seller Hub.

V2 is read-only. We show the exception, the evidence and the action we would take. Writing back comes later, probably as a button on the exception that fixes that one issue, or fixes every issue on that listing.

Myntra and Ajio are planned, not proven. We have no seller connected yet, so their capability row in this note is a guess and should be treated as one until the first connection.

## One definition first, because it decides Amazon data

Amazon Brand Registry is an Amazon program the seller enrols in, not something Kuinn does. It needs a registered trademark, and it is what unlocks Brand Analytics, A+ content and Manage Your Experiments.[4][7] A seller who is not enrolled sees no impressions or clicks at all, from Amazon or from us, because the API reports that carry those metrics require the Brand Analytics role.[1]

The brand context we capture in V1 onboarding is a different thing. It is our own record of tone and banned words, and it does not grant any Amazon data.

So the first question for every Amazon customer is whether they are enrolled, not whether we support it.

## Data availability by marketplace

| | Listing state and visibility | Content quality signals | Traffic and search | Orders, returns, stock | Access method |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Amazon.in** | Full. Suppression and issue events with attribute names and enforcement actions.[2][11] | Full. Issue codes, severity, Fix Your Products report.[2][3][11] | Full. Impressions, clicks, cart adds, purchases per ASIN weekly, per query weekly, sessions and conversion daily.[1][4][5] | Full, through reports.[3] | API, push and pull. OAuth. |
| **Flipkart** | Partial. Inactive and stranded inventory with reasons, current availability by warehouse.[13] | Portal-side catalogue score, not available through the API | None through the API. Seller Lens, Flipkart's own extension, shows traffic, sales rank, keywords and demand, but as a browser overlay, not data we can pull.[14] | Full. Orders, returns, sales, settlement and P&L reports.[13] | API reports, plus order notifications. Self-access app. |
| **Myntra** | Partial. Catalogue is uploaded to the seller portal and moves through Myntra's checks. Inventory and price are push APIs.[15] | None exposed. Rejections live in the portal. | None. | Orders, returns, invoices, inventory push.[15] | Push APIs for orders and inventory. No analytics. |
| **Ajio** | Partial. Catalogue goes up as an Excel template and passes Auto QC and Manual QC, with rejected rows downloadable.[16] | QC rejection reasons only.[16] | None. | Orders and returns through the Fynd stack, partner-gated.[16] | Portal upload plus partner integration. |

Two things fall out of that table.

Flipkart is closer to Amazon than the others, but its seller API is a commerce API. Fifteen report types are documented, covering inventory, sales, orders, returns, settlement, GST and profit and loss. None of them carry impressions or clicks.[13]

Myntra and Ajio are operational integrations. They move stock, orders and returns. They do not report how the listing performed.[15][16]

## What we cannot promise

A unified traffic dashboard with four equal columns. Three of the four marketplaces do not expose impressions or clicks to any third party, and scraping is off the table.

Comparable click-through and conversion across marketplaces. Only Amazon gives search impressions and clicks. Flipkart's Seller Lens shows traffic and rank to a human in a browser, but it is an extension reading product pages, not an API feed.[14] If we ever want that data we would be scraping through someone else's tool, which is the same problem with extra steps.

Keyword or rank tracking outside Amazon. Same reason.

Review sentiment. Amazon's Customer Feedback API does not cover India.[8] Flipkart, Myntra and Ajio expose nothing at ASIN level through their APIs.

## What is genuinely comparable across all four

This is where the unified product actually lives, and it is a shorter list than people expect.

- Units and revenue per SKU per day, from order and sales reports.
- Return rate and return reasons, which every one of them provides.
- Cancellation rate, which is the seller-side failure metric every marketplace penalises.
- Stock cover, since all four accept inventory pushes or report current stock.
- Whether the SKU is sellable right now, and the marketplace's stated reason if it is not.
- Content compliance, scored by us against each marketplace's rules.

That last one is the important one, and I would build the product around it.

## The read-only exception list

This is the actual screen. Four families, twelve exceptions, each one detectable from automated data alone.

| Exception                                     | Where we can detect it                                | Signal and cadence                                                                  | What the user sees                                         | Button later                    |
| :-------------------------------------------- | :---------------------------------------------------- | :---------------------------------------------------------------------------------- | :--------------------------------------------------------- | :------------------------------ |
| Lost buyability                               | Amazon, Flipkart. Myntra and Ajio unknown             | Amazon status event, minutes. Flipkart stranded or inactive inventory report, daily | Which SKU, since when, the marketplace's own reason        | Republish, or restock           |
| Search suppression                            | Amazon                                                | Issue event with code, severity and attribute names, minutes                        | The exact attribute or image that caused it                | Fix that field                  |
| Catalogue rejection                           | Flipkart and Ajio today, Myntra unknown               | Rejected or failed listing state                                                    | Reason code and the rejected fields                        | Resubmit corrected              |
| Listing drift                                 | Amazon and Flipkart. Others where we have read access | Diff of live listing against our canonical, daily                                   | Field level diff, and what the marketplace changed         | Restore our version             |
| Missing or invalid attributes                 | All four, scored by our rules engine                  | Nightly score against that marketplace's rule set                                   | Score, failing rules, missing fields                       | Fill and republish              |
| Quality score regression                      | All four, scored by us                                | Score fell against the last snapshot                                                | Which rule broke and on which SKU                          | Regenerate the field            |
| Visibility drop                               | Amazon for search. Others on units only               | Weekly for impressions and clicks, daily for units                                  | Funnel decomposition and the likely cause                  | Content edit, or stock check    |
| Query share loss, or a new query worth taking | Amazon                                                | Weekly, per query                                                                   | Query, share change, our clicks and purchases              | Title or backend keyword edit   |
| Weak delivery promise                         | Amazon                                                | Weekly impression split by delivery message                                         | Share of impressions without a fast delivery message       | Handling time change, flag only |
| Return reason spike                           | All four                                              | Returns report, daily or weekly                                                     | Top reason, affected SKUs, rate against the brand baseline | Size chart or description edit  |
| Cancellation spike                            | All four                                              | Orders report, daily                                                                | Rate, SKUs, and whether stock was the cause                | Stock correction                |
| Stock cover risk                              | All four                                              | Inventory read against sales velocity, daily                                        | Days of cover and revenue at risk                          | Replenishment flag only         |

Three design rules make this usable rather than noisy.

Group before you show. A suppressed listing also produces a sales drop and a rising stock cover, so the agent should open one incident per SKU per marketplace, name the root exception and attach the symptoms underneath. Twelve tables of alerts is not a product.

Rank by revenue at risk, not by severity label. We have units and order value on every marketplace, so the ranking can be recent daily revenue multiplied by how long the SKU has been affected. A suppressed bestseller outranks a missing attribute on a slow mover without anyone configuring a threshold.

Never render a signal a marketplace cannot supply. If Flipkart has no impressions, the visibility row is absent for Flipkart and the tile says the marketplace does not publish it. A zero in that cell would be a lie, and it would make every cross-marketplace comparison wrong.

## Where the value is, ranked

### 1. One exceptions queue, across marketplaces

Today the operator has four tabs: Amazon's Fix Your Products, Flipkart's inventory pages, a Myntra mail thread, an Ajio QC file. Each shows a different failure in a different shape. None of them tell the operator which SKU on which marketplace is losing money right now.

We can normalise the state of a listing into four values across all four marketplaces: sellable, not sellable with a reason, live but incomplete, and drifted from what we published. Then rank by money at risk. That single queue is the product, and it is only possible because we hold the catalogue for all four.

### 2. A content compliance score we compute ourselves

Each marketplace judges listing quality by its own standard, and none of those standards is comparable to another. Myntra and Ajio reject at upload and say nothing after that.[15][16] There is no number that lines up across marketplaces.

We already have a deterministic rules engine and per-marketplace rule sets from V1. Extending it to score live listings, not just drafts, gives us the one comparable number in the market. "This kurta is 92 percent compliant on Amazon, 71 on Flipkart because the description is short and two attributes are missing, and unscoreable on Ajio because it has not been re-uploaded since the QC rule change."

That score is ours, it needs no marketplace cooperation, and it improves every time we add a rule set.

### 3. Drift detection

Marketplaces edit listings. Amazon sends a branded content change notification, Flipkart corrects catalogue data during QC, Myntra and Ajio reject and resubmit. The seller finds out when the copy reads wrong or a field disappears.

We hold the canonical listing we published. Re-fetching the live listing from each marketplace and diffing it against ours detects every marketplace-side edit, in one place, across four marketplaces. This needs only read access, which we have on Amazon, Flipkart and Myntra.

### 4. Like-for-like performance comparison

Once units, returns, cancellations and stock cover are normalised, we can answer questions no single portal can. Which marketplace returns this SKU most, and does the reason differ. Which marketplace has stock cover under two weeks while the other has eight. Where does the same SKU convert better relative to its own marketplace baseline.

Deliberately not cross-marketplace CTR. That comparison would be false, because the inputs are not the same.

### 5. Amazon search depth, as a module

Where the seller is brand-registered, the Amazon module can do what nothing else can. Weekly impressions and click-through per ASIN with the delivery promise split, query-level share and new queries entering, sessions and conversion, and the funnel decomposition that says whether a drop is visibility, click or conversion.[1][4][5]

This is the deepest monitoring we can offer anywhere, and it is Amazon-only for now. Price it and label it that way rather than implying it generalises.

### 6. New SKU launch watch

A new SKU has no history, so every threshold-based alert misfires. What works is a fixed 8-week checklist per marketplace: is it sellable, is it indexed for the target queries (Amazon only, and only where the query appears in the report), is content complete, is stock cover adequate, is the return rate inside the category band.

The cross-marketplace part is the useful part, because a launch that goes well on Amazon and stalls on Flipkart is usually a listing or stock problem, not a demand problem.

## What does not survive the move to four marketplaces

A repricer, or any pricing feature. Out of scope for V2 anyway.

Anything that needs scraping. Rank tracking, competitor prices, review text. It breaks, and it puts the seller accounts at risk.

A single "traffic" number per SKU. It does not exist.

## How to build it without four codebases

The V1 adapter pattern already separates marketplace quirks from shared code. Extend it rather than inventing a monitoring stack.

One signal adapter per marketplace, with a capability declaration. Each adapter says which signals it can supply and at what grain. The UI reads the declaration and hides what a marketplace does not provide. Never zero-fill a missing metric, because a zero is a claim.

Two ingestion modes, one scheduler. Events where the marketplace pushes (Amazon issues and status, Flipkart order notifications, Myntra orders and returns). Report and endpoint pulls where the marketplace only answers when asked (Amazon reports, Flipkart report API, inventory reads everywhere). The ingestion layer should not care which mode a signal arrived through, only that it is stamped with source and method.

Read-only makes the adapters simpler. A signal adapter needs read methods only, so none of the write paths, approval records or per-field error handling from V1 are in scope. What it does need from V1 is the canonical listing, because drift detection and compliance scoring both compare the live listing against what we published.

Diagnosis rules as data, not code. A suppression rule for Amazon and a stranded inventory rule for Flipkart should be the same shape: condition, threshold, explanation, suggested fix. Otherwise every marketplace adds branching to the diagnosis layer.

Effort should follow the capability tiers, not the customer list. Amazon carries most of the work because it has the most signals and the push events. Flipkart is next, mostly report parsing. Myntra and Ajio are thin, and mostly worth doing because the exceptions queue is stronger with them than without.

## What to check when the first Myntra or Ajio seller connects

Four things, in this order, because each one changes what we can promise.

1. Whether their API gives a listing state per SKU, not just an order feed. Without it, the exceptions queue for that marketplace is returns and cancellations only.
2. Whether rejected catalogue items can be read after upload, not only at upload time. For Ajio that means a status endpoint or a rejection list, not the QC file in the portal.[16]
3. Whether inventory and price are readable as well as writable. A writable API is not automatically a readable one, and stock cover needs a read.
4. How long the access approval takes and who grants it. Myntra and Ajio both gate third-party access, so this is a sales and partnerships task running in parallel with the build, not a coding task.[15][16]

Until those are answered, the honest scope is Amazon and Flipkart. Those two alone carry the exceptions queue, because Amazon supplies the root causes and Flipkart supplies enough commerce data to make the cross-marketplace comparison real.

## What to decide later

How the fix button behaves. Per issue, or fix all issues on the listing in one go. The data model should already store the intended action per exception so either version is a UI decision rather than a rebuild.

Whether to show a marketplace before it has useful coverage. Connecting Myntra early gives orders and returns but no listing state, and a mostly empty column may read as a broken product rather than an honest one.

Whether the Amazon search module is sold only to brand-registered sellers. If it is, onboarding should check enrolment before promising the visibility and query rows.

## Sources

[1] https://developer-docs.amazon.com/sp-api/docs/report-type-values-analytics

[2] https://developer-docs.amazon.com/sp-api/docs/notification-type-values

[3] https://developer-docs.amazon.com/sp-api/docs/report-type-values

[4] https://sellercentral.amazon.in/help/hub/reference/external/SWQU4LQSP2JH75Z?locale=en-IN

[5] https://sellercentral.amazon.in/help/hub/reference/external/G8J4CB5ZBF3NX7TP?locale=en-IN

[7] https://sellercentral.amazon.in/help/hub/reference/external/G9FCELUZGHBD9C7H?locale=en-IN

[8] https://developer-docs.amazon.com/sp-api/docs/customer-feedback-api-v2024-06-01-use-case-guide

[11] https://raw.githubusercontent.com/amzn/selling-partner-api-models/main/models/listings-items-api-model/listingsItems_2021-08-01.json

[13] https://seller.flipkart.com/api-docs/reports-api-docs/ReportTypes.html

[14] https://seller.flipkart.com/seller-lens

[15] https://mmip.myntrainfo.com/documentation/myntra-ppmp-api-v4

[16] https://documentation.fynd.com/konnect/channels/marketplaces-webstores/ajio/create-catalog
