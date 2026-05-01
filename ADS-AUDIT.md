# Ad Performance Audit: CH_NationalShipping1
**Audit Date:** April 30, 2026
**Period Analyzed:** February 1 – April 30, 2026 (90 days)
**Platform:** Google Ads — Performance Max
**Total Spend Analyzed:** $1,847

---

## Overall Ad Performance Score: 50/100 — Needs Work

```
Score: [==================================================          ] 50/100
```

| Range | Interpretation |
|-------|---------------|
| 80–100 | Excellent — minor optimizations only |
| 60–79 | Good — solid foundation with optimization opportunities |
| **40–59** | **Needs Work — significant improvements needed in multiple areas** |
| 20–39 | Poor — fundamental strategy issues to address |
| 0–19 | Critical — major problems, consider pausing and restructuring |

---

## Executive Summary

- **Top Finding:** April mobile ROAS has collapsed to 0.89x — the campaign is currently spending $425 on mobile to return only $380 in conversion value, meaning every mobile dollar spent in April is losing money. This is not a gradual decline; it is a 74% drop in total conversions from March (34.7) to April (9.0) in a single month.
- **Biggest Waste:** Approximately $425 in April mobile spend at sub-breakeven ROAS, plus $46 in tablet spend at 3.59x overall ROAS (with the April tablet data unreliable due to a 200% conversion rate anomaly), plus $0.02 in TV screen spend with zero conversions ever recorded.
- **Biggest Opportunity:** Identifying and resolving the cause of the April conversion collapse. If April performance reverted to February baseline (5.47x ROAS), the same $585 April budget would have returned approximately $3,200 in conversion value instead of $1,082 — a $2,118 difference in a single month.
- **Estimated Improvement with Tier 1 Changes:** 40–60% improvement in ROAS possible if conversion collapse is diagnosed and resolved, device waste is eliminated, and attribution anomalies are cleaned up.

**Critical Context — Attribution Warning:** The overall 90-day ROAS of 6.09x is heavily distorted by two outlier events: March 9 ($2,637 in conversion value from $4.70 spend) and March 3 ($892 value from minimal spend). Removing these two days would reduce the 90-day ROAS materially. Do not use the headline 6.09x figure for strategic decisions. The most reliable recent signal is April's actual performance: 1.85x blended ROAS, with mobile at 0.89x.

**Campaign Structure Note:** Zero impression share at absolute top or top of page across all 90 days and all devices confirms this campaign has no search presence whatsoever. All traffic is coming from Display, Shopping, YouTube, or Gmail placements. This has significant implications for intent quality and conversion reliability.

---

## Performance Dashboard

### Key Metrics vs Benchmarks

*Note: Benchmarks applied are Google Display/Shopping/PMax composites, as impression share data confirms zero search traffic. Standard Google Search benchmarks do not apply.*

| Metric | Your Value (90d) | Display Benchmark | Status | Gap |
|--------|-----------------|-------------------|--------|-----|
| Mobile CTR | 1.15% avg | 0.3–0.5% avg | Above Average | +0.65–0.85pp |
| Computer CTR | 1.6% avg | 0.3–0.5% avg | Strong | +1.1–1.3pp |
| Tablet CTR | 0.3% avg | 0.3–0.5% avg | Below Average | At floor |
| Mobile CPC | ~$0.05 avg | $0.25–$0.50 avg | Anomalously Low | -$0.20–$0.45 |
| Computer CPC | ~$0.28 avg | $0.25–$0.50 avg | Average | On benchmark |
| Overall ROAS (90d) | 6.09x | 2–4x Display avg | Appears Strong* | +2–4x* |
| April ROAS (blended) | 1.85x | 2–4x Display avg | Below Average | -0.15–2.15x |
| April Mobile ROAS | 0.89x | 2–4x Display avg | Critical — Below Breakeven | -1.11–3.11x |
| April Computer ROAS | 3.63x | 2–4x Display avg | Average–Good | On benchmark |
| Conversions per Day | ~0.73/day overall | N/A | Low — 33% active days | — |
| April Conv per Day | ~0.31/day | N/A | Very Low — 10% active days | — |
| Top Impression Share | 0% | >10% healthy PMax | Critical Gap | -10%+ |
| Abs. Top Impression Share | 0% | >5% healthy PMax | Critical Gap | -5%+ |

