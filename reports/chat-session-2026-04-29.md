# AI Ads Claude — Chat Session
**Date:** 2026-04-29
**Session:** Skill Exploration & Intake

---

## 1. /ads-audit — Ad Performance Auditor

**Claude:**

### Ad Performance Auditor

Ready to diagnose your campaigns. Let's start by gathering your data.

**How would you like to share your campaign data?**

**Option A — Manual Input**
Paste your key metrics directly. I'll need:
- Platform (Meta, Google, TikTok, LinkedIn, etc.)
- Campaign objective (awareness, traffic, conversions, leads)
- Date range / how long it's been running
- Spend, Impressions, Clicks, CTR, CPC
- Conversions, Conversion Rate, CPA or ROAS
- Frequency (if available)
- Ad creative type (image, video, carousel)

**Option B — Screenshot**
Share a screenshot of your Ads Manager dashboard and I'll extract the metrics from it.

**Option C — Described Data**
Just tell me what's happening in plain language — e.g., "I'm spending $50/day on Meta, getting clicks but no purchases" — and I'll ask follow-up questions to fill in the gaps.

**Also helpful to know:**
- What industry/business type are you in? (e-commerce, SaaS, local service, etc.)
- What's your primary goal — lower CPA, higher ROAS, more volume, or just a general health check?
- Have you noticed any specific issues, or is this a routine audit?

---

## 2. /ads-budget — Budget Allocation & ROI Projector

**Claude:**

### Budget Allocation & ROI Projector

To build your plan, I need a few details. Let's start with the essentials:

**Required Inputs**

**1. Monthly Budget**
How much are you planning to spend on ads per month?
*(e.g., $1,000 / $3K / $5,000/mo)*

**2. Business Type**
Which best describes you?
- E-commerce (physical or digital products)
- SaaS / Software
- Local Service (dental, legal, trades, etc.)
- Agency / B2B Services
- Creator / Course / Info Product
- Restaurant / Food
- Real Estate
- Other (describe)

**3. Average Order Value (AOV)**
What's the average revenue per sale/customer?
*(e.g., $97 course, $500 service package, $65 average cart)*

