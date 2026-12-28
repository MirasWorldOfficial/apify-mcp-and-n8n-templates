"""openapp-apify-mcp MCP server.

Exposes twenty MCP tools that run our live public Apify Actors in the
``openapp`` namespace using the caller's ``APIFY_TOKEN`` environment variable.
"""

from __future__ import annotations

import os
from typing import Any

from apify_client import ApifyClient

try:
    from mcp.server.fastmcp import FastMCP
except ImportError:  # mcp>=2 renamed FastMCP to MCPServer
    from mcp.server.mcpserver import MCPServer as FastMCP

ACTOR_SLUGS: dict[str, str] = {
    "hn_hiring": "hn-hiring-extractor",
    "sam_gov_contracts": "sam-gov-contracts-finder",
    "yc_companies": "yc-companies-directory",
    "sec_form_d": "sec-edgar-form-d-filings",
    "shopify_app_reviews": "shopify-app-reviews-parser",
    "product_hunt_daily_launches": "product-hunt-daily-launches",
    "github_trending": "github-trending-repos-scraper",
    "uspto_trademarks": "uspto-trademark-filings-search",
    "clinical_trials": "clinical-trials-finder",
    "federal_register": "federal-register-regulations-tracker",
    "trustpilot_reviews": "trustpilot-business-reviews-scraper",
    "remote_tech_jobs": "remote-tech-jobs-aggregator",
    "software_alternatives": "alternativeto-software-directory-scraper",
    "indiehackers_products": "indiehackers-products-revenue-scraper",
    "clutch_b2b_agencies": "clutch-b2b-agencies-scraper",
    "app_store_reviews": "appstore-googleplay-reviews-scraper",
    "substack_publications": "substack-publications-newsletters-scraper",
    "chrome_extensions": "chrome-web-store-extensions-scraper",
    "wordpress_plugins": "wordpress-plugins-directory-scraper",
    "npm_packages": "npm-registry-packages-scraper",
}

mcp = FastMCP(
    "openapp-apify-mcp",
    instructions=(
        "Search public data using the openapp Apify Actors: Hacker News Who Is "
        "Hiring listings, SAM.gov federal contract opportunities, Y Combinator "
        "companies, SEC EDGAR Form D filings, Shopify App Store reviews, "
        "Product Hunt daily launches, GitHub trending repositories, USPTO "
        "trademark filings, ClinicalTrials.gov clinical trials, Federal "
        "Register regulatory documents, Trustpilot business reviews, remote "
        "tech job listings from RemoteOK and We Work Remotely, AlternativeTo "
        "software profiles and alternatives, Clutch B2B agency listings, Indie "
        "Hackers product revenue profiles, Apple App Store / Google Play app "
        "reviews, Substack publications and newsletters, Chrome Web Store "
        "extensions, WordPress.org plugin directory listings, and npm "
        "Registry package listings. "
        "Requires the APIFY_TOKEN environment variable."
    ),
)


def _api_token() -> str:
    token = (os.environ.get("APIFY_TOKEN") or "").strip()
    if not token:
        raise RuntimeError(
            "APIFY_TOKEN environment variable is required to call openapp Actors."
        )
    return token


def _run_actor(slug: str, run_input: dict[str, Any], timeout: float = 300.0) -> list[dict[str, Any]]:
    """Run an Actor synchronously and return its dataset items."""
    client = ApifyClient(_api_token())
    actor = client.actor(f"openapp/{slug}")
    run = actor.call(run_input=run_input, timeout_secs=int(timeout))
    dataset_id: str | None = None
    if isinstance(run, dict):
        dataset_id = run.get("defaultDatasetId")
    else:
        dataset_id = getattr(run, "default_dataset_id", None) or getattr(
            run, "defaultDatasetId", None
        )
    if not dataset_id:
        raise RuntimeError(f"Actor openapp/{slug} finished without a dataset id.")
    result = client.dataset(dataset_id).list_items()
    items = result.items if hasattr(result, "items") else result.get("items", [])
    return list(items or [])


