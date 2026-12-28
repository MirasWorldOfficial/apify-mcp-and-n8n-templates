# Npm Registry Packages Scraper - Apify MCP & n8n Integration Guide

Want structured **npm Registry package intelligence** inside your AI agent or automation workflow - **without an API key**? This guide shows how to run **[openapp/npm-registry-packages-scraper](https://apify.com/openapp/npm-registry-packages-scraper)** from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

It returns clean npm package records with package name, version, description, keywords, license, author, maintainers, weekly downloads, repository URL, homepage URL, npm URL, publish date, and quality score.

## Actor links

- **Apify Store page:** <https://apify.com/openapp/npm-registry-packages-scraper>
- **Actor ID:** `openapp/npm-registry-packages-scraper` (API slug: `openapp~npm-registry-packages-scraper`)
- **Pricing:** Pay-Per-Event `package-extracted` at **$0.002 per pushed package record** ($2.00 per 1,000 packages)
- **Default input:** `{"maxItems": 1}` works cleanly for smoke tests using the default `mcp` query.

## Inputs

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `query` | string | `mcp` | Search term across npm packages (e.g. `mcp`, `ai agent`, `scraper`). |
| `minWeeklyDownloads` | integer | `0` | Minimum weekly downloads required (0 disables the filter). |
| `maxItems` | integer | `25` | Maximum matching package records (1-1000). |

## Output fields

`packageName`, `version`, `description`, `keywords`, `license`, `authorName`, `maintainers`, `weeklyDownloads`, `repositoryUrl`, `homepageUrl`, `npmUrl`, `publishedAt`, `qualityScore`.

`weeklyDownloads` is refreshed from the public last-week downloads endpoint. Nullable fields are `null` when the public npm API does not provide a usable value.

## Sample output

```json
{
  "packageName": "lodash",
  "version": "4.18.1",
  "description": "Lodash modular utilities.",
  "keywords": ["modules", "stdlib", "util"],
  "license": "MIT",
  "authorName": "jdalton",
  "maintainers": ["jdalton"],
  "weeklyDownloads": 192984397,
  "repositoryUrl": "git+https://github.com/lodash/lodash.git",
  "homepageUrl": "https://lodash.com/",
  "npmUrl": "https://www.npmjs.com/package/lodash",
  "publishedAt": "2026-04-01T21:01:20.458Z",
  "qualityScore": 2765.1257
}
```

## Run with Python (Apify SDK)

```bash
pip install apify-client
```

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")
run_input = {"query": "mcp", "maxItems": 5}
run = client.actor("openapp/npm-registry-packages-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["packageName"], item["version"], item["weeklyDownloads"])
```

## Run with cURL (Apify REST API)

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~npm-registry-packages-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"query": "mcp", "maxItems": 5}'
```

## MCP setup (Claude Desktop / Cursor)

```json
{
  "mcpServers": {
    "apify-npm-registry-packages-scraper": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "openapp/npm-registry-packages-scraper"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_API_TOKEN" }
    }
  }
}
```

Replace the token and paste into Claude Desktop or Cursor.

## n8n workflow

1. Import `n8n-workflow.json`.
2. Replace the token in the URL.
3. Edit the JSON body.

## Pricing

Pay-Per-Event `package-extracted` at **$0.002 per pushed package record** ($2.00 per 1,000 packages).

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
