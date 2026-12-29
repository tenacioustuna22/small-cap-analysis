# HYPR research notes: full detail

Hyperfine. The filings phase of the analysis, started 2026-12-28. Prices are the 2026-12-24 close ($0.539,
yfinance) unless marked otherwise. Every figure comes from SEC filings; links are at the end. Labels:

- **(estimate)**: our arithmetic or inference from filed figures, with the method shown.
- **(unverified)**: from outside the filings. Check it before relying on it.

This phase used SEC filings only: no earnings calls, news or competitor research yet (owner, 2026-12-28). The
summary is [HYPR.md](HYPR.md) and the action list is in [TODO.md](../../TODO.md).

## The short version

1. **The +80% growth is part rebound, part price.** Over two years, units are up 13%, but revenue per
   scanner is up 36% (estimate).
2. **Q3 2026's record came mostly from price or mix.** Units went from 12 to 14, while device revenue per unit
   went from $264k to $374k (estimate). One quarter does not show that the higher price will last.
3. **Break-even is far off.** At today's costs HYPR needs about $69-74M of revenue a year, against $19.1M in the
   last four quarters (estimate).
4. **More money is probably needed.** At 30-40% growth with flat costs, HYPR falls about $12-35M short of
   reaching break-even (estimate). Its market value is $57M.
5. **Past share sales were expensive for holders:** priced 20% and 43% below the previous close.
6. **Delisting would be a default on the $15M loan, but a reverse split can prevent it.** The deadline is 2027-03-16.
7. **Costs are under control.** Operating expenses fell from $50.2M to $42.0M in two years while revenue grew.

## Terms used here

- **Units**: Swoop scanners sold, as reported each quarter. The company calls Q4 2025's figure "net" without
  defining it in the filings we read.
- **Revenue per unit**: device sales divided by units (estimate). It moves with price, model, country and
  timing, so one quarter can mislead.
- **Net cash burn**: the company's own measure, the change in cash less financing proceeds. It differs slightly
  from operating cash flow plus capex because it leaves out restricted cash.
- **ATM**: "at the market", selling new shares gradually at the market price.
- **Shelf (S-3)**: a registration that lets a company sell securities quickly, up to a stated amount.

## Revenue: units, price and service

Fourth quarters are the 10-K year less the first nine months. $ thousands except units.

| Quarter | Units | Revenue | Device | Service | Device revenue per unit (estimate) | Gross margin |
|---|---|---|---|---|---|---|
| Q1 2023 | 10 | 2,635 | 2,132 | 503 | 213 | 44% |
| Q2 2023 | 14 | 3,381 | 2,810 | 571 | 201 | 43% |
| Q3 2023 | 6 | 2,330 | 1,728 | 602 | 288 | 48% |
| Q4 2023 | 7 | 2,686 | 2,076 | 610 | 297 | 38% |
| Q1 2024 | 13 | 3,295 | 2,704 | 591 | 208 | 41% |
| Q2 2024 | 13 | 3,631 | 2,970 | 661 | 228 | 50% |
| Q3 2024 | 13 | 3,643 | 3,033 | 610 | 233 | 52% |
| Q4 2024 | 9 | 2,321 | 1,743 | 578 | 194 | 36% |
| Q1 2025 | 6 | 2,137 | 1,522 | 615 | 254 | 41% |
| Q2 2025 | 8 | 2,696 | 2,128 | 568 | 266 | 49% |
| Q3 2025 | 8 | 3,437 | 2,891 | 546 | 361 | 54% |
| Q4 2025 | 16 (net) | 5,293 | 4,857 | 436 | 304 | 51% |
| Q1 2026 | 10 | 3,903 | 3,257 | 646 | 326 | 51% |
| Q2 2026 | 12 | 3,904 | 3,170 | 734 | 264 | 51% |
| Q3 2026 | 14 | 5,960 | 5,243 | 717 | 374 | 57% |

**Four quarters to September, which smooths the lumps:**

| Four quarters to | Units | Revenue | Device revenue per unit (estimate) | Operating expenses |
|---|---|---|---|---|
| 2024-09-30 | 46 | $13.3M | $234k | $50.2M |
| 2025-09-30 | 31 | $10.6M | $267k | $45.1M |
| 2026-09-30 | 52 | $19.1M | $318k | $42.0M |

- **One year:** units +68%, revenue per unit +19%. The comparison year was the weakest in the table.
- **Two years:** units +13%, revenue per unit +36%, total revenue +44%. Price or mix did more than volume.