*The 90-day ROAS figure is not reliable for benchmarking due to confirmed attribution anomalies. See Critical Anomalies section below.*

### Monthly Performance Summary

| Month | Spend | Conversions | Conv Value | ROAS | Conv Days | Zero-Conv Rate |
|-------|-------|-------------|------------|------|-----------|---------------|
| February | $662 | 22.3 | $3,621 | 5.47x | ~8/28 | 71% of days |
| March | $600 | 34.7 | $6,552 | 10.92x* | ~15/31 | 52% of days |
| April | $585 | 9.0 | $1,082 | 1.85x | ~3/29 | 90% of days |
| **TOTAL** | **$1,847** | **66.0** | **$11,255** | **6.09x*** | **~26/88** | **70% of days** |

*March 10.92x ROAS is heavily inflated by two attribution anomaly events (Mar 3 and Mar 9) worth ~$3,529 in flagged conversion value.*

### Scoring Breakdown

| Dimension | Weight | Score | Key Finding |
|-----------|--------|-------|-------------|
| Cost Efficiency | 25% | 12/25 | April mobile ROAS at 0.89x is sub-breakeven; campaign is currently losing money on its largest spend device |
| Creative Performance | 20% | 13/20 | CTR is stable and above display benchmark — this is NOT a creative fatigue problem. Score held back by zero search/top impression share |
| Conversion Quality | 25% | 8/25 | 74% conversion volume drop in April, spiky attribution-unreliable pattern, multiple fractional/modeled conversions, two extreme outlier events |
| Audience Targeting | 15% | 8/15 | No device exclusions in place, TV and tablet generating waste, zero search presence means all traffic is lower-intent display audience |
| Budget Optimization | 15% | 9/15 | 69% of budget going to mobile, which is currently the worst-performing device in April; no automated rules or bid adjustments in evidence |
| **TOTAL** | **100%** | **50/100** | **Needs Work — conversion collapse and attribution integrity are the two highest-priority issues** |

---

## Detailed Analysis

### Creative Fatigue Assessment

**Verdict: NOT Creative Fatigue**

Creative fatigue is not the issue with this campaign. The evidence is clear:

| Signal | Threshold for Fatigue | Actual Value | Fatigue Detected? |
|--------|-----------------------|--------------|-------------------|
| CTR decline >20% over 7 days | >20% sustained drop | CTR stable at 0.95–1.42% mobile, 0.73–2.59% computer | No |
| Frequency increase | >3 per 7 days | Not provided, but CTR stability indicates frequency is not saturating audiences | No |
| CPC increase >30% | Sustained increase | Mobile CPC remains extremely low ($0.01–$0.17); Computer CPC variable but no trend increase | No |
| Creative quality score declining | Declining score | No data indicating creative score drop | No |
| Conversion rate declining with stable CTR | Conv rate drop while CTR holds | CTR holds — conversions have collapsed independently of click volume | Conversion-layer issue, not creative |

The CTR data is actually above the display network benchmark across both mobile and desktop. Ads are still generating clicks at a healthy rate. The problem is what happens after the click. This is a **post-click conversion collapse**, not a creative fatigue problem.

**Implication:** Do not pause or refresh ad creative as a primary response to April's performance drop. The creative is working. The failure is in the conversion layer — either tracking, landing page, offer, or audience quality.

---

### Audience Analysis

#### Device Performance Breakdown

