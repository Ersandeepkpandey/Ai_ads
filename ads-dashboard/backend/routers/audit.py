from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter(prefix="/audit", tags=["Audit"])

# Platform benchmarks (industry averages)
BENCHMARKS = {
    "google": {"ctr": 2.0, "conversion_rate": 3.75, "quality_score_min": 7},
    "meta": {"ctr": 1.0, "frequency_max": 3.5, "cpc_max": 2.0},
}


class CampaignData(BaseModel):
    campaigns: List[dict]
    keywords: Optional[List[dict]] = []
    ads: Optional[List[dict]] = []


class MetaData(BaseModel):
    campaigns: List[dict]
    adsets: Optional[List[dict]] = []
    ads: Optional[List[dict]] = []


def _score(value, target, higher_is_better=True, weight=1.0):
    if target == 0:
        return 0
    ratio = value / target
    if higher_is_better:
        return min(ratio, 1.0) * 10 * weight
    else:
        return max(0, 1 - (value - target) / target) * 10 * weight


@router.post("/google")
def audit_google(data: CampaignData):
    issues = []
    recommendations = []
    score_components = []

    campaigns = data.campaigns
    keywords = data.keywords or []
    ads = data.ads or []

    if not campaigns:
        return {"score": 0, "grade": "N/A", "issues": ["No campaign data"], "recommendations": [], "breakdown": {}}

    # ── CTR Analysis ──────────────────────────────────────────────────────────
    avg_ctr = sum(c["ctr"] for c in campaigns) / len(campaigns)
    ctr_score = _score(avg_ctr, BENCHMARKS["google"]["ctr"], higher_is_better=True, weight=2)
    score_components.append(ctr_score)

    if avg_ctr < BENCHMARKS["google"]["ctr"]:
        issues.append(f"Low average CTR: {avg_ctr:.2f}% (benchmark: {BENCHMARKS['google']['ctr']}%)")
        recommendations.append("Test new ad headlines and descriptions. Use Dynamic Search Ads or RSAs.")
    else:
        recommendations.append(f"CTR is strong at {avg_ctr:.2f}% — above the {BENCHMARKS['google']['ctr']}% benchmark.")

    # ── Conversion Rate Analysis ───────────────────────────────────────────────
    total_clicks = sum(c["clicks"] for c in campaigns)
    total_conversions = sum(c["conversions"] for c in campaigns)
    conv_rate = (total_conversions / total_clicks * 100) if total_clicks > 0 else 0
    conv_score = _score(conv_rate, BENCHMARKS["google"]["conversion_rate"], higher_is_better=True, weight=3)
    score_components.append(conv_score)

    if conv_rate < BENCHMARKS["google"]["conversion_rate"]:
        issues.append(f"Conversion rate {conv_rate:.2f}% below benchmark ({BENCHMARKS['google']['conversion_rate']}%)")
        recommendations.append("Audit landing pages for message match, speed, and mobile UX. Add trust signals.")

    # ── Budget Utilization ─────────────────────────────────────────────────────
    paused_campaigns = [c for c in campaigns if c["status"] == "PAUSED"]
    if paused_campaigns:
        issues.append(f"{len(paused_campaigns)} campaigns are paused — review if intentional")
        recommendations.append(f"Review {len(paused_campaigns)} paused campaigns. Reactivate or remove to clean account structure.")

    active_campaigns = [c for c in campaigns if c["status"] == "ENABLED"]
    budget_score = _score(len(active_campaigns), max(len(campaigns) * 0.8, 1), weight=1)
    score_components.append(budget_score)

    # ── Quality Score Analysis ─────────────────────────────────────────────────
    if keywords:
        scored_kws = [k for k in keywords if k.get("quality_score") is not None]
        if scored_kws:
            avg_qs = sum(k["quality_score"] for k in scored_kws) / len(scored_kws)
            qs_score = _score(avg_qs, BENCHMARKS["google"]["quality_score_min"], higher_is_better=True, weight=2)
            score_components.append(qs_score)

            low_qs = [k for k in scored_kws if k["quality_score"] < 6]
            if low_qs:
                issues.append(f"{len(low_qs)} keywords have Quality Score below 6")
                recommendations.append(
                    f"Fix low-QS keywords: improve ad relevance and landing page alignment for "
                    f"{', '.join(k['keyword'] for k in low_qs[:3])}{'...' if len(low_qs) > 3 else ''}"
                )

    # ── Ad Variety ────────────────────────────────────────────────────────────
    if ads:
        ad_types = set(a["type"] for a in ads)
        if "RESPONSIVE_SEARCH_AD" not in ad_types:
            issues.append("No Responsive Search Ads (RSA) found — Google strongly recommends RSAs")
            recommendations.append("Add at least one RSA per ad group with 15 headlines and 4 descriptions.")

        disapproved = [a for a in ads if a.get("approval_status") == "DISAPPROVED"]
        if disapproved:
            issues.append(f"{len(disapproved)} ads are disapproved")
            recommendations.append(f"Fix {len(disapproved)} disapproved ads — they are not serving.")

    # ── Final Score ────────────────────────────────────────────────────────────
    raw_score = sum(score_components) / len(score_components) * 10 if score_components else 0
    final_score = min(round(raw_score), 100)
    grade = _grade(final_score)

    return {
        "score": final_score,
        "grade": grade,
        "issues": issues,
        "recommendations": recommendations,
        "breakdown": {
            "avg_ctr": round(avg_ctr, 2),
            "conversion_rate": round(conv_rate, 2),
            "total_spend": round(sum(c["spend"] for c in campaigns), 2),
            "total_conversions": round(total_conversions, 2),
            "active_campaigns": len(active_campaigns),
            "paused_campaigns": len(paused_campaigns),
        },
    }


