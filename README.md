# Stablecoin Tracker

[English](./README.en.md) | [한국어](./README.md)

[![Daily update](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml/badge.svg)](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml)
[![Python 3.14+](https://img.shields.io/badge/python-3.14%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/partrita/stablecoin-tracker.svg)](https://github.com/partrita/stablecoin-tracker/blob/main/LICENSE)
[![Live demo](https://img.shields.io/badge/live%20demo-visit-2ea44f)](https://partrita.github.io/stablecoin-tracker/)

<!-- START_dashboard -->

### 📊 Market Overview
*Last Updated: 2026-12-29 05:24:12 (UTC)*

| Total Market Cap | 24h Change | 7d Change |
| :--- | :--- | :--- |
| **$267,232,494,843** | 🔴 -0.32% | 🔴 -0.13% |

### 📈 Charts
| Market Cap History | Market Dominance |
| :---: | :---: |
| ![History](data/stablecoin_marketcap_plot.png) | ![Dominance](data/stablecoin_dominance_plot.png) |

### 📰 Latest News
- [3 Digital Payments Stocks in Focus as Stablecoin Rules Reach Mainstream Finance - Yahoo Finance](https://news.google.com/rss/articles/CBMinAFBVV95cUxPVGtscjMwWDRQeVVkeFgwcmNXbnNYV0pkemhnM2tkVkFORm1VdFFCc3VUZmkzeHE5TklSMEtuWl8tQWJSeFJ5OTRYdmJvZm1UaXJOdVhBLUN2anhPbE9hb2VxSGVaZzVOdlNnV2YwRDFSMi1hSm5lODFBR2J4NkhVeUFnVHB1cFFBU090a1hMcC1wazRWbVdqU09pNDU?oc=5) (Tue, 29 Dec 2026 02:07:00 GMT)
- [Japan Yen Stablecoin Can Move to Your Wallet January 6, but Code Still Allows Seizure - Tech Times](https://news.google.com/rss/articles/CBMizAFBVV95cUxNWmx5S3BCTThjZll3ZEdtbFBNbjNNQV9ScjRmNm1jNElScnUxM1RqNUJ5Q2htSGtBd0EteE5jVVZSUUh0MHVianNoWW5DWGRxY1RTZTBLZFhsSTZ3SWFqWGVYTk5GaGU2eHYwUE41X0RHSEFoM1N0eEpNaU9PbmEya0VvdmFKalYxc2ZFTVVpX0taNHdtcUc3SDZhZkVGeWNuZjRLMDFSTFNYZjFBdGlNVnF5Ui1Bdmh2bHBXUm5RWld6Zm1lbjdjNTdIVTU?oc=5) (Tue, 29 Dec 2026 01:48:25 GMT)
- [Hong Kong’s First Two Licensed Stablecoin Issuers Have HK$692 Million in Circulation, One-Third of Estimated Break-Even Threshold - TradingView](https://news.google.com/rss/articles/CBMimwJBVV95cUxQMm5YeGtQUkhIQk1CZm5WZ2lHTkpjQ0lpUTZtcE54a1psZ1RwV3p3RnZMUkZUTGhPaWs2QUNPM3RIM2xUMXRNS3lPRENCWDJLYlVuUlRTak5UdmNnR0E1VzhWNjl4cHN4SDFzc09iN2NBbU52RnZwUlZvNnRCS1VUMEF0Y2NYZlJIM1BqQjdSWHJfWnlSaUt2dUgyMUdBN05JVG1VWWVrSm1fSW1RWmZ0MUZORlJxVUxwN1JUT01Vb25QQnQ0UEZKZG1xaFRkbnhlZnhlc0ZzckFXdzRQVWtROTVvTkxjUDNhdFB0dzlzc3JaTkI5MHQ1WmVoTGh0T3JMaEFwS2d4LThEOFpfLWppM1NoNEJzUnVseTNz?oc=5) (Tue, 29 Dec 2026 01:38:00 GMT)
- [Ethena Adds Tether’s USAT to the Assets Backing Its $5 Billion Stablecoin - unchainedcrypto.com](https://news.google.com/rss/articles/CBMiogFBVV95cUxNOUhjdG03NUVsSGxQcXhhUXFsMDMxMnB0VklGYi1PZ08xeENjeFJIU092SktIMVY5dVY1Z3d1VTloM2hkSFc1NkZtOUlUY1Q5aHAycVlrcWsya19SOXhQOU93SXlIWHpLT3cxT1RhSk5pdEpaNk4wMUh3OGhqMmhTUFA5bEZmX0FSOGNxMW9wR29WcGhQOGhFU0EzRmN4d0F5ekE?oc=5) (Mon, 28 Dec 2026 20:45:00 GMT)
- [Texas-Based Ark Bank Moves Closer to Becoming a Stablecoin Specialist - PYMNTS.com](https://news.google.com/rss/articles/CBMijAFBVV95cUxQZlJNQkFEYU1vNllPQ1FzaGtjbXVhcXUzaWZMRWZlOTd4ai1BdFZDZk5EWHc0bHhvQXhPZ3FaZXBkUGZJR2FwaHIxS1VaVUdIcVpDTjVUZE94dUc5dkM3Nzd2YVNZc3Zmd1JBVERnbTFjcEd5ZlRSUlhjQ2dfS0wyek5GcjJnRXNBN2pOcw?oc=5) (Mon, 28 Dec 2026 20:19:41 GMT)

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