| Device | Spend | % Budget | Conversions | Conv Value | ROAS | Assessment |
|--------|-------|----------|-------------|------------|------|------------|
| Mobile | $1,270 | 69% | 53 | $8,291 | 6.53x overall | 90-day figure misleading — April ROAS is 0.89x |
| Computers | $531 | 29% | 11 | $2,800 | 5.27x overall | Most reliable performer; April ROAS 3.63x |
| Tablets | $46 | 2.5% | 2 | $164 | 3.59x overall | Low volume, anomalous April data (200% conv rate) |
| TV screens | $0.02 | ~0% | 0 | $0 | 0x | Zero value, should be excluded immediately |

#### April Device ROAS — The Critical Picture

| Device | April Spend | April Conv Value | April ROAS | Action Required |
|--------|-------------|-----------------|------------|-----------------|
| Mobile | $425 | $380 | **0.89x — below breakeven** | Immediate investigation; bid reduction |
| Computers | $148 | $538 | **3.63x — acceptable** | Hold or increase allocation |
| Tablets | ~$12 est. | $164* | Unreliable* | Monitor; 200% conv rate is a tracking anomaly |
| TV screens | $0.02 | $0 | 0x | Exclude immediately |

*April 26 tablets: 1 click generated 2 conversions and $164 in value. A 200% conversion rate is physically impossible without attribution error or a double-fire tracking event. This data should not be used for decision-making.*

#### No Search Presence — A Fundamental Discovery

The most structurally important finding in this audit is that **Impression Share (Absolute Top)% = 0% and Impression Share (Top)% = 0% for every single day across all 90 days and all devices.**

This means:
- The campaign has never appeared in a Google Search results page
- All 66 conversions and all $11,255 in conversion value came from Display, Shopping, YouTube, or Gmail placements
- There is no search-intent traffic — every visitor was interrupted, not seeking

**Why this matters for conversion rate reliability:**
Search traffic converts at 3–8%+ because users are actively searching for a solution. Display/Shopping traffic converts at 0.5–2% because users are browsing, not intent-driven. The campaign's conversion rate and ROAS volatility is partly explained by the absence of any high-intent search traffic. When Google's algorithm shifts which non-search placements it uses, conversion rates fluctuate dramatically.

#### CTR by Device — Placement Signal

| Device | CTR Range | Average CTR | Benchmark (Display) | Assessment |
|--------|-----------|-------------|---------------------|------------|
| Mobile | 0.95–1.42% | ~1.15% | 0.3–0.5% | 2–3x above benchmark — ads are compelling |
| Computers | 0.73–2.59% | ~1.6% | 0.3–0.5% | 3–4x above benchmark — strong creative match |
| Tablets | 0.05–0.65% | ~0.3% | 0.3–0.5% | At the floor of benchmark |
| TV screens | 0% | 0% | N/A | No engagement possible — exclude |

#### Average CPC — Placement Quality Concern

| Device | CPC Range | Average CPC | What This Signals |
|--------|-----------|-------------|-------------------|
| Mobile | $0.01–$0.17 | ~$0.05 | Extremely low — likely low-quality display inventory, app traffic, or content network. Not premium placements. |
| Computers | $0.02–$1.22 | ~$0.28 | Normal display/shopping range |
| Tablets | $0.01–$0.80 | Low avg | One Feb 23 anomaly: $7.39 CPC on 3 clicks, 10% CTR — suggests Google tested a high-value auction that did not recur |

The $0.05 average mobile CPC is a concern. While cheap CPCs look efficient on paper, extremely low CPCs on display networks typically indicate:
1. Low-value content network placements (news sites, apps, games)
2. Broad audience targeting reaching unqualified users
3. Potential bot traffic or invalid clicks on low-quality publisher sites

The April mobile conversion collapse (0.89x ROAS while CTR remains stable) is consistent with a shift in Google's placement mix toward lower-quality inventory — more clicks from unqualified sources that do not convert.

---

### Budget Waste Report

