# Clutch B2B Agencies Scraper - Apify MCP & n8n Integration Guide

Want structured **B2B agency and service-provider directory listings from Clutch** inside your AI agent or automation workflow - **without an API key**? This guide shows how to run **[openapp/clutch-b2b-agencies-scraper](https://apify.com/openapp/clutch-b2b-agencies-scraper)** from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

It returns clean lead-generation records with agency names, taglines, star ratings, review counts, minimum project sizes, hourly rate ranges, employee counts, headquarters locations, service focus allocation percentages, official website URLs, and Clutch profile links.

## Actor links

- **Apify Store page:** <https://apify.com/openapp/clutch-b2b-agencies-scraper>
- **Actor ID:** `openapp/clutch-b2b-agencies-scraper` (API slug: `openapp~clutch-b2b-agencies-scraper`)
- **Pricing:** Pay-Per-Event `agency-extracted` at **$0.002 per pushed agency record** ($2.00 per 1,000 records)
- **Default input:** `{"categoryPath": "developers", "locationFilter": "", "minRating": 0.0, "maxItems": 25}` - runs cleanly with `{"maxItems": 1}` for smoke tests

## Inputs

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `categoryPath` | string | `developers` | Clutch directory category slug or path (for example `developers`, `web-designers`, `seo-firms`, or `agencies/digital-marketing`). |
| `locationFilter` | string | - | Optional location filter substring matched against headquarters location (e.g. `New York` or `FL`). |
| `minRating` | number | `0.0` | Minimum review star rating (`0` to `5`). Set to `0` to include all ratings. |
| `maxItems` | integer | `25` | Maximum matching agency records pushed to the dataset (`1`-`1000`). |

## Output fields

`agencySlug`, `agencyName`, `tagline`, `rating`, `reviewsCount`, `minProjectSize`, `hourlyRate`, `employees`, `location`, `serviceFocus`, `websiteUrl`, `clutchProfileUrl`.

`websiteUrl` can be `null` when Clutch does not expose an official link.

## Sample output

```json
{
  "agencySlug": "simform",
  "agencyName": "Simform",
  "tagline": "Simform is a Custom Software Development company offering full-stack engineering, mobile app development, modernization, and staff augmentation. All 10 reviews provide positive feedback...",
  "rating": 4.8,
  "reviewsCount": 94,
  "minProjectSize": "$25,000+",
  "hourlyRate": "$25 - $49 / hr",
  "employees": "1,000 - 9,999",
  "location": "Orlando, FL",
  "serviceFocus": {
    "Custom Software Development": 10,
    "AI Consulting": 10,
    "Mobile App Development": 10
  },
  "websiteUrl": "https://www.simform.com/",
  "clutchProfileUrl": "https://clutch.co/profile/simform"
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
    "categoryPath": "developers",
    "locationFilter": "New York",
    "minRating": 4.5,
    "maxItems": 25,
}

run = client.actor("openapp/clutch-b2b-agencies-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["agencyName"], "|", item["rating"], "⭐", "|", item["hourlyRate"], "|", item["location"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~clutch-b2b-agencies-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "categoryPath": "web-designers",
    "minRating": 4.8,
    "maxItems": 10
  }'
```

## REST Gateway (AutoApify)

The Actor is also exposed via **AutoApify Unified API Gateway** at `POST /v1/b2b-agencies`:

```bash
curl -X POST "https://your-gateway/v1/b2b-agencies" \
  -H "Content-Type: application/json" \
  -H "X-Gateway-Key: YOUR_GATEWAY_API_KEY" \
  -d '{"categoryPath": "developers", "maxItems": 5}'
```

## MCP setup (Claude Desktop / Cursor)

Use the official Apify MCP server locally over stdio and expose only this Actor:

```json
{
  "mcpServers": {
    "apify-clutch-b2b-agencies-scraper": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/clutch-b2b-agencies-scraper"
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
3. Restart the client and prompt: *"Run openapp/clutch-b2b-agencies-scraper for top-rated New York software development agencies."*

## n8n workflow

1. In n8n, open **Import from File** and select `n8n-workflow.json` from this folder.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (`categoryPath`, `locationFilter`, `minRating`, `maxItems`) and click **Execute workflow**.

## Pricing

This Actor uses Apify Pay-Per-Event billing: **`agency-extracted` at $0.002 per pushed agency record**.

## Keywords

Clutch scraper, Clutch B2B agencies, Clutch directory extractor, software development agencies scraper, web designers scraper, B2B lead generation, agency hourly rates, min project size dataset, Clutch API alternative, n8n Clutch workflow, Claude Desktop MCP Clutch.

## Links

- Apify Store: <https://apify.com/openapp/clutch-b2b-agencies-scraper>
- Clutch: <https://clutch.co/>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This template only calls a publicly available Apify Actor that collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
