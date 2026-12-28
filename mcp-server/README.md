# openapp-apify-mcp

MCP server exposing twenty public [Apify Actors](https://apify.com/openapp) as MCP tools:

| MCP tool | Apify Actor |
| --- | --- |
| `search_hn_hiring` | [`openapp/hn-hiring-extractor`](https://apify.com/openapp/hn-hiring-extractor) |
| `search_sam_gov_contracts` | [`openapp/sam-gov-contracts-finder`](https://apify.com/openapp/sam-gov-contracts-finder) |
| `search_yc_companies` | [`openapp/yc-companies-directory`](https://apify.com/openapp/yc-companies-directory) |
| `search_sec_form_d` | [`openapp/sec-edgar-form-d-filings`](https://apify.com/openapp/sec-edgar-form-d-filings) |
| `scrape_shopify_app_reviews` | [`openapp/shopify-app-reviews-parser`](https://apify.com/openapp/shopify-app-reviews-parser) |
| `search_product_hunt_launches` | [`openapp/product-hunt-daily-launches`](https://apify.com/openapp/product-hunt-daily-launches) |
| `search_github_trending` | [`openapp/github-trending-repos-scraper`](https://apify.com/openapp/github-trending-repos-scraper) |
| `search_uspto_trademarks` | [`openapp/uspto-trademark-filings-search`](https://apify.com/openapp/uspto-trademark-filings-search) |
| `search_clinical_trials` | [`openapp/clinical-trials-finder`](https://apify.com/openapp/clinical-trials-finder) |
| `search_federal_register` | [`openapp/federal-register-regulations-tracker`](https://apify.com/openapp/federal-register-regulations-tracker) |
| `scrape_trustpilot_reviews` | [`openapp/trustpilot-business-reviews-scraper`](https://apify.com/openapp/trustpilot-business-reviews-scraper) |
| `search_remote_tech_jobs` | [`openapp/remote-tech-jobs-aggregator`](https://apify.com/openapp/remote-tech-jobs-aggregator) |
| `search_software_alternatives` | [`openapp/alternativeto-software-directory-scraper`](https://apify.com/openapp/alternativeto-software-directory-scraper) |
| `search_indiehackers_products` | [`openapp/indiehackers-products-revenue-scraper`](https://apify.com/openapp/indiehackers-products-revenue-scraper) |
| `search_clutch_agencies` | [`openapp/clutch-b2b-agencies-scraper`](https://apify.com/openapp/clutch-b2b-agencies-scraper) |
| `scrape_app_store_reviews` | [`openapp/appstore-googleplay-reviews-scraper`](https://apify.com/openapp/appstore-googleplay-reviews-scraper) |
| `search_substack_publications` | [`openapp/substack-publications-newsletters-scraper`](https://apify.com/openapp/substack-publications-newsletters-scraper) |
| `search_chrome_extensions` | [`openapp/chrome-web-store-extensions-scraper`](https://apify.com/openapp/chrome-web-store-extensions-scraper) |
| `search_wordpress_plugins` | [`openapp/wordpress-plugins-directory-scraper`](https://apify.com/openapp/wordpress-plugins-directory-scraper) |
| `search_npm_packages` | [`openapp/npm-registry-packages-scraper`](https://apify.com/openapp/npm-registry-packages-scraper) |

## Requirements

- An [Apify API token](https://console.apify.com/settings/integrations) in the `APIFY_TOKEN` environment variable.
- Python 3.10+ (or `uv`/`uvx` for zero-install runs).

## Run with uvx (recommended)

```json
{
  "mcpServers": {
    "openapp-apify-mcp": {
      "command": "uvx",
      "args": ["openapp-apify-mcp"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_API_TOKEN" }
    }
  }
}
```

## Install with pip

```bash
pip install openapp-apify-mcp
openapp-apify-mcp
```

Claude Desktop / Cursor config:

```json
{
  "mcpServers": {
    "openapp-apify-mcp": {
      "command": "openapp-apify-mcp",
      "env": { "APIFY_TOKEN": "YOUR_APIFY_API_TOKEN" }
    }
  }
}
```

## Run with npx

```json
{
  "mcpServers": {
    "openapp-apify-mcp": {
      "command": "npx",
      "args": ["-y", "@mirasworldofficial/apify-mcp"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_API_TOKEN" }
    }
  }
}
```

The npx wrapper launches `uvx openapp-apify-mcp` (falling back to `python -m openapp_apify_mcp`).

## Glama.ai

The server is compatible with [Glama.ai](https://glama.ai/mcp/servers) MCP hosting. Connect the repository `MirasWorldOfficial/apify-mcp-and-n8n-templates` (subdirectory `mcp-server`) or deploy the `uvx openapp-apify-mcp` command with `APIFY_TOKEN` set as a secret environment variable.

## Local development

```bash
cd mcp-server
pip install -e .
APIFY_TOKEN=your_token openapp-apify-mcp
```