| Waste Category | Spend | Period | Evidence | Estimated Waste | Priority |
|----------------|-------|--------|----------|-----------------|----------|
| April mobile sub-breakeven spend | $425 | April | ROAS 0.89x — spending $1 to return $0.89 | ~$45 net loss on $425 spend | Critical |
| TV screen spend — zero conversions | $0.02 | 90 days | 0 conversions, 0 ROAS, ever | $0.02 | Immediate (principle) |
| Tablet low-volume unreliable spend | $46 | 90 days | Only 2 conversions total in 90 days; April data anomalous | ~$20–30 if ROAS is actually sub-3x | Medium |
| Attribution-inflated "false ROAS" on Mar 9 | — | Mar 9 | $2,637 value from $4.70 spend (561x ROAS) — almost certainly a tracking error; if conversions were actually zero, March ROAS drops from 10.92x to ~5.1x | Not direct spend waste, but creates false confidence | High |
| Attribution-inflated "false ROAS" on Mar 3 | — | Mar 3 | 2.65 conversions, $892 value, 124x ROAS — Google-modeled conversion likely over-credited | Same as above | High |
| Zero search presence opportunity cost | $1,847 | 90 days | If even 20% of budget reached search-intent traffic, conversion rates would likely be 3–5x higher | Qualitative — structural inefficiency | Strategic |

**Total Quantifiable Direct Waste (conservative estimate): $65–$75 over the 90-day period**

The more significant issue is not the waste in absolute dollars — it is the **structural inefficiency** of spending 69% of budget on a device (mobile) that is currently below breakeven, and the **false confidence** created by the March attribution anomalies that inflated the ROAS narrative heading into April budget decisions.

---

### Funnel Leak Analysis

```
IMPRESSIONS
    |
    | CTR: 1.15% Mobile (good — above display benchmark)
    | CTR: 1.6% Computer (good — above display benchmark)
    |
    v
CLICKS  <--- NO LEAK HERE. CTR is stable and healthy.
    |
    | [UNKNOWN: Landing page load speed, mobile UX, bounce rate]
    |
    v
LANDING PAGE VIEWS  <--- POTENTIAL LEAK POINT 1
    |
    | Conversion rate data not directly available, but:
    | February: ~1.1 conv per conv-day avg
    | March: ~2.3 conv per conv-day avg (inflated by anomalies)
    | April: ~3.0 conv per conv-day on the ~3 days it converted, BUT
    |         27 of 29 days showed ZERO conversions on mobile
    |
    v
CONVERSIONS  <--- PRIMARY LEAK POINT. April mobile went from
                  converting regularly to converting on <10% of days.
```

#### Monthly Conversion Active Days

| Month | Total Days | Days with Any Conversion | Zero-Conv Rate | Zero-Conv Mobile Specifically |
|-------|------------|--------------------------|----------------|-------------------------------|
| February | 28 | ~8 | 71% | 20/28 days (71%) |
| March | 31 | ~15 | 52% | 16/31 days (52%) |
| April | 29 | ~3 | ~90% | 27/29 days (93%) |

The zero-conversion day trend on mobile has worsened dramatically from February to April. In March, the algorithm found converting placements roughly half the time. In April, it found them on fewer than 1 in 10 days.

#### Possible Causes of April Conversion Collapse

The following should be investigated in priority order:

1. **Conversion tracking failure or change.** If a conversion tag stopped firing (e.g., due to a website code change, CMS update, or tag manager modification in late March/early April), conversions would disappear from Google Ads while purchases might still be occurring. This is the highest-priority investigation item.

2. **Landing page change or degradation.** If the landing page was modified in late March — new layout, new offer, slower load time on mobile, checkout flow change — conversion rates would drop while click volume remains stable. The CTR stability is strong evidence that the ad creative did not change. Something changed after the click.

