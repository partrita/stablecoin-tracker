"""Collect the daily top-10 USD stablecoin market caps into the CSV store.

CoinGecko's website sits behind Cloudflare, which answers `403 Forbidden` to
GitHub Actions runner IPs, so the HTML category page can no longer be the
primary source. Data is now collected from JSON APIs first and the page scrape
is kept only as a last resort:

1. CoinGecko public API   (``/api/v3/coins/markets?category=usd-stablecoin``)
   — same provider and numbers as the old page scrape, no HTML parsing.
2. DefiLlama stablecoins API (``/stablecoins?includePrices=true``)
   — independent of CoinGecko, so a CoinGecko block or rate limit cannot stop
   the daily run.
3. CoinGecko category page HTML — last resort, with browser-like headers.

All sources are normalised to the existing CSV schema
(``date, coin_name, market_cap``) so the plot / README / Quarto pipeline keeps
working unchanged.
"""

import datetime
import json
import math
import os
import sys

import cloudscraper
import pandas as pd
import requests
from bs4 import BeautifulSoup

CSV_PATH = "data/stablecoin_marketcap.csv"
TOP_N = 10

COINGECKO_API_URL = "https://api.coingecko.com/api/v3/coins/markets"
COINGECKO_API_PARAMS = {
    "vs_currency": "usd",
    "category": "usd-stablecoin",
    "order": "market_cap_desc",
    "per_page": TOP_N,
    "page": 1,
    "sparkline": "false",
}
DEFILLAMA_URL = "https://stablecoins.llama.fi/stablecoins?includePrices=true"
COINGECKO_PAGE_URLS = [
    "https://www.coingecko.com/ko/categories/usd-stablecoin",
    "https://www.coingecko.com/en/categories/usd-stablecoin",
]

TIMEOUT = 20
MAX_JSON_BYTES = 10 * 1024 * 1024  # 10 MB
MAX_HTML_BYTES = 5 * 1024 * 1024  # 5 MB

