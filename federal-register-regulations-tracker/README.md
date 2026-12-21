# Federal Register Regulations Tracker Scraper — Apify MCP & n8n Integration Guide

Want public **US Federal Register rules, proposed rules, executive orders, and agency notices** inside your AI agent or automation workflow — **without an API key**? This guide shows how to run **[openapp/federal-register-regulations-tracker](https://apify.com/openapp/federal-register-regulations-tracker)** from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

No API key required: the Actor queries the official public Federal Register v1 REST API by keyword, agency, document type, and publication lookback window, then returns normalized regulatory records:

`documentNumber`, `title`, `documentType`, `abstract`, `agencies`, `publicationDate`, `effectiveOn`, `commentsCloseOn`, `citation`, `htmlUrl`, `pdfUrl`.

- **Apify Store page:** <https://apify.com/openapp/federal-register-regulations-tracker>
- **Actor ID:** `openapp/federal-register-regulations-tracker` (API slug: `openapp~federal-register-regulations-tracker`)
- **Pricing:** Pay-Per-Event — `document-extracted` at **$0.002** per pushed document ($2.00 per 1,000 documents)

## Input

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `keywords` | string | — | Optional full-text keywords, e.g. `artificial intelligence` or `data privacy`. |
| `agency` | string | — | Optional agency slug, name, or Federal Register agency URL, e.g. `securities-and-exchange-commission`. Names and URLs are normalized to the official slug. |
| `documentType` | string | — | Optional type: `RULE` (final rules), `PRORULE` (proposed rules), `NOTICE` (agency notices), or `PRESDOCU` (presidential documents and executive orders). |
| `daysBack` | integer | `30` | Publication lookback window in calendar days (`1`–`3650`). |
| `maxItems` | integer | `25` | Maximum matching document records pushed to the dataset (`1`–`1000`). |

Omit all filters to fetch the newest Federal Register documents from the last 30 days. The minimal input `{"maxItems": 1}` works for monitoring probes.

### Sample output

```json
{
  "documentNumber": "2026-25945",
  "title": "Notice Announcing Upward Bound Program Competition",
  "documentType": "NOTICE",
  "abstract": "The Employment and Training Administration at the U.S. Department of Labor (DOL) is soliciting applications in support of the administration of the Fiscal Year (FY) 2027 Upward Bound program, Assistance Listing Number (ALN) 84.047A, on behalf of the U.S. Department of Education (ED).",
  "agencies": [
    "Education Department"
  ],
  "publicationDate": "2026-12-21",
  "effectiveOn": null,
  "commentsCloseOn": "2027-02-01",
  "citation": "91 FR 84120",
  "htmlUrl": "https://www.federalregister.gov/documents/2026/12/21/2026-25945/notice-announcing-upward-bound-program-competition",
  "pdfUrl": "https://www.govinfo.gov/content/pkg/FR-2026-12-21/pdf/2026-25945.pdf"
}
```

Optional fields may be `null`; `agencies` is a deduplicated array of public agency names. `documentType` is normalized to `RULE`, `PRORULE`, `NOTICE`, or `PRESDOCU`.

## Run with Python (Apify SDK)

```bash
pip install apify-client
```

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")

run_input = {
    "keywords": "artificial intelligence",
    "agency": "securities-and-exchange-commission",
    "documentType": "PRORULE",
    "daysBack": 30,
    "maxItems": 25,
}

run = client.actor("openapp/federal-register-regulations-tracker").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["documentNumber"], "|", item["documentType"], "|", item["publicationDate"], "|", item["title"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~federal-register-regulations-tracker/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "keywords": "artificial intelligence",
    "agency": "securities-and-exchange-commission",
    "documentType": "RULE",
    "daysBack": 30,
    "maxItems": 25
  }'
```

Start an asynchronous run instead:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~federal-register-regulations-tracker/runs?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords": "artificial intelligence", "documentType": "PRORULE", "daysBack": 30, "maxItems": 10}'
```

## MCP setup (Claude Desktop / Cursor)

Use [`mcp-config.json`](./mcp-config.json) from this folder. It runs the official Apify MCP server locally over stdio and exposes only this Actor:

```json
{
  "mcpServers": {
    "apify-federal-register-regulations-tracker": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/federal-register-regulations-tracker"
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
3. Restart the client and prompt: *"Run openapp/federal-register-regulations-tracker for recent artificial intelligence rules and summarize the agencies, publication dates, effective dates, and comment deadlines."*

Prefer the hosted server? Use `"url": "https://mcp.apify.com?actors=openapp/federal-register-regulations-tracker"` with bearer auth instead of the `command`/`args`/`env` block.

## n8n workflow

Use [`n8n-workflow.json`](./n8n-workflow.json) from this folder:

1. In n8n, open **Import from File** and select `n8n-workflow.json`.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (for example `keywords`, `agency`, `documentType`, `daysBack`, `maxItems`) and click **Execute workflow**.
5. The node outputs the dataset items array, ready for Slack, Google Sheets, Airtable, Notion, email, or any other n8n node.

## SEO / use cases

- **Regulatory monitoring:** track new final rules and proposed rules by agency or topic.
- **Compliance workflows:** collect effective dates and public comment deadlines for review.
- **Policy and GovTech research:** monitor executive orders, presidential documents, and agency notices.
- **Legal and lobbying intelligence:** follow SEC, EPA, FDA, FTC, DOL, and other agencies by keyword.
- **AI agents and automation:** give Claude Desktop, Cursor, or n8n structured Federal Register records as JSON, CSV, or Excel without an API key.

## Keywords

Federal Register scraper, federal regulations API, proposed rules tracker, executive orders scraper, agency notices API, regulatory compliance data, comment deadline tracker, no API key Federal Register, public policy data, GovTech automation, n8n Federal Register workflow, Claude Desktop MCP regulations, Cursor MCP Apify.

## Links

- Apify Store: <https://apify.com/openapp/federal-register-regulations-tracker>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
