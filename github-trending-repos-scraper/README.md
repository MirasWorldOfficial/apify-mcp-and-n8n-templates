# GitHub Trending Repositories Scraper — Apify MCP & n8n Integration Guide

Want public **GitHub Trending repositories** inside your AI agent or automation workflow — **without an API key**? This guide shows how to run **[openapp/github-trending-repos-scraper](https://apify.com/openapp/github-trending-repos-scraper)** on Apify from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

No API key required: the Actor reads public GitHub Trending pages for an optional language and daily, weekly, or monthly period, then returns structured JSON fields:

`repoName`, `owner`, `fullName`, `description`, `language`, `starsTotal`, `starsPeriod`, `forks`, `url`, `builtBy`.

- **Apify Store page:** <https://apify.com/openapp/github-trending-repos-scraper>
- **Actor ID:** `openapp/github-trending-repos-scraper` (API slug: `openapp~github-trending-repos-scraper`)
- **Pricing:** Pay-Per-Event — `repo-extracted` at **$0.002** per pushed repository ($2.00 per 1,000 repositories)

## Input

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `language` | string | — | Optional GitHub Trending language path, e.g. `python`, `typescript`, `c++`, or `jupyter-notebook`. Leave empty for all languages. Case-insensitive; spaces become hyphens. |
| `since` | string | `daily` | Trending period: `daily`, `weekly`, or `monthly`. |
| `minStars` | integer | `0` | Only include repositories with at least this many total stars (`starsTotal`). |
| `maxItems` | integer | `25` | Maximum matching repositories pushed to the dataset (`1`–`1000`). |

### Sample output

```json
{
  "repoName": "GNM",
  "owner": "google",
  "fullName": "google/GNM",
  "description": "An open ecosystem of parametric human models and perception stacks, starting with GNM Head.",
  "language": "Python",
  "starsTotal": 4785,
  "starsPeriod": 1240,
  "forks": 422,
  "url": "https://github.com/google/GNM",
  "builtBy": [
    "gaspardzoss",
    "bednarikjan",
    "mircom-g",
    "alexanderwaldin",
    "winbergs"
  ]
}
```

`description` and `language` are `null` when GitHub does not display them. `builtBy` is an array of public GitHub usernames listed in the Trending "Built by" section and is empty when unavailable.

## Run with Python (Apify SDK)

```bash
pip install apify-client
```

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")

run_input = {
    "language": "python",
    "since": "weekly",
    "minStars": 20000,
    "maxItems": 25,
}

run = client.actor("openapp/github-trending-repos-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["fullName"], "|", item["starsTotal"], "|", item["starsPeriod"], "|", item["language"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~github-trending-repos-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "language": "python",
    "since": "weekly",
    "minStars": 20000,
    "maxItems": 25
  }'
```

Start an asynchronous run instead:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~github-trending-repos-scraper/runs?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"since": "daily", "maxItems": 10}'
```

## MCP setup (Claude Desktop / Cursor)

Use [`mcp-config.json`](./mcp-config.json) from this folder. It runs the official Apify MCP server locally over stdio and exposes only this Actor:

```json
{
  "mcpServers": {
    "apify-github-trending-repos-scraper": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/github-trending-repos-scraper"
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
3. Restart the client and prompt: *"Run openapp/github-trending-repos-scraper for weekly Python trending repositories with at least 20,000 stars and summarize the fastest-growing projects."*

Prefer the hosted server? Use `"url": "https://mcp.apify.com?actors=openapp/github-trending-repos-scraper"` with bearer auth instead of the `command`/`args`/`env` block.

## n8n workflow

Use [`n8n-workflow.json`](./n8n-workflow.json) from this folder:

1. In n8n, open **Import from File** and select `n8n-workflow.json`.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (for example `language`, `since`, `minStars`, `maxItems`) and click **Execute workflow**.
5. The node outputs the dataset items array, ready for Slack, Google Sheets, Airtable, Notion, CRM, email, or any other n8n node.

## SEO / use cases

- **Developer-tool market research:** track trending languages, frameworks, and infrastructure projects daily, weekly, or monthly.
- **Open-source trend monitoring:** compare total stars, period star growth, and forks across languages.
- **Engineering and DevRel intelligence:** discover rising repositories and public maintainers for content or community engagement.
- **Startup and investor scouting:** export trending repositories as JSON, CSV, or Excel for research workflows.
- **AI agents & automation:** give Claude Desktop, Cursor, or n8n structured GitHub Trending data without an API key.

## Keywords

GitHub trending scraper, GitHub trending repositories API, no API key GitHub scraper, trending Python repositories, trending TypeScript repos, GitHub stars and forks dataset, daily weekly monthly GitHub trending, n8n GitHub workflow, Claude Desktop MCP GitHub, Cursor MCP Apify.

## Links

- Apify Store: <https://apify.com/openapp/github-trending-repos-scraper>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
