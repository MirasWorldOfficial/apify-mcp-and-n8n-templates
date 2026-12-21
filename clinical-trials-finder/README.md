# ClinicalTrials.gov Clinical Trials Scraper — Apify MCP & n8n Integration Guide

Want public **ClinicalTrials.gov clinical study records** inside your AI agent or automation workflow — **without an API key**? This guide shows how to run **[openapp/clinical-trials-finder](https://apify.com/openapp/clinical-trials-finder)** from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

No API key required: the Actor queries the official ClinicalTrials.gov v2 REST API by condition, intervention, status, and sponsor, then returns normalized biotech and healthcare lead records:

`nctId`, `briefTitle`, `officialTitle`, `overallStatus`, `phase`, `studyType`, `conditions`, `interventions`, `leadSponsor`, `collaborators`, `enrollmentCount`, `startDate`, `completionDate`, `locations`, `studyUrl`.

- **Apify Store page:** <https://apify.com/openapp/clinical-trials-finder>
- **Actor ID:** `openapp/clinical-trials-finder` (API slug: `openapp~clinical-trials-finder`)
- **Pricing:** Pay-Per-Event — `trial-extracted` at **$0.002** per pushed study ($2.00 per 1,000 studies)

## Input

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `condition` | string | `oncology` | Optional condition or disease, e.g. `oncology`, `diabetes`, or `breast cancer`. Defaults to `oncology` when no filters are supplied. |
| `intervention` | string | — | Optional drug, device, procedure, or intervention name, e.g. `pembrolizumab` or `placebo`. |
| `status` | string | — | Optional official status or comma-separated statuses, e.g. `RECRUITING` or `RECRUITING, COMPLETED`. Case, spaces, and hyphens are normalized. |
| `sponsor` | string | — | Optional lead sponsor or collaborator name, e.g. `Pfizer` or `Novo Nordisk`. |
| `maxItems` | integer | `25` | Maximum matching study records pushed to the dataset (`1`–`1000`). |

Supported statuses: `ACTIVE_NOT_RECRUITING`, `COMPLETED`, `ENROLLING_BY_INVITATION`, `NOT_YET_RECRUITING`, `RECRUITING`, `SUSPENDED`, `TERMINATED`, `UNKNOWN`, `WITHDRAWN`.

### Sample output

```json
{
  "nctId": "NCT07578584",
  "briefTitle": "A Research Study Investigating the Effect of NNC0497-0040 in Healthy Participants, Participants With Overweight or Obesity, and Participants With Type 1 Diabetes With Overweight or Obesity",
  "officialTitle": "Investigation of the Safety, Tolerability, Pharmacokinetics and Pharmacodynamics of Subcutaneous Weekly Doses of NNC0497-0040 in Healthy Participants, Participants With Overweight or Obesity, and in Participants With Type 1 Diabetes With Overweight or Obesity",
  "overallStatus": "RECRUITING",
  "phase": "PHASE1",
  "studyType": "INTERVENTIONAL",
  "conditions": [
    "Type 1 Diabetes (T1D)",
    "Overweight",
    "Obesity",
    "Healthy Volunteers"
  ],
  "interventions": [
    {"type": "DRUG", "name": "NNC0497-0040", "otherNames": []},
    {"type": "DRUG", "name": "Placebo", "otherNames": []}
  ],
  "leadSponsor": "Novo Nordisk A/S",
  "collaborators": [],
  "enrollmentCount": 146,
  "startDate": "2026-05-07",
  "completionDate": "2028-02-18",
  "locations": [
    {
      "facility": "Profil Institut für Stoffwechselforschung GmbH",
      "city": "Neuss",
      "state": null,
      "zip": "41460",
      "country": "Germany",
      "status": "RECRUITING"
    }
  ],
  "studyUrl": "https://clinicaltrials.gov/study/NCT07578584"
}
```

Optional fields may be `null`; array fields are empty arrays when unavailable. Each intervention object has `type`, `name`, and `otherNames`; each location object has `facility`, `city`, `state`, `zip`, `country`, and `status`.

## Run with Python (Apify SDK)

```bash
pip install apify-client
```

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")

run_input = {
    "condition": "diabetes",
    "intervention": "placebo",
    "status": "RECRUITING",
    "sponsor": "Novo Nordisk",
    "maxItems": 25,
}

run = client.actor("openapp/clinical-trials-finder").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["nctId"], "|", item["phase"], "|", item["overallStatus"], "|", item["leadSponsor"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~clinical-trials-finder/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "condition": "diabetes",
    "intervention": "placebo",
    "status": "RECRUITING",
    "sponsor": "Novo Nordisk",
    "maxItems": 25
  }'
```

Start an asynchronous run instead:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~clinical-trials-finder/runs?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"condition": "oncology", "status": "RECRUITING", "maxItems": 10}'
```

## MCP setup (Claude Desktop / Cursor)

Use [`mcp-config.json`](./mcp-config.json) from this folder. It runs the official Apify MCP server locally over stdio and exposes only this Actor:

```json
{
  "mcpServers": {
    "apify-clinical-trials-finder": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/clinical-trials-finder"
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
3. Restart the client and prompt: *"Run openapp/clinical-trials-finder for recruiting diabetes studies with placebo interventions and summarize the sponsors, phases, and trial sites."*

Prefer the hosted server? Use `"url": "https://mcp.apify.com?actors=openapp/clinical-trials-finder"` with bearer auth instead of the `command`/`args`/`env` block.

## n8n workflow

Use [`n8n-workflow.json`](./n8n-workflow.json) from this folder:

1. In n8n, open **Import from File** and select `n8n-workflow.json`.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (for example `condition`, `intervention`, `status`, `sponsor`, `maxItems`) and click **Execute workflow**.
5. The node outputs the dataset items array, ready for Slack, Google Sheets, Airtable, Notion, CRM, email, or any other n8n node.

## SEO / use cases

- **Biotech pipeline intelligence:** monitor recruiting, active, or completed studies by disease area, drug, or sponsor.
- **Clinical trial lead generation:** build lists of sponsors, collaborators, interventions, enrollment counts, and trial sites.
- **Competitive monitoring:** track competitor studies across oncology, diabetes, cardiology, rare disease, and other conditions.
- **CRO and site prospecting:** find public trial facilities and locations for outreach research.
- **AI agents & automation:** give Claude Desktop, Cursor, or n8n structured ClinicalTrials.gov records as JSON, CSV, or Excel without an API key.

## Keywords

ClinicalTrials.gov scraper, clinical trials API, clinical trial finder, no API key clinical trials, NCT ID lookup, oncology clinical trials, diabetes studies, trial sponsor and site data, biotech lead generation, n8n clinical trials workflow, Claude Desktop MCP clinical trials, Cursor MCP Apify.

## Links

- Apify Store: <https://apify.com/openapp/clinical-trials-finder>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
