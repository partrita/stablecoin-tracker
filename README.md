# Stablecoin Tracker

[English](./README.en.md) | [한국어](./README.md)

[![Daily update](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml/badge.svg)](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml)
[![Python 3.14+](https://img.shields.io/badge/python-3.14%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/partrita/stablecoin-tracker.svg)](https://github.com/partrita/stablecoin-tracker/blob/main/LICENSE)
[![Live demo](https://img.shields.io/badge/live%20demo-visit-2ea44f)](https://partrita.github.io/stablecoin-tracker/)

<!-- START_dashboard -->

### 📊 Market Overview
*Last Updated: 2026-12-14 11:44:33 (UTC)*

| Total Market Cap | 24h Change | 7d Change |
| :--- | :--- | :--- |
| **$269,293,201,421** | 🔴 -0.02% | 🟢 +0.14% |

### 📈 Charts
| Market Cap History | Market Dominance |
| :---: | :---: |
| ![History](data/stablecoin_marketcap_plot.png) | ![Dominance](data/stablecoin_dominance_plot.png) |

### 📰 Latest News
- [Kbank and Japan’s SBI Holdings to Study Stablecoin Remittances: 7 outlets compared - NewsCord](https://news.google.com/rss/articles/CBMi0AFBVV95cUxNZkFrTGk1WDJxRE1NT2Jac0ozNW1rN0JGWHFxWFdSOWk0VVlESUtJOVhoOWxtUXQ1Z3JqV2VlV2JjdmI5dGVWMWhjOVpGR2l5Y2xQRmk0UUVSR2hmNTlibU54NXkxUzFESlRNcGxXNGNsWERKTG1tRkZFN1NXeVN3dFhiQUxReXROQkpXaElVclFsXzNmVDNNWldsenN3c1ZaNjJsV0RBaHlYR0R3THRPRWtUWjNoeXhEUUwxeFRoN1Q1Q0FNNXhYRnBBUHl0czVn?oc=5) (Mon, 14 Dec 2026 11:20:12 GMT)
- [FDIC final rule opens stablecoin door for US banks - FinTech Global](https://news.google.com/rss/articles/CBMijgFBVV95cUxPemNqbGN0OHliNF9zUndvdXVRdzZBYlFEcC1BYUM4YXJ4bnBoRFdFSldYNWx5OWdVZGpWODhWTWZ5Qmh1dkx5SjJ3dExKSmlMTHRxZUV2VG9fdWJJcmVxWklReHJMYnJZYnlyTVVNM3VFZHBiaVo4Nk9YUEgtbEZCM19ibno5Y0tDd21teHdR?oc=5) (Mon, 14 Dec 2026 10:04:44 GMT)
- [The CLARITY Act’s stablecoin rewards fight after the FDIC’s final rule - Crypto News](https://news.google.com/rss/articles/CBMikwFBVV95cUxNa1lkRXhUNEthMzJQbS1tNng3XzZWVFBOYlJHT3g0V1JscW5BbmFRcUVIcXRheE1qcjMyZ3plbGRrZ3gyNVBucGFRcGp0TXA3VEl1UnlZMzZ5eTlSSkRkYzFsbWUtWHQ3ci1yY0dWNVpyRWJNRlNpRkxCY1ZGRndOOUUyZVp3WFJXSEEwMnpSdHJlYjA?oc=5) (Mon, 14 Dec 2026 10:01:36 GMT)
- [Are Stablecoins Ready for Everyday Payments? Crypto&#x27;s 2027 Test - Yahoo Finance](https://news.google.com/rss/articles/CBMirAFBVV95cUxNY09vSnQtYm1KUWFwLS1lWHgzOUgxZHN2WE5qazg5d3FzbTVXeTV2MzN5V1lYT3ZjNGEybEkyRmQzZGRQZHJYdWtWRVlNNkFZM3lGWkNodjlMMmlDbzdlenczWWcxTTdCUDVkYVloTU9xRFFoZzVsdmJhTWJhNEc5U19Nc29Za1V5MkEyQzVOTDZhQjZVUjNOZHNrTnRvOHZJMGtxekZpU0g1QlRP?oc=5) (Mon, 14 Dec 2026 09:41:50 GMT)
- [FDIC Finalizes GENIUS Act Rule for Bank Stablecoin Issuers - Blockhead](https://news.google.com/rss/articles/CBMimwFBVV95cUxPbzJpckpGVUxpc19KUmJkbkFHVnh5RjZxekk0ODN5TFdNWW1IVHRaYlFpMmRPNmY5R2F4UTNmTEsxaUtmTHp0aUVEXy04UHV5M21ZOTR5N0I2a18yVDFENEJnMWdBSndrVW45REh2THpKQU15bWdYZWh1bV9QOXB6SVlxMFBsREF4dDFUZmJhdVI1TDlMdG5takF2UQ?oc=5) (Mon, 14 Dec 2026 09:33:53 GMT)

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
