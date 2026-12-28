# Chrome Web Store Extensions Scraper - Apify MCP & n8n Integration Guide

Want structured **Chrome Web Store extension market intelligence** inside your AI agent or automation workflow - **without an API key**? This guide shows how to run **[openapp/chrome-web-store-extensions-scraper](https://apify.com/openapp/chrome-web-store-extensions-scraper)** from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

It returns clean extension records with extension ID, name, summary, category, rating, ratings count, users count, manifest version, update date, developer name, developer website, and canonical store URL.

## Actor links

- **Apify Store page:** <https://apify.com/openapp/chrome-web-store-extensions-scraper>
- **Actor ID:** `openapp/chrome-web-store-extensions-scraper` (API slug: `openapp~chrome-web-store-extensions-scraper`)
- **Pricing:** Pay-Per-Event `extension-extracted` at **$0.002 per pushed extension record** ($2.00 per 1,000 extensions)
- **Default input:** `{"query": "ai assistant", "minRating": 0, "maxItems": 25}` - runs cleanly with `{"maxItems": 1}` for smoke tests

## Inputs

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `query` | string | `ai assistant` | Search term (e.g. `ai assistant`, `seo`, `scraper`) or a Chrome Web Store category URL/path (e.g. `productivity/tools`). |
| `minRating` | number | `0` | Minimum average extension rating from `0` to `5`. |
| `maxItems` | integer | `25` | Maximum matching extension records pushed to the dataset (`1`-`1000`). |

## Output fields

`extensionId`, `name`, `summary`, `category`, `rating`, `ratingsCount`, `usersCount`, `version`, `updatedAt`, `developerName`, `developerWebsite`, `storeUrl`.

`category` is normalized (for example, `productivity/tools` becomes `Productivity > Tools`). `updatedAt` is an ISO 8601 UTC timestamp sourced from the public detail page's update date. `developerName` and `developerWebsite` are `null` when the store does not expose them; developer emails are never collected.

## Sample output

```json
{
  "extensionId": "hajphibbdloomfdkeoejchiikjggnaif",
  "name": "QuestionAI Homework Powered AI Assistant",
  "summary": "AI Copilot can answer screenshot queries and assist with writing, summarizing, translating, and grammar checking.",
  "category": "Productivity > Education",
  "rating": 4.68,
  "ratingsCount": 2178,
  "usersCount": 100000,
  "version": "2.8.28",
  "updatedAt": "2026-04-11T00:00:00Z",
  "developerName": "D3 DIMENSION TECHNOLOGY PTE. LTD.",
  "developerWebsite": "https://www.questionai.com/",
  "storeUrl": "https://chromewebstore.google.com/detail/hajphibbdloomfdkeoejchiikjggnaif"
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
    "query": "ai assistant",
    "minRating": 4.0,
    "maxItems": 25,
}

run = client.actor("openapp/chrome-web-store-extensions-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["name"], "|", item["rating"], "|", item["usersCount"], "|", item["developerName"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~chrome-web-store-extensions-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "ai assistant",
    "minRating": 4.0,
    "maxItems": 5
  }'
```

## MCP setup (Claude Desktop / Cursor)

Use the official Apify MCP server locally over stdio and expose only this Actor:

```json
{
  "mcpServers": {
    "apify-chrome-web-store-extensions-scraper": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/chrome-web-store-extensions-scraper"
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
3. Restart the client and prompt: *"Run openapp/chrome-web-store-extensions-scraper for top-rated AI assistant extensions."*

## n8n workflow

1. In n8n, open **Import from File** and select `n8n-workflow.json` from this folder.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (`query`, `minRating`, `maxItems`) and click **Execute workflow**.

## Pricing

Pay-Per-Event `extension-extracted` at **$0.002 per pushed extension record** ($2.00 per 1,000 extensions).

## Links

- Apify Store: <https://apify.com/openapp/chrome-web-store-extensions-scraper>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