3. **Google automated PMax changes.** Performance Max campaigns allow Google to adjust bidding strategy, asset serving, audience expansion, and placement mix without advertiser input. Google may have shifted the campaign toward broader, lower-intent audiences in late March or early April based on its own signals. Check the "Automatically applied recommendations" log in the Google Ads account for any changes applied in the March 25 – April 5 window.

4. **Offer or inventory change.** If the product being advertised went out of stock, the price changed, or a promotional offer expired in late March, the conversion rate would drop immediately.

5. **Placement mix quality degradation.** As the campaign scaled in March (driven in part by high artificial ROAS signals from the attribution anomalies), Google may have expanded to lower-quality placements. The $0.05 mobile CPC suggests the campaign is running on very cheap inventory. As bidding optimized toward high-ROAS signals, it may have expanded into placements that produced lots of cheap clicks but zero conversions.

6. **Seasonality.** February–March is typically a stronger shipping/logistics season. If CH_NationalShipping1 serves a seasonal vertical, April may represent natural seasonal softening. However, a 74% conversion drop and 0.89x mobile ROAS is more severe than typical seasonal variation.

#### Fractional Conversion Pattern — Google-Modeled Attribution

Multiple days show fractional conversions (0.33, 0.99, 1.01, 1.50, 2.65). These are Google-modeled conversions — Google's data-driven attribution assigns fractional credit across touchpoints rather than last-click. This is normal and expected in PMax campaigns. However, it means:

- Conversion counts are estimates, not hard counts
- The actual number of purchases may differ from reported conversions
- Modeled conversion accuracy degrades when there is insufficient data (low conversion volume like April compounds this)

---

## Critical Anomalies — Flagged for Verification

These events should be verified against actual sales/CRM records before any reporting or budget decisions are made based on the 90-day ROAS figure.

| Date | Device | Spend | Reported Conv | Reported Value | Implied ROAS | Issue |
|------|--------|-------|---------------|----------------|--------------|-------|
| Mar 9 | All | $4.70 | 4 | $2,637 | 561x | Statistically impossible for display; likely a delayed attribution event, duplicate conversion fire, or test transaction |
| Mar 3 | All | ~$7 est. | 2.65 | $892 | 124x | Google-modeled over-attribution; verify against actual revenue |
| Feb 26 | Computers | $8.65 | 2 | $1,271 | 147x | Verify — $635 avg order value from 2 display clicks is unusual |
| Feb 16 | Mobile | $12.26 | 1 | $544 | 44x | Single $544 transaction from a $0.05 CPC mobile display click — verify against orders |
| Apr 26 | Tablets | — | 2 | $164 | — | 1 click → 2 conversions = 200% conversion rate. Tracking double-fire or anomaly. Do not count as reliable data. |
| Mar 11 | All | — | 0.01 | — | — | Fractional conversion at $3,669 cost/conv — data artifact, ignore |

**Recommendation:** Cross-reference these specific dates against your order management system, Shopify/WooCommerce/CRM, or payment processor records. If the March 9 $2,637 event does not correspond to actual orders on that date, the conversion tracking has a misfire that is inflating reported performance.

---

## Recommendations

### Tier 1: Immediate Actions (This Week)

