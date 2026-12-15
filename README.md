# Stablecoin Tracker

[English](./README.en.md) | [한국어](./README.md)

[![Daily update](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml/badge.svg)](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml)
[![Python 3.14+](https://img.shields.io/badge/python-3.14%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/partrita/stablecoin-tracker.svg)](https://github.com/partrita/stablecoin-tracker/blob/main/LICENSE)
[![Live demo](https://img.shields.io/badge/live%20demo-visit-2ea44f)](https://partrita.github.io/stablecoin-tracker/)

<!-- START_dashboard -->

### 📊 Market Overview
*Last Updated: 2026-12-15 17:45:58 (UTC)*

| Total Market Cap | 24h Change | 7d Change |
| :--- | :--- | :--- |
| **$269,187,386,956** | 🔴 -0.04% | 🟢 +0.20% |

### 📈 Charts
| Market Cap History | Market Dominance |
| :---: | :---: |
| ![History](data/stablecoin_marketcap_plot.png) | ![Dominance](data/stablecoin_dominance_plot.png) |

### 📰 Latest News
- [OCC opens GENIUS applications for stablecoin issuers and waivers - Ledger Insights](https://news.google.com/rss/articles/CBMinAFBVV95cUxONVlITXUtWkc4R3JGN1lpQVRKU21wWGxvcmdpRm9OZUdCb2hWUF9YSlIxZ05vS2dPN0c1RWJ3MkRuUjFkY3pKNU40Ymc2QUNnOUszeTNlWWdLTHctNTRXQlpIVmlGUzN6ZjFYR0h0Nm5qeEdMUkl3WnJhSUIwS0xqTHpBc0syTUNnOWFMT0VGemREWC03b3VmcmxoMVc?oc=5) (Tue, 15 Dec 2026 16:35:46 GMT)
- [Bank of England keeps £40 billion cap in final UK stablecoin framework - The Block](https://news.google.com/rss/articles/CBMivgFBVV95cUxNcEl2QTFkRTgxUEJNRHdmWlNHcDBrQTE2UkFfRzFQZ2ZMQXo1R0YtUmdpUTJyZThYMzVMQ1BnYWVyMC1KRXlKUW5jY1RPdzBzSVRxMTZfYl9iOVlIeVFPODFScHR6UjNRblN2cDlRSkowWDBiRWJ6OHE4Zy1KZ08wNHdfMUJjMUFxR0xlOUNxQm5vY0hzVGNCZUJwS2pzODFBSXh2NGVkTEZpNmIwWEZYZm1DakNnMURabGl2NHpR?oc=5) (Tue, 15 Dec 2026 15:10:00 GMT)
- [Circle Sets March 2027 Deadline To Make Stablecoin Quantum Safe - Yahoo Finance](https://news.google.com/rss/articles/CBMinAFBVV95cUxNRkM2MGdTWUlCdUdWZFE2d0w0WUhEbHVoREN4MndqU3pQZDFtYWt0T1JDRmx2c2hRRlNrWE1XQjkyRmNLeXlqZTF5Q1VnX3BNbDBacmhmc0REa0tfNlNPRENLenlLSmRnNGlHRTA1VTFSU05rQ2szSnhGRDJ0Rm9kUzVLNEItVVdBSWUtNS1LaGlNMmJELVE0QUFVYjE?oc=5) (Tue, 15 Dec 2026 14:10:00 GMT)
- [US Stablecoin Market Opens to New Players Under the GENIUS Act - TradingView](https://news.google.com/rss/articles/CBMivAFBVV95cUxPUWhUTlF0NVV3ZnBzNGZ2ZlBCSVFUVFd2T1RfZDNvRkRoUHpmWFpuRDZ3MzZrbGhfTEhJRXN4cTFTZXZoY1dTbkRGR1ctM0xabExzTGE0TzJOeDBHczJYLVMxSDlUOVlScU13aWVNLVhJLXZhcVFmNEtlYkRMb1pJYllsS2pCc29hcjNrMmdiakE3bVZ6enNVdmNuVlRqbjdvLVZMOFJXWnVlalMycEc3LUU0Y2IzOHV4TDF1cA?oc=5) (Tue, 15 Dec 2026 12:55:14 GMT)
- [FDIC approves final GENIUS Act rule for stablecoins - The Paypers](https://news.google.com/rss/articles/CBMiowFBVV95cUxQQ2VxQ1BuV2N6SFZmWUo0dDZjalh2dTdOSEdSMHJ4RmRTbWV0Z2oyb3E1bjBXTGFJNWlXYmVDaDNiMWJiLV9ZSDJvVW5BakRNejNJalNvcXdZOGE5LWpMRzNzT2VtdVQ1X2d4bFo4VVJVR2lVb1lyRkdVdWNrWFNVbnJTSDd6OWtLbExlZHpSRi1OblhEUzkwYmt5UlFTTTRMUFhF?oc=5) (Tue, 15 Dec 2026 12:18:46 GMT)

<!-- END_dashboard -->

주요 스테이블코인의 시가총액(Market Cap) 변화를 추적하고 시각화하는 프로젝트입니다.
매일 자동으로 CoinGecko 데이터를 수집하여 시장 흐름을 한눈에 파악할 수 있습니다.

## 📂 프로젝트 구조

- **`data/`**: 수집된 데이터(`csv`)와 시각화 결과물(`png`)이 저장되는 폴더입니다.
- **`src/`**: 데이터 수집 및 시각화 스크립트가 위치합니다.
    - `fetch_daily_data.py`: 현재 시점의 상위 10개 USD 스테이블코인 시가총액을 가져와 CSV에 추가합니다. (CoinGecko 공개 API → DefiLlama API → 페이지 HTML 순서로 자동 폴백)
    - `generate_plot.py`: 누적된 데이터를 바탕으로 그래프(선 그래프 및 파이 차트)를 생성합니다.
    - `update_readme.py`: 최신 데이터를 바탕으로 `README.md`의 대시보드 섹션을 업데이트합니다.
    - `get_coingekodata.py`: 특정 코인들의 전체 과거 데이터를 한 번에 수집할 때 사용합니다.

## 🚀 시작하기

이 프로젝트는 Python 패키지 매니저인 [uv](https://github.com/astral-sh/uv)를 사용하여 의존성을 관리합니다.

### 설치

```bash
# 의존성 설치
uv sync
```

### 사용 방법

**1. 일일 데이터 수집 (Daily Update)**

현재 시장 데이터를 가져와 `data/stablecoin_marketcap.csv` 파일에 추가합니다.

```bash
uv run src/fetch_daily_data.py
```

**2. 그래프 생성**

수집된 데이터를 기반으로 시각화 이미지를 업데이트합니다. (선 그래프 및 시장 점유율 파이 차트 생성)

```bash
uv run src/generate_plot.py
```

**3. README 대시보드 업데이트**

최신 데이터를 기반으로 `README.md` 파일을 업데이트합니다.

```bash
uv run src/update_readme.py
```

**4. 전체 히스토리 수집 (초기화용)**

지정된 코인들의 과거 모든 데이터를 가져옵니다. (기존 데이터를 덮어쓸 수 있으니 주의하세요)

```bash
uv run src/get_coingekodata.py --output data/stablecoin_marketcap.csv
```

## 🤖 자동화 (GitHub Actions)

이 리포지토리는 GitHub Actions를 통해 **매일 00:00 (UTC)** 에 자동으로 데이터를 수집하고 그래프를 업데이트합니다.
(`.github/workflows/daily_scrape.yml` 참조)

## 💡 참고 사항

- **수집 경로**: CoinGecko가 Cloudflare로 웹페이지 요청을 차단(`403 Forbidden`)하기 때문에, HTML 스크래핑 대신 JSON API를 먼저 사용합니다.
    1. CoinGecko 공개 API: `/api/v3/coins/markets?vs_currency=usd&category=usd-stablecoin`
    2. DefiLlama API: `https://stablecoins.llama.fi/stablecoins?includePrices=true` (`pegType=peggedUSD`만 사용)
    3. CoinGecko 카테고리 페이지 HTML (최후 수단, 브라우저 헤더 적용)
- **동일 스키마 유지**: 어떤 소스를 쓰든 `date, coin_name, market_cap` 형식으로 정규화되어 그래프·README 생성 로직은 그대로 동작합니다.
- **안전한 수집**: 요청에 타임아웃을 두고, 응답 크기 상한(JSON 10MB / HTML 5MB)을 넘으면 중단합니다.
- **데이터 인코딩**: CSV 파일은 엑셀 호환성을 위해 `utf-8-sig` 인코딩(또는 호환 형식)을 사용합니다.
- **테스트**: `uv run python -m unittest discover -s tests -v` (네트워크 없이 파서/폴백 로직 검증)
