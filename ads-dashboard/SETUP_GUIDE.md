# Ads Dashboard — Credential Setup Guide

## Step 1: Copy the env file

```
cp .env.example .env
```

---

## Step 2: Google Ads Credentials

You need **5 things**. Get them in this order:

### 2a. Google Ads Developer Token
1. Sign into [Google Ads](https://ads.google.com) as an admin
2. Go to **Tools & Settings → API Center**
3. Apply for a developer token (takes 1–2 business days for approval)
4. While waiting, you can use **test account** mode

### 2b. Google Cloud OAuth Credentials
1. Go to [console.cloud.google.com](https://console.cloud.google.com)
2. Create a new project (or use existing)
3. Enable the **Google Ads API**
4. Go to **APIs & Services → Credentials → Create Credentials → OAuth 2.0 Client ID**
5. Application type: **Desktop App**
6. Download the JSON — you need `client_id` and `client_secret`

### 2c. Get Your Refresh Token
Run this script after filling in client_id and client_secret in .env:

```python
from google_auth_oauthlib.flow import InstalledAppFlow

flow = InstalledAppFlow.from_client_secrets_file(
    'client_secrets.json',
    scopes=['https://www.googleapis.com/auth/adwords']
)
credentials = flow.run_local_server()
print("Refresh Token:", credentials.refresh_token)
```

### 2d. Your Customer ID
- In Google Ads UI, look at the top right — it shows `XXX-XXX-XXXX`
- Remove dashes when entering in .env

---

## Step 3: Meta Ads Credentials

### 3a. Create a Meta App
1. Go to [developers.facebook.com](https://developers.facebook.com)
2. Click **My Apps → Create App**
3. Choose **Business** type
4. Add the **Marketing API** product to your app
5. Note your **App ID** and **App Secret** (Settings → Basic)

### 3b. Get a Long-Lived Access Token
1. Go to [Graph API Explorer](https://developers.facebook.com/tools/explorer)
2. Select your app
3. Add permissions: `ads_read`, `ads_management`, `business_management`
4. Generate token
5. Exchange for a long-lived token (60-day) via:

```
GET https://graph.facebook.com/v18.0/oauth/access_token?
  grant_type=fb_exchange_token
  &client_id={app_id}
  &client_secret={app_secret}
  &fb_exchange_token={short_lived_token}
```

**For permanent access** (recommended for production):
- Use a **System User** token in Meta Business Manager
- Business Settings → System Users → Add System User → Generate Token

### 3c. Your Ad Account ID
- In Ads Manager, look at the URL: `act_XXXXXXXXX`
- Or: Business Settings → Ad Accounts → copy the ID
- Format in .env: `act_123456789` (keep the `act_` prefix)

---

## Step 4: Fill in .env and Run

```env
GOOGLE_DEVELOPER_TOKEN=ABcDeFgHiJkLm
GOOGLE_CLIENT_ID=123456789-abc.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=GOCSPX-xxxxx
GOOGLE_REFRESH_TOKEN=1//xxxxx
GOOGLE_CUSTOMER_ID=123-456-7890

META_APP_ID=1234567890
META_APP_SECRET=abcdef123456
META_ACCESS_TOKEN=EAAxxxxx
META_AD_ACCOUNT_ID=act_123456789
```

Then run:
```
run.bat          # Windows
```

Open: **http://localhost:8000**

---

## Troubleshooting

| Error | Fix |
|---|---|
| `Missing Google Ads credentials` | Check all 5 Google fields in .env |
| `Developer token not approved` | Use test account or wait for approval |
| `Meta token expired` | Regenerate long-lived token or use System User |
| `Invalid customer ID` | Remove dashes from Customer ID |
| `OAuthError` | Re-run the refresh token script |
