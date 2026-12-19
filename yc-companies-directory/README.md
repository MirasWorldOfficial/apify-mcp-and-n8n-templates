# Y Combinator Companies Directory Scraper — Apify MCP & n8n Integration Guide

Want public **Y Combinator startup profiles** inside your AI agent or automation workflow — **without an API key**? This guide shows how to run **[openapp/yc-companies-directory](https://apify.com/openapp/yc-companies-directory)** on Apify from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

No API key required: the Actor reads the public YC companies directory index and returns structured JSON fields:

`companyName`, `slug`, `batch`, `oneLiner`, `longDescription`, `industry`, `subindustry`, `tags`, `location`, `teamSize`, `isHiring`, `status`, `websiteUrl`, `ycProfileUrl`.

- **Apify Store page:** <https://apify.com/openapp/yc-companies-directory>
- **Actor ID:** `openapp/yc-companies-directory` (API slug: `openapp~yc-companies-directory`)
- **Pricing:** Pay-Per-Event — `company-extracted` at **$0.002** per pushed company ($2.00 per 1,000 companies)

## Input

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `keywords` | string | `""` | Full-text search terms matched against company names, one-liners, descriptions, and tags (e.g. `AI agents`, `fintech`, `developer tools`). |
| `batch` | string | `""` | YC batch code (`W25`, `S26`, `X26`, `F25`) or full name (`Winter 2025`, `Summer 2026`, `Spring 2026`). Leave empty for all batches. |
| `industry` | string | `""` | YC industry or subindustry label, e.g. `Fintech`, `B2B`, `Healthcare`, `Industrials`, `Education`, `AI`, `Developer Tools`. |
| `isHiring` | boolean | `false` | When enabled, keep only companies marked as currently hiring. |
| `maxItems` | integer | `25` | Maximum number of matching company profiles pushed to the dataset (1–1000). |

### Sample output

```json
{
  "companyName": "CopyCat AI",
  "slug": "copycat-ai",
  "batch": "Winter 2025",
  "oneLiner": "AI for Commercial Insurance Agencies",
  "longDescription": "CopyCat builds AI for commercial, personal & benefits insurance brokers. It turns carrier quotes and policy documents into branded proposals, quote comparisons, and coverage reviews, and helps teams check policies and review insurance contracts, flagging discrepancies and documenting findings with source references.",
  "industry": "Fintech",
  "subindustry": "Insurance",
  "tags": ["Insurance", "AI"],
  "location": "Seattle, WA, USA",
  "teamSize": 4,
  "isHiring": true,
  "status": "Active",
  "websiteUrl": "https://runcopycat.com",
  "ycProfileUrl": "https://www.ycombinator.com/companies/copycat-ai"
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
    "keywords": "AI",
    "batch": "W25",
    "industry": "Fintech",
    "isHiring": True,
    "maxItems": 25,
}

run = client.actor("openapp/yc-companies-directory").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["companyName"], "|", item["batch"], "|", item["status"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~yc-companies-directory/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "keywords": "AI",
    "batch": "W25",
    "industry": "Fintech",
    "isHiring": true,
    "maxItems": 25
  }'
```

Start an asynchronous run instead:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~yc-companies-directory/runs?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"batch": "S26", "industry": "Fintech", "isHiring": true, "maxItems": 20}'
```

## MCP setup (Claude Desktop / Cursor)

Use [`mcp-config.json`](./mcp-config.json) from this folder. It runs the official Apify MCP server locally over stdio and exposes only this Actor:

```json
{
  "mcpServers": {
    "apify-yc-companies-directory": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/yc-companies-directory"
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
3. Restart the client and prompt: *"Run openapp/yc-companies-directory with batch W25, industry Fintech, isHiring true, maxItems 10 and summarize the companies."*

Prefer the hosted server? Use `"url": "https://mcp.apify.com?actors=openapp/yc-companies-directory"` with bearer auth instead of the `command`/`args`/`env` block.

## n8n workflow

Use [`n8n-workflow.json`](./n8n-workflow.json) from this folder:

1. In n8n, open **Import from File** and select `n8n-workflow.json`.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (for example `keywords`, `batch`, `industry`, `isHiring`, `maxItems`) and click **Execute workflow**.
5. The node outputs the dataset items array, ready for Slack, Google Sheets, Airtable, Notion, CRM, email, or any other n8n node.

## SEO / use cases

- **Startup sales prospecting:** build YC company lists by batch, industry, and hiring status for outbound teams.
- **Venture and market research:** monitor new YC cohorts, industry distribution, team sizes, and product positioning.
- **Recruiting workflows:** find YC startups currently hiring in a specific industry and send them to Slack or a CRM.
- **AI agents & RAG:** give LLM agents live public YC directory data via MCP or n8n.
- **Data enrichment:** export company one-liners, descriptions, tags, websites, and profile links as JSON, CSV, or Excel.

## Keywords

Y Combinator scraper, YC companies directory API, YC startup list, Y Combinator batch scraper, no API key startup directory, YC companies without API key, n8n YC workflow, Claude Desktop MCP Y Combinator, Cursor MCP Apify, startup directory extractor.

## Links

- Apify Store: <https://apify.com/openapp/yc-companies-directory>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
