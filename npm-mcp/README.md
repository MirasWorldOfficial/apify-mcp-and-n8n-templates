# @mirasworldofficial/apify-mcp

Lightweight `npx` wrapper for the [openapp-apify-mcp](../mcp-server/) Python MCP server. It launches `uvx openapp-apify-mcp` (falling back to `python -m openapp_apify_mcp`) and bridges stdio to your MCP client.

## Usage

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

## Tools

- `search_hn_hiring` → `openapp/hn-hiring-extractor`
- `search_sam_gov_contracts` → `openapp/sam-gov-contracts-finder`
- `search_yc_companies` → `openapp/yc-companies-directory`
- `search_sec_form_d` → `openapp/sec-edgar-form-d-filings`
- `scrape_shopify_app_reviews` → `openapp/shopify-app-reviews-parser`
- `search_product_hunt_launches` → `openapp/product-hunt-daily-launches`
- `search_github_trending` → `openapp/github-trending-repos-scraper`
- `search_uspto_trademarks` → `openapp/uspto-trademark-filings-search`
- `search_clinical_trials` → `openapp/clinical-trials-finder`
- `search_federal_register` → `openapp/federal-register-regulations-tracker`
- `scrape_trustpilot_reviews` → `openapp/trustpilot-business-reviews-scraper`
- `search_remote_tech_jobs` → `openapp/remote-tech-jobs-aggregator`
- `search_software_alternatives` → `openapp/alternativeto-software-directory-scraper`
- `search_indiehackers_products` → `openapp/indiehackers-products-revenue-scraper`
- `search_clutch_agencies` → `openapp/clutch-b2b-agencies-scraper`
- `scrape_app_store_reviews` → `openapp/appstore-googleplay-reviews-scraper`
- `search_substack_publications` → `openapp/substack-publications-newsletters-scraper`
- `search_chrome_extensions` → `openapp/chrome-web-store-extensions-scraper`
- `search_wordpress_plugins` → `openapp/wordpress-plugins-directory-scraper`
- `search_npm_packages` → `openapp/npm-registry-packages-scraper`

## Requirements

- Node.js 18+
- `uv`/`uvx` or Python 3.10+ with `pip install openapp-apify-mcp`
- `APIFY_TOKEN` environment variable
