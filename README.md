# Stablecoin Tracker

[English](./README.en.md) | [한국어](./README.md)

[![Daily update](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml/badge.svg)](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml)
[![Python 3.14+](https://img.shields.io/badge/python-3.14%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/partrita/stablecoin-tracker.svg)](https://github.com/partrita/stablecoin-tracker/blob/main/LICENSE)
[![Live demo](https://img.shields.io/badge/live%20demo-visit-2ea44f)](https://partrita.github.io/stablecoin-tracker/)

<!-- START_dashboard -->

### 📊 Market Overview
*Last Updated: 2026-12-21 03:19:28 (UTC)*

| Total Market Cap | 24h Change | 7d Change |
| :--- | :--- | :--- |
| **$267,914,381,682** | 🟢 +0.05% | 🔴 -0.51% |

### 📈 Charts
| Market Cap History | Market Dominance |
| :---: | :---: |
| ![History](data/stablecoin_marketcap_plot.png) | ![Dominance](data/stablecoin_dominance_plot.png) |

### 📰 Latest News
- [Why Payment Companies Are Paying Billions for Stablecoin Orchestrators: By Jason Fullam - Finextra Research](https://news.google.com/rss/articles/CBMiswFBVV95cUxPQWFnMG43NFh0Z1VaWVo3YXBmdkpLR05MblJJcEpDcEZtdkNRUXJJRUgtWFRDaXFDVl9jWjBWVHJmRnktZ3pBMHJfd2NMLUFOU2lXNGhkbnh0T1p6X2VDUURwNG52V1ZUcWZpV1gxdjd3OF9NM25sTEJ2ZzBUZkRkWTZNaDVhRjF2VzdmMVgwMy1LMk95aXYyOUZwSEtaSE9MeXM3MWU1SFJIRUlWRkl4anF6Zw?oc=5) (Mon, 21 Dec 2026 02:25:54 GMT)
- [Dubai’s New Stablecoin Rules Could Give RLUSD an Edge Over USDT. What Does It Mean for XRP? - Yahoo Finance](https://news.google.com/rss/articles/CBMioAFBVV95cUxQUWVNNVhKTGJEbnBjRHZQY1U1Rkt1ekFzNkVrcHo5OExaOUxCSFRwa0hRb2VtbWo4cGpoUHREWXVKb3JCRkY5dERVOE53SE1WTlA5Q25naDNlV24wZ1doNXZ3UmZMZEVQcUNvTkxHNDQtUk5xZVFYa0dmblZhcVFBN3pxWjIxN2UteWNhUmc3Y2JlaXJjSm5CZDI2dlg5QUZ1?oc=5) (Sun, 20 Dec 2026 21:05:10 GMT)
- [Dubai&#x27;s New Stablecoin Rules Could Give RLUSD an Edge Over USDT. What Does It Mean for XRP? - 24/7 Wall St.](https://news.google.com/rss/articles/CBMi4AFBVV95cUxOblBTYzdqckZ2V1ZvNGIwUTQ2VHJJUDNIZ1o0WklFRU1OSnl5NUVYdDYxQVY5R1gtSXA2Y3Y3aV85ZzhBZFA2SVVzVUpIUElqdUFRYm02STdlcTg4bkNLb2kxM2VfM0JtMUs1V0hnNkhSSTlZSU1idmF1WU5NUWI3M1F1TnJVdHU4Q2ZodUZlb1NpdlE3V08xTk13d3Q1N1M1aE4yRTJZRVg5QlNUSFNLUENUQW94VWtJaGNLTHlEQk1QWndnd3E1M0QtakVPRFVBNzBxRWF5cWZmRVVMTGlEeQ?oc=5) (Sun, 20 Dec 2026 21:05:00 GMT)
- [Trump-Backed USD1 Stablecoin Lost Its Peg, Drawing Lawmaker and OCC Scrutiny - International Business Times](https://news.google.com/rss/articles/CBMigwFBVV95cUxOY0VPUlZVWHRlREp1ak9KYjZYdnFFVURpU1lUM0FjeVZ0WFY1Q1hsWFplTXJudFlvWkJGbmxCSk9zd3JpcmhUblA1Ri1uLU9lZngtcmFrT04xbC02UDNLRGk4enVCdGc0YXlMR1FmYk03czluSGVCaW1hZ3BPenFPbTRPYw?oc=5) (Sun, 20 Dec 2026 16:23:01 GMT)
- [Infinite taps Socure to automate compliance decisions for B2B stablecoin payments - Biometric Update](https://news.google.com/rss/articles/CBMivAFBVV95cUxNMXpuWDBJLUJMUHFKakx2emxpVEdUZElCYU5IYXgxWTBmaTBLLTQxTGZtbDVidzNPSFVlUlJ1WHVtcldmQlg4eXNaOTRONGFTZ1ZuVm5pQ3FVNllObkJhbGFXSE1RTHRuUjcyQjl1aUZ4OWlldUpHSzNGd0cyVHphUHNSSkQ5Z21aNjJ0cUV6RzZ0cUlBMk41RVByRUlmRE5fcmxFSGpIMGpXdTE0aXgwZUFvbGFlRDdITllQZw?oc=5) (Sat, 19 Dec 2026 20:52:00 GMT)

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