**Why the price per scanner rose** (added 2026-12-28, the owner's question):

- **The company credits the new model.** The next-generation scanner (now "Model 2") launched in mid-2025. The
  Q3 2026 10-Q cites "higher average selling prices driven by the mid-2025 launch". The October 2026 presentation
  says "realizing higher ASP supported by Model 2 system".
- **List price, US hospitals:** $590k, plus $70k a year for software, service and support
  ([presentation, 2026-10-08][p2610], slide 18). It was $550k and $66k in October 2025 ([2025-10-15][p2510],
  slide 16), and $475k and $47.5k in February 2025, before the new model ([2025-02-11][p2502], slide 30).
  - **The rise in price per scanner matches the rise in the list price.** List rose 24% ($475k to $590k). Revenue per
    scanner rose 24% too, from $261k in the first half of 2025 to $324k over the five quarters since (estimate).
  - HYPR received $374k per scanner in Q3 2026, 37% below list, and $318k over four quarters, 46% below (estimate).
    Sales abroad go through distributors, and neither gap is explained in the filings.
  - **Correction, 2026-12-28:** we first wrote that the presentation gives no list price. It is in a slide image that
    our text search can't read.
- **The first quarter with real Model 2 sales shows it.** In Q3 2025, 63% of the eight scanners sold were the new
  model, and the average price was about $360,000, up 36% on the quarter before (release, 2025-10-15). That
  implies about $420-425k for a new one, if the three older ones sold at the earlier $254-265k (estimate:
  ($2,891k - 3 x $254k) / 5).
- **It hasn't held at that level.** The next three quarters averaged $297k ($11,284k / 38 scanners, estimate). Known
  or possible reasons: Q4 2025 included upgrades at existing hospitals, and older models may still have been selling.
- **Sales abroad may explain some of the swings** (inference, from three quarters). Revenue per scanner moved with
  the US share in 2026: $326k at 81% US (Q1), $264k at 70% (Q2), $374k at 80% (Q3). The filings don't give prices
  by country. Model 2 went on sale in Europe in mid-2026.
- **Year on year, the step is nearly used up:** Q3 2026 was only 4% above Q3 2025 ($374k against $361k, estimate).
  From here, growth has to come mostly from more scanners, unless prices rise again (inference).
- **What Q4 2026 would tell us:** at or above about $320k, the four-quarter average, suggests the higher price is
  holding. Near $264-300k suggests Q3 was a good mix. Q4 2025 was $304k.
- **Q4 2025's 16 units included technology upgrades** at hospitals (release, 2026-01-12). How many is not
  disclosed. If upgrades were a large share, demand from new customers was weaker than 16 suggests (inference).
- **Service is small and slow.** It fell 11% in 2025 as old subscription contracts expired and were replaced by
  cheaper service plans (2025 10-K). It grew 21% in the first nine months of 2026, and Q2's included
  "non-recurring revenue items" (Q2 10-Q). It is 12% of revenue, so this is mainly a one-off equipment sale.

**Installed base: some sales may be replacements** (inference, added 2026-12-28)

- The company counts "over 190" scanners in June 2025, "over 200" in December 2025 and "over 225" in September 2026,
  commercial and research units together (the presentations of 2025-10-15, 2026-01-12 and 2026-10-08).
- It sold 60 in those 15 months (8 + 16 + 36), but the installed base rose by only about 35 (225 less 190; both are
  rounded). That leaves about 25 unexplained.
- **Some are upgrades, confirmed.** Q4 2025 "included multi-unit system for-charge technology upgrades"
  ([presentation, 2026-10-08][p2610], slide 21). No count is given, and no other quarter carries that note.
- **The gap was smaller before the new model:** from September 2023 to June 2025, 69 sold and about 57 added, so about
  12 of 69 (17%), against 25 of 60 (42%) since. That fits upgrades starting in mid-2025.
- **But free units going away could explain it too.** In September 2023 the 133 installed included 42 that hospitals
  had not bought: 21 research units on loan and 21 supplied under grants (Q3 2023 10-Q). The whole gap since then is
  about 37 (129 sold, 92 added). So replacements since mid-2025 are somewhere between a few and about 25.
- **Replacements don't explain the discount to list price** (the owner's idea, checked 2026-12-28). It was the same
  before there was a new model to upgrade to: 45% below list in the first half of 2025 ($261k against $475k), and 41-45%
  since ($324k against $550-590k). For replacements to explain it, they would have to be free and every other
  scanner, including those sold through distributors abroad, would have to sell at about $555k ($19.4M / 35).
  Ordinary hospital discounts, distributor prices and lower office prices are likelier. The company says it uses
  "product segmentation" to set office prices (presentation, 2026-01-12, slide 15).
- **What upgrades mean:** paying to upgrade is a good sign of satisfaction, but it doesn't add new sites, and
  it draws on a limited pool of about 190 older scanners (inference).
- **Service revenue is small per scanner:** about $11k over four quarters ($2.5M / 225, estimate), against the $70k
  list price. Either few owners pay for service, or most pay far less than list.

**United States and international** (dollar figures are the filed percentage times filed revenue, estimate):

| | US share | US | International |
|---|---|---|---|
| 2024 | 50% | $6.4M | $6.4M |
| 2025 | 77% | $10.4M | $3.1M |
| First nine months of 2025 | 71.0% | $5.9M | $2.4M |
| First nine months of 2026 | 77.6% | $10.7M | $3.1M |

- **The weak 2025 total hid a split:** US revenue rose about 62% while international halved. The filings we read
  don't explain the international fall.
- **In 2026 the US still leads:** about +82% for nine months, against about +29% abroad.

**Customers over 10% of revenue:**
- 2023: two, at $3.4M and $1.7M (47% of the year between them). 2024: one, at $1.5M. 2025: none.
- Q3 2026: one, at $652k (11% of the quarter). First nine months of 2026: one, at $1.4M (10%).
- Concentration has eased as the business has moved toward US sites.

## Guidance and track record

Revenue guidance by release date, against the result:

| Year | First guidance | Changes | Result | Against the first midpoint |
|---|---|---|---|---|
| 2024 | $12-15M (Mar) | $13-16M (Aug), $14-14.5M (Nov) | $12.9M | -5% |
| 2025 | +20-30%, or $15.5-16.8M (Mar) | +10-20% (May), $13-14M (Nov) | $13.6M, +5% | -16% |
| 2026 | $20-22M (Mar) | Unchanged in May, Aug, Oct and Nov | $13.8M in nine months | open |

