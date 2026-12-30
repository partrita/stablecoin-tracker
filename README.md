# Stablecoin Tracker

[English](./README.en.md) | [한국어](./README.md)

[![Daily update](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml/badge.svg)](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml)
[![Python 3.14+](https://img.shields.io/badge/python-3.14%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/partrita/stablecoin-tracker.svg)](https://github.com/partrita/stablecoin-tracker/blob/main/LICENSE)
[![Live demo](https://img.shields.io/badge/live%20demo-visit-2ea44f)](https://partrita.github.io/stablecoin-tracker/)

<!-- START_dashboard -->

### 📊 Market Overview
*Last Updated: 2026-12-30 04:19:21 (UTC)*

| Total Market Cap | 24h Change | 7d Change |
| :--- | :--- | :--- |
| **$267,198,004,587** | 🔴 -0.01% | 🟢 +0.02% |

### 📈 Charts
| Market Cap History | Market Dominance |
| :---: | :---: |
| ![History](data/stablecoin_marketcap_plot.png) | ![Dominance](data/stablecoin_dominance_plot.png) |

### 📰 Latest News
- [Naver-Upbit deal blocked over market dominance, stablecoin risks - Korea JoongAng Daily](https://news.google.com/rss/articles/CBMitgFBVV95cUxPdzNHRFJVdlg4VnFQOFQ4WDFRMnI5MDgtLWNmS1BQd0dIbEtrYnExTm5lcDBaSmtma25pRGQyUV9Ob0RlVHNzUWJlelJ0ZXpkTHN3S19VbU02ZUxwRUZmYlVkSHR5LVJnVDdOd0J4VElzV0NSYU9Nd1pyVWR4MFBtV1BjR01hV3JRZVpQY3hzVmtqZC1qQTRmdmlrLTBuVHZYb2J6YVQ2bW80X3A4aEltMENrX1FxZw?oc=5) (Wed, 30 Dec 2026 03:57:17 GMT)
- [Changer+ Stablecoin Wallet Launches Industry-First Wallet Score for All Users After 1.5M+ Global Installations - Investing.com](https://news.google.com/rss/articles/CBMi-AFBVV95cUxNSDVpb2NnbGxXOHJkN25ZeUZjZEtBdldVSW1OUWpsVWxCREpiNExzb2ljMmd1VnBqc2dYWnA3YjZPU2llZ1h4M1pCQTRVbUlsekVBZlc3YzZKRkE4LWJnTzJkR0dVX3dod1o0T0JPQnZsOG1aSEljdnBPbjZDdXVnMzVUWUg3OFh0Z3preGxLSXU2Tl9lTTN5MXBWWHBiZkxGWkhpT1VjM3VuTVRXOXFGOG91Vm5pYXNxYkdpVnJzbG1oWjNfellHUDJVQmxyMHdRMHlOVE5DY0Y1cmpfelNxQTVCU2gxbHpsQ3JGRW51Qy1mci1VUk9FYg?oc=5) (Wed, 30 Dec 2026 02:37:43 GMT)
- [Fidelity and MoonPay Among Seven Applicants for OCC Payment Stablecoin Licenses, All Pending - TradingView](https://news.google.com/rss/articles/CBMi6gFBVV95cUxQZi1aODZ3TDBmQkYtZ3k2WS1RWGpFZ0ZPTkMzSm9WdkFlOTdUTEo0aG1OT2tTV1BsYWlJODd6NEM4QkR5MFNKWGZqOENPdmtzNDdCb0dzMXBQWVJscktNMmstQWlId2FOTEtkSXMxdndpWElHWnFWNTFscWdacXRZanlYQkZrOHUtVDliUGNyZjNxSjZsYzRKOEJ3LWktNUR1UkxYcDV2OWRzXzJ0c0poOWJ4NEkxT0ZOVnNEd2lNMnFRQlhvTl9HY3RyaW1zOEY5eUJhQ25sSXhfRGk3dDRONHpzbWJhUGIydWc?oc=5) (Wed, 30 Dec 2026 01:48:00 GMT)
- [USDT Holds Share as Stablecoin Supplies Shrink - Briefs Finance](https://news.google.com/rss/articles/CBMikgFBVV95cUxQT3lJcHI4TjA5Q0l6RE5keG9TbHRBT2tpX2I3TTZhOUtGemJuWDYtLUQxcG5sMDNSR3lxWU1KLUJmWU5pMFhUNjluc0tLVjZmWE5RaGdfS2M0ZmRKclhZaE16QVNyYUhKSFpxeTZYU0NxOVQ0RlFLb3pUQ2I2RC1hSlp6Y2pvZzFQc2xiTDdmeEp3QQ?oc=5) (Wed, 30 Dec 2026 00:30:00 GMT)
- [Stablecoins’ 2027 Growth Market Is the Cost of Trust - PYMNTS.com](https://news.google.com/rss/articles/CBMimwFBVV95cUxPOEFuanhCQm9GMHo5Mm1mUk9xdFhnb3hELXpmZmE0LTRnUEl6WVZlTU1yaTd4RC1lVVNSR0dRQnEtcDFBNG8xWlhWdU1WWWV0SFZOMHJ0ajI0UlJqb09NYTkzXzRTcVBXTHFLY1ViSTNmcDk2Y2RUbTJOekZRanVRQlVReFd2RUJPSjFSYlZyT0RqZDl2Sl9WNWVyaw?oc=5) (Wed, 30 Dec 2026 00:04:50 GMT)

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
