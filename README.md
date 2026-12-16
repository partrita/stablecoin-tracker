# Stablecoin Tracker

[English](./README.en.md) | [한국어](./README.md)

[![Daily update](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml/badge.svg)](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml)
[![Python 3.14+](https://img.shields.io/badge/python-3.14%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/partrita/stablecoin-tracker.svg)](https://github.com/partrita/stablecoin-tracker/blob/main/LICENSE)
[![Live demo](https://img.shields.io/badge/live%20demo-visit-2ea44f)](https://partrita.github.io/stablecoin-tracker/)

<!-- START_dashboard -->

### 📊 Market Overview
*Last Updated: 2026-12-16 10:40:24 (UTC)*

| Total Market Cap | 24h Change | 7d Change |
| :--- | :--- | :--- |
| **$268,910,627,695** | 🔴 -0.10% | 🟢 +0.02% |

### 📈 Charts
| Market Cap History | Market Dominance |
| :---: | :---: |
| ![History](data/stablecoin_marketcap_plot.png) | ![Dominance](data/stablecoin_dominance_plot.png) |

### 📰 Latest News
- [The risk that AI and quantum computers pose to stablecoins is interruption rather than lost value, according to a new analysis from Valuno - TradingView](https://news.google.com/rss/articles/CBMiqwJBVV95cUxNbTVSeGJlSFdFdmZwSWJLaUJxWmY1Zmk5ZFFxblBvYnRFbkFnd29TOTljV20tbFFQTER4X0g0MXU4Y2t5MkdBODNaaVFoNDBtUDhkcDF2WEdQZkhTcHZZc3I1SkJaS3NxdVBDZG9MUTVvbDJoM0ZQQnlvdEpwV0twNHNiSVlCNzZCNjFNWTVjejRycVVKcXFEcUtXZWVVTGp5RWVEak83Ry1wSF8tamJkbDlEZWtqMkVJMXlKdG9aQWJKcjkwOVY0eURJdkJjVWZWUTI0VEM3YVlxUGRrZ2diWnNWSXdiWXNoV1MyUzRpYzN2RWNhWC12N2ZzTnVQVEgxd3FaNFJoWnFxTlBfLXMzNlU3TTdvZ21RZEdlSWVvYlNrOE1FSGFtQVlpOA?oc=5) (Wed, 16 Dec 2026 07:39:00 GMT)
- [BANKING OPERATIONS—OCC opens GENIUS Act licensing window (Dec 15, 2026) - VitalLaw.com](https://news.google.com/rss/articles/CBMiwgFBVV95cUxPN2hTWTBYTXA2am5vWjRfbVUyeUY3SkkwVnc2RnJPenZINDduZEZlQXNMN2NNaWdzc2V2bnlUQm0tU3VzYVE3M1J2MDBJR1Q4cm5WVVZidDdpSkZwZWN0bDJDWDNYSmNNd2JZdU0tUjhFZmJHU2VkdkxqaGM4alRjd1J0ZElFdlNIVXFNeWxYUWRKOGlPbmVkS3NDcDRXbk1zMkhsUjV2T0NmRV9HRjhYTlpTbk5RYXpzQndsR3VWWjR5QQ?oc=5) (Wed, 16 Dec 2026 04:30:59 GMT)
- [The £40 Billion Handcuff: Bank of England Keeps Sterling Stablecoin Cap - Blockhead](https://news.google.com/rss/articles/CBMiqgFBVV95cUxNS25IVXJnM0lWZVZjME44Mkw2Yk9OZDVGYkowZVh2a09QdV9NUkN6V0wtSnhIZ3VnWkJjVno2UU5JU2RKdnhhQ0FtMWk0SXFQZndiRFc1Wm9KM2ZfNEVHZHhNRmxmTF9JMmRHdXFqd0I2OVdIX1ZWLUlmOW8tb3FKYTI4eDVkSXBsRlF0QUpnclBwdjBrSDBxOFF6LWFHQnpPeFJsV2ljbEVFZw?oc=5) (Wed, 16 Dec 2026 04:04:33 GMT)
- [REGULATION &#124; Bank of England Publishes Final Sterling Stablecoin Rules, Retains £40B Issuance Cap - BitKE](https://news.google.com/rss/articles/CBMiiAFBVV95cUxQQWEtVUhaN0RnTnJRNnNPZjNhOGxpNjhzSDduNDJhODNTcVIzMlRiLVAyMnkwc2JJanlZazZ5c2N6bVBXck9DcTAzRWtVMjdPcmdoUmxLZmFBM1ktUTVSTVhobWdlQk45R2haWllkOGdoZ0c0THo2SVFJT1JXNko2Zm1kaVkxYV9M?oc=5) (Wed, 16 Dec 2026 04:00:24 GMT)
- [FDIC Approves Final GENIUS Act Rules, Effective January 18, 2027, Without Stablecoin Bank-Failure Resolution Provisions - TradingView](https://news.google.com/rss/articles/CBMiiwJBVV95cUxQQnNiOE4xdjlNM2ozRDlYbUFrMUJKSVhKME5mNkRtSW83NmpzNEhIdzdOQTJBYXF0c0hiazJEY0JkT1dPb256Y0UtU1pyX3pkNjJ2Q0hTMk9fSUxfVEZOSEpwak42TDlsWWszbWRpUUpFNkVFSXJqVm1IeXVwZ0pUT3hBNE9MS0pEZGlWUnYtLVhEd19kZFhRcEg0SGlaV3A2ZDRQSEdzUUlVTVpKdklfbFFlWWMyUTZwMWhoaklYWG1udnl1U2x3R1FXRFpUNnU1Z1VnbEtsNFMxc2QyRWhsZjJ2bU5sUUJTWmZJVy1qS1NMT0tPb0U5UnNkbWw1VC1vdWxRV29Fa2I4U0U?oc=5) (Wed, 16 Dec 2026 02:58:00 GMT)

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
