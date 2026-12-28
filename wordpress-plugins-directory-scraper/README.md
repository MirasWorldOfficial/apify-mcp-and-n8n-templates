# WordPress Plugins Directory Scraper - Apify MCP & n8n Integration Guide

Want structured **WordPress.org plugin intelligence** inside your AI agent or automation workflow - **without an API key**? This guide shows how to run **[openapp/wordpress-plugins-directory-scraper](https://apify.com/openapp/wordpress-plugins-directory-scraper)** from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

It returns clean plugin records with slug, name, version, author, author profile, star rating, ratings count, active installs, downloads, last updated, tested WordPress version, required PHP version, short description, tags, homepage URL, and canonical plugin URL.

## Actor links

- **Apify Store page:** <https://apify.com/openapp/wordpress-plugins-directory-scraper>
- **Actor ID:** `openapp/wordpress-plugins-directory-scraper` (API slug: `openapp~wordpress-plugins-directory-scraper`)
- **Pricing:** Pay-Per-Event `plugin-extracted` at **$0.002 per pushed plugin record** ($2.00 per 1,000 plugins)
- **Default input:** `{"maxItems": 1}` works cleanly for smoke tests using the default `popular` browse mode.

## Inputs

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `search` | string | `""` | Optional keyword search (e.g. `seo`, `woocommerce`). |
| `tag` | string | `""` | Optional WordPress.org tag slug (e.g. `ai`, `woocommerce`). |
| `browse` | string enum | `popular` | `popular`, `updated`, `new`, or `top-rated`; used when `search` and `tag` are empty. |
| `minActiveInstalls` | integer | `0` | Minimum active installs required (0 disables the filter). |
| `maxItems` | integer | `25` | Maximum matching plugin records (1-1000). |

## Output fields

`slug`, `name`, `version`, `author`, `authorProfile`, `starRating`, `numRatings`, `activeInstalls`, `downloaded`, `lastUpdated`, `testedWpVersion`, `requiresPhp`, `shortDescription`, `tags`, `homepageUrl`, `pluginUrl`.

`starRating` is normalized to a 0-5 scale, `lastUpdated` is ISO 8601 UTC, and `tags` contains unique display labels. `authorProfile`, `homepageUrl`, `lastUpdated`, `testedWpVersion`, and `requiresPhp` are `null` when the public API does not provide a usable value.

## Sample output

```json
{
  "slug": "elementor",
  "name": "Elementor Agent Ready Website Builder",
  "version": "4.4.4",
  "author": "Elementor",
  "authorProfile": "https://profiles.wordpress.org/elemntor/",
  "starRating": 4.5,
  "numRatings": 7345,
  "activeInstalls": 10000000,
  "downloaded": 936790894,
  "lastUpdated": "2026-12-21T13:56:00Z",
  "testedWpVersion": "7.2",
  "requiresPhp": "7.4",
  "shortDescription": "Build WordPress sites visually or with AI. Atomic Editor, design systems, MCP for Claude, Codex and Cursor, and Agent Ready tools.",
  "tags": ["AI", "editor", "mcp", "page builder", "website builder"],
  "homepageUrl": "https://elementor.com/?utm_source=wp-plugins&utm_campaign=plugin-uri&utm_medium=wp-dash",
  "pluginUrl": "https://wordpress.org/plugins/elementor/"
}
```

## Run with Python (Apify SDK)

```bash
pip install apify-client
```

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_API_TOKEN")

run_input = {"search": "seo", "minActiveInstalls": 1000, "maxItems": 5}
run = client.actor("openapp/wordpress-plugins-directory-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["slug"], item["name"], item["starRating"])
```

## Run with cURL (Apify REST API)

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~wordpress-plugins-directory-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"search": "seo", "maxItems": 5}'
```

## MCP setup (Claude Desktop / Cursor)

```json
{
  "mcpServers": {
    "apify-wordpress-plugins-directory-scraper": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/wordpress-plugins-directory-scraper"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

Replace `YOUR_APIFY_API_TOKEN`, paste into `claude_desktop_config.json` or `.cursor/mcp.json`, and restart the client.

## n8n workflow

1. Import `n8n-workflow.json`.
2. Replace `YOUR_APIFY_API_TOKEN` with your Apify token.
3. Edit the JSON body in the HTTP Request node.

## Pricing

Pay-Per-Event `plugin-extracted` at **$0.002 per pushed plugin record** ($2.00 per 1,000 plugins).

## Links

- Apify Store: <https://apify.com/openapp/wordpress-plugins-directory-scraper>
- WordPress.org Plugins Directory: <https://wordpress.org/plugins/>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This Actor only collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