| # | Action | Expected Impact | Effort |
|---|--------|----------------|--------|
| 1 | **Exclude TV screens from the campaign.** Apply a -100% bid adjustment or device exclusion for TV screens in campaign settings. This device has spent $0.02 across 90 days with zero conversions ever. It contributes nothing and will scale to waste as budgets grow. | Eliminates a zero-ROAS device category | Low — 2 minutes in Google Ads |
| 2 | **Audit conversion tracking immediately.** Check Google Tag Manager or the conversion tag implementation to confirm the purchase conversion tag is firing correctly on the order confirmation page. Check for any code changes deployed to the site in the March 25 – April 5 window. Compare Google Ads reported conversions for April against actual orders in your backend system. | If tracking is broken, fixing it restores visibility immediately; if tracking is fine, rules out the most common cause | Low–Medium — 1–2 hours |
| 3 | **Check Google Ads "Automatically Applied Recommendations" log for late March/early April changes.** Navigate to Recommendations > Auto-applied in the Google Ads account. Look for any automated changes to bidding strategy, campaign goals, URL expansion, or asset serving applied between March 20 and April 10. If changes were auto-applied, review and reverse any that broadened audience targeting or switched bidding strategy. | May directly identify the cause of conversion collapse | Low — 15 minutes |
| 4 | **Apply a device bid adjustment to reduce mobile spend while April ROAS is below breakeven.** Apply a -30% to -50% bid adjustment on mobile while the conversion collapse is investigated. This will not fix the underlying problem but will reduce spend on a device returning 0.89x ROAS while you diagnose. Monitor daily. Do not apply -100% as mobile was 6.53x over 90 days — this may be temporary. | Reduces financial exposure on sub-breakeven device; preserves budget for computers (April ROAS 3.63x) | Low — 5 minutes in Google Ads |
| 5 | **Verify the March 9 and March 3 attribution anomalies against actual sales records.** Specifically: did you receive orders totaling approximately $2,637 on March 9 and $892 on March 3? Check your order management system. If these conversions are real, your tracking is accurate. If they are not, you have a duplicate-fire or mis-attribution issue that has been overstating ROAS for two months. | Establishes true baseline ROAS for campaign evaluation | Low — 30 minutes |
| 6 | **Flag the April 26 tablet event (1 click, 2 conversions, $164 value) to your developer.** A 200% conversion rate from a single click is a tracking implementation error — either the conversion tag is firing twice on one page load, or a back-end event is triggering two purchase events for one transaction. This will compound as tablet traffic scales. | Fixes data integrity; prevents future over-reporting | Low — flag to dev team today |
| 7 | **Add Search Themes to the PMax campaign.** In the campaign settings, add 5–10 specific search themes relevant to your shipping/logistics offer (e.g., "national shipping services," "freight shipping quote," "business shipping solutions"). This gives Google signals to seek out search-intent placements. While it does not guarantee search impressions, it is the primary lever available within PMax to push toward search inventory. | May generate first search impression share; increases traffic quality over 2–4 weeks | Low–Medium — 20 minutes |

---

### Tier 2: Short-Term Optimizations (Next 2 Weeks)

| # | Action | Expected Impact | Effort |
|---|--------|----------------|--------|
| 1 | **Shift budget allocation toward Computers while mobile underperforms.** If mobile bid adjustment reduces mobile spend by 30–40%, reallocate that budget to Computers (April ROAS 3.63x) or hold it as a daily budget buffer. The split should move from 69%/29% mobile/computer toward 50%/45% or similar until mobile ROAS recovers. | Improve blended ROAS by routing budget to the device that is currently converting | Medium — ongoing monitoring |
| 2 | **Conduct a mobile landing page audit.** Since CTR is stable but mobile conversions have collapsed, load the landing page on a mobile device and complete a purchase test or at minimum a full checkout walkthrough. Check: page load time on mobile (target under 2.5 seconds), checkout form usability on small screen, any broken elements, trust signals visibility on mobile, and offer clarity above the fold. Compare to February when mobile converted at 6.53x ROAS. | If a mobile UX issue is found, fixing it can restore mobile conversion rates immediately | Medium — 2–4 hours |
| 3 | **Review tablet bid strategy and set a bid adjustment.** Tablet has spent $46 across 90 days with only 2 conversions and a 3.59x overall ROAS (with April data unreliable). Apply a -30% tablet bid adjustment to reduce allocation to this device until cleaner data accumulates. Tablets are typically the weakest-performing device on display networks and PMax. | Reduces spend on a low-signal device; redirects to better-performing inventory | Low — 5 minutes |
| 4 | **Add negative audiences to limit low-intent display traffic.** In the PMax campaign's audience signals section, add exclusions for audiences unlikely to convert: children's content categories, non-relevant interest segments, competitor brand audiences if applicable. This can help push Google's optimization away from the cheap-but-non-converting display inventory that appears to have taken over in April. | Improves audience quality; may improve conversion rate within 1–2 weeks as optimization re-learns | Medium — 1–2 hours |
| 5 | **Build a separate audience signal asset group.** If the campaign currently uses a single asset group, create a second asset group with stronger audience signals — first-party customer list upload (if available), custom intent audiences built from your top converting keywords, and in-market audiences for your shipping/logistics vertical. This gives Google's algorithm better signals for who to target. | Improves audience targeting quality over 2–4 weeks | Medium — 3–4 hours |
| 6 | **Implement a conversion value rule for mobile vs. desktop.** If mobile customers have lower lifetime value or higher return rates than desktop customers (a common pattern in shipping/B2B categories), apply a conversion value rule that downweights mobile conversion values. This will tell Google's Smart Bidding that mobile conversions are worth less, causing it to bid less aggressively for mobile placements and reduce the 69% mobile budget skew. | Structural fix to mobile over-allocation; improves long-term bidding intelligence | Medium — 2 hours |

