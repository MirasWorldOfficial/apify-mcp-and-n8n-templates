# Product Hunt Daily Launches Scraper — Apify MCP & n8n Integration Guide

Want public **Product Hunt daily launches** inside your AI agent or automation workflow — **without an API key**? This guide shows how to run **[openapp/product-hunt-daily-launches](https://apify.com/openapp/product-hunt-daily-launches)** on Apify from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

No API key required: the Actor reads the public Product Hunt daily leaderboard and public launch/product pages, then returns structured JSON fields:

`productName`, `slug`, `tagline`, `description`, `upvotes`, `commentsCount`, `topics`, `launchDate`, `websiteUrl`, `productHuntUrl`, `makers`.

- **Apify Store page:** <https://apify.com/openapp/product-hunt-daily-launches>
- **Actor ID:** `openapp/product-hunt-daily-launches` (API slug: `openapp~product-hunt-daily-launches`)
- **Pricing:** Pay-Per-Event — `launch-extracted` at **$0.002** per pushed launch ($2.00 per 1,000 launches)

## Input

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `date` | string | — | Optional leaderboard date in `YYYY-MM-DD` format. Omit to start with today in `America/Los_Angeles` and walk back up to 7 days until public launches are found. |
| `topic` | string | — | Optional Product Hunt topic slug or name to keep, e.g. `artificial-intelligence`, `developer-tools`, or `Open Source`. Case-insensitive; spaces, hyphens, and underscores are normalized. |
| `minUpvotes` | integer | `0` | Only include launches with at least this many upvotes. |
| `maxItems` | integer | `25` | Maximum matching launches pushed to the dataset (`1`–`1000`). |

### Sample output

```json
{
  "productName": "ZizkaDB",
  "slug": "zizka-ai",
  "tagline": "Open-source compliance database for AI agents",
  "description": "Open-source agentic database with built-in audit trails, designed for regulated industries, especially in Europe.",
  "upvotes": 225,
  "commentsCount": 65,
  "topics": [
    "open-source",
    "developer-tools",
    "artificial-intelligence"
  ],
  "launchDate": "2026-12-20",
  "websiteUrl": "https://zizka.ai",
  "productHuntUrl": "https://www.producthunt.com/products/zizka-ai",
  "makers": [
    "Saad Amjad",
    "Shivam👾",
    "Mir Arshad Ali Talpur"
  ]
}
```

`description` is an empty string when no public description is available. `websiteUrl` is `null` when Product Hunt does not list a public website. `topics` and `makers` are arrays and are empty when unavailable.

## Run with Python (Apify SDK)

```bash
pip install apify-client
```

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")

run_input = {
    "date": "2026-12-20",
    "topic": "artificial-intelligence",
    "minUpvotes": 100,
    "maxItems": 25,
}

run = client.actor("openapp/product-hunt-daily-launches").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["productName"], "|", item["upvotes"], "|", item["launchDate"], "|", item["websiteUrl"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~product-hunt-daily-launches/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "date": "2026-12-20",
    "topic": "artificial-intelligence",
    "minUpvotes": 100,
    "maxItems": 25
  }'
```

Start an asynchronous run instead:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~product-hunt-daily-launches/runs?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"maxItems": 50}'
```

## MCP setup (Claude Desktop / Cursor)

Use [`mcp-config.json`](./mcp-config.json) from this folder. It runs the official Apify MCP server locally over stdio and exposes only this Actor:

```json
{
  "mcpServers": {
    "apify-product-hunt-daily-launches": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/product-hunt-daily-launches"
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
3. Restart the client and prompt: *"Run openapp/product-hunt-daily-launches for today's Product Hunt launches in artificial intelligence with at least 100 upvotes, and summarize the top products and makers."*

Prefer the hosted server? Use `"url": "https://mcp.apify.com?actors=openapp/product-hunt-daily-launches"` with bearer auth instead of the `command`/`args`/`env` block.

## n8n workflow

Use [`n8n-workflow.json`](./n8n-workflow.json) from this folder:

1. In n8n, open **Import from File** and select `n8n-workflow.json`.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (for example `date`, `topic`, `minUpvotes`, `maxItems`) and click **Execute workflow**.
5. The node outputs the dataset items array, ready for Slack, Google Sheets, Airtable, Notion, CRM, email, or any other n8n node.

## SEO / use cases

- **Daily launch monitoring:** schedule a morning run to capture every public Product Hunt launch for a day.
- **B2B lead and prospecting lists:** export new products, website URLs, taglines, and public maker names for market research.
- **Competitive and trend analysis:** track topics, upvotes, and comment volume across categories.
- **Newsletter and content research:** collect daily launches for digests, roundups, or curated feeds.
- **AI agents & automation:** give Claude Desktop, Cursor, or n8n structured Product Hunt launch data without an API key.

## Keywords

Product Hunt scraper, Product Hunt daily launches API, no API key Product Hunt, launch leaderboard data, startup launch tracker, upvote and comment counts, Product Hunt topics filter, n8n Product Hunt workflow, Claude Desktop MCP Product Hunt, Cursor MCP Apify.

## Links

- Apify Store: <https://apify.com/openapp/product-hunt-daily-launches>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
