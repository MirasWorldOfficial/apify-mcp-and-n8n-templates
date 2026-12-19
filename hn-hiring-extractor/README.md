# Hacker News Who Is Hiring Extractor — Apify MCP & n8n Integration Guide

Looking for a fast, structured way to pull the latest **"Ask HN: Who is hiring?"** jobs into your AI agent or automation workflow? This guide shows how to run **[openapp/hn-hiring-extractor](https://apify.com/openapp/hn-hiring-extractor)** on Apify from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

The Actor reads the newest public "Ask HN: Who is hiring?" thread through the HN Algolia API, parses each top-level job comment, and returns clean JSON fields:

`company`, `role`, `salaryRange`, `remoteStatus`, `techStack`, `location`, `applyUrl`, `postedAt`, `commentUrl`.

No login, no browser automation, and no private data — only public Hacker News comments.

- **Apify Store page:** <https://apify.com/openapp/hn-hiring-extractor>
- **Actor ID:** `openapp/hn-hiring-extractor` (API slug: `openapp~hn-hiring-extractor`)
- **Pricing:** Pay-Per-Event — `job-extracted` at **$0.002** per pushed listing ($2.00 per 1,000 listings)

## Input

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `keywords` | array of strings | `[]` | Keep listings whose comment text contains at least one keyword (case-insensitive). A comma/semicolon/newline separated string is also accepted via the API. |
| `remoteOnly` | boolean | `false` | Keep only listings detected as `remote` (excludes `hybrid` and `onsite`). |
| `minSalary` | integer | `0` | Minimum annual USD salary. Keeps listings whose parsed salary range reaches at least this amount. When > 0, listings without a detectable salary are excluded. |
| `maxItems` | integer | `50` | Maximum number of matching listings pushed to the dataset. |

### Sample output

```json
{
  "company": "Exponent",
  "role": "Senior Software Engineer, Software Engineer",
  "salaryRange": "$175k-$190k",
  "remoteStatus": "hybrid",
  "techStack": ["Ruby", "Ruby on Rails", "PostgreSQL", "AWS", "LLM", "Hotwire", "Sidekiq"],
  "location": "New York City (Flatiron)",
  "applyUrl": "https://exponentfi.com/careers",
  "postedAt": "2026-12-16T16:37:54Z",
  "commentUrl": "https://news.ycombinator.com/item?id=50922007"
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
    "keywords": ["python", "backend"],
    "remoteOnly": True,
    "minSalary": 140000,
    "maxItems": 25,
}

run = client.actor("openapp/hn-hiring-extractor").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["company"], "—", item["role"], item["salaryRange"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~hn-hiring-extractor/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "keywords": ["python", "backend"],
    "remoteOnly": true,
    "minSalary": 140000,
    "maxItems": 25
  }'
```

Start an asynchronous run instead:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~hn-hiring-extractor/runs?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["typescript"], "maxItems": 20}'
```

## MCP setup (Claude Desktop / Cursor)

Use [`mcp-config.json`](./mcp-config.json) from this folder. It runs the official Apify MCP server locally over stdio and exposes only this Actor:

```json
{
  "mcpServers": {
    "apify-hn-hiring-extractor": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/hn-hiring-extractor"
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
3. Restart the client and prompt: *"Run openapp/hn-hiring-extractor with keywords python and maxItems 10, then list the companies and salaries."*

Prefer the hosted server? Use `"url": "https://mcp.apify.com?actors=openapp/hn-hiring-extractor"` with bearer auth instead of the `command`/`args`/`env` block.

## n8n workflow

Use [`n8n-workflow.json`](./n8n-workflow.json) from this folder:

1. In n8n, open **Import from File** and select `n8n-workflow.json`.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (for example `keywords`, `remoteOnly`, `maxItems`) and click **Execute workflow**.
5. The node outputs the dataset items array, ready for Slack, Google Sheets, Airtable, Notion, or any other n8n node.

## SEO / use cases

- **Recruiting & talent sourcing:** monitor monthly "Who is hiring?" threads for specific stacks or cities.
- **Job board aggregation:** feed fresh startup roles into your own job board, newsletter, or Telegram bot.
- **AI agents & RAG:** give LLM agents clean, structured hiring data via MCP or n8n.
- **Market research:** track salary ranges, remote trends, and in-demand technologies month over month.

## Keywords

Hacker News hiring scraper, HN Who is hiring API, Apify HN jobs Actor, n8n Hacker News workflow, Claude Desktop MCP job scraper, Cursor MCP Apify, remote jobs JSON dataset, startup hiring data.

## Links

- Apify Store: <https://apify.com/openapp/hn-hiring-extractor>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
