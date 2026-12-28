# App Store & Google Play Reviews Scraper - Apify MCP & n8n Integration Guide

Want structured **Apple App Store and Google Play app customer reviews** inside your AI agent or automation workflow - **without an API key**? This guide shows how to run **[openapp/appstore-googleplay-reviews-scraper](https://apify.com/openapp/appstore-googleplay-reviews-scraper)** from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

It returns clean mobile app intelligence records with store name, app ID, app name, review ID, reviewer name, star rating, review title, review text, app version, published date, and review URL.

## Actor links

- **Apify Store page:** <https://apify.com/openapp/appstore-googleplay-reviews-scraper>
- **Actor ID:** `openapp/appstore-googleplay-reviews-scraper` (API slug: `openapp~appstore-googleplay-reviews-scraper`)
- **Pricing:** Pay-Per-Event `review-extracted` at **$0.002 per pushed review record** ($2.00 per 1,000 reviews)
- **Default input:** `{"store": "apple", "appId": "389801252", "country": "us", "maxItems": 25}` - runs cleanly with `{"maxItems": 1}` for smoke tests

## Inputs

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `store` | string enum | `apple` | Store to extract from: `apple` (Apple App Store RSS JSON feed) or `google` (Google Play public review endpoint). |
| `appId` | string | `389801252` | Apple numeric app ID (e.g. `389801252`) when `store` is `apple`, or Google Play package ID (e.g. `com.Slack`) when `store` is `google`. |
| `country` | string | `us` | Two-letter App Store / Google Play country code (e.g. `us`, `gb`, `de`). |
| `minRating` | integer | - | Optional minimum star rating to keep (`1`-`5`). Omit to include all ratings. |
| `maxItems` | integer | `25` | Maximum matching review records pushed to the dataset (`1`-`1000`). |

## Output fields

`store`, `appId`, `appName`, `reviewId`, `author`, `rating`, `title`, `content`, `appVersion`, `publishedAt`, `reviewUrl`.

Google Play does not expose per-review titles, so `title` is an empty string for Google Play reviews.

## Sample output

```json
{
  "store": "apple",
  "appId": "389801252",
  "appName": "Instagram",
  "reviewId": "14961525254",
  "author": "Kate46077",
  "rating": 1,
  "title": "Instagram bottom of the barrel",
  "content": "Yall like taking people accounts and wont let us get it back...",
  "appVersion": "460.0.0",
  "publishedAt": "2026-12-26T09:27:00-07:00",
  "reviewUrl": "https://apps.apple.com/us/app/instagram/id389801252?see-all=reviews"
}
```

## Run with Python (Apify SDK)

```bash
pip install apify-client
```

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")

run_input = {
    "store": "google",
    "appId": "com.Slack",
    "country": "us",
    "minRating": 4,
    "maxItems": 25,
}

run = client.actor("openapp/appstore-googleplay-reviews-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["store"], "|", item["appName"], "|", item["rating"], "|", item["publishedAt"], "|", item["content"][:80])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~appstore-googleplay-reviews-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "store": "apple",
    "appId": "389801252",
    "country": "us",
    "minRating": 5,
    "maxItems": 10
  }'
```

## REST Gateway (AutoApify)

The Actor is also exposed via **AutoApify Unified API Gateway** at `POST /v1/app-store-reviews`:

```bash
curl -X POST "https://your-gateway/v1/app-store-reviews" \
  -H "Content-Type: application/json" \
  -H "X-Gateway-Key: YOUR_GATEWAY_API_KEY" \
  -d '{"store": "apple", "appId": "389801252", "maxItems": 5}'
```

## MCP setup (Claude Desktop / Cursor)

Use the official Apify MCP server locally over stdio and expose only this Actor:

```json
{
  "mcpServers": {
    "apify-appstore-googleplay-reviews-scraper": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/appstore-googleplay-reviews-scraper"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

1. Replace `YOUR_APIFY_API_TOKEN` with your [Apify API token](https://console.apify.com/settings/integrations).
2. Paste into Claude Desktop's `claude_desktop_config.json` or Cursor's `.cursor/mcp.json`.
3. Restart the client and prompt: *"Run openapp/appstore-googleplay-reviews-scraper for recent 1-star Instagram reviews in the US."*

## n8n workflow

1. In n8n, open **Import from File** and select `n8n-workflow.json` from this folder.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (`store`, `appId`, `country`, `minRating`, `maxItems`) and click **Execute workflow**.

## Pricing

This Actor uses Apify Pay-Per-Event billing: **`review-extracted` at $0.002 per pushed review record** ($2.00 per 1,000 reviews).

## Keywords

App Store reviews scraper, Google Play reviews scraper, Apple RSS customer reviews, mobile app review extractor, iOS app reviews, Android app reviews, app rating scraper, ASO review monitor, SaaS app intelligence, no API key app reviews, n8n app review workflow, Claude Desktop MCP app reviews.

## Links

- Apify Store: <https://apify.com/openapp/appstore-googleplay-reviews-scraper>
- Apple App Store: <https://www.apple.com/app-store/>
- Google Play: <https://play.google.com/store>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This template only calls a publicly available Apify Actor that collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
