import os
from fastapi import APIRouter, HTTPException
from facebook_business.api import FacebookAdsApi
from facebook_business.adobjects.adaccount import AdAccount
from facebook_business.adobjects.campaign import Campaign
from facebook_business.adobjects.adset import AdSet
from facebook_business.adobjects.ad import Ad

router = APIRouter(prefix="/meta", tags=["Meta Ads"])

DATE_PRESET = "last_30d"


def _init_api():
    required = ["META_APP_ID", "META_APP_SECRET", "META_ACCESS_TOKEN", "META_AD_ACCOUNT_ID"]
    missing = [k for k in required if not os.getenv(k)]
    if missing:
        raise HTTPException(status_code=503, detail=f"Missing Meta Ads credentials: {missing}")

    FacebookAdsApi.init(
        app_id=os.getenv("META_APP_ID"),
        app_secret=os.getenv("META_APP_SECRET"),
        access_token=os.getenv("META_ACCESS_TOKEN"),
    )
    return AdAccount(os.getenv("META_AD_ACCOUNT_ID"))


@router.get("/status")
def meta_status():
    required = ["META_APP_ID", "META_APP_SECRET", "META_ACCESS_TOKEN", "META_AD_ACCOUNT_ID"]
    missing = [k for k in required if not os.getenv(k)]
    return {"connected": len(missing) == 0, "missing_fields": missing}


@router.get("/campaigns")
def get_campaigns():
    account = _init_api()

    fields = [
        Campaign.Field.id,
        Campaign.Field.name,
        Campaign.Field.status,
        Campaign.Field.objective,
    ]
    insight_fields = ["impressions", "clicks", "spend", "actions",
                      "ctr", "cpc", "cpp", "reach", "frequency"]

    params = {
        "date_preset": DATE_PRESET,
        "fields": ",".join(insight_fields),
        "level": "campaign",
    }

    try:
        campaigns_raw = account.get_campaigns(fields=fields)
        insights = account.get_insights(params=params)

        insight_map = {i["campaign_id"]: i for i in insights if "campaign_id" in i}

        campaigns = []
        for c in campaigns_raw:
            ins = insight_map.get(str(c["id"]), {})
            conversions = sum(
                int(a.get("value", 0))
                for a in ins.get("actions", [])
                if a.get("action_type") in ["purchase", "lead", "complete_registration"]
            ) if ins.get("actions") else 0

            campaigns.append({
                "id": c["id"],
                "name": c["name"],
                "status": c.get("status", "UNKNOWN"),
                "objective": c.get("objective", "UNKNOWN"),
                "impressions": int(ins.get("impressions", 0)),
                "clicks": int(ins.get("clicks", 0)),
                "spend": float(ins.get("spend", 0)),
                "reach": int(ins.get("reach", 0)),
                "frequency": float(ins.get("frequency", 0)),
                "conversions": conversions,
                "ctr": float(ins.get("ctr", 0)),
                "cpc": float(ins.get("cpc", 0)),
                "cpp": float(ins.get("cpp", 0)),
            })
        return {"campaigns": campaigns, "total": len(campaigns)}

    except Exception as ex:
        raise HTTPException(status_code=400, detail=str(ex))


@router.get("/adsets")
def get_adsets():
    account = _init_api()

    fields = [
        AdSet.Field.id,
        AdSet.Field.name,
        AdSet.Field.status,
        AdSet.Field.campaign_id,
        AdSet.Field.targeting,
        AdSet.Field.daily_budget,
        AdSet.Field.lifetime_budget,
        AdSet.Field.optimization_goal,
    ]

    insight_fields = ["impressions", "clicks", "spend", "actions", "ctr", "cpc", "reach", "frequency"]
    params = {"date_preset": DATE_PRESET, "fields": ",".join(insight_fields), "level": "adset"}

    try:
        adsets_raw = account.get_ad_sets(fields=fields)
        insights = account.get_insights(params=params)
        insight_map = {i["adset_id"]: i for i in insights if "adset_id" in i}

        adsets = []
        for a in adsets_raw:
            ins = insight_map.get(str(a["id"]), {})
            adsets.append({
                "id": a["id"],
                "name": a["name"],
                "status": a.get("status", "UNKNOWN"),
                "campaign_id": a.get("campaign_id"),
                "optimization_goal": a.get("optimization_goal", "UNKNOWN"),
                "daily_budget": float(a.get("daily_budget", 0)) / 100,
                "impressions": int(ins.get("impressions", 0)),
                "clicks": int(ins.get("clicks", 0)),
                "spend": float(ins.get("spend", 0)),
                "reach": int(ins.get("reach", 0)),
                "frequency": float(ins.get("frequency", 0)),
                "ctr": float(ins.get("ctr", 0)),
                "cpc": float(ins.get("cpc", 0)),
            })
        return {"adsets": adsets}

    except Exception as ex:
        raise HTTPException(status_code=400, detail=str(ex))


@router.get("/ads")
def get_ads():
    account = _init_api()

    fields = [Ad.Field.id, Ad.Field.name, Ad.Field.status, Ad.Field.campaign_id, Ad.Field.adset_id]
    insight_fields = ["impressions", "clicks", "spend", "actions", "ctr", "cpc", "reach", "frequency"]
    params = {"date_preset": DATE_PRESET, "fields": ",".join(insight_fields), "level": "ad"}

    try:
        ads_raw = account.get_ads(fields=fields)
        insights = account.get_insights(params=params)
        insight_map = {i["ad_id"]: i for i in insights if "ad_id" in i}

        ads = []
        for a in ads_raw:
            ins = insight_map.get(str(a["id"]), {})
            conversions = sum(
                int(x.get("value", 0))
                for x in ins.get("actions", [])
                if x.get("action_type") in ["purchase", "lead", "complete_registration"]
            ) if ins.get("actions") else 0

            ads.append({
                "id": a["id"],
                "name": a["name"],
                "status": a.get("status", "UNKNOWN"),
                "campaign_id": a.get("campaign_id"),
                "adset_id": a.get("adset_id"),
                "impressions": int(ins.get("impressions", 0)),
                "clicks": int(ins.get("clicks", 0)),
                "spend": float(ins.get("spend", 0)),
                "reach": int(ins.get("reach", 0)),
                "frequency": float(ins.get("frequency", 0)),
                "conversions": conversions,
                "ctr": float(ins.get("ctr", 0)),
                "cpc": float(ins.get("cpc", 0)),
            })
        return {"ads": ads}

    except Exception as ex:
        raise HTTPException(status_code=400, detail=str(ex))
