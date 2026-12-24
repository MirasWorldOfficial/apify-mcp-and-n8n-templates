# Remote Tech Jobs Aggregator Scraper - Apify MCP & n8n Integration Guide

Want live **remote software engineering, AI, product, and startup job listings** inside your AI agent or automation workflow - **without an API key**? This guide shows how to run **[openapp/remote-tech-jobs-aggregator](https://apify.com/openapp/remote-tech-jobs-aggregator)** from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

No API key required: the Actor reads the public RemoteOK JSON API feed (`https://remoteok.com/api`) and the public We Work Remotely RSS feed (`https://weworkremotely.com/remote-jobs.rss`) over fast HTTP, cleans and deduplicates both feeds, applies keyword and salary filters, and returns normalized B2B recruitment records:

`jobId`, `sourceBoard`, `title`, `company`, `companyLogo`, `tags`, `location`, `salaryMin`, `salaryMax`, `salaryText`, `publishedAt`, `applyUrl`, `descriptionSnippet`.

- **Apify Store page:** <https://apify.com/openapp/remote-tech-jobs-aggregator>
- **Actor ID:** `openapp/remote-tech-jobs-aggregator` (API slug: `openapp~remote-tech-jobs-aggregator`)
- **Pricing:** Pay-Per-Event - `job-extracted` at **$0.002** per pushed job ($2.00 per 1,000 jobs)

## Input

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `keywords` | string | - | Optional keywords matched case-insensitively against title, company, tags, location, and description snippet (e.g. `python`, `ai`). |
| `source` | string enum | `all` | Job board feed to aggregate: `all`, `remoteok`, or `weworkremotely`. |
| `minSalary` | integer | - | Optional minimum annual salary (USD) matched against the disclosed salary maximum. Jobs without a disclosed salary are excluded when set. |
| `maxItems` | integer | `25` | Maximum matching job records pushed to the dataset (`1`-`1000`). |

The zero-config input `{"maxItems": 1}` works cleanly for monitoring probes using both public feeds.

### Sample output

```json
{
  "jobId": "remoteok-1139480",
  "sourceBoard": "RemoteOK",
  "title": "Head of Product and Technology Finance",
  "company": "Zoom",
  "companyLogo": "",
  "tags": ["product"],
  "location": "US Only",
  "salaryMin": null,
  "salaryMax": null,
  "salaryText": "",
  "publishedAt": "2026-12-23T20:00:21Z",
  "applyUrl": "https://remoteOK.com/remote-jobs/remote-head-of-product-and-technology-finance-zoom-1139480",
  "descriptionSnippet": "What You Can Expect As Head of Product & Technology Finance, you will shape how Zoom invests more than $1B each year across product, engineering, security, DevOps and infrastructure."
}
```

`salaryMin` and `salaryMax` may be `null` when the board does not disclose compensation.

## Run with Python (Apify SDK)

```bash
pip install apify-client
```

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")

run_input = {
    "keywords": "python",
    "source": "all",
    "minSalary": 100000,
    "maxItems": 25,
}

run = client.actor("openapp/remote-tech-jobs-aggregator").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["sourceBoard"], "|", item["title"], "|", item["company"], "|", item["salaryText"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~remote-tech-jobs-aggregator/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "keywords": "ai",
    "source": "all",
    "maxItems": 25
  }'
```

Start an asynchronous run instead:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~remote-tech-jobs-aggregator/runs?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"source": "remoteok", "minSalary": 120000, "maxItems": 10}'
```

## MCP setup (Claude Desktop / Cursor)

Use [`mcp-config.json`](./mcp-config.json) from this folder. It runs the official Apify MCP server locally over stdio and exposes only this Actor:

```json
{
  "mcpServers": {
    "apify-remote-tech-jobs-aggregator": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/remote-tech-jobs-aggregator"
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
3. Restart the client and prompt: *"Run openapp/remote-tech-jobs-aggregator for AI jobs paying at least $100k and summarize the top hiring companies."*

Prefer the hosted server? Use `"url": "https://mcp.apify.com?actors=openapp/remote-tech-jobs-aggregator"` with bearer auth instead of the `command`/`args`/`env` block.

## n8n workflow

Use [`n8n-workflow.json`](./n8n-workflow.json) from this folder:

1. In n8n, open **Import from File** and select `n8n-workflow.json`.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (for example `keywords`, `source`, `minSalary`, `maxItems`) and click **Execute workflow**.
5. The node outputs the dataset items array, ready for Slack, Google Sheets, Airtable, Notion, email, or any other n8n node.

## SEO / use cases

- **B2B recruitment intelligence:** monitor live remote engineering, AI, product, and startup roles across two job boards.
- **Staffing and recruiting lead generation:** build deduplicated lists of hiring companies, titles, locations, and compensation ranges.
- **Talent-market research:** compare remote demand by keyword, salary floor, board, and publication date.
- **Job board and newsletter automation:** feed fresh remote roles into n8n, Slack, Airtable, Notion, or email digests.
- **AI agents and automation:** give Claude Desktop, Cursor, or n8n structured remote job records as JSON, CSV, or Excel without an API key.

## Keywords

Remote tech jobs aggregator, remote job scraper, RemoteOK scraper, We Work Remotely scraper, remote software engineering jobs API, remote AI jobs dataset, remote startup jobs, recruitment intelligence data, job board aggregator, no API key remote jobs, n8n remote jobs workflow, Claude Desktop MCP remote jobs, Cursor MCP Apify, RapidAPI remote jobs, Zyla remote jobs.

## Links

- Apify Store: <https://apify.com/openapp/remote-tech-jobs-aggregator>
- RemoteOK: <https://remoteok.com/>
- We Work Remotely: <https://weworkremotely.com/>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