Net cash burn guidance:

| Year | First guidance | Changes | Result |
|---|---|---|---|
| 2024 | about $40M | $37-40M (Nov) | about $38.4M |
| 2025 | $25-27M (Mar) | $25-28M (May), $27-29M (Aug), $29-31M (Nov) | about $29.9M |
| 2026 | $26-28M (Mar) | Unchanged | $22.2M in nine months |

- **November 2024 is the warning.** With seven weeks left in the year, HYPR guided $14-14.5M and delivered
  $12.9M. Q4 revenue came in at $2.3M, against the $3.4-3.9M that guidance implied.
- **2025 was cut twice,** and the first half missed as well: $4.8M, against guidance of about $6M (March) and
  then $5-6M (May). Burn guidance rose three times.
- **2026 has held so far.** To reach the range, Q4 2026 needs $6.2-8.2M. Even the bottom would be a record, above
  Q3's $6.0M. The midpoint ($7.2M) needs 37% growth on a strong Q4 2025.
- Q4 burn should be $3.8-5.8M if guidance holds ($26-28M less $22.2M).
- HYPR released early results in October 2025, January 2026 and October 2026, all good, and in February 2025, which
  was a miss. If there is no early release in January 2027, treat it as a mild warning (inference).

## Contracted revenue

| Date | Remaining performance obligations |
|---|---|
| 2023-12-31 | $5.5M |
| 2024-12-31 | $5.6M |
| 2025-12-31 | $6.7M |
| 2026-06-30 | $7.6M |
| 2026-09-30 | $9.0M |

- The Q3 2026 10-Q expects 18% in the rest of 2026, 30% in 2027 and 52% later: about $1.6M, $2.7M and $4.7M.
- So signed contracts cover about 10% of 2027's $27.1M consensus (4 analysts, Yahoo, 2026-12-28). HYPR has to
  sell nearly all of each year's revenue within that year.
- The balance rose 46% in a year (from $6.2M), a good sign for service attached to new scanners.

## Margins and costs

- **Gross margin** was 53% over four quarters and 57% in Q3 2026, the best yet. Device margin was 56% that
  quarter and service 60%.
- **Research and development** fell from $22.5M in 2024 to $17.5M in 2025. A January 2025 restructuring cut about
  14% of staff, mostly technical roles.
- **Gates Foundation grants lower the reported cost.** Work done under grants is credited against R&D: $1.6M in
  the first nine months of 2026, against $0.8M a year earlier. Before those credits, R&D fell about 8%, not the
  reported 15% (estimate: $13.2M against $14.4M). The current $3.7M grant runs to March 2028.
- **Selling costs barely moved:** sales and marketing was $7.9M in the first nine months of 2026, +4%, while
  revenue grew 66%. That is real operating leverage, but it also raises the question of whether growth can
  continue without more sales staff.

**Revenue needed to break even at today's costs (estimate):**

| | At 53% gross margin | At 57% |
|---|---|---|
| Operating break-even: expenses of $42.0M | $79M | $74M |
| Cash break-even: $39.3M | $74M | $69M |

Cash costs are the $42.0M, less $3.2M of stock pay and $1.1M of depreciation, plus $1.6M a year of loan interest
at the 10.75% minimum rate. Interest earned on cash is left out.

## Cash burn

$M. A positive number is cash in. Quarters are worked out from year-to-date figures.

| | Q4 24 | Q1 25 | Q2 25 | Q3 25 | Q4 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|---|---|---|
| Loss after non-cash items (stock pay, depreciation, warrant revaluation, debt discount) | -9.1 | -9.9 | -8.4 | -7.8 | -6.4 | -7.4 | -7.4 | -6.2 |
| Receivables | +0.8 | +0.6 | +0.3 | +0.2 | -0.4 | +1.5 | -0.4 | -1.0 |
| Inventory | +1.1 | +1.2 | -0.5 | -1.0 | -1.3 | +0.8 | -0.5 | +0.4 |
| Prepaid and other assets | +0.4 | -1.1 | +0.3 | 0.0 | +1.4 | -1.5 | +1.0 | -0.2 |
| Payables and accrued costs | -1.4 | -0.8 | +0.8 | +2.0 | +0.9 | -1.2 | -1.3 | +1.1 |
| Deferred revenue and grants | -0.2 | +0.3 | -0.4 | +0.4 | +0.4 | -0.4 | +1.0 | -0.5 |
| Other, including unbilled receivables (the residual) | 0.0 | +0.4 | +0.1 | +0.6 | +0.2 | -0.7 | +0.5 | +0.2 |
| **Operating cash flow** | **-8.4** | **-9.2** | **-7.9** | **-5.6** | **-5.2** | **-9.0** | **-7.3** | **-6.1** |
| Capex | 0.0 | -0.5 | -0.5 | -0.1 | -0.1 | -0.2 | 0.0 | 0.0 |

- **The burn is real, not timing.** Over the last four quarters the underlying loss was $27.5M and operating cash
  use was $27.6M, so working capital neither helped nor hurt.
- **It is improving:** the underlying loss was $35.2M in the four quarters before.
- **Q1 is always heavy,** because annual bonuses are paid then. Accrued bonuses fell from $2.5M to $0.9M in Q1
  2026. Expect a heavy Q1 2027, just as the Nasdaq deadline arrives.