---

### Tier 3: Strategic Changes (Next 30 Days)

| # | Action | Expected Impact | Effort |
|---|--------|----------------|--------|
| 1 | **Launch a separate Google Search campaign alongside PMax.** The zero impression share finding is the most important structural issue in this account. PMax does not guarantee search coverage. A dedicated Search campaign with exact and phrase match keywords targeting high-intent shipping/logistics queries will capture users actively searching for your service — the highest-intent, highest-converting traffic available on Google. Even with 15–20% of total budget, a Search campaign could outperform the entire PMax campaign in conversion quality. | Highest long-term impact action; introduces genuine search intent traffic | High — 1–2 days to build properly |
| 2 | **Complete a full conversion tracking audit and implement enhanced conversions.** Work with a developer to audit every conversion action in the account: confirm purchase tag fires once and only once per transaction, implement enhanced conversions (passing hashed customer data), and set up value rules if different product categories have different average order values. This fixes the attribution anomaly risk and improves Smart Bidding quality. | Fixes data integrity permanently; improves bidding signal quality | High — developer required, 4–8 hours |
| 3 | **Perform a structured landing page A/B test.** Using Google Optimize or your CMS's built-in testing, test the current landing page against a variant with: stronger mobile-first layout, simplified above-the-fold CTA, social proof elements, and urgency/scarcity for the shipping offer. Run for a minimum of 2 weeks with statistical significance threshold set at 95%. | If a landing page issue is contributing to April collapse, this will quantify and fix it | High — designer/developer required |
| 4 | **Evaluate campaign architecture: split into mobile-specific and desktop-specific campaigns.** Google PMax gives limited device-level control. If mobile and desktop audiences respond to fundamentally different messaging (B2C mobile impulse vs. B2B desktop research), two separate PMax campaigns — one with mobile bid adjustments and mobile-optimized assets, one with desktop-focused assets and landing pages — would give more control. This is a structural overhaul, not a quick fix. | Long-term improvement to device-level optimization and creative relevance | Very High — 1–2 weeks planning and migration |
| 5 | **Evaluate the "national" scope of CH_NationalShipping1.** The campaign name indicates national targeting. Depending on the business vertical, national targeting on a display-only PMax campaign may be too broad, spreading budget too thinly across geographic markets with very different conversion rates. A geo-performance report (by state or region) may reveal that 80% of conversions come from 20% of geographic coverage. If so, geo-targeted campaigns focused on high-converting regions would improve efficiency significantly. | Potentially large ROAS improvement if geographic waste is significant | Medium — requires geo data pull and analysis |

---

## Projected Impact of Tier 1 Changes

