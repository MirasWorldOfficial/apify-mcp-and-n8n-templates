# AlternativeTo Software Directory Scraper - Apify MCP & n8n Integration Guide

Want public **AlternativeTo software profiles and alternatives** inside your AI agent or automation workflow - **without an API key**? This guide shows how to run **[openapp/alternativeto-software-directory-scraper](https://apify.com/openapp/alternativeto-software-directory-scraper)** from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

It returns the queried software profile plus its public alternatives with taglines, descriptions, license models, platforms, categories, user likes, and official websites - ideal for SaaS competitive intelligence, market mapping, and product research.

## Actor links

- **Apify Store page:** <https://apify.com/openapp/alternativeto-software-directory-scraper>
- **Actor ID:** `openapp/alternativeto-software-directory-scraper` (API slug: `openapp~alternativeto-software-directory-scraper`)
- **Pricing:** Pay-Per-Event `software-extracted` at **$0.002 per pushed software record** ($2.00 per 1,000 records)
- **Default input:** `{"appSlug": "notion", "maxItems": 25}` - runs cleanly with `{"maxItems": 1}` for smoke tests

## Inputs

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `appSlug` | string | `notion` | AlternativeTo software slug or software URL (e.g. `notion`, `slack`). |
| `platform` | string | - | Optional platform filter such as `web`, `mac`, `windows`, `linux`, `android`, or `ios`. |
| `licenseFilter` | string | - | Optional filter: `free` (free or freemium), `open-source`, or `commercial` (proprietary/paid). |
| `maxItems` | integer | `25` | Maximum matching software records (`1`-`1000`). A run returns at most the queried profile plus the 12-entry alternatives listing. |

## Output fields

`appSlug`, `appName`, `tagline`, `description`, `licenseModel`, `platforms`, `categories`, `likesCount`, `officialWebsite`, `alternativeToUrl`, `isAlternativeTo`.

`isAlternativeTo` is `false` for the queried profile and `true` for each public alternative. `officialWebsite` can be `null` when AlternativeTo does not expose an official link.

## Sample output

```json
{
  "appSlug": "notion",
  "appName": "Notion",
  "tagline": "Streamline teamwork with real-time collaboration, drag-and-drop content organization, and visual simplicity across notes, tasks, wikis, and databases.",
  "description": "Notion is a collaboration and organization tool for teams. It allows simultaneous content access and contribution in a structured environment, with drag and drop functionality for diverse content types. It is suitable for managing both team projects and individual work, with features such as idea capturing, feedback solicitation, and AI-assisted editing and drafting. It offers over 100 content types, collaborative tools and customizable workflows. The built-in assistant, Notion AI, simplifies the search process, integrating with other apps to find what you need. It also offers dedicated spaces for each team and project. Additionally, Notion provides templates for various purposes like company wikis, project roadmaps, meeting notes, and calendars. Its range of tools includes a document builder, a wiki, a project manager, a calendar, goal trackers, a website builder, and over 30,000 templates.",
  "licenseModel": "Proprietary (Freemium)",
  "platforms": ["Windows", "Mac", "Online", "Software as a Service (SaaS)", "Android", "iPhone", "iPad", "Android Tablet"],
  "categories": ["Office & Productivity", "Social & Communications", "Development", "Education & Reference", "AI Tools & Services", "Security & Privacy"],
  "likesCount": 721,
  "officialWebsite": "https://www.notion.com",
  "alternativeToUrl": "https://alternativeto.net/software/notion/about/",
  "isAlternativeTo": false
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
    "appSlug": "notion",
    "platform": "web",
    "licenseFilter": "free",
    "maxItems": 25,
}

run = client.actor("openapp/alternativeto-software-directory-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["appName"], "|", item["licenseModel"], "|", item["likesCount"], "|", item["isAlternativeTo"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~alternativeto-software-directory-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "appSlug": "notion",
    "maxItems": 25
  }'
```

Start an asynchronous run instead:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~alternativeto-software-directory-scraper/runs?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"appSlug": "slack", "platform": "mac", "licenseFilter": "commercial", "maxItems": 10}'
```

## MCP setup (Claude Desktop / Cursor)

Use the official Apify MCP server locally over stdio and expose only this Actor:

```json
{
  "mcpServers": {
    "apify-alternativeto-software-directory-scraper": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/alternativeto-software-directory-scraper"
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
3. Restart the client and prompt: *"Run openapp/alternativeto-software-directory-scraper for Notion web alternatives and summarize the top commercial competitors."*

Prefer the hosted server? Use `"url": "https://mcp.apify.com?actors=openapp/alternativeto-software-directory-scraper"` with bearer auth instead of the `command`/`args`/`env` block.

## n8n workflow

1. In n8n, open **Import from File** and select `n8n-workflow.json` from this folder.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (`appSlug`, `platform`, `licenseFilter`, `maxItems`) and click **Execute workflow**.
5. The node outputs the dataset items array, ready for Slack, Google Sheets, Airtable, Notion, email, or any other n8n node.

## Pricing

This Actor uses Apify Pay-Per-Event billing: **`software-extracted` at $0.002 per pushed software record**. You are only charged for matching records written to the dataset.

## Keywords

AlternativeTo scraper, AlternativeTo API alternative, AlternativeTo software directory, software alternatives scraper, SaaS competitor intelligence, software listing extractor, license model dataset, platforms categories dataset, official website URLs, no API key software data, n8n AlternativeTo workflow, Claude Desktop MCP software, Cursor MCP Apify.

## Links

- Apify Store: <https://apify.com/openapp/alternativeto-software-directory-scraper>
- AlternativeTo: <https://alternativeto.net/>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This template only calls a publicly available Apify Actor that collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