**4. Customer Lifetime Value (LTV)**
Do customers buy more than once? Rough estimate of total value per customer over their lifetime?
*(If unsure, I'll estimate as AOV × 2.5)*

**5. Profit Margin**
Roughly what % of revenue is profit after COGS/delivery?
*(This sets your break-even CPA — the most important number in the plan)*

**Optional but helpful:**
- Which platforms are you currently running on (or interested in)?
- Do you have pixel/tracking data already installed?
- Any platforms you want to exclude?

---

## 3. /ads-landing — Landing Page Audit & Optimizer

**Claude:**

### Landing Page Audit & Optimizer

No URL detected. I can work two ways — which do you need?

**Option A: Audit an Existing Landing Page**

Provide a URL and I'll fetch the page, score it across 8 categories, and deliver specific before/after rewrites.

What you'll get:
- Overall score (0-100) across message match, CTA clarity, trust signals, above-the-fold impact, copy quality, form friction, mobile optimization, and page speed
- Section-by-section before/after copy rewrites
- Priority action plan ranked by conversion impact
- Estimated conversion rate improvement

Just share: `your-landing-page-url.com`

**Option B: Build a Landing Page from Scratch**

No page yet? I'll write the complete copy outline — headline, subheadline, hero CTA, problem section, solution walkthrough, benefit bullets, testimonial placeholders, FAQ, and final CTA block.

What I need:
1. Business type — what do you sell / offer?
2. Primary offer — what is the visitor converting on? (purchase, free trial, book a call, download, etc.)
3. Target audience — who is this page for? What's their main pain point?
4. Conversion action — what should the visitor do? (buy, sign up, call, book, download)
5. Price point — free, paid, subscription? Rough price range?

---

## 4. /ads-competitors — Competitive Ad Intelligence

**Claude:**

### Competitive Ad Intelligence

No URL detected. To run a full competitive analysis, I need your business URL as the starting point — I'll use it to understand your positioning, then identify and analyze 3-5 competitors against you.

**What I Need to Get Started**

Your business URL: *(e.g., `yourwebsite.com` or `yourwebsite.com/landing-page`)*

This is the only required input. From there I'll:

1. Fetch your site to map your positioning, offer, and audience
2. Search for 3-5 direct and indirect competitors
3. Fetch each competitor's website
4. Scan Meta Ad Library, Google Ads Transparency Center, and LinkedIn for their active ads
5. Reverse-engineer their targeting, creative approach, and messaging
6. Identify the gaps — what they're NOT doing that you can own
7. Build your "Beat the Competition" strategy with specific ad angles and hooks
8. Deliver everything as `ADS-COMPETITORS.md`

**Optional — speeds up the analysis:**
- Your industry / niche (if not obvious from the URL)
- Any specific competitors you already know about and want included
- The platform you're most focused on competing on (Meta, Google, LinkedIn, TikTok)

---

## 5. /ads-creative — Creative Brief Generator

**Claude:**

### Creative Brief Generator

No URL or product detected. I'll need a few details to build production-ready briefs for your designers, video editors, and UGC creators.

**What I Need**

**1. Product or Service**
What are you advertising? Give me a clear 1-2 sentence description.

**2. Target Audience**
Who is this ad for? Age range, role, lifestyle, or pain point.

**3. Top 3 Selling Points**
What are the three most compelling reasons someone should buy/try/sign up?

**4. Brand Colors**
Hex codes preferred. If you don't have them, tell me the color vibe or I'll recommend an industry-appropriate palette.

**5. Platforms**
Which platforms are these ads running on? Determines formats and aspect ratios.
*(Meta / Google / TikTok / LinkedIn / YouTube / Pinterest — or "all of them")*

**Optional but helpful:**
- Any competitors whose style you want to differ from
- Existing brand assets (logo style, photography style)
- Tone direction (bold and punchy / warm and conversational / authoritative and data-driven)

Once you share these, I'll generate 5 complete briefs: Static Image, Carousel, 15s Video, 60s Video, and UGC-Style — each with full visual concepts, copy, shot lists, and platform specs, saved to `ADS-CREATIVE-BRIEF.md`.

---

## 6. /ads-quick — 60-Second Ad Readiness Snapshot

**Claude:**

### 60-Second Ad Readiness Snapshot

This skill requires a URL — it fetches your homepage and scores it in under 60 seconds across 5 dimensions.

**Usage:** `/ads quick yourwebsite.com`

Share your URL and I'll instantly assess:

- Value proposition strength
- Offer clarity
- CTA quality
- Landing page readiness
- Trust signal presence

And deliver a score, platform recommendation, estimated budget, and one clear next step — all in under 40 lines.

**What's your URL?**

---

## Skills Reference

| Command | Purpose |
|---|---|
| `/ads audit` | Analyze existing campaigns — CTR, CPA, ROAS vs benchmarks, creative fatigue, budget waste |
| `/ads budget <amount>` | Allocate a monthly budget across platforms with 3 scenarios and ROI projections |
| `/ads landing <url>` | Score a landing page (0-100) and get before/after copy rewrites |
| `/ads competitors <url>` | Identify 3-5 competitors, reverse-engineer their ads, find positioning gaps |
| `/ads creative <url or product>` | Generate 5 creative briefs: static, carousel, 15s video, 60s video, UGC |
| `/ads quick <url>` | 60-second ad readiness snapshot — score + platform recommendation |
| `/ads strategy <url>` | Full 5-agent parallel strategy: audience + creative + funnel + budget + competitors |
| `/ads audience <url>` | Build 5-7 detailed audience personas with platform targeting parameters |
| `/ads copy <platform>` | Generate 10+ ad copy variations with A/B testing and character-count compliance |
| `/ads hooks <url>` | Generate 20+ scroll-stopping hooks by psychological angle |
| `/ads video <url>` | Write video scripts for 15s, 30s, and 60s with shot-by-shot breakdowns |
| `/ads funnel <url>` | Build a full TOFU/MOFU/BOFU/retargeting funnel architecture |
| `/ads keywords <url>` | Build a complete Google Ads keyword strategy with ad group structure |
| `/ads testing <url>` | Create an A/B testing plan with 90-day calendar |
| `/ads report-pdf` | Convert a markdown strategy report into a PDF |

---

*Generated by AI Ads Claude — Claude Code Skills Package*
*Contact: sandeepp@4xdigital.ai*
