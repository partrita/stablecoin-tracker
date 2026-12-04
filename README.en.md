# Stablecoin Tracker

[한국어](./README.md) | [English](./README.en.md)

[![Daily update](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml/badge.svg)](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml)
[![Python 3.14+](https://img.shields.io/badge/python-3.14%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/partrita/stablecoin-tracker.svg)](https://github.com/partrita/stablecoin-tracker/blob/main/LICENSE)
[![Live demo](https://img.shields.io/badge/live%20demo-visit-2ea44f)](https://partrita.github.io/stablecoin-tracker/)

Tracks the market cap of the major USD stablecoins and publishes a dashboard that updates itself every day.

**Live dashboard:** <https://partrita.github.io/stablecoin-tracker/>

Data comes from CoinGecko and — because CoinGecko blocks page scraping behind Cloudflare — falls back to the DefiLlama API and finally to the CoinGecko HTML page. Whichever source answers, the result is normalised to the same `date, coin_name, market_cap` schema, so the chart and README generators never need to care where the numbers came from.

## What it produces

- `data/stablecoin_marketcap.csv` — daily market cap history for the top 10 USD stablecoins
- Line chart of market cap over time and a pie chart of market dominance
- A market overview and the latest stablecoin news in this README, refreshed by `src/update_readme.py`
- The same content on a Quarto site deployed to GitHub Pages

## Requirements

- Python 3.14+ (see `pyproject.toml`)
- [uv](https://github.com/astral-sh/uv)

## Install

```bash
uv sync
```

## Usage

```bash
# 1. collect today's data into data/stablecoin_marketcap.csv
uv run src/fetch_daily_data.py

# 2. regenerate the charts (line chart + dominance pie chart)
uv run src/generate_plot.py

# 3. refresh the dashboard section of README.md
uv run src/update_readme.py

# (one-off) backfill the full history of the tracked coins — overwrites the CSV
uv run src/get_coingekodata.py --output data/stablecoin_marketcap.csv
```

## Automation

`.github/workflows/daily_scrape.yml` runs every day at 00:00 UTC: it collects the data, regenerates the charts and updates this README, then commits the result.

## Notes on the data path

- **Source order**: CoinGecko public API (`/api/v3/coins/markets?vs_currency=usd&category=usd-stablecoin`) → DefiLlama (`pegType=peggedUSD` only) → CoinGecko category page HTML with browser headers as a last resort.
- **Same schema everywhere**: any source is normalised to `date, coin_name, market_cap`.
- **Safe fetching**: requests have timeouts, and response sizes are capped (10 MB JSON / 5 MB HTML) before parsing.
- **Encoding**: CSV files are written as `utf-8-sig` so Excel opens them without mangling non-ASCII names.
- **Tests**: `uv run python -m unittest discover -s tests -v` validates the parsers and the fallback chain without network access.

## License

MIT — see [LICENSE](LICENSE).