| Action | Current Performance | Projected Outcome | Confidence | Timeframe |
|--------|--------------------|--------------------|------------|-----------|
| Exclude TV screens | $0.02 spent, 0 ROAS | $0.02 saved; negligible but correct | High | Immediate |
| Conversion tracking audit | April: 9 conversions reported | If tag broken and fixed: potentially 2–4x conversion volume visible; if tracking is correct: confirms April underperformance is real | High | 1–3 days |
| Mobile bid adjustment -30 to -50% | April mobile: $425 spend, 0.89x ROAS | Reduce mobile spend to $210–$300; reallocate $125–$215 to computers at 3.63x ROAS; blended April ROAS could improve from 1.85x to 2.5–3.0x | Medium | 3–7 days to see change |
| Add Search Themes | 0% top impression share | 2–5% top impression share after 2–4 weeks of learning; introduces first search-intent traffic | Medium-Low | 2–4 weeks |
| Fix April 26 tablet double-fire | 1 click = 2 conversions reported | Accurate conversion counting; small downward adjustment to conversion totals | High | Immediate post-fix |
| Verify March anomalies against actual orders | 90-day ROAS: 6.09x (stated) | True 90-day ROAS likely 4.0–5.0x after removing attribution anomalies; more accurate baseline for planning | High | 1 day |

---

## Summary Findings Matrix

| Finding | Severity | Confidence | Action Required |
|---------|----------|------------|-----------------|
| April mobile ROAS at 0.89x — below breakeven | Critical | High | Immediate bid adjustment + root cause investigation |
| Zero impression share — no search traffic | Critical | High (data confirmed) | Add Search Themes; build separate Search campaign |
| 74% conversion drop February→April | Critical | High | Conversion tracking audit; LP audit; check auto-applied changes |
| March ROAS inflated by attribution anomalies | High | High | Verify against actual orders; adjust strategic baseline |
| TV screens spending with 0x ROAS | Medium | High | Exclude immediately |
| Tablet April 200% conversion rate | Medium | High | Flag to developer; fix tracking double-fire |
| Mobile CPC at $0.05 avg suggesting low-quality inventory | Medium | Medium | Monitor placement report; add placement exclusions if confirmed |
| 70% of campaign days have zero conversions | High | High | Address through audience quality + search campaign addition |
| Tablet low overall ROAS (3.59x) with small sample | Low-Medium | Low (small sample) | Apply -30% bid adjustment; monitor |

---

## Next Steps

1. **Today:** Exclude TV screens. Apply -30% to -50% mobile bid adjustment. Pull the Google Ads "Automatically Applied Recommendations" log for March 20 – April 10.
2. **Within 24–48 hours:** Complete conversion tracking audit — compare April Google Ads conversion count against actual order records. Verify March 9 and March 3 anomaly dates against actual sales.
3. **Within 3–5 days:** Complete mobile landing page walkthrough on an actual mobile device. Add Search Themes to the PMax campaign.
4. **Within 7 days:** Apply tablet bid adjustment. Begin building audience signals asset group. Implement negative audiences.
5. **Within 2 weeks:** Re-audit campaign performance with `/ads audit` to assess whether Tier 1 actions have moved the needle. If April mobile ROAS has not recovered above 2x, escalate to the Tier 3 Search campaign build.
6. **Within 30 days:** Begin Search campaign build alongside PMax. Complete landing page A/B test setup. Conduct geo-performance analysis.

**Re-audit trigger:** If mobile ROAS does not recover above 2.0x within 14 days of implementing Tier 1 actions, the conversion collapse should be treated as structural (not temporary) and the Tier 3 Search campaign build should be accelerated.

---

*Audit generated by Claude Code — AI Ads Strategist*
*Audit Date: April 30, 2026*
*Campaign: CH_NationalShipping1 | Platform: Google Ads Performance Max*
*Period: February 1 – April 30, 2026 (90 days) | Total Spend: $1,847*
