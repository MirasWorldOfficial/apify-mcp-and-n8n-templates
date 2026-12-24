# Indie Hackers Products Revenue Scraper - Apify MCP & n8n Integration Guide

Want public **Indie Hackers product profiles and monthly revenue data** inside your AI agent or automation workflow - **without an API key**? This guide shows how to run **[openapp/indiehackers-products-revenue-scraper](https://apify.com/openapp/indiehackers-products-revenue-scraper)** from **Claude Desktop, Cursor (MCP)**, **n8n**, **Python**, or **cURL**.

It returns 11-field product records (`productId`, `slug`, `productName`, `tagline`, `description`, `monthlyRevenue`, `revenueVerified`, `tags`, `founderHandles`, `websiteUrl`, `indieHackersUrl`) - ideal for SaaS competitive intelligence, bootstrapped-product research, and revenue analysis.

## Actor links

- **Apify Store page:** <https://apify.com/openapp/indiehackers-products-revenue-scraper>
- **Actor ID:** `openapp/indiehackers-products-revenue-scraper` (API slug: `openapp~indiehackers-products-revenue-scraper`)
- **Pricing:** Pay-Per-Event `product-extracted` at **$0.002 per pushed product record** ($2.00 per 1,000 records)
- **Default input:** `{"keywords": "", "minRevenue": 0, "verifiedOnly": false, "maxItems": 25}` - runs cleanly with `{"maxItems": 1}` for smoke tests

## Inputs

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `keywords` | string | "" | Optional keywords matched against product name, tagline, description, tags, and founders (e.g. `ai`, `saas`). All tokens must match. Short tokens use word-boundary matching. |
| `minRevenue` | integer | `0` | Minimum self-reported monthly revenue in US dollars. Set to `0` to include all revenue levels. |
| `verifiedOnly` | boolean | `false` | When enabled, only return products whose revenue is marked as Stripe-verified by Indie Hackers. |
| `maxItems` | integer | `25` | Maximum matching product records (`1`-`1000`). |

## Output fields

`productId`, `slug`, `productName`, `tagline`, `description`, `monthlyRevenue`, `revenueVerified`, `tags`, `founderHandles`, `websiteUrl`, `indieHackersUrl`.

`websiteUrl` can be `null` when Indie Hackers does not expose an official link. `revenueVerified` is `true` when Stripe-verified MRR is shown. `tags` are profile category/function tags (e.g. `Blogging & CMS`, `Email, SMS, & messaging campaigns`). `founderHandles` are public Indie Hackers usernames for listed founders.

## Sample output

```json
{
  "productId": "ghost",
  "slug": "ghost",
  "productName": "Ghost",
  "tagline": "Indie subscription platform for creators",
  "description": "Indie subscription platform for creators",
  "monthlyRevenue": 848000,
  "revenueVerified": true,
  "tags": [
    "Blogging & CMS",
    "Email, SMS, & messaging campaigns",
    "Fan memberships, tips, & crowdfunding"
  ],
  "founderHandles": [
    "johnonolan"
  ],
  "websiteUrl": "https://ghost.org/",
  "indieHackersUrl": "https://www.indiehackers.com/product/ghost"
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
    "keywords": "ai",
    "minRevenue": 0,
    "verifiedOnly": false,
    "maxItems": 5,
}

run = client.actor("openapp/indiehackers-products-revenue-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["productName"], "|", item["monthlyRevenue"], "|", item["revenueVerified"], "|", item["indieHackersUrl"])
```

## Run with cURL (Apify REST API)

Run synchronously and receive dataset items directly:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~indiehackers-products-revenue-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "keywords": "ai",
    "maxItems": 5
  }'
```

Start an asynchronous run instead:

```bash
curl -X POST "https://api.apify.com/v2/acts/openapp~indiehackers-products-revenue-scraper/runs?token=YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords": "saas", "minRevenue": 10000, "verifiedOnly": true, "maxItems": 10}'
```

## REST Gateway (AutoApify)

The Actor is also exposed via **AutoApify Unified API Gateway** at `POST /v1/bootstrapped-products` with the same input fields:

```bash
curl -X POST "https://your-gateway/v1/bootstrapped-products" \
  -H "Content-Type: application/json" \
  -H "X-Gateway-Key: YOUR_GATEWAY_API_KEY" \
  -d '{"keywords": "ai", "maxItems": 5}'
```

## MCP setup (Claude Desktop / Cursor)

Use the official Apify MCP server locally over stdio and expose only this Actor:

```json
{
  "mcpServers": {
    "apify-indiehackers-products-revenue-scraper": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "openapp/indiehackers-products-revenue-scraper"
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
3. Restart the client and prompt: *"Run openapp/indiehackers-products-revenue-scraper for AI SaaS products and summarize verified monthly revenue by founder."*

Prefer the hosted server? Use `"url": "https://mcp.apify.com?actors=openapp/indiehackers-products-revenue-scraper"` with bearer auth instead of the `command`/`args`/`env` block.

## n8n workflow

1. In n8n, open **Import from File** and select `n8n-workflow.json` from this folder.
2. The workflow has a **Manual Trigger** and an **HTTP Request** node calling Apify's `run-sync-get-dataset-items` endpoint.
3. Replace `YOUR_APIFY_API_TOKEN` in the HTTP Request URL with your Apify token.
4. Edit the JSON body in the HTTP Request node (`keywords`, `minRevenue`, `verifiedOnly`, `maxItems`) and click **Execute workflow**.
5. The node outputs the dataset items array, ready for Slack, Google Sheets, Airtable, Notion, email, or any other n8n node.

## Pricing

This Actor uses Apify Pay-Per-Event billing: **`product-extracted` at $0.002 per pushed product record**. You are only charged for matching records written to the dataset.

## Keywords

Indie Hackers scraper, Indie Hackers API alternative, Indie Hackers products revenue scraper, bootstrapped SaaS scraper, monthly revenue dataset, verified MRR dataset, product research scraper, no API key Indie Hackers data, n8n Indie Hackers workflow, Claude Desktop MCP Indie Hackers, Cursor MCP Apify.

## Links

- Apify Store: <https://apify.com/openapp/indiehackers-products-revenue-scraper>
- Indie Hackers: <https://www.indiehackers.com/>
- Apify API token: <https://console.apify.com/settings/integrations>
- Apify MCP server: <https://docs.apify.com/platform/integrations/mcp>
- Apify n8n integration: <https://docs.apify.com/platform/integrations/n8n>

> **Disclaimer:** This template only calls a publicly available Apify Actor that collects publicly available data. Users are solely responsible for complying with the target website's Terms of Service and applicable data privacy laws.