- **Net income misleads.** The warrants are revalued with the share price: a $2.3M loss in Q3 2025 and a $1.5M gain
  in Q3 2026. Operating loss is the cleaner measure: $7.3M against $8.9M.
- **Collections improved:** receivables plus unbilled were about 100 days of sales at 2026-09-30, against about
  169 a year earlier (estimate).
- **Runway:** $37.9M at 2026-09-30 lasts 16-19 months at recent burn, to February-April 2028. The company says
  "into 2028" (presentation, 2026-10-08). Neither counts the loan's minimum cash balance, which is redacted.

**The gap to break-even (estimate).** Method: revenue starts at $21M, the 2026 guidance midpoint. Cash costs stay
flat at $39.3M. Cash at the end of 2026 is about $33.1M ($37.9M less $4.8M, the midpoint of implied Q4 burn).
Working capital is ignored.

| Growth a year | Break-even year | More cash needed, at 57% margin | At 53% |
|---|---|---|---|
| 20% | after 2031 | at least $57M | at least $64M |
| 30% | 2031 | $28M | $35M |
| 40% | 2030 | $12M | $17M |
| 50% | 2029 (57%), 2030 (53%) | about $1M | $6M |

- This leaves out the loan's minimum cash balance and its repayment (about $15.75M by March 2031), so true needs
  are higher.
- Flat costs at 40-50% growth for four years is generous. So these are low estimates of what must be raised.

## Debt

Horizon Technology Finance, 2026-03-18 ([loan agreement][loan]):

| Term | Detail |
|---|---|
| Amount | $15M drawn. Five more tranches of $5M are available until 2027-12-31 |
| Rate | Prime plus 4.25%, at least 10.75%. Effective rate 16.21% (Q3 10-Q) |
| Repayment | Interest only for 48 months, then equal instalments to 2031-03-18. Interest only to the end if 2027 revenue reaches a redacted figure |
| Extra cost | 5% final fee, and 1-3% for early repayment |
| Security | Substantially all assets. Patents and other intellectual property are excluded until the next draw |
| Warrants | 562,500 at $1.20, plus 520,835 more if further tranches are drawn |

- **What is really owed is about $15.75M** ($15M plus the $0.75M fee), not the $13.4M carrying value the report uses.
  On that basis EV is about $35.1M rather than $32.7M (estimate).
- **Events of default that matter here:**
  - **Delisting from Nasdaq** for failing its listing standards (section 8.15).
  - **Falling below the minimum cash balance** at any month end. The amount is redacted, and there is no cure
    period (sections 6.16 and 8.2).
  - **A material adverse effect** on the business (section 8.4). This is broad wording, in the lender's favour.
- **A revenue test starts only after the next draw** (our reading of section 6.15). HYPR would then have to meet a
  redacted share of its budget each quarter. That is a reason not to draw.
- **It probably can't draw another tranche today.** Total debt must not exceed annualized revenue, meaning the last
  six months times two. That is $19.7M, against $20M after a draw (estimate, using Q2 and Q3 2026). A Q4 inside
  guidance lifts it to about $24-28M, which allows one or two tranches. The full $25M needs about $40M of
  annualized revenue. Other conditions apply; the company calls them "commercial milestones".

## Dilution and fundraising

**Every raise since 2023:**

| Date | What | Shares | Price | Against the previous close | Gross |
|---|---|---|---|---|---|
| Nov 2023 - Dec 2025 | First ATM (B. Riley) | 3.5M | $1.26 average | | $4.4M |
| 2025-02-11 | Direct offering, one warrant with each share | 4.5M | $1.33 | -20% ($1.67), plus the warrant | $6.0M |
| 2025-10-15 | Underwritten offering, Lake Street, option exercised | 16.1M | $1.25 | -43% ($2.20) | $20.1M |
| First half of 2026 | Second ATM (B. Riley and BTIG) | 7.8M | $1.49 average | | $11.7M |

- **The stock fell 33% and 35% on the first trading day after the two offerings** ($1.67 to $1.12 and $2.20 to
  $1.42, yfinance).
  - February 2025 mixed two pieces of bad news. The same day, HYPR put 2024 revenue at about $12.9M, below its
    November guidance of $14-14.5M (8-K, 2025-02-11).
  - October 2025 came the day after good early Q3 results, so that fall was about the offering.
- **The ATM was the better tool.** Most sales came in Q2 2026, when the stock closed between $1.09 and $1.87. It sold nothing in Q3, when
  the price was below $1.
- **Shares:** 106.2M (91.1M Class A, 15.1M Class B) at 2026-11-04, up from 79.0M on average a year earlier (+34%).

**Potential shares, 26.2M at 2026-09-30:**

| | Shares | Strike | At $0.539 |
|---|---|---|---|
| Restricted stock units | 5.8M | none | dilutes |
| Options | 15.5M | $1.37 average | out of the money |
| February 2025 warrants | 4.3M | $1.33 | out of the money |
| Lender warrants | 0.6M (0.5M more if it draws) | $1.20 | out of the money |

So the report's 25% overhang is about 5.5% at today's price. The rest matters above about $1.20-1.40, where it would
hold back a recovery.

**What it can still sell:**
- **A new $150M shelf took effect 2026-11-19,** including a $50M ATM.
- **Selling the full $50M at $0.539 would take about 93M shares,** 87% of today's count (estimate). So price is the
  real limit, not the registration.
