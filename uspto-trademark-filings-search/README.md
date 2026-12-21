# USPTO Trademark Filings Search Scraper — Apify MCP & n8n Integration Guide

Want public **USPTO trademark applications and registration records** inside your AI agent or automation workflow — **without an API key**? This guide shows how to run **[openapp/uspto-trademark-filings-search](https://apify.com/openapp/uspto-trademark-filings-search)** from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

No API key required: the Actor searches the official public USPTO Trademark Search service by mark keywords, owner name, and status, then returns normalized JSON fields:

`serialNumber`, `registrationNumber`, `markLiteral`, `status`, `filingDate`, `registrationDate`, `ownerName`, `internationalClasses`, `goodsAndServices`, `attorneyName`, `tsdrUrl`.

- **Apify Store page:** <https://apify.com/openapp/uspto-trademark-filings-search>
- **Actor ID:** `openapp/uspto-trademark-filings-search` (API slug: `openapp~uspto-trademark-filings-search`)
- **Pricing:** Pay-Per-Event — `trademark-extracted` at **$0.002** per pushed record ($2.00 per 1,000 records)

## Input

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `keywords` | string | `AI` | Optional mark keywords searched in the combined trademark mark (`CM`). Defaults to `AI` when no filters are supplied. |
| `ownerName` | string | — | Optional owner name searched in the official owner field (`ON`), e.g. `OpenAI` or `Nike`. |
| `statusFilter` | string | — | Optional `live` or `dead` (official alive flag), or any status text matched case-insensitively, e.g. `registered`, `abandoned`, `suspended`. |
| `maxItems` | integer | `25` | Maximum matching trademark records pushed to the dataset (`1`–`1000`). |

### Sample output

```json
{
  "serialNumber": "98795277",
  "registrationNumber": "8498167",
  "markLiteral": "AI",
  "status": "REGISTERED",
  "filingDate": "2024-10-10",
  "registrationDate": "2026-10-13",
  "ownerName": "Midea Group Co., Ltd. (limited company (ltd.); China)",
  "internationalClasses": ["IC 011"],
  "goodsAndServices": [
    "IC 011: air-conditioning apparatus; air purifying apparatus and machines; air-conditioning, air cooling and ventilation apparatus and instruments; air sterilisers; dehumidifiers; water heaters; heat pumps; fireplaces, domestic; underfloor heating apparatus and installations; heating installations; pressure water tanks, namely, hot water tanks, water purification tanks; heaters for baths; disinfectant apparatus; radiators, electric."
  ],
  "attorneyName": "Nazly Aileen Bayramoglu",
  "tsdrUrl": "https://tsdr.uspto.gov/#caseNumber=98795277&caseSearchType=US_APPLICATION&caseType=DEFAULT&searchType=statusSearch"
}
```

`registrationNumber`, `markLiteral`, `status`, `filingDate`, `registrationDate`, `ownerName`, and `attorneyName` can be `null` when the public record does not include them. `internationalClasses` and `goodsAndServices` are arrays, and are empty arrays when unavailable.

## Run with Python (Apify SDK)

```bash
pip install apify-client
```

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")

run_input = {
    "keywords": "AI",
    "ownerName": "Midea",
    "statusFilter": "registered",
    "maxItems": 25,
}

run = client.actor("openapp/uspto-trademark-filings-search").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["serialNumber"], "|", item["markLiteral"], "|", item["status"], "|", item["ownerName"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~uspto-trademark-filings-search/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "keywords": "AI",
    "ownerName": "Midea",
    "statusFilter": "registered",
    "maxItems": 25
  }'
```

Start an asynchronous run instead:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~uspto-trademark-filings-search/runs?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords": "OPENAI", "statusFilter": "live", "maxItems": 10}'
```

## MCP setup (Claude Desktop / Cursor)

Use [`mcp-config.json`](./mcp-config.json) from this folder. It runs the official Apify MCP server locally over stdio and exposes only this Actor:

```json
{
  "mcpServers": {
    "apify-uspto-trademark-filings-search": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/uspto-trademark-filings-search"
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
3. Restart the client and prompt: *"Run openapp/uspto-trademark-filings-search for live AI trademark filings and summarize the marks, owners, classes, and registration status."*

Prefer the hosted server? Use `"url": "https://mcp.apify.com?actors=openapp/uspto-trademark-filings-search"` with bearer auth instead of the `command`/`args`/`env` block.

## n8n workflow

Use [`n8n-workflow.json`](./n8n-workflow.json) from this folder:

1. In n8n, open **Import from File** and select `n8n-workflow.json`.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (for example `keywords`, `ownerName`, `statusFilter`, `maxItems`) and click **Execute workflow**.
5. The node outputs the dataset items array, ready for Slack, Google Sheets, Airtable, Notion, CRM, email, or any other n8n node.

## SEO / use cases

- **Trademark clearance research:** review public mark text, owners, international classes, and goods and services before filing or launching a brand.
- **IP and brand monitoring:** track new applications, registered marks, abandoned filings, and competitor portfolios by keyword or owner.
- **Legal operations automation:** export serial numbers, registration numbers, filing dates, status, attorneys, and TSDR links to spreadsheets or document workflows.
- **Competitive intelligence:** monitor AI, software, retail, and consumer-brand filings without a USPTO API key.
- **AI agents & automation:** give Claude Desktop, Cursor, or n8n structured USPTO trademark data as JSON, CSV, or Excel.

## Keywords

USPTO trademark scraper, USPTO trademark search API, trademark filings extractor, no API key USPTO scraper, trademark status search, TSDR link lookup, mark owner and international class data, brand clearance research, n8n trademark workflow, Claude Desktop MCP USPTO, Cursor MCP Apify.

## Links

- Apify Store: <https://apify.com/openapp/uspto-trademark-filings-search>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
