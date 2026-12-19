# Shopify App Store Reviews Scraper — Apify MCP & n8n Integration Guide

Want public **Shopify App Store reviews** inside your AI agent or automation workflow — **without an API key**? This guide shows how to run **[openapp/shopify-app-reviews-parser](https://apify.com/openapp/shopify-app-reviews-parser)** on Apify from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

No API key required: the Actor reads public `https://apps.shopify.com/<app-slug>/reviews` pages, paginates the server-rendered review cards, and returns structured JSON fields:

`appSlug`, `reviewId`, `reviewerStoreName`, `reviewerCountry`, `rating`, `reviewDate`, `reviewText`, `timeSpentUsingApp`, `developerReplyText`, `developerReplyDate`, `reviewUrl`.

- **Apify Store page:** <https://apify.com/openapp/shopify-app-reviews-parser>
- **Actor ID:** `openapp/shopify-app-reviews-parser` (API slug: `openapp~shopify-app-reviews-parser`)
- **Pricing:** Pay-Per-Event — `review-extracted` at **$0.002** per pushed review ($2.00 per 1,000 reviews)

## Input

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `appSlug` | string (required) | — | Shopify App Store app slug from the app URL, e.g. `judgeme`, `loox`, or `klaviyo-email-marketing`. A full `https://apps.shopify.com/<slug>` URL is also accepted. Common hyphenated or former slug variants are resolved to the reachable canonical app page when possible. |
| `ratingFilter` | integer | — | Optional exact star rating from `1` to `5`. Leave empty to collect every rating. |
| `sortBy` | string | `recent` | `recent` orders by newest first; `helpful` uses Shopify's public relevance / most-helpful ordering. |
| `maxItems` | integer | `25` | Maximum number of matching reviews pushed to the dataset (`1`–`1000`). |

### Sample output

```json
{
  "appSlug": "judgeme",
  "reviewId": "2467158",
  "reviewerStoreName": "Etta Pierce",
  "reviewerCountry": "United States",
  "rating": 5,
  "reviewDate": "2026-12-19",
  "reviewText": "It was such a breeze to bring all of my Etsy reviews over to Shopify with this tool, and if you keep both shops, it will continue to transfer them automatically. Great stuff!",
  "timeSpentUsingApp": "6 months using the app",
  "developerReplyText": null,
  "developerReplyDate": null,
  "reviewUrl": "https://apps.shopify.com/reviews/2467158"
}
```

Optional fields such as `reviewerCountry`, `timeSpentUsingApp`, and developer replies are `null` when not shown on the public review card. Reviews with a developer reply include both `developerReplyText` and `developerReplyDate` (ISO `YYYY-MM-DD`).

## Run with Python (Apify SDK)

```bash
pip install apify-client
```

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")

run_input = {
    "appSlug": "judgeme",
    "ratingFilter": 1,
    "sortBy": "recent",
    "maxItems": 25,
}

run = client.actor("openapp/shopify-app-reviews-parser").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["reviewId"], "|", item["rating"], "|", item["reviewDate"], "|", item["reviewerCountry"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~shopify-app-reviews-parser/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "appSlug": "judgeme",
    "ratingFilter": 1,
    "sortBy": "recent",
    "maxItems": 25
  }'
```

Start an asynchronous run instead:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~shopify-app-reviews-parser/runs?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"appSlug": "loox", "sortBy": "helpful", "maxItems": 20}'
```

## MCP setup (Claude Desktop / Cursor)

Use [`mcp-config.json`](./mcp-config.json) from this folder. It runs the official Apify MCP server locally over stdio and exposes only this Actor:

```json
{
  "mcpServers": {
    "apify-shopify-app-reviews-parser": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/shopify-app-reviews-parser"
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
3. Restart the client and prompt: *"Run openapp/shopify-app-reviews-parser for the judgeme app, 1-star reviews, maxItems 20, and summarize the main complaints and developer replies."*

Prefer the hosted server? Use `"url": "https://mcp.apify.com?actors=openapp/shopify-app-reviews-parser"` with bearer auth instead of the `command`/`args`/`env` block.

## n8n workflow

Use [`n8n-workflow.json`](./n8n-workflow.json) from this folder:

1. In n8n, open **Import from File** and select `n8n-workflow.json`.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (for example `appSlug`, `ratingFilter`, `sortBy`, `maxItems`) and click **Execute workflow**.
5. The node outputs the dataset items array, ready for Slack, Google Sheets, Airtable, Notion, CRM, email, or any other n8n node.

## SEO / use cases

- **App-market research:** compare ratings, review volume, and recurring complaints across Shopify apps.
- **Voice-of-customer analysis:** send review text and developer replies to LLMs, sentiment models, or RAG stores.
- **Product and support intelligence:** monitor low-star reviews, setup friction, billing complaints, and developer response dates.
- **Reputation monitoring:** schedule runs for tracked apps and alert a team when new reviews or developer replies appear.
- **AI agents & automation:** give Claude Desktop, Cursor, or n8n structured Shopify App Store review data without an API key.

## Keywords

Shopify App Store reviews scraper, Shopify app reviews API, no API key Shopify scraper, app marketplace reviews, developer replies, star rating filter, review sentiment dataset, n8n Shopify workflow, Claude Desktop MCP Shopify, Cursor MCP Apify.

## Links

- Apify Store: <https://apify.com/openapp/shopify-app-reviews-parser>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