- **The one-third cap, checked 2026-12-28:**
  - Form S-3 needs $75M of stock held by outsiders. Below that, sales in any 12 months are capped at a third of it.
  - HYPR has about 88.9M outside Class A shares (estimate: 91.1M less about 2.3M held by directors and officers,
    2026 proxy). The $75M line is therefore about $0.84 a share.
  - It qualified in November 2026, helped by the $0.94 close on 2026-10-08, which was inside the 60-day window
    (inference). At $0.539 the outside value is about $48M.
  - Eligibility is tested again when the 10-K is filed, about March 2027 (SEC staff guidance, question 114.04).
    If the price stays under about $0.84, a new offering would be capped at about $16M in 12 months.
  - **Correction:** our plan guessed the cap would make the $50M ATM "mostly unusable". That was wrong. Since March
    2026, SEC staff do not object to selling the full amount of an ATM supplement filed before the test (question
    116.26). The cap would bind other offerings, such as another underwritten deal.
  - **To check:** the ATM supplement was inside the S-3 itself, and no separate final supplement appears in the filing
    list to 2026-12-28. Whether question 116.26 covers that is a legal point we can't settle.
- **Incentive:** HYPR has a reason to raise money before the 10-K is filed (inference).

## Nasdaq listing

| Notice | Outcome |
|---|---|
| 2024-05-29 | Cured 2024-07-24, when the price recovered |
| 2025-04-30 | Cured 2025-08-06, when the price recovered |
| 2026-09-17 | Open. Deadline 2027-03-16 |

- **Delisting is possible but unlikely** (inference, revised 2026-12-28 after the owner's question). A reverse split
  can cure this notice, and both the company and Rothberg have strong reasons to do one.
- **This time the gap is bigger.** $0.539 needs an 86% rise, held for ten business days in a row.
- **A second 180 days** (to about 2027-09-12, our count) needs a move to the Nasdaq Capital Market and Nasdaq's
  approval. The notice names a reverse split as a possible cure.
- **No reverse split has been put to a vote.** None of the 2024, 2025 or 2026 proxies mentions one. Jonathan Rothberg
  holds 78.9% of the votes, so approval is his decision in practice. The signal to look for is a preliminary
  proxy (PRE 14A), an information statement or a special meeting notice.
- **He can approve it without a meeting.** The charter allows written consent while Class B holds at least half the
  votes ([S-3, 2026-11-09][s3], "Limitations on Stockholder Action by Written Consent"). An information statement must
  still go out at least 20 days before the split ([timeline][rsrules]).
- **Timing:** for ten closes by 2027-03-16, the split must take effect by about 2027-03-03 (our count, no holidays in
  between). So the first filing would be due around late January or early February, unless HYPR gets the second
  180 days.
- **What could still go wrong:**
  - **Falling below $1.00 again within a year of a split.** Nasdaq then gives no new grace period ([summary][rsnrf]).
    A bigger ratio makes that unlikely: at 1-for-10, today's price would be $5.39 (estimate).
  - **Failing a different Nasdaq test,** such as minimum equity. Equity was $31.7M at 2026-09-30 (Q3 10-Q) and falls
    with each quarter's loss. We have not checked the minimums, because Nasdaq's rulebook site blocks automated reads.
- **A reverse split does not change what the company is worth,** brings in no cash, and doesn't help with the $75M
  test. It removes the default risk from this notice, but not from the loan's minimum cash balance. Small companies often raise money soon after one (general
  observation, unverified).

## Control

- Jonathan Rothberg founded both Hyperfine and Butterfly Network (2025 10-K).
  - He holds all 15.1M Class B shares, at 20 votes each: 78.9% of the votes (2026 proxy).
  - HYPR is a "controlled company", so it can skip some Nasdaq governance rules.
- Class B turns into ordinary Class A automatically on 2028-12-22 (8-K, 2024-06-12).
- BFLY and HYPR are both in our watchlist, so his selling or a problem at one could affect the other (inference).

## Comparison companies

Four quarters to 2026-09-30, prices of 2026-12-24 (`scripts\profitability.py`).

| | EV/sales | EV / next year's sales | Growth | Gross margin | Operating margin | FCF margin | Share growth |
|---|---|---|---|---|---|---|---|
| **HYPR** | 1.7x | 1.2x | +80% | 53% | -168% | -146% | +34% |
| STXS | 2.6x | 2.0x | +5% | 53% | -72% | -49% | +11% |
| ARAY | 2.3x | n/a | -13% | 28% | -13% | -7% | +16% |
| LUNG | 1.4x | 1.3x | -3% | 77% | -44% | -29% | +5% |
| IRTC | 4.2x | 3.3x | +22% | 72% | -6% | +1% | +3% |
| PRCT | 4.6x | 3.4x | +17% | 65% | -34% | -24% | +3% |
| SGHT | 8.8x | 7.5x | +16% | 88% | -30% | -19% | +5% |

- **STXS is the closest match:** a small company selling expensive hospital equipment, at the same gross margin and a
  similar market value ($84M). It grows far slower but gets a higher multiple.
- **ARAY** sells large imaging-guided systems, but is mature, shrinking and in debt.
- **HYPR has the fastest growth and nearly the lowest multiple.** It also has by far the largest losses against
  revenue and the fastest-growing share count.
- **The multiple can't tell us which of these worries investors** (corrected 2026-12-28, the owner's point). We had
  read it as doubt about funding more than growth. One number can't separate them: doubts about growth, the losses and
  dilution all lower it.
- **NNOX (Nano-X) is left out.** It files 20-Fs, and our code reads only 10-Qs and 10-Ks.

