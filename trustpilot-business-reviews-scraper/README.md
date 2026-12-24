# Trustpilot Business Reviews Scraper - Apify MCP & n8n Integration Guide

Want public **Trustpilot company profile stats and customer reviews** inside your AI agent or automation workflow - **without an API key**? This guide shows how to run **[openapp/trustpilot-business-reviews-scraper](https://apify.com/openapp/trustpilot-business-reviews-scraper)** from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

No API key required: the Actor reads `https://www.trustpilot.com/review/<domain>`, parses Trustpilot's embedded `__NEXT_DATA__` JSON payload (with a clean HTML fallback), paginates, and returns normalized reputation and lead records:

`companyDomain`, `companyName`, `trustScore`, `totalReviewsCount`, `reviewId`, `reviewerName`, `reviewerCountry`, `rating`, `reviewTitle`, `reviewText`, `publishedDate`, `experienceDate`, `isVerified`, `companyReply`, `reviewUrl`.

- **Apify Store page:** <https://apify.com/openapp/trustpilot-business-reviews-scraper>
- **Actor ID:** `openapp/trustpilot-business-reviews-scraper` (API slug: `openapp~trustpilot-business-reviews-scraper`)
- **Pricing:** Pay-Per-Event - `review-extracted` at **$0.002** per pushed review ($2.00 per 1,000 reviews)

## Input

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `domain` | string | `shopify.com` | Company domain on Trustpilot (`shopify.com`, `www.shopify.com`) or a full `https://www.trustpilot.com/review/<domain>` URL. |
| `minRating` | integer | - | Optional minimum star rating to keep (`1`-`5`). |
| `maxRating` | integer | - | Optional maximum star rating to keep (`1`-`5`). |
| `verifiedOnly` | boolean | `false` | Keep only reviews marked as verified by Trustpilot. |
| `maxItems` | integer | `25` | Maximum matching review records pushed to the dataset (`1`-`1000`). |

The zero-config input `{"maxItems": 1}` works cleanly for monitoring probes using the default `shopify.com` domain.

### Sample output

```json
{
  "companyDomain": "shopify.com",
  "companyName": "Shopify",
  "trustScore": 1.2,
  "totalReviewsCount": 5508,
  "reviewId": "6b2d3a9428bf609f9ff767cd",
  "reviewerName": "Andrius",
  "reviewerCountry": "GB",
  "rating": 1,
  "reviewTitle": "Scammers",
  "reviewText": "Do not buy anything through this platform. It allows fraudsters to operate, and offers no protection to buyers",
  "publishedDate": "2026-12-24",
  "experienceDate": "2026-08-22",
  "isVerified": false,
  "companyReply": null,
  "reviewUrl": "https://www.trustpilot.com/reviews/6b2d3a9428bf609f9ff767cd"
}
```

Optional fields may be `null`; dates use `YYYY-MM-DD`.

## Run with Python (Apify SDK)

```bash
pip install apify-client
```

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")

run_input = {
    "domain": "shopify.com",
    "minRating": 1,
    "maxRating": 2,
    "verifiedOnly": False,
    "maxItems": 25,
}

run = client.actor("openapp/trustpilot-business-reviews-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["companyDomain"], "|", item["rating"], "|", item["reviewTitle"], "|", item["publishedDate"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~trustpilot-business-reviews-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "domain": "shopify.com",
    "maxItems": 25
  }'
```

Start an asynchronous run instead:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~trustpilot-business-reviews-scraper/runs?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"domain": "shopify.com", "minRating": 1, "maxRating": 2, "maxItems": 10}'
```

## MCP setup (Claude Desktop / Cursor)

Use [`mcp-config.json`](./mcp-config.json) from this folder. It runs the official Apify MCP server locally over stdio and exposes only this Actor:

```json
{
  "mcpServers": {
    "apify-trustpilot-business-reviews-scraper": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/trustpilot-business-reviews-scraper"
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
3. Restart the client and prompt: *"Run openapp/trustpilot-business-reviews-scraper for shopify.com and summarize the trust score, review volume, and recent complaints."*

Prefer the hosted server? Use `"url": "https://mcp.apify.com?actors=openapp/trustpilot-business-reviews-scraper"` with bearer auth instead of the `command`/`args`/`env` block.

## n8n workflow

Use [`n8n-workflow.json`](./n8n-workflow.json) from this folder:

1. In n8n, open **Import from File** and select `n8n-workflow.json`.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (for example `domain`, `minRating`, `maxRating`, `verifiedOnly`, `maxItems`) and click **Execute workflow**.
5. The node outputs the dataset items array, ready for Slack, Google Sheets, Airtable, Notion, email, or any other n8n node.

## SEO / use cases

- **Reputation monitoring:** track Trustpilot TrustScore and recent reviews for clients, competitors, or partners.
- **Sales and lead intelligence:** build commercial lead lists of companies with public Trustpilot profiles, ratings, and review counts.
- **Customer experience research:** collect public review text, reviewer country, dates, ratings, and company replies.
- **Competitor benchmarking:** compare review volume and rating distributions across domains.
- **AI agents and automation:** give Claude Desktop, Cursor, or n8n structured Trustpilot records as JSON, CSV, or Excel without an API key.

## Keywords

Trustpilot scraper, Trustpilot reviews scraper, Trustpilot business reviews API, Trustpilot company profile data, Trustpilot trust score extractor, Trustpilot review text export, reputation monitoring data, commercial lead records, no API key Trustpilot, review sentiment dataset, n8n Trustpilot workflow, Claude Desktop MCP Trustpilot, Cursor MCP Apify.

## Links

- Apify Store: <https://apify.com/openapp/trustpilot-business-reviews-scraper>
- Trustpilot: <https://www.trustpilot.com>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