def _response(actor_key: str, items: list[dict[str, Any]]) -> dict[str, Any]:
    slug = ACTOR_SLUGS[actor_key]
    return {"actor": f"openapp/{slug}", "count": len(items), "items": items}


@mcp.tool()
def search_hn_hiring(
    keywords: list[str] | None = None,
    remote_only: bool = False,
    min_salary: int = 0,
    max_items: int = 25,
) -> dict[str, Any]:
    """Extract structured job listings from the latest Hacker News 'Ask HN: Who is hiring?' thread.

    Args:
        keywords: Optional keywords matched against comment text (case-insensitive).
        remote_only: Keep only listings detected as remote.
        min_salary: Minimum parsed annual salary in USD (0 disables the filter).
        max_items: Maximum listings to return (1-1000).
    """
    run_input = {
        "keywords": list(keywords or []),
        "remoteOnly": bool(remote_only),
        "minSalary": max(0, int(min_salary)),
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    return _response("hn_hiring", _run_actor(ACTOR_SLUGS["hn_hiring"], run_input))


@mcp.tool()
def search_sam_gov_contracts(
    keywords: str = "",
    naics_code: str = "",
    set_aside: str = "",
    state: str = "",
    notice_type: str = "",
    max_items: int = 25,
) -> dict[str, Any]:
    """Search active U.S. federal contract opportunities on SAM.gov (no API key required).

    Args:
        keywords: Full-text search terms for opportunity notices.
        naics_code: NAICS code or prefix filter (e.g. "541511").
        set_aside: Set-aside code or label (e.g. "SBA", "SDVOSBC", "WOSB").
        state: Place-of-performance state code or name (e.g. "VA").
        notice_type: Notice type name or code (e.g. "Solicitation").
        max_items: Maximum opportunities to return (1-1000).
    """
    run_input = {
        "keywords": keywords.strip(),
        "naicsCode": naics_code.strip(),
        "setAside": set_aside.strip(),
        "state": state.strip(),
        "noticeType": notice_type.strip(),
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    return _response("sam_gov_contracts", _run_actor(ACTOR_SLUGS["sam_gov_contracts"], run_input))


@mcp.tool()
def search_yc_companies(
    keywords: str = "",
    batch: str = "",
    industry: str = "",
    is_hiring: bool = False,
    max_items: int = 25,
) -> dict[str, Any]:
    """Search the public Y Combinator company directory for startup profiles.

    Args:
        keywords: Full-text terms matched against names, one-liners, and descriptions.
        batch: YC batch code or name (e.g. "W25", "Winter 2025").
        industry: YC industry or subindustry label (e.g. "Fintech", "AI").
        is_hiring: Keep only companies marked as currently hiring.
        max_items: Maximum companies to return (1-1000).
    """
    run_input = {
        "keywords": keywords.strip(),
        "batch": batch.strip(),
        "industry": industry.strip(),
        "isHiring": bool(is_hiring),
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    return _response("yc_companies", _run_actor(ACTOR_SLUGS["yc_companies"], run_input))


@mcp.tool()
def search_sec_form_d(
    keywords: str = "",
    industry_group: str = "",
    state: str = "",
    days_back: int = 7,
    max_items: int = 25,
) -> dict[str, Any]:
    """Extract recent SEC EDGAR Form D private offering filings (no API key required).

    Args:
        keywords: Full-text search terms matched against Form D filings.
        industry_group: Form D industry group label (e.g. "Other Technology").
        state: State/jurisdiction of incorporation code or name (e.g. "DE").
        days_back: Number of calendar days back from today (1-365).
        max_items: Maximum filings to return (1-1000).
    """
    run_input = {
        "keywords": keywords.strip(),
        "industryGroup": industry_group.strip(),
        "state": state.strip(),
        "daysBack": min(max(int(days_back), 1), 365),
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    return _response("sec_form_d", _run_actor(ACTOR_SLUGS["sec_form_d"], run_input))


@mcp.tool()
def scrape_shopify_app_reviews(
    app_slug: str = "judgeme",
    rating_filter: int | None = None,
    sort_by: str = "recent",
    max_items: int = 25,
) -> dict[str, Any]:
    """Scrape public Shopify App Store reviews for a given app slug.

    Args:
        app_slug: Shopify App Store app slug (e.g. "judgeme", "loox") or full URL.
        rating_filter: Optional exact star rating to keep (1-5).
        sort_by: Review ordering, "recent" (newest) or "helpful" (relevance).
        max_items: Maximum reviews to return (1-1000).
    """
    run_input: dict[str, Any] = {
        "appSlug": (app_slug or "judgeme").strip(),
        "sortBy": "helpful" if str(sort_by).lower() == "helpful" else "recent",
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    if rating_filter is not None:
        rating_value = int(rating_filter)
        if 1 <= rating_value <= 5:
            run_input["ratingFilter"] = rating_value
    return _response(
        "shopify_app_reviews",
        _run_actor(ACTOR_SLUGS["shopify_app_reviews"], run_input),
    )


@mcp.tool()
def search_product_hunt_launches(
    date: str = "",
    topic: str = "",
    min_upvotes: int = 0,
    max_items: int = 25,
) -> dict[str, Any]:
    """Scrape public Product Hunt daily launches (no API key required).

    Args:
        date: Optional leaderboard date in YYYY-MM-DD format; omit for the latest day.
        topic: Optional Product Hunt topic slug or name to keep (e.g. "artificial-intelligence").
        min_upvotes: Minimum public upvote score to keep (0 disables the filter).
        max_items: Maximum launches to return (1-1000).
    """
    run_input: dict[str, Any] = {
        "minUpvotes": max(0, int(min_upvotes)),
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    if date and str(date).strip():
        run_input["date"] = str(date).strip()
    if topic and str(topic).strip():
        run_input["topic"] = str(topic).strip()
    return _response(
        "product_hunt_daily_launches",
        _run_actor(ACTOR_SLUGS["product_hunt_daily_launches"], run_input),
    )


@mcp.tool()
def search_github_trending(
    language: str = "",
    since: str = "daily",
    min_stars: int = 0,
    max_items: int = 25,
) -> dict[str, Any]:
    """Scrape public GitHub Trending repositories (no API key required).

    Args:
        language: Optional GitHub Trending language path (e.g. "python", "typescript", "c++").
        since: Trending period: "daily", "weekly", or "monthly".
        min_stars: Minimum total GitHub stars to keep (0 disables the filter).
        max_items: Maximum repositories to return (1-1000).
    """
    normalized_since = str(since or "daily").strip().lower()
    if normalized_since not in {"daily", "weekly", "monthly"}:
        normalized_since = "daily"
    run_input: dict[str, Any] = {
        "since": normalized_since,
        "minStars": max(0, int(min_stars)),
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    if language and str(language).strip():
        run_input["language"] = str(language).strip()
    return _response(
        "github_trending",
        _run_actor(ACTOR_SLUGS["github_trending"], run_input),
    )


@mcp.tool()
def search_uspto_trademarks(
    keywords: str = "",
    owner_name: str = "",
    status_filter: str = "",
    max_items: int = 25,
) -> dict[str, Any]:
    """Search public USPTO trademark applications and registrations (no API key required).

    Args:
        keywords: Optional mark keywords (e.g. "AI", "OPENAI"); defaults to "AI" when no filters are supplied.
        owner_name: Optional trademark owner name to filter by (e.g. "OpenAI", "Nike").
        status_filter: Optional "live"/"dead" or case-insensitive status text (e.g. "registered", "abandoned").
        max_items: Maximum trademark records to return (1-1000).
    """
    run_input: dict[str, Any] = {
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    if keywords and str(keywords).strip():
        run_input["keywords"] = str(keywords).strip()
    if owner_name and str(owner_name).strip():
        run_input["ownerName"] = str(owner_name).strip()
    if status_filter and str(status_filter).strip():
        run_input["statusFilter"] = str(status_filter).strip()
    return _response(
        "uspto_trademarks",
        _run_actor(ACTOR_SLUGS["uspto_trademarks"], run_input),
    )


@mcp.tool()
def search_clinical_trials(
    condition: str = "",
    intervention: str = "",
    status: str = "",
    sponsor: str = "",
    max_items: int = 25,
) -> dict[str, Any]:
    """Search public ClinicalTrials.gov clinical study records (no API key required).

    Args:
        condition: Optional condition or disease (e.g. "oncology", "diabetes"); defaults to "oncology" when no filters are supplied.
        intervention: Optional drug, device, procedure, or intervention name (e.g. "pembrolizumab").
        status: Optional official overall status or comma-separated statuses (e.g. "RECRUITING" or "RECRUITING, COMPLETED").
        sponsor: Optional lead sponsor or collaborator name (e.g. "Pfizer").
        max_items: Maximum clinical study records to return (1-1000).
    """
    run_input: dict[str, Any] = {
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    if condition and str(condition).strip():
        run_input["condition"] = str(condition).strip()
    if intervention and str(intervention).strip():
        run_input["intervention"] = str(intervention).strip()
    if status and str(status).strip():
        run_input["status"] = str(status).strip()
    if sponsor and str(sponsor).strip():
        run_input["sponsor"] = str(sponsor).strip()
    return _response(
        "clinical_trials",
        _run_actor(ACTOR_SLUGS["clinical_trials"], run_input),
    )


@mcp.tool()
def search_federal_register(
    keywords: str = "",
    agency: str = "",
    document_type: str = "",
    days_back: int = 30,
    max_items: int = 25,
) -> dict[str, Any]:
    """Search public Federal Register rules, proposed rules, executive orders, and notices (no API key required).

    Args:
        keywords: Optional full-text keywords (e.g. "artificial intelligence", "data privacy").
        agency: Optional agency slug, name, or Federal Register agency URL (e.g. "securities-and-exchange-commission").
        document_type: Optional type: "RULE" (final rules), "PRORULE" (proposed rules), "NOTICE" (agency notices), or "PRESDOCU" (presidential documents and executive orders).
        days_back: Publication lookback window in calendar days (1-3650).
        max_items: Maximum Federal Register document records to return (1-1000).
    """
    run_input: dict[str, Any] = {
        "daysBack": min(max(int(days_back), 1), 3650),
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    if keywords and str(keywords).strip():
        run_input["keywords"] = str(keywords).strip()
    if agency and str(agency).strip():
        run_input["agency"] = str(agency).strip()
    if document_type and str(document_type).strip():
        run_input["documentType"] = str(document_type).strip()
    return _response(
        "federal_register",
        _run_actor(ACTOR_SLUGS["federal_register"], run_input),
    )


@mcp.tool()
def scrape_trustpilot_reviews(
    domain: str = "shopify.com",
    min_rating: int | None = None,
    max_rating: int | None = None,
    verified_only: bool = False,
    max_items: int = 25,
) -> dict[str, Any]:
    """Scrape public Trustpilot company reviews (no API key required).

    Args:
        domain: Company domain (e.g. "shopify.com" or "www.shopify.com") or full Trustpilot review URL.
        min_rating: Optional minimum star rating to keep (1-5).
        max_rating: Optional maximum star rating to keep (1-5).
        verified_only: Keep only Trustpilot-verified reviews.
        max_items: Maximum reviews to return (1-1000).
    """
    run_input: dict[str, Any] = {
        "domain": (domain or "shopify.com").strip(),
        "verifiedOnly": bool(verified_only),
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    if min_rating is not None:
        min_value = int(min_rating)
        if 1 <= min_value <= 5:
            run_input["minRating"] = min_value
    if max_rating is not None:
        max_value = int(max_rating)
        if 1 <= max_value <= 5:
            run_input["maxRating"] = max_value
    return _response(
        "trustpilot_reviews",
        _run_actor(ACTOR_SLUGS["trustpilot_reviews"], run_input),
    )


@mcp.tool()
def search_remote_tech_jobs(
    keywords: str = "",
    source: str = "all",
    min_salary: int | None = None,
    max_items: int = 25,
) -> dict[str, Any]:
    """Aggregate live remote software, AI, product, and startup job listings from RemoteOK and We Work Remotely (no API key required).

    Args:
        keywords: Optional keywords matched case-insensitively against title, company, tags, location, and snippet (e.g. "python", "ai").
        source: Job board feed to aggregate: "all", "remoteok", or "weworkremotely".
        min_salary: Optional minimum annual salary (USD) matched against the disclosed salary maximum.
        max_items: Maximum remote job records to return (1-1000).
    """
    normalized_source = (source or "all").strip().lower()
    if normalized_source not in {"all", "remoteok", "weworkremotely"}:
        normalized_source = "all"
    run_input: dict[str, Any] = {
        "source": normalized_source,
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    if keywords and str(keywords).strip():
        run_input["keywords"] = str(keywords).strip()
    if min_salary is not None:
        try:
            salary_floor = int(min_salary)
        except (TypeError, ValueError):
            salary_floor = -1
        if salary_floor >= 0:
            run_input["minSalary"] = salary_floor
    return _response(
        "remote_tech_jobs",
        _run_actor(ACTOR_SLUGS["remote_tech_jobs"], run_input),
    )


@mcp.tool()
def search_software_alternatives(
    app_slug: str = "notion",
    platform: str = "",
    license_filter: str = "",
    max_items: int = 25,
) -> dict[str, Any]:
    """Extract public AlternativeTo software profiles and alternatives with taglines, licenses, platforms, categories, likes, and official websites (no API key required).

    Args:
        app_slug: AlternativeTo software slug or software URL (e.g. "notion", "slack").
        platform: Optional platform filter (e.g. "web", "mac", "windows", "linux", "android", "ios").
        license_filter: Optional license/pricing filter: "free", "open-source", or "commercial".
        max_items: Maximum software records to return (1-1000).
    """
    normalized_slug = str(app_slug or "notion").strip() or "notion"
    run_input: dict[str, Any] = {
        "appSlug": normalized_slug,
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    if platform and str(platform).strip():
        run_input["platform"] = str(platform).strip()
    if license_filter and str(license_filter).strip():
        run_input["licenseFilter"] = str(license_filter).strip()
    return _response(
        "software_alternatives",
        _run_actor(ACTOR_SLUGS["software_alternatives"], run_input),
    )


@mcp.tool()
def search_clutch_agencies(
    category_path: str = "developers",
    location_filter: str = "",
    min_rating: float = 0.0,
    max_items: int = 25,
) -> dict[str, Any]:
    """Search Clutch B2B agencies and service providers by category, location, and rating."""
    run_input = {
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    if category_path and str(category_path).strip():
        run_input["categoryPath"] = str(category_path).strip()
    if location_filter and str(location_filter).strip():
        run_input["locationFilter"] = str(location_filter).strip()
    if min_rating is not None:
        run_input["minRating"] = float(min_rating)
    return _response(
        "clutch_b2b_agencies",
        _run_actor(ACTOR_SLUGS["clutch_b2b_agencies"], run_input),
    )


@mcp.tool()
def scrape_app_store_reviews(
    store: str = "apple",
    app_id: str = "389801252",
    country: str = "us",
    min_rating: int | None = None,
    max_items: int = 25,
) -> dict[str, Any]:
    """Extract mobile app reviews from the Apple App Store or Google Play Store.

    Args:
        store: Store to extract from: "apple" or "google".
        app_id: Apple numeric app ID (e.g. "389801252") or Google Play package ID (e.g. "com.Slack").
        country: Two-letter storefront country code (e.g. "us", "gb", "de").
        min_rating: Optional minimum star rating filter (1-5).
        max_items: Maximum review records to return (1-1000).
    """
    normalized_store = (store or "apple").strip().lower()
    if normalized_store not in {"apple", "google"}:
        normalized_store = "apple"
    run_input = {
        "store": normalized_store,
        "appId": (app_id or "389801252").strip() or "389801252",
        "country": (country or "us").strip() or "us",
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    if min_rating is not None:
        run_input["minRating"] = min(max(int(min_rating), 1), 5)
    return _response(
        "app_store_reviews",
        _run_actor(ACTOR_SLUGS["app_store_reviews"], run_input),
    )


@mcp.tool()
def search_substack_publications(
    keywords: str = "",
    category: str = "technology",
    max_items: int = 25,
) -> dict[str, Any]:
    """Search public Substack newsletters and publications by category and keywords.

    Args:
        keywords: Optional keywords matched against publication name, description, author, and subdomain.
        category: Substack leaderboard category slug (e.g. "technology", "business", "finance", "culture").
        max_items: Maximum publication records to return (1-1000).
    """
    normalized_keywords = (keywords or "").strip()
    run_input: dict[str, Any] = {
        "category": (category or "technology").strip().lower() or "technology",
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    if normalized_keywords:
        run_input["keywords"] = normalized_keywords
    return _response(
        "substack_publications",
        _run_actor(ACTOR_SLUGS["substack_publications"], run_input),
    )


@mcp.tool()
def search_chrome_extensions(
    query: str = "ai assistant",
    min_rating: float = 0.0,
    max_items: int = 25,
) -> dict[str, Any]:
    """Search public Chrome Web Store extensions by keyword or category.

    Args:
        query: Search term (e.g. "ai assistant", "seo") or a Chrome Web Store category URL/path (e.g. "productivity/tools").
        min_rating: Minimum average rating from 0 to 5.
        max_items: Maximum extension records to return (1-1000).
    """
    normalized_query = (query or "ai assistant").strip() or "ai assistant"
    normalized_rating = min(max(float(min_rating or 0.0), 0.0), 5.0)
    run_input: dict[str, Any] = {
        "query": normalized_query,
        "minRating": normalized_rating,
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    return _response(
        "chrome_extensions",
        _run_actor(ACTOR_SLUGS["chrome_extensions"], run_input),
    )


@mcp.tool()
def search_wordpress_plugins(
    search: str = "",
    tag: str = "",
    browse: str = "popular",
    min_active_installs: int = 0,
    max_items: int = 25,
) -> dict[str, Any]:
    """Search public WordPress.org plugins by keyword, tag, or browse mode.

    Args:
        search: Optional keyword search (e.g. "seo" or "woocommerce").
        tag: Optional WordPress.org tag slug (e.g. "ai" or "woocommerce").
        browse: Browse ordering when search and tag are empty: "popular", "updated", "new", or "top-rated".
        min_active_installs: Minimum active installs required (0 disables the filter).
        max_items: Maximum plugin records to return (1-1000).
    """
    normalized_search = (search or "").strip()
    normalized_tag = (tag or "").strip().lower()
    normalized_browse = (browse or "popular").strip().lower()
    if normalized_browse not in {"popular", "updated", "new", "top-rated"}:
        normalized_browse = "popular"
    run_input: dict[str, Any] = {
        "browse": normalized_browse,
        "minActiveInstalls": max(0, int(min_active_installs or 0)),
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    if normalized_search:
        run_input["search"] = normalized_search
    if normalized_tag:
        run_input["tag"] = normalized_tag
    return _response(
        "wordpress_plugins",
        _run_actor(ACTOR_SLUGS["wordpress_plugins"], run_input),
    )


@mcp.tool()
def search_npm_packages(
    query: str = "mcp",
    min_weekly_downloads: int = 0,
    max_items: int = 25,
) -> dict[str, Any]:
    """Search public npm Registry packages by keyword and minimum weekly downloads.

    Args:
        query: Search term (e.g. "mcp", "ai agent", "scraper").
        min_weekly_downloads: Minimum weekly downloads required (0 disables the filter).
        max_items: Maximum package records to return (1-1000).
    """
    normalized_query = (query or "mcp").strip() or "mcp"
    normalized_min = max(0, int(min_weekly_downloads or 0))
    run_input: dict[str, Any] = {
        "query": normalized_query,
        "minWeeklyDownloads": normalized_min,
        "maxItems": min(max(int(max_items), 1), 1000),
    }
    return _response(
        "npm_packages",
        _run_actor(ACTOR_SLUGS["npm_packages"], run_input),
    )


def main() -> None:
    """Run the MCP server over stdio (default transport)."""
    mcp.run()


if __name__ == "__main__":
    main()