## What the price implies

- **Market value is $57.2M.** Cash less what is owed on the loan is $22.1M, or $0.21 a share, about 39% of the price
  (estimate). That cash is being spent at about $27M a year.
- **The business is valued at about $33-35M,** 1.7-1.8x sales.
- **At STXS's 2.6x, today's price would be about $0.70** (estimate: $49.6M plus $24.5M of net cash at carrying value,
  over 106.2M shares). So a normal multiple alone does not get the stock back to $1.00.
- **Raising $28M at today's price would add about 52M shares,** 49% more (estimate). At a 20-43% discount it would
  add about 65-91M. This is why the terms of the next raise matter as much as growth.

## Evidence for the scenario decisions

| Decision | Evidence above |
|---|---|
| Starting revenue | 2026 guidance $20-22M; four quarters $19.1M; Q3 × 4 $23.8M |
| Growth | Two years: units +13%, price +36%, but price was only +4% in Q3 2026 year on year, so units must carry it. Consensus for 2027: +33%, 4 analysts |
| EV/sales at the end | STXS 2.6x, ARAY 2.3x, LUNG 1.4x; faster growers 4.2-4.6x |
| Starting burn | Underlying $27.5M over four quarters; guided to $26-28M for 2026; Q3 annualized $24.4M |
| Break-even | The funding table: 2029-2031 at 30-50% growth with flat costs |
| Discount on new shares | 20% and 43% in the two offerings; the ATM sells near the market price |

## Scenario decisions

Year 1 = 2027. One business, no split.

### 1. Revenue path: proposed 2026-12-28, not agreed yet

**The owner's view (2026-12-28): these are largely speculation, and there is little to go on.** We agree. HYPR has
about three years of sales at 6-16 scanners a quarter, so read the paths as test cases, not forecasts. The base is the
weakest: 139 scanners in 2031 is hard to support when the installed base grows by about 28 a year (35 in 15 months).

Scanners sold x revenue per scanner, plus service. All figures are our assumptions; dollars in millions.

| | 2026 (consensus) | 2027 | 2028 | 2029 | 2030 | 2031 | Growth a year |
|---|---|---|---|---|---|---|---|
| **Bear: revenue** | 20.4 | 18 | 19 | 20 | 21 | 22 | 1% |
| scanners, at $300k | about 54 | 50 | 52 | 54 | 56 | 58 | |
| **Base: revenue** | 20.4 | 25 | 32 | 39 | 46 | 54 | 21% |
| scanners, at $325k | about 54 | 68 | 85 | 103 | 121 | 139 | |
| **Bull: revenue** | 20.4 | 30 | 42 | 58 | 78 | 101 | 38% |
| scanners, at $340-360k | about 54 | 76 | 107 | 145 | 190 | 240 | |

- **2026 start:** consensus is $20.4M, with Q4 at $6.6M (4 analysts, Yahoo, 2026-12-28). About 18 scanners in Q4 fits
  that ($6.6M less $0.75M service, at $320k), so about 54 for the year.
- **Bear, sales stall.** 2025 is the precedent: scanners sold fell from 48 to 38. The price slips to $300k, near the
  $297k average of Q4 2025 to Q2 2026.
- **Base, the two-year pace continues.** Revenue grew 20% a year over two years ($13.3M to $19.1M). But scanners grew
  only 6% a year and price did the rest, so this case needs sales volume to speed up a lot. 2027 is just under the
  lowest analyst ($26.0M), because HYPR missed its first guidance in 2024 and 2025.
- **Bull, wide adoption.** 2027 is above the highest analyst ($28.5M). In 2031, 240 scanners would equal 1.5% of the
  15,600 US sites the company counts, if all were sold in the US. The company calls that level $100M of revenue.
- **Service** is the installed base times revenue per scanner: $12k flat in the bear, $13k to $17k in the base, $14k to
  $22k in the bull. The installed base starts at 235 and grows by 50%, 60% and 70% of scanners sold.
