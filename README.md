# Apify MCP & n8n Templates

Ready-to-paste **MCP (Claude Desktop / Cursor)** configs and **n8n workflow templates** for public [Apify Store](https://apify.com/store) Actors published by [openapp](https://apify.com/openapp).

Each folder contains:

- `README.md` — an SEO-friendly integration guide with Python and cURL examples
- `mcp-config.json` — a paste-ready MCP server configuration for Claude Desktop / Cursor
- `n8n-workflow.json` — an importable n8n workflow template that runs the Actor

## Public Actors index

<!-- ACTOR_TABLE_START -->
| Actor | Apify Store | What it does | Template folder |
| --- | --- | --- | --- |
| **Hacker News Who Is Hiring Extractor** | [Apify Store](https://apify.com/openapp/hn-hiring-extractor) | Turns the latest monthly "Ask HN: Who is hiring?" thread into a filterable dataset of structured job listings. | [`hn-hiring-extractor/`](./hn-hiring-extractor/) |
| **SAM.gov Federal Contract Opportunities Finder** | [Apify Store](https://apify.com/openapp/sam-gov-contracts-finder) | Searches active U.S. federal contract opportunities on SAM.gov with no API key required and returns structured solicitation data. | [`sam-gov-contracts-finder/`](./sam-gov-contracts-finder/) |
| **Y Combinator Companies Directory Scraper** | [Apify Store](https://apify.com/openapp/yc-companies-directory) | Extracts public YC startup profiles with batch, industry, team size, hiring status, tags, and website links, with no API key required. | [`yc-companies-directory/`](./yc-companies-directory/) |
| **SEC EDGAR Form D Startup Funding Filings Scraper** | [Apify Store](https://apify.com/openapp/sec-edgar-form-d-filings) | Extracts recent public SEC EDGAR Form D private offering filings with issuer, industry, offering amounts, first-sale status, and filing links, with no API key required. | [`sec-edgar-form-d-filings/`](./sec-edgar-form-d-filings/) |
| **Shopify App Store Reviews Scraper** | [Apify Store](https://apify.com/openapp/shopify-app-reviews-parser) | Extracts public Shopify App Store reviews with ratings, reviewer countries, review text, dates, time using app, and developer replies, with no API key required. | [`shopify-app-reviews-parser/`](./shopify-app-reviews-parser/) |
| **Product Hunt Daily Launches Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Extracts public Product Hunt daily launches with product name, tagline, description, upvotes, comments, topics, launch date, website URL, and makers, with no API key required. | [`product-hunt-daily-launches/`](./product-hunt-daily-launches/) |
| **GitHub Trending Repositories Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Extracts public GitHub Trending repositories for any language and daily, weekly, or monthly period with owner, stars, forks, language, description, and builders, with no API key required. | [`github-trending-repos-scraper/`](./github-trending-repos-scraper/) |
| **USPTO Trademark Filings Search Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Searches public USPTO trademark applications and registrations by keyword, owner, or status with serial numbers, mark text, dates, classes, goods and services, and TSDR links, with no API key required. | [`uspto-trademark-filings-search/`](./uspto-trademark-filings-search/) |
| **ClinicalTrials.gov Clinical Trials Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Searches public ClinicalTrials.gov studies by condition, intervention, status, or sponsor with NCT IDs, phases, sponsors, sites, and dates, with no API key required. | [`clinical-trials-finder/`](./clinical-trials-finder/) |
| **Federal Register Regulations Tracker Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Searches public Federal Register rules, proposed rules, executive orders, and agency notices by keyword, agency, type, and date with document numbers, abstracts, agencies, dates, citations, and links, with no API key required. | [`federal-register-regulations-tracker/`](./federal-register-regulations-tracker/) |
| **Trustpilot Business Reviews Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Extracts public Trustpilot company review pages by domain with trust score, review count, ratings, reviewer country, verified status, company replies, and dates, with no API key required. | [`trustpilot-business-reviews-scraper/`](./trustpilot-business-reviews-scraper/) |
| **Remote Tech Jobs Aggregator Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Aggregates live remote software, AI, product, and startup jobs from RemoteOK and We Work Remotely with job titles, companies, tags, locations, salaries, dates, and apply URLs, with no API key required. | [`remote-tech-jobs-aggregator/`](./remote-tech-jobs-aggregator/) |
| **AlternativeTo Software Directory Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Extracts public AlternativeTo software profiles and alternatives with taglines, descriptions, license models, platforms, categories, likes, and official websites, with no API key required. | [`alternativeto-software-directory-scraper/`](./alternativeto-software-directory-scraper/) |
| **Indie Hackers Products Revenue Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Extracts public Indie Hackers product profiles with monthly revenue, tags, founders, and websites over fast `curl_cffi` HTTP; filters optional `keywords`, `minRevenue`, `verifiedOnly`, and `maxItems` (default 25, max 1000); returns 11‑field normalized records and charges one Pay-Per-Event `product-extracted` event per pushed record (`$2.00 per 1 000`). Gateway route `POST /v1/bootstrapped-products`; sibling MCP tool `search_indiehackers_products`; pure-HTTP Dockerfile on `apify/actor-python:3.12`; zero-config Watchdog `{"maxItems":1}` → 1 pushed; self-audit passed. | [indiehackers-products-revenue-scraper/](./indiehackers-products-revenue-scraper/) |
| **Clutch B2B Agencies Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Extracts structured B2B agency and service-provider directory listings from Clutch with ratings, hourly rates, project sizes, employee counts, locations, service focus percentages, and websites over fast `curl_cffi` HTTP; filters `categoryPath`, `locationFilter`, `minRating`, and `maxItems`; returns 12‑field normalized records and charges one Pay-Per-Event `agency-extracted` event per pushed record (`$2.00 per 1 000`). Gateway route `POST /v1/b2b-agencies`; sibling MCP tool `search_clutch_agencies`; pure-HTTP Dockerfile on `apify/actor-python:3.12`; zero-config Watchdog `{"maxItems":1}` → 1 pushed; self-audit passed. | [clutch-b2b-agencies-scraper/](./clutch-b2b-agencies-scraper/) |
| **App Store & Google Play Reviews Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Extracts Apple App Store and Google Play reviews with ratings, titles, review text, authors, app versions, dates, and app links over fast `curl_cffi` HTTP; filters `store`, `appId`, `country`, `minRating`, `maxItems`; returns 11-field normalized records and charges one Pay-Per-Event `review-extracted` event per pushed record (`$2.00 per 1,000`). Gateway route `POST /v1/app-store-reviews`; sibling MCP tool `scrape_app_store_reviews`; pure-HTTP Dockerfile on `apify/actor-python:3.12`; zero-config Watchdog `{"maxItems":1}` -> 1 pushed; self-audit passed. | [appstore-googleplay-reviews-scraper/](./appstore-googleplay-reviews-scraper/) |
| **Substack Publications & Newsletters Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Extracts public Substack newsletters and publications with author, description, category, subscriber badge, custom domain, URLs, and up to three recent posts over fast `curl_cffi` HTTP; filters `keywords`, `category`, `maxItems`; returns 11-field normalized records and charges one Pay-Per-Event `publication-extracted` event per pushed record (`$2.00 per 1,000`). Gateway route `POST /v1/substack-publications`; sibling MCP tool `search_substack_publications`; pure-HTTP Dockerfile on `apify/actor-python:3.12`; zero-config Watchdog `{"maxItems":1}` -> 1 pushed; self-audit passed. | [substack-publications-newsletters-scraper/](./substack-publications-newsletters-scraper/) |
| **Chrome Web Store Extensions Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Extracts public Chrome Web Store extensions with summary, category, rating, ratings count, users count, manifest version, update date, developer name/website, and store URL over fast `curl_cffi` HTTP; filters `query` (keyword or category URL/path), `minRating`, `maxItems`; returns 12-field normalized records and charges one Pay-Per-Event `extension-extracted` event per pushed record (`$2.00 per 1,000`). Gateway route `POST /v1/chrome-extensions`; sibling MCP tool `search_chrome_extensions`; pure-HTTP Dockerfile on `apify/actor-python:3.12`; zero-config Watchdog `{"maxItems":1}` -> 1 pushed; self-audit passed. | [chrome-web-store-extensions-scraper/](./chrome-web-store-extensions-scraper/) |
| **WordPress Plugins Directory Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Extracts public WordPress.org plugin directory listings with version, author, rating, active installs, downloads, update date, WP/PHP compatibility, tags, homepage, and plugin URL over fast `curl_cffi` HTTP; filters `search`, `tag`, `browse` (popular, updated, new, top-rated), `minActiveInstalls`, and `maxItems`; returns 16-field normalized records and charges one Pay-Per-Event `plugin-extracted` event per pushed record (`$2.00 per 1,000`). Gateway route `POST /v1/wordpress-plugins`; sibling MCP tool `search_wordpress_plugins`; pure-HTTP Dockerfile on `apify/actor-python:3.12`; zero-config Watchdog `{"maxItems":1}` -> 1 pushed; self-audit passed. | [wordpress-plugins-directory-scraper/](./wordpress-plugins-directory-scraper/) |
| **Npm Registry Packages Scraper** | Coming Soon on Apify (Live Now on RapidAPI & Zyla) | Extracts public npm Registry package intelligence with version, description, keywords, license, author, maintainers, weekly downloads, repository, homepage, npm URL, publish date, and quality score over fast `curl_cffi` HTTP; filters `query`, `minWeeklyDownloads`, and `maxItems`; returns 13-field normalized records and charges one Pay-Per-Event `package-extracted` event per pushed record (`$2.00 per 1,000`). Gateway route `POST /v1/npm-packages`; sibling MCP tool `search_npm_packages`; pure-HTTP Dockerfile on `apify/actor-python:3.12`; zero-config Watchdog `{"maxItems":1}` -> 1 pushed; self-audit passed. | [npm-registry-packages-scraper/](./npm-registry-packages-scraper/) |
<!-- ACTOR_TABLE_END -->

## Quick start

### 20-in-1 MCP server (`openapp-apify-mcp`)

One MCP server exposing all twenty Actors as tools (`search_hn_hiring`, `search_sam_gov_contracts`, `search_yc_companies`, `search_sec_form_d`, `scrape_shopify_app_reviews`, `search_product_hunt_launches`, `search_github_trending`, `search_uspto_trademarks`, `search_clinical_trials`, `search_federal_register`, `scrape_trustpilot_reviews`, `search_remote_tech_jobs`, `search_software_alternatives`, `search_indiehackers_products`, `search_clutch_agencies`, `scrape_app_store_reviews`, `search_substack_publications`, `search_chrome_extensions`, `search_wordpress_plugins`, `search_npm_packages`). All tools run the live `openapp/<slug>` Actors with your `APIFY_TOKEN`.

**Run with `uvx` (zero install):**

```bash
export APIFY_TOKEN=YOUR_APIFY_API_TOKEN
uvx openapp-apify-mcp
```

Claude Desktop / Cursor config:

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

**Install with `pip`:**

```bash
pip install openapp-apify-mcp
openapp-apify-mcp
```

**Run with `npx`:**

```bash
npx -y @mirasworldofficial/apify-mcp
```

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

The npx wrapper launches `uvx openapp-apify-mcp` and falls back to `python -m openapp_apify_mcp`.

**Glama.ai:** connect the repository `MirasWorldOfficial/apify-mcp-and-n8n-templates` (subdirectory `mcp-server`) or register the `uvx openapp-apify-mcp` command with `APIFY_TOKEN` set as a secret environment variable.

**n8n:** use any Actor's `n8n-workflow.json` template below, or add the MCP server as an AI Agent tool in n8n. The `mcp-server/` folder also contains the publishable Python package (`pyproject.toml`) and `npm-mcp/` contains the `@mirasworldofficial/apify-mcp` wrapper. Version bumps auto-publish via `.github/workflows/publish-packages.yml`.

### MCP (Claude Desktop / Cursor)

1. Create an [Apify API token](https://console.apify.com/settings/integrations).
2. Copy the matching `mcp-config.json` into your client's MCP configuration.
3. Replace `YOUR_APIFY_API_TOKEN` with your token and restart the client.

Local stdio uses the official [`@apify/actors-mcp-server`](https://www.npmjs.com/package/@apify/actors-mcp-server) (Node.js 22+). Hosted remote MCP is also available at `https://mcp.apify.com`.

### n8n

1. Open your n8n workflow canvas.
2. Choose **Import from File** and select the Actor's `n8n-workflow.json`.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request node URL with your Apify API token.
4. Adjust the input JSON in the HTTP Request node and execute the workflow.

## Disclaimer

> **Disclaimer:** These templates only call publicly available Apify Actors that collect publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
