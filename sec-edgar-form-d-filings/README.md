# SEC EDGAR Form D Filings Scraper — Apify MCP & n8n Integration Guide

Want recent public **SEC EDGAR Form D startup funding filings** inside your AI agent or automation workflow — **without an API key**? This guide shows how to run **[openapp/sec-edgar-form-d-filings](https://apify.com/openapp/sec-edgar-form-d-filings)** on Apify from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

No API key required: the Actor searches SEC EDGAR's official full-text search API for Form D filings, enriches issuers with the SEC submissions API, parses the public Form D XML, and returns structured JSON fields:

`companyName`, `cik`, `accessionNumber`, `filingDate`, `stateOfIncorporation`, `industryGroup`, `totalOfferingAmount`, `totalAmountSold`, `isFirstSale`, `filingUrl`.

- **Apify Store page:** <https://apify.com/openapp/sec-edgar-form-d-filings>
- **Actor ID:** `openapp/sec-edgar-form-d-filings` (API slug: `openapp~sec-edgar-form-d-filings`)
- **Pricing:** Pay-Per-Event — `filing-extracted` at **$0.002** per pushed filing ($2.00 per 1,000 filings)

## Input

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `keywords` | string | `""` | Full-text search terms matched against recent EDGAR Form D filings (e.g. `AI`, `software`, `biotech`). Leave empty to browse all recent Form D filings in the date window. |
| `industryGroup` | string | `""` | Form D industry group label, matched case-insensitively (e.g. `Other Technology`, `Pooled Investment Fund`, `Commercial`, `Residential`). Partial labels such as `Technology` also match. |
| `state` | string | `""` | State or jurisdiction of incorporation as a two-letter code or full name (e.g. `DE`, `Delaware`, `CA`, `California`). |
| `daysBack` | integer | `7` | How many calendar days back from today to search EDGAR filing dates (1–365). |
| `maxItems` | integer | `25` | Maximum number of matching Form D filings pushed to the dataset (1–1000). |

### Sample output

```json
{
  "companyName": "Paragility, Inc.",
  "cik": "0002171203",
  "accessionNumber": "0002171203-26-000001",
  "filingDate": "2026-12-18",
  "stateOfIncorporation": "DE",
  "industryGroup": "Other Technology",
  "totalOfferingAmount": 2000000,
  "totalAmountSold": 500000,
  "isFirstSale": true,
  "filingUrl": "https://www.sec.gov/Archives/edgar/data/2171203/000217120326000001/primary_doc.xml"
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
    "industryGroup": "Other Technology",
    "state": "Delaware",
    "daysBack": 7,
    "maxItems": 25,
}

run = client.actor("openapp/sec-edgar-form-d-filings").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["companyName"], "|", item["filingDate"], "|", item["totalOfferingAmount"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~sec-edgar-form-d-filings/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "keywords": "AI",
    "industryGroup": "Other Technology",
    "state": "DE",
    "daysBack": 7,
    "maxItems": 25
  }'
```

Start an asynchronous run instead:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~sec-edgar-form-d-filings/runs?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"industryGroup": "Pooled Investment Fund", "daysBack": 3, "maxItems": 20}'
```

## MCP setup (Claude Desktop / Cursor)

Use [`mcp-config.json`](./mcp-config.json) from this folder. It runs the official Apify MCP server locally over stdio and exposes only this Actor:

```json
{
  "mcpServers": {
    "apify-sec-edgar-form-d-filings": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/sec-edgar-form-d-filings"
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
3. Restart the client and prompt: *"Run openapp/sec-edgar-form-d-filings for Other Technology filings in Delaware from the last 7 days, maxItems 10, and summarize the offering amounts."*

Prefer the hosted server? Use `"url": "https://mcp.apify.com?actors=openapp/sec-edgar-form-d-filings"` with bearer auth instead of the `command`/`args`/`env` block.

## n8n workflow

Use [`n8n-workflow.json`](./n8n-workflow.json) from this folder:

1. In n8n, open **Import from File** and select `n8n-workflow.json`.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (for example `keywords`, `industryGroup`, `state`, `daysBack`, `maxItems`) and click **Execute workflow**.
5. The node outputs the dataset items array, ready for Slack, Google Sheets, Airtable, Notion, CRM, email, or any other n8n node.

## SEO / use cases

- **Venture capital deal sourcing:** monitor recent Form D filings by industry and state of incorporation to spot new private offerings.
- **Startup funding research:** track offering amounts, amounts sold, and first-sale activity across technology, biotech, and real estate issuers.
- **Sales intelligence:** send new Form D issuer lists to Slack, Google Sheets, or a CRM for fintech, legal, and advisory outreach.
- **AI agents & RAG:** give Claude Desktop, Cursor, or custom agents live public SEC EDGAR Form D data via MCP or n8n.
- **Compliance monitoring:** filter recent private offerings by keyword, industry group, and incorporation state.

## Keywords

SEC EDGAR Form D scraper, Form D filings API, startup funding filings, SEC Form D no API key, private offering data, Reg D filings, EDGAR full-text search, n8n SEC EDGAR workflow, Claude Desktop MCP SEC filings, Cursor MCP Apify, startup fundraising leads.

## Links

- Apify Store: <https://apify.com/openapp/sec-edgar-form-d-filings>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