@router.post("/meta")
def audit_meta(data: MetaData):
    issues = []
    recommendations = []
    score_components = []

    campaigns = data.campaigns
    adsets = data.adsets or []
    ads = data.ads or []

    if not campaigns:
        return {"score": 0, "grade": "N/A", "issues": ["No campaign data"], "recommendations": [], "breakdown": {}}

    # ── CTR Analysis ──────────────────────────────────────────────────────────
    valid_ctr = [c["ctr"] for c in campaigns if c.get("impressions", 0) > 100]
    avg_ctr = sum(valid_ctr) / len(valid_ctr) if valid_ctr else 0
    ctr_score = _score(avg_ctr, BENCHMARKS["meta"]["ctr"], higher_is_better=True, weight=2)
    score_components.append(ctr_score)

    if avg_ctr < BENCHMARKS["meta"]["ctr"]:
        issues.append(f"Low average CTR: {avg_ctr:.2f}% (Meta benchmark: {BENCHMARKS['meta']['ctr']}%)")
        recommendations.append("Test new creative formats: video > carousel > static. Refresh creatives every 2-3 weeks.")

    # ── Frequency Analysis ────────────────────────────────────────────────────
    high_freq = [c for c in campaigns if c.get("frequency", 0) > BENCHMARKS["meta"]["frequency_max"]]
    if high_freq:
        issues.append(f"{len(high_freq)} campaigns have frequency > {BENCHMARKS['meta']['frequency_max']} (ad fatigue risk)")
        recommendations.append(
            f"Campaigns with high frequency: {', '.join(c['name'] for c in high_freq[:3])}. "
            "Rotate creatives or expand audience targeting."
        )
    freq_score = _score(
        max(0, BENCHMARKS["meta"]["frequency_max"] - max((c.get("frequency", 0) for c in campaigns), default=0)),
        BENCHMARKS["meta"]["frequency_max"],
        weight=2
    )
    score_components.append(freq_score)

    # ── CPC Analysis ──────────────────────────────────────────────────────────
    valid_cpc = [c["cpc"] for c in campaigns if c.get("clicks", 0) > 10 and c.get("cpc", 0) > 0]
    avg_cpc = sum(valid_cpc) / len(valid_cpc) if valid_cpc else 0
    if avg_cpc > BENCHMARKS["meta"]["cpc_max"]:
        issues.append(f"Average CPC ${avg_cpc:.2f} above benchmark (${BENCHMARKS['meta']['cpc_max']})")
        recommendations.append("Test broader audiences, lookalikes, or interest stacks to lower CPC.")
    cpc_score = _score(BENCHMARKS["meta"]["cpc_max"], max(avg_cpc, 0.01), higher_is_better=True, weight=1.5)
    score_components.append(cpc_score)

    # ── Conversion Analysis ────────────────────────────────────────────────────
    total_spend = sum(c.get("spend", 0) for c in campaigns)
    total_conversions = sum(c.get("conversions", 0) for c in campaigns)
    roas_proxy = total_conversions / total_spend if total_spend > 0 else 0
    conv_score = _score(total_conversions, max(total_spend * 0.05, 1), weight=3)
    score_components.append(conv_score)

    if total_conversions == 0 and total_spend > 0:
        issues.append("Zero conversions recorded — check pixel installation and event configuration")
        recommendations.append("Verify Meta Pixel fires correctly on thank-you/confirmation pages. Use Events Manager to debug.")

    # ── Campaign Objective Mix ─────────────────────────────────────────────────
    objectives = [c.get("objective", "") for c in campaigns]
    if "OUTCOME_AWARENESS" in objectives and "OUTCOME_SALES" not in objectives:
        issues.append("Only awareness campaigns running — no conversion-focused campaigns")
        recommendations.append("Add OUTCOME_SALES or OUTCOME_LEADS campaigns to capture bottom-funnel demand.")

    # ── Final Score ────────────────────────────────────────────────────────────
    raw_score = sum(score_components) / len(score_components) * 10 if score_components else 0
    final_score = min(round(raw_score), 100)
    grade = _grade(final_score)

    return {
        "score": final_score,
        "grade": grade,
        "issues": issues,
        "recommendations": recommendations,
        "breakdown": {
            "avg_ctr": round(avg_ctr, 2),
            "avg_cpc": round(avg_cpc, 2),
            "avg_frequency": round(sum(c.get("frequency", 0) for c in campaigns) / len(campaigns), 2),
            "total_spend": round(total_spend, 2),
            "total_conversions": total_conversions,
            "total_reach": sum(c.get("reach", 0) for c in campaigns),
        },
    }


def _grade(score: int) -> str:
    if score >= 85:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 55:
        return "C"
    elif score >= 40:
        return "D"
    return "F"
