import os
from fastapi import APIRouter, HTTPException
from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException

router = APIRouter(prefix="/google", tags=["Google Ads"])

DATE_RANGE = "LAST_30_DAYS"


def _get_client():
    required = ["GOOGLE_DEVELOPER_TOKEN", "GOOGLE_CLIENT_ID",
                "GOOGLE_CLIENT_SECRET", "GOOGLE_REFRESH_TOKEN", "GOOGLE_CUSTOMER_ID"]
    missing = [k for k in required if not os.getenv(k)]
    if missing:
        raise HTTPException(status_code=503, detail=f"Missing Google Ads credentials: {missing}")

    config = {
        "developer_token": os.getenv("GOOGLE_DEVELOPER_TOKEN"),
        "client_id": os.getenv("GOOGLE_CLIENT_ID"),
        "client_secret": os.getenv("GOOGLE_CLIENT_SECRET"),
        "refresh_token": os.getenv("GOOGLE_REFRESH_TOKEN"),
        "use_proto_plus": True,
    }
    return GoogleAdsClient.load_from_dict(config)


def _customer_id():
    return os.getenv("GOOGLE_CUSTOMER_ID", "").replace("-", "")


@router.get("/status")
def google_status():
    required = ["GOOGLE_DEVELOPER_TOKEN", "GOOGLE_CLIENT_ID",
                "GOOGLE_CLIENT_SECRET", "GOOGLE_REFRESH_TOKEN", "GOOGLE_CUSTOMER_ID"]
    missing = [k for k in required if not os.getenv(k)]
    return {"connected": len(missing) == 0, "missing_fields": missing}


@router.get("/campaigns")
def get_campaigns():
    client = _get_client()
    ga_service = client.get_service("GoogleAdsService")
    customer_id = _customer_id()

    query = f"""
        SELECT
            campaign.id,
            campaign.name,
            campaign.status,
            campaign.advertising_channel_type,
            metrics.impressions,
            metrics.clicks,
            metrics.cost_micros,
            metrics.conversions,
            metrics.ctr,
            metrics.average_cpc,
            metrics.conversion_rate,
            metrics.cost_per_conversion
        FROM campaign
        WHERE segments.date DURING {DATE_RANGE}
            AND campaign.status != 'REMOVED'
        ORDER BY metrics.cost_micros DESC
    """

    try:
        response = ga_service.search(customer_id=customer_id, query=query)
        campaigns = []
        for row in response:
            c = row.campaign
            m = row.metrics
            campaigns.append({
                "id": c.id,
                "name": c.name,
                "status": c.status.name,
                "type": c.advertising_channel_type.name,
                "impressions": m.impressions,
                "clicks": m.clicks,
                "spend": round(m.cost_micros / 1_000_000, 2),
                "conversions": round(m.conversions, 2),
                "ctr": round(m.ctr * 100, 2),
                "avg_cpc": round(m.average_cpc / 1_000_000, 2),
                "conversion_rate": round(m.conversion_rate * 100, 2),
                "cost_per_conversion": round(m.cost_per_conversion / 1_000_000, 2),
            })
        return {"campaigns": campaigns, "total": len(campaigns)}

    except GoogleAdsException as ex:
        raise HTTPException(status_code=400, detail=str(ex.failure))


@router.get("/keywords")
def get_keywords():
    client = _get_client()
    ga_service = client.get_service("GoogleAdsService")
    customer_id = _customer_id()

    query = f"""
        SELECT
            ad_group_criterion.keyword.text,
            ad_group_criterion.keyword.match_type,
            ad_group_criterion.quality_info.quality_score,
            ad_group_criterion.status,
            campaign.name,
            ad_group.name,
            metrics.impressions,
            metrics.clicks,
            metrics.cost_micros,
            metrics.conversions,
            metrics.ctr,
            metrics.average_cpc
        FROM keyword_view
        WHERE segments.date DURING {DATE_RANGE}
            AND ad_group_criterion.status != 'REMOVED'
            AND metrics.impressions > 0
        ORDER BY metrics.cost_micros DESC
        LIMIT 100
    """

    try:
        response = ga_service.search(customer_id=customer_id, query=query)
        keywords = []
        for row in response:
            kw = row.ad_group_criterion.keyword
            qi = row.ad_group_criterion.quality_info
            m = row.metrics
            keywords.append({
                "keyword": kw.text,
                "match_type": kw.match_type.name,
                "quality_score": qi.quality_score if qi.quality_score else None,
                "campaign": row.campaign.name,
                "ad_group": row.ad_group.name,
                "impressions": m.impressions,
                "clicks": m.clicks,
                "spend": round(m.cost_micros / 1_000_000, 2),
                "conversions": round(m.conversions, 2),
                "ctr": round(m.ctr * 100, 2),
                "avg_cpc": round(m.average_cpc / 1_000_000, 2),
            })
        return {"keywords": keywords}

    except GoogleAdsException as ex:
        raise HTTPException(status_code=400, detail=str(ex.failure))


@router.get("/ads")
def get_ads():
    client = _get_client()
    ga_service = client.get_service("GoogleAdsService")
    customer_id = _customer_id()

    query = f"""
        SELECT
            ad_group_ad.ad.id,
            ad_group_ad.ad.name,
            ad_group_ad.ad.type,
            ad_group_ad.status,
            ad_group_ad.policy_summary.approval_status,
            campaign.name,
            ad_group.name,
            metrics.impressions,
            metrics.clicks,
            metrics.cost_micros,
            metrics.conversions,
            metrics.ctr
        FROM ad_group_ad
        WHERE segments.date DURING {DATE_RANGE}
            AND ad_group_ad.status != 'REMOVED'
            AND metrics.impressions > 0
        ORDER BY metrics.impressions DESC
        LIMIT 50
    """

    try:
        response = ga_service.search(customer_id=customer_id, query=query)
        ads = []
        for row in response:
            ad = row.ad_group_ad.ad
            m = row.metrics
            ads.append({
                "id": ad.id,
                "name": ad.name or f"Ad #{ad.id}",
                "type": ad.type_.name,
                "status": row.ad_group_ad.status.name,
                "approval_status": row.ad_group_ad.policy_summary.approval_status.name,
                "campaign": row.campaign.name,
                "ad_group": row.ad_group.name,
                "impressions": m.impressions,
                "clicks": m.clicks,
                "spend": round(m.cost_micros / 1_000_000, 2),
                "conversions": round(m.conversions, 2),
                "ctr": round(m.ctr * 100, 2),
            })
        return {"ads": ads}

    except GoogleAdsException as ex:
        raise HTTPException(status_code=400, detail=str(ex.failure))
