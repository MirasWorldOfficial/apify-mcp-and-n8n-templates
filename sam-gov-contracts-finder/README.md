# SAM.gov Federal Contract Opportunities Finder — Apify MCP & n8n Integration Guide

Want active **U.S. federal contract opportunities** inside your AI agent or automation workflow — **without a SAM.gov API key**? This guide shows how to run **[openapp/sam-gov-contracts-finder](https://apify.com/openapp/sam-gov-contracts-finder)** on Apify from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

No SAM.gov API key required: the Actor searches SAM.gov's public opportunity search endpoint, enriches each notice with public details, and returns clean JSON fields:

`solicitationNumber`, `title`, `noticeType`, `department`, `agency`, `office`, `naicsCode`, `setAside`, `postedDate`, `responseDeadline`, `placeOfPerformanceState`, `noticeUrl`.

- **Apify Store page:** <https://apify.com/openapp/sam-gov-contracts-finder>
- **Actor ID:** `openapp/sam-gov-contracts-finder` (API slug: `openapp~sam-gov-contracts-finder`)
- **Pricing:** Pay-Per-Event — `opportunity-extracted` at **$0.002** per pushed opportunity ($2.00 per 1,000 opportunities)

## Input

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `keywords` | string | `""` | Full-text search terms matched against active SAM.gov notices (e.g. `software development`, `cybersecurity`). Leave empty to browse the most recently modified active opportunities. |
| `naicsCode` | string | `""` | Filter by NAICS code, e.g. `541511` or a 2–4 digit prefix. |
| `setAside` | string | `""` | Filter by set-aside type. Accepts codes or plain text: `SBA`, `SDVOSBC`, `WOSB`, `HUBZone`, `8A`, `VSA`, `small business`, etc. |
| `state` | string | `""` | Place-of-performance state/territory: two-letter code (`VA`) or full name (`Virginia`). |
| `noticeType` | string | `""` | Notice type name or code: `Solicitation`, `Sources Sought`, `Special Notice`, `Combined Synopsis/Solicitation`, `Presolicitation`, `Award Notice`. |
| `maxItems` | integer | `25` | Maximum number of matching opportunities pushed to the dataset (1–1000). |
| `samApiKey` | string (secret) | — | Optional. Try the official SAM.gov Opportunities API first; falls back to the public search endpoint on failure. |

### Sample output

```json
{
  "solicitationNumber": "75N98027Q00182",
  "title": "Security Screening Equipment (SSE) Preventive and Corrective Maintenance Services",
  "noticeType": "Sources Sought",
  "department": "HEALTH AND HUMAN SERVICES, DEPARTMENT OF",
  "agency": "NATIONAL INSTITUTES OF HEALTH",
  "office": "NATIONAL INSTITUTE OF HEALTH NIH-OD",
  "naicsCode": "561621",
  "setAside": "No set-aside",
  "postedDate": "2026-12-19T01:46:25+00:00",
  "responseDeadline": "2027-01-04T09:00:00-05:00",
  "placeOfPerformanceState": null,
  "noticeUrl": "https://sam.gov/opp/356265601998402dac51a51cc63092df/view"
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
    "keywords": "software",
    "naicsCode": "541511",
    "setAside": "SBA",
    "state": "VA",
    "noticeType": "Solicitation",
    "maxItems": 25,
}

run = client.actor("openapp/sam-gov-contracts-finder").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["solicitationNumber"], "|", item["title"], "|", item["responseDeadline"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~sam-gov-contracts-finder/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "keywords": "software",
    "naicsCode": "541511",
    "state": "VA",
    "noticeType": "Solicitation",
    "maxItems": 25
  }'
```

Start an asynchronous run instead:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~sam-gov-contracts-finder/runs?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords": "cybersecurity", "setAside": "SBA", "maxItems": 20}'
```

## MCP setup (Claude Desktop / Cursor)

Use [`mcp-config.json`](./mcp-config.json) from this folder. It runs the official Apify MCP server locally over stdio and exposes only this Actor:

```json
{
  "mcpServers": {
    "apify-sam-gov-contracts-finder": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/sam-gov-contracts-finder"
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
3. Restart the client and prompt: *"Run openapp/sam-gov-contracts-finder with keywords software, state VA, noticeType Solicitation, maxItems 10 and summarize the deadlines."*

Prefer the hosted server? Use `"url": "https://mcp.apify.com?actors=openapp/sam-gov-contracts-finder"` with bearer auth instead of the `command`/`args`/`env` block.

## n8n workflow

Use [`n8n-workflow.json`](./n8n-workflow.json) from this folder:

1. In n8n, open **Import from File** and select `n8n-workflow.json`.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (for example `keywords`, `naicsCode`, `state`, `maxItems`) and click **Execute workflow**.
5. The node outputs the dataset items array, ready for Slack, Google Sheets, Airtable, Notion, email, or any other n8n node.

## SEO / use cases

- **GovCon business development:** monitor active federal opportunities matching your NAICS codes and set-aside status.
- **Proposal pipeline automation:** send new solicitations and response deadlines to Slack, Teams, or a CRM daily.
- **AI agents & RAG:** give LLM agents live federal contracting data via MCP or n8n.
- **Market research:** track federal software, cybersecurity, and services demand by agency and state.

## Keywords

SAM.gov scraper, federal contract opportunities API, SAM.gov without API key, government contracting leads, NAICS contract search, set-aside opportunities, n8n SAM.gov workflow, Claude Desktop MCP government contracts, Cursor MCP Apify, GovCon opportunity finder.

## Links

- Apify Store: <https://apify.com/openapp/sam-gov-contracts-finder>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