BROWSER_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json, text/html,application/xhtml+xml,*/*;q=0.8",
    "Accept-Language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
}

# Mapping slugs to CSV Display Names
SLUG_MAP = {
    "tether": "Tether",
    "usd-coin": "USDC",
    "usds": "USDS",
    "ethena-usde": "Ethena USDe",
    "dai": "Dai",
    "paypal-usd": "PayPal USD",
    "usd1-wlfi": "USD1",
    "falcon-finance": "Falcon USD",
    "falcon-usd": "Falcon USD",
    "global-dollar": "Global Dollar",
    "ripple-usd": "Ripple USD",
    "usdd": "USDD",
}


def normalize_name(slug):
    if slug in SLUG_MAP:
        return SLUG_MAP[slug]
    # Fallback: Title Case, replace hyphens
    return slug.replace("-", " ").title()


def sanitize_csv_value(value):
    """
    Security: Prevent CSV Formula Injection by prepending a single quote
    to values starting with formula execution characters.
    Strips leading whitespaces to prevent bypass.
    """
    val_str = str(value).lstrip()
    if val_str.startswith(("=", "+", "-", "@")):
        return f"'{val_str}"
    return val_str


def _positive_float(value):
    """Return value as a finite positive float, or None when unusable."""
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(number) or number <= 0:
        return None
    return number


def _row(name, market_cap):
    return {
        "coin_name": sanitize_csv_value(name),
        "market_cap": market_cap,
    }


def _read_limited(response, max_bytes):
    """Stream the response and enforce a size limit (Memory Exhaustion DoS)."""
    downloaded_size = 0
    chunks = []
    for chunk in response.iter_content(chunk_size=8192):
        if not chunk:
            continue
        downloaded_size += len(chunk)
        if downloaded_size > max_bytes:
            raise ValueError(
                f"Response exceeds maximum allowed size of {max_bytes} bytes"
            )
        chunks.append(chunk)
    return b"".join(chunks)


def _request_bytes(url, params=None, max_bytes=MAX_JSON_BYTES, scraper=None):
    client = scraper or requests
    # Security: Add timeout to prevent DoS if the external service hangs
    with client.get(
        url, params=params, headers=BROWSER_HEADERS, timeout=TIMEOUT, stream=True
    ) as response:
        response.raise_for_status()
        return _read_limited(response, max_bytes)


def _load_json(body):
    try:
        return json.loads(body)
    except json.JSONDecodeError:
        # Fall back to a tolerant decode for servers that send stray bytes
        return json.loads(body.decode("utf-8", errors="replace"))


def parse_coingecko_api(payload):
    """Parse the CoinGecko /coins/markets response into CSV rows."""
    if not isinstance(payload, list):
        raise ValueError("CoinGecko API payload is not a list")

    rows = []
    for coin in payload:
        if len(rows) >= TOP_N:
            break
        if not isinstance(coin, dict):
            continue

        slug = coin.get("id")
        if not isinstance(slug, str) or not slug.strip():
            continue

        market_cap = _positive_float(coin.get("market_cap"))
        if market_cap is None:
            print(f"Warning: Could not read market cap for {slug}")
            continue

        rows.append(_row(normalize_name(slug), market_cap))

    if not rows:
        raise ValueError("No usable coins in CoinGecko API response")
    return rows


def parse_defillama(payload):
    """Parse the DefiLlama /stablecoins response into CSV rows."""
    if not isinstance(payload, dict):
        raise ValueError("DefiLlama payload is not an object")

    assets = payload.get("peggedAssets")
    if not isinstance(assets, list):
        raise ValueError("DefiLlama payload has no peggedAssets list")

    usd_assets = []
    for asset in assets:
        if not isinstance(asset, dict):
            continue
        # The old page tracked the USD stablecoin category only
        if asset.get("pegType") != "peggedUSD":
            continue

        circulating = asset.get("circulating")
        if not isinstance(circulating, dict):
            continue

        market_cap = _positive_float(circulating.get("peggedUSD"))
        if market_cap is None:
            continue

        usd_assets.append((market_cap, asset))

    usd_assets.sort(key=lambda pair: pair[0], reverse=True)

    rows = []
    for market_cap, asset in usd_assets[:TOP_N]:
        gecko_id = asset.get("gecko_id")
        if isinstance(gecko_id, str) and gecko_id.strip():
            name = normalize_name(gecko_id)
        else:
            # Unlisted coins have no CoinGecko slug; the ticker is the best label
            symbol = asset.get("symbol") or asset.get("name") or "Unknown"
            name = str(symbol).strip() or "Unknown"
        rows.append(_row(name, market_cap))

    if not rows:
        raise ValueError("No usable coins in DefiLlama response")
    return rows


def parse_coingecko_html(html_content):
    """Parse the CoinGecko category page HTML (legacy path) into CSV rows."""
    soup = BeautifulSoup(html_content, "html.parser")
    tbody = soup.find("tbody")
    if not tbody:
        raise ValueError("Could not find table body in CoinGecko page")

    rows = []
    for row in tbody.find_all("tr"):
        if len(rows) >= TOP_N:
            break

        # Get Name
        star_icon = row.select_one(".fa-star")
        if not star_icon:
            continue

        props_str = star_icon.get("data-analytics-event-properties")
        if not props_str:
            continue

        try:
            props = json.loads(props_str)
            if not isinstance(props, dict):
                print(
                    f"Warning: Expected dict but got {type(props).__name__} for row properties"
                )
                continue
            slug = props.get("coin_name")
        except json.JSONDecodeError as e:
            print(f"Warning: Failed to parse props for row: {e}")
            continue
        except Exception as e:  # noqa: BLE001 — unexpected row property format
            print(f"Warning: Unexpected error processing row properties: {e}")
            continue

        if not slug:
            print("Warning: Missing coin_name in row properties")
            continue

        if not isinstance(slug, str):
            print(
                f"Warning: Expected string for coin_name but got {type(slug).__name__}"
            )
            continue

        cells = row.find_all("td")
        if len(cells) < 11:
            print(f"Skipping {slug}: not enough columns")
            continue

        market_cap = _positive_float(cells[10].get("data-sort"))
        if market_cap is None:
            print(f"Warning: Could not parse market cap for {slug}")
            continue

        rows.append(_row(normalize_name(slug), market_cap))

    if not rows:
        raise ValueError("No usable rows in CoinGecko page")
    return rows


def fetch_from_coingecko_api():
    body = _request_bytes(COINGECKO_API_URL, params=COINGECKO_API_PARAMS)
    return parse_coingecko_api(_load_json(body))


def fetch_from_defillama():
    body = _request_bytes(DEFILLAMA_URL)
    return parse_defillama(_load_json(body))


def fetch_from_coingecko_html():
    scraper = cloudscraper.create_scraper(
        browser={"browser": "chrome", "platform": "windows", "desktop": True}
    )
    last_error = None
    for url in COINGECKO_PAGE_URLS:
        print(f"Fetching data from {url}...")
        try:
            body = _request_bytes(url, max_bytes=MAX_HTML_BYTES, scraper=scraper)
        except Exception as e:  # noqa: BLE001 — try the next locale / give up
            print(f"Error fetching URL: {e}")
            last_error = e
            continue
        return parse_coingecko_html(body.decode("utf-8", errors="replace"))
    raise ValueError(f"All CoinGecko page URLs failed: {last_error}")


SOURCES = [
    ("CoinGecko API", fetch_from_coingecko_api),
    ("DefiLlama API", fetch_from_defillama),
    ("CoinGecko HTML (last resort)", fetch_from_coingecko_html),
]


def collect_rows():
    """Try each data source in order and return the first usable batch."""
    for label, fetch in SOURCES:
        try:
            rows = fetch()
        except Exception as e:  # noqa: BLE001 — fall back to the next source
            print(f"Warning: {label} failed: {e}")
            continue
        if rows:
            print(f"Collected {len(rows)} coins from {label}.")
            return rows
        print(f"Warning: {label} returned no data.")
    raise RuntimeError("All data sources failed")


def fetch_data():
    try:
        rows = collect_rows()
    except Exception as e:  # noqa: BLE001 — no source worked
        print(f"Error: {e}")
        sys.exit(1)

    # Format: 2024-12-26 12:34:56.000
    timestamp = datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%d %H:%M:%S.000")

    new_data = []
    for count, row in enumerate(rows, start=1):
        new_data.append(
            {
                "date": timestamp,
                "coin_name": row["coin_name"],
                "market_cap": row["market_cap"],
            }
        )
        print(f"Fetched {count}. {row['coin_name']}: {row['market_cap']}")

    if not new_data:
        print("No data fetched.")
        return

    # Check for duplicate date — skip if today's data already exists
    today_str = datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%d")
    if os.path.exists(CSV_PATH):
        try:
            df_existing = pd.read_csv(CSV_PATH)
            df_existing["date"] = pd.to_datetime(df_existing["date"], errors="coerce")
            existing_dates = set(df_existing["date"].dt.strftime("%Y-%m-%d").dropna())
            if today_str in existing_dates:
                print(f"Data for {today_str} already exists. Skipping.")
                return
        except Exception as e:  # noqa: BLE001 — could not check existing data; skip dedup
            print(f"Warning: Could not check existing data: {e}")

    # Append to CSV
    df_new = pd.DataFrame(new_data)

    # Ensure directory exists
    os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)

    if os.path.exists(CSV_PATH):
        try:
            df_new.to_csv(CSV_PATH, mode="a", header=False, index=False)
            print(f"Appended {len(df_new)} rows to {CSV_PATH}")
        except Exception as e:  # noqa: BLE001 — disk full / permission error; report and continue
            print(f"Error appending to CSV: {e}")
    else:
        df_new.to_csv(CSV_PATH, index=False)
        print(f"Created {CSV_PATH} with {len(df_new)} rows")


if __name__ == "__main__":
    fetch_data()
