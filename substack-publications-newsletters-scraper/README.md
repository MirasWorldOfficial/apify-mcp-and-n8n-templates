# Substack Publications & Newsletters Scraper - Apify MCP & n8n Integration Guide

Want structured **Substack newsletter and publication intelligence** inside your AI agent or automation workflow - **without an API key**? This guide shows how to run **[openapp/substack-publications-newsletters-scraper](https://apify.com/openapp/substack-publications-newsletters-scraper)** from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

It returns clean newsletter intelligence records with publication ID, subdomain, name, author, description, category, subscriber badge, custom domain, URLs, RSS feed URL, and up to three recent posts.

## Actor links

- **Apify Store page:** <https://apify.com/openapp/substack-publications-newsletters-scraper>
- **Actor ID:** `openapp/substack-publications-newsletters-scraper` (API slug: `openapp~substack-publications-newsletters-scraper`)
- **Pricing:** Pay-Per-Event `publication-extracted` at **$0.002 per pushed publication record** ($2.00 per 1,000 publications)
- **Default input:** `{"category": "technology", "maxItems": 25}` - runs cleanly with `{"maxItems": 1}` for smoke tests

## Inputs

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `keywords` | string | - | Optional keywords matched against publication name, description, author name, subdomain, and category (e.g. `ai`, `startups`). |
| `category` | string | `technology` | Substack leaderboard category slug or name (e.g. `technology`, `business`, `finance`, `culture`). |
| `maxItems` | integer | `25` | Maximum matching publication records pushed to the dataset (`1`-`1000`). |

## Output fields

`publicationId`, `subdomain`, `name`, `authorName`, `description`, `category`, `subscriberBadge`, `customDomain`, `publicationUrl`, `rssFeedUrl`, `recentPosts`.

Each entry in `recentPosts` contains `title`, `url`, and `publishedAt`. `customDomain` and `subscriberBadge` are `null` when Substack does not expose them.

## Sample output

```json
{
  "publicationId": 6349492,
  "subdomain": "semianalysis",
  "name": "SemiAnalysis",
  "authorName": "Dylan Patel",
  "description": "Bridging the gap between the world's most important industry, semiconductors, and business.",
  "category": "technology",
  "subscriberBadge": "Tens of thousands of paid subscribers",
  "customDomain": "newsletter.semianalysis.com",
  "publicationUrl": "https://newsletter.semianalysis.com",
  "rssFeedUrl": "https://newsletter.semianalysis.com/feed",
  "recentPosts": [
    {
      "title": "Congress Is Sleepwalking Into War With China",
      "url": "https://newsletter.semianalysis.com/p/congress-is-sleepwalking-into-war",
      "publishedAt": "2026-12-23T14:03:11.199Z"
    }
  ]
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
    "keywords": "ai",
    "category": "technology",
    "maxItems": 25,
}

run = client.actor("openapp/substack-publications-newsletters-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["name"], "|", item["authorName"], "|", item["subscriberBadge"], "|", len(item["recentPosts"]))
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~substack-publications-newsletters-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "keywords": "ai",
    "category": "technology",
    "maxItems": 5
  }'
```

## MCP setup (Claude Desktop / Cursor)

Use the official Apify MCP server locally over stdio and expose only this Actor:

```json
{
  "mcpServers": {
    "apify-substack-publications-newsletters-scraper": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/substack-publications-newsletters-scraper"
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
3. Restart the client and prompt: *"Run openapp/substack-publications-newsletters-scraper for top technology newsletters about AI."*

## n8n workflow

1. In n8n, open **Import from File** and select `n8n-workflow.json` from this folder.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (`keywords`, `category`, `maxItems`) and click **Execute workflow**.

## Pricing

Pay-Per-Event `publication-extracted` at **$0.002 per pushed publication record** ($2.00 per 1,000 publications).

## Links

- Apify Store: <https://apify.com/openapp/substack-publications-newsletters-scraper>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