- **Against break-even** ($69-74M a year at today's costs): bull passes it in 2030, base and bear not by 2031.
- **What moves the base most (2031):** 20% fewer scanners gives about $44M; $300k instead of $325k gives about $50M.

### What today's price requires (estimate, 2026-12-28)

The owner preferred this to guessing growth. It asks how much revenue HYPR needs for a share to be worth a set amount,
after the new shares it must sell on the way.

| Value a share, at 2.6x sales | Revenue needed | Growth a year | New shares | Scanners that year |
|---|---|---|---|---|
| **2029:** $0.54, no gain | $43M | 28% | +75% | about 107 |
| **2029:** $0.82, 15% a year | $55M | 39% | +51% | about 138 |
| **2031:** $0.54, no gain | $56M | 22% | +130% | about 138 |
| **2031:** $1.08, 15% a year | $82M | 32% | +76% | about 203 |

**The other way round:** value a share in 2031 for a given growth rate.

| Growth a year | 2031 revenue | At 1.7x (HYPR today) | At 2.6x (STXS) | At 4.2x (IRTC) | Cash raised |
|---|---|---|---|---|---|
| 0% | $20M | $0.08 | $0.12 | $0.21 | $115M |
| 10% | $33M | $0.15 | $0.24 | $0.40 | $95M |
| 20% | $51M | $0.29 | $0.46 | $0.76 | $70M |
| 30% | $76M | $0.62 | $0.95 | $1.53 | $41M |
| 40% | $110M | $1.25 | $1.84 | $2.89 | $24M |

- **Method:** revenue starts at $20.4M (2026 consensus) and grows at a steady rate. Cash costs stay at $39.3M a year and
  gross margin at 57%. Cash starts at $33.1M and is topped up to $10M whenever it would fall lower (our stand-in for the
  loan's redacted minimum). New shares sell at $0.431, 20% below today. Value is revenue x multiple, plus cash, less
  the $15.75M owed on the loan, over 112.0M shares (106.2M plus 5.8M RSUs) plus the new ones.
- **Scanners:** 87% of revenue from devices, at $350k each (assumption; $324k over the last five quarters).
- **Check by hand, 2029, no gain:** 2.6 x $42.9M + $10M - $15.75M = $105.8M, over 196.3M shares = $0.54.
- **What would raise the 2031 no-gain figure of $56M:** costs growing 5% a year, $65M; shares sold 43% below today,
  $62M; a 53% margin, $58M. At other multiples it is $71M (1.7x) or $41M (4.2x).
- **Low-growth rows are not realistic as written.** HYPR could not raise $70-115M at a market value of $57M. It would
  cut costs, sell itself or fail first. Read them as "most of the value is lost".
- **Left out:** options and warrants, which would dilute above about $1.20; the loan's repayment by 2031-03-18, which
  we assume is refinanced; and any effect of the results on the price at which shares are sold.

### 2. EV/sales at the end: agreed with the owner 2026-12-28

| Case | Multiple | Why |
|---|---|---|
| Bear | 1.7x | HYPR's own multiple today |
| Base | 2.6x | STXS, the closest match: hospital equipment, the same gross margin, a similar market value |
| Bull | 4.2x | IRTC, a faster grower. A stretch: IRTC is close to break-even (-6% operating margin), so HYPR would have to be too |

Peer multiples are four quarters to 2026-09-30 at prices of 2026-12-24.

### 3. Discount on new shares: agreed with the owner 2026-12-28

Measured below today's $0.539, not below the price on the day, because that is how our model works.

| Case | Discount | Price | Why |
|---|---|---|---|
| Bear | 75% | $0.13 | The stock would already have fallen, so new shares sell far below today. BFLY's bear uses the same |
| Base | 30% | $0.38 | Between HYPR's two offerings: 20% (February 2025, with warrants) and 43% (October 2025) |
| Bull | 10% | $0.49 | Mostly small sales at the market price through the ATM, as in the first half of 2026 |

Effect on the 2031 base value at 20% growth and 2.6x (estimate): $0.46 at a 20% discount, $0.43 at 30%, $0.37 at 43%.

### 4. Starting cash burn: agreed 2026-12-28

The model takes a burn rate at the start of 2027 and lowers it in a straight line to the break-even year.

| Case | Start, a year | Why |
|---|---|---|
| Bear | $28M | Top of 2026 guidance ($26-28M). It never improves, because sales stall |
| Base | $27M | Middle of guidance, and close to the $27.5M underlying loss over the last four quarters |
| Bull | $25M | Near Q3 2026's annualized rate ($24.4M), which held only because revenue was a record |

- **Cross-check (estimate):** $39.3M of cash costs less 57% of $20.4M revenue is $27.7M.
- **Break-even year, for later:** with these starts, 20% growth fits break-even in about 8 years ($93M burned over five
  years either way), and 35% growth about 4 years ($53M).
- **Revisit if Q4 burn falls outside $3.8-5.8M,** the range that 2026 guidance implies ($26-28M less $22.2M).

### 5. After the Q4 results: growth, break-even year, then the report

1. Decide growth and the break-even year together, with the owner, from Q4 units, revenue per scanner and burn.
2. Write `[HYPR]` in `assumptions.toml` only then. All three cases need every setting, or the report stops with an error.
3. Give it these caveats, which the model leaves out:
   - the loan's repayment in March 2031 ($15M plus a 5% fee), and the further $25M available until the end of 2027
   - any limits on how many shares HYPR can sell
   - a reverse split or a delisting
   - options and warrants
   - a slow-growth bear case is close to a wipeout, and not realistic as written: HYPR couldn't raise that much at
     today's market value, so it would cut costs, sell itself or fail first.
4. The model subtracts the loan at its $13.4M carrying value, but $15.75M is owed. If that moves any case by more than
   about 10%, raise a model change with the owner.

## Questions for the next phase (calls, news, competitors)

- How many of Q4 2025's 16 units were upgrades, and are "net" units after returns or trade-ins?
- Why did international revenue halve in 2025?
- What drove Q3 2026's price per unit, and will it last? How many scanners are Model 2, and what do buyers abroad pay?
- What are the "commercial milestones" for the loan tranches, and does management plan to draw?
- What does management say about a reverse split, and when?
- Does the contrast-agent clearance (FDA submission expected by the end of 2026) open a larger use, or only extend the
  label?
- Why did the installed base grow by about 35 while 60 scanners were sold? How many sales each quarter are upgrades?
- What share of owners pay for service?
- Office scanners: how many are sold, and how often are they used? The company cites 3,000 office scans in the first
  year.
- How much of US demand depends on NIH-funded buyers? The filings list NIH funding as a risk but give no share.

## Sources

- Periodic reports: [Q3 2026 10-Q][q3], [2025 10-K][k25], [2024 10-K][k24], [2023 10-K][k23]
- Releases with guidance: [2026-11-09][r2611], [2026-03-18][r2603], [2025-11-13][r2511], [2025-08-13][r2508],
  [2025-05-13][r2505], [2025-03-17][r2503], [2024-11-12][r2411], [2024-08-08][r2408], [2024-03-21][r2403]
- Early results: [2025-02-11 8-K][r2502], [2026-10-08 presentation][p2610], [2026-01-12][r2601], [2025-10-15][r2510]
- Loan: [8-K, 2026-03-18][loan8k], [loan agreement][loan]
- Offerings: [S-3, 2026-11-09][s3], [prospectus, 2025-10-16][o2510], [prospectus, 2025-02-11][o2502]
- Listing: [2026-09-18][n2609], [2025-05-02][n2505], [2025-08-06][c2508], [2024-05-31][n2405], [2024-07-24][c2407]
- Other: [2026 proxy][proxy], [restructuring, 2025-01-29][cut], [Class B conversion, 2024-06-12][classb]
- SEC rules: [Form S-3][forms3], [staff guidance, Securities Act forms][cdi]
- Nasdaq reverse split rules, law firm summaries, not filings: [Norton Rose Fulbright, 2025-03][rsnrf], [timeline, 2026-06-18][rsrules]

[q3]: https://www.sec.gov/Archives/edgar/data/1833769/000119312526453604/hypr-20260930.htm
[k25]: https://www.sec.gov/Archives/edgar/data/1833769/000119312526114044/hypr-20251231.htm
[k24]: https://www.sec.gov/Archives/edgar/data/1833769/000095017025040281/hypr-20241231.htm
[k23]: https://www.sec.gov/Archives/edgar/data/1833769/000095017024035343/hypr-20231231.htm
[r2611]: https://www.sec.gov/Archives/edgar/data/1833769/000119312526453569/hypr-ex99_1.htm
[r2603]: https://www.sec.gov/Archives/edgar/data/1833769/000119312526113960/hypr-ex99_1.htm
[r2511]: https://www.sec.gov/Archives/edgar/data/1833769/000119312525280181/hypr-ex99_1.htm
[r2508]: https://www.sec.gov/Archives/edgar/data/1833769/000095017025108030/hypr-ex99_1.htm
[r2505]: https://www.sec.gov/Archives/edgar/data/1833769/000095017025070340/hypr-ex99_1.htm
[r2503]: https://www.sec.gov/Archives/edgar/data/1833769/000095017025040251/hypr-ex99_1.htm
[r2411]: https://www.sec.gov/Archives/edgar/data/1833769/000095017024125433/hypr-ex99_1.htm
[r2408]: https://www.sec.gov/Archives/edgar/data/1833769/000095017024093965/hypr-ex99_1.htm
[r2403]: https://www.sec.gov/Archives/edgar/data/1833769/000095017024034697/hypr-ex99_1.htm
[p2610]: https://www.sec.gov/Archives/edgar/data/1833769/000119312526417437/d142207dex992.htm
[p2510]: https://www.sec.gov/Archives/edgar/data/1833769/000119312525240255/d24811dex992.htm
[p2502]: https://www.sec.gov/Archives/edgar/data/1833769/000119312525023996/d867062dex991.htm
[r2502]: https://www.sec.gov/Archives/edgar/data/1833769/000119312525023996/d867062d8k.htm
[r2601]: https://www.sec.gov/Archives/edgar/data/1833769/000119312526009859/d949104dex991.htm
[r2510]: https://www.sec.gov/Archives/edgar/data/1833769/000119312525240255/d24811dex991.htm
[loan8k]: https://www.sec.gov/Archives/edgar/data/1833769/000119312526113996/d86022d8k.htm
[loan]: https://www.sec.gov/Archives/edgar/data/1833769/000119312526113996/d86022dex101.htm
[s3]: https://www.sec.gov/Archives/edgar/data/1833769/000119312526453850/d919001ds3.htm
[o2510]: https://www.sec.gov/Archives/edgar/data/1833769/000119312525241446/d25162d424b5.htm
[o2502]: https://www.sec.gov/Archives/edgar/data/1833769/000119312525024322/d906393d424b5.htm
[n2609]: https://www.sec.gov/Archives/edgar/data/1833769/000119312526395525/hypr-20260917.htm
[n2505]: https://www.sec.gov/Archives/edgar/data/1833769/000095017025062762/hypr-20250430.htm
[c2508]: https://www.sec.gov/Archives/edgar/data/1833769/000095017025103970/hypr-20250806.htm
[n2405]: https://www.sec.gov/Archives/edgar/data/1833769/000095017024067303/hypr-20240529.htm
[c2407]: https://www.sec.gov/Archives/edgar/data/1833769/000095017024086057/hypr-20240724.htm
[proxy]: https://www.sec.gov/Archives/edgar/data/1833769/000119312526147623/d938990ddef14a.htm
[cut]: https://www.sec.gov/Archives/edgar/data/1833769/000095017025010230/hypr-20250128.htm
[classb]: https://www.sec.gov/Archives/edgar/data/1833769/000095017024072416/hypr-20240611.htm
[rsnrf]: https://www.nortonrosefulbright.com/en-us/insights/publications/2025/03/new-nasdaq-and-nyse-rules-on-use-of-reverse-stock-splits
[rsrules]: https://www.securitieslawyer101.com/2026/06/18/nasdaq-reverse-stock-split-rules-timeline/
[forms3]: https://www.sec.gov/files/forms-3.pdf
[cdi]: https://www.sec.gov/rules-regulations/staff-guidance/compliance-disclosure-interpretations/securities-act-forms
