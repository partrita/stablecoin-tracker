# Stablecoin Tracker

[English](./README.en.md) | [한국어](./README.md)

[![Daily update](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml/badge.svg)](https://github.com/partrita/stablecoin-tracker/actions/workflows/daily_scrape.yml)
[![Python 3.14+](https://img.shields.io/badge/python-3.14%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/partrita/stablecoin-tracker.svg)](https://github.com/partrita/stablecoin-tracker/blob/main/LICENSE)
[![Live demo](https://img.shields.io/badge/live%20demo-visit-2ea44f)](https://partrita.github.io/stablecoin-tracker/)

<!-- START_dashboard -->

### 📊 Market Overview
*Last Updated: 2026-12-27 03:39:10 (UTC)*

| Total Market Cap | 24h Change | 7d Change |
| :--- | :--- | :--- |
| **$268,004,813,711** | 🟢 +0.04% | 🟢 +0.08% |

### 📈 Charts
| Market Cap History | Market Dominance |
| :---: | :---: |
| ![History](data/stablecoin_marketcap_plot.png) | ![Dominance](data/stablecoin_dominance_plot.png) |

### 📰 Latest News
- [GENIUS Act Stablecoin Rules Start Jan 18, 2027 - Briefs Finance](https://news.google.com/rss/articles/CBMihgFBVV95cUxNdGdYZklNRDlZRUdpQVNTa0cwMDlBWGJhZUJiYWNRY3duNlNBam5lRXhHbGV0RXNQM2U2RENGamhraGFTak1JdFEza3VYWnEtS1BMNGpiZTcyd2xNbXJVZ0N3Um15UGhYbWc2OGFuSWRJTUhZel85LTQxVXFpTUZjV2VoTmdUZw?oc=5) (Sat, 26 Dec 2026 22:57:00 GMT)
- [SBI’s yen stablecoin has ¥32.5 billion and one exchange. On January 6 it reaches Ethereum - Yahoo Finance](https://news.google.com/rss/articles/CBMikgFBVV95cUxNT1JFX0gzd0hQOGQ5cWZnek12T21VWEwwZnF5eHBhNE5TaUdPZjVhNUttWmVMNWxyLVF3VU0wR1BQc2NfVzRLaHNma19mUEY0ZGs2UDFHb2hwN1JPT2xZUjVlcmFNeGt6U3REamFjVENfcVUzbnBrSGZqYWlBMXkwbUtzem0xZU1kWWZmWnNrZ0xwUQ?oc=5) (Sat, 26 Dec 2026 21:59:24 GMT)
- [Deutsche Bank: The Digital Dollar Is Quietly Rewiring Global Finance - The Dark Side Of The Boom](https://news.google.com/rss/articles/CBMiggFBVV95cUxQMERULUZsR3lHQkpVWEdqaTVJQlVXTGJmakR3UUVVblJ3b2stQUF3bWFuX1lXakRlTzZHbmFxMnFXei1TNnNXY1ZLeVJlZ29jeHVxbmFaRVNJWUZDSVJJTXdaNEt1R1p1blJvYVJLdDR5ZjhzQ29XMFY5Mmw5ZXFFMDhn?oc=5) (Sat, 26 Dec 2026 21:31:05 GMT)
- [As Stablecoins Spread Across Blockchains, Payment Providers Inherit the Complexity - KoreaTechDesk](https://news.google.com/rss/articles/CBMihAFBVV95cUxQempvM0lVRDNVdExERi1TVlBnQU1KbWtYaWl0cFo3Snd1TUtDbzhSZnI2Z25TTHAxM2plOFByeDZvSzViOGw3QnVTV1VZMl9ic1kybWtlZUcybVJqRzg0ZXMxcV9DZGZIOHlkdDRjSll2QU1XdDkwR1dZdjAzOGowQkVNaXE?oc=5) (Sat, 26 Dec 2026 21:00:00 GMT)
- [Circle’s USDC falls below half of Solana’s stablecoin market - PrimeXBT](https://news.google.com/rss/articles/CBMijgFBVV95cUxPMG9PbHdfRnZZZ3l0eno5c1AxR3UyQUozYTJqSHU4X2xSdFQ3NDJIZzJaYTM5N0w1QjBPMWE0WjRMQmowX0xGaS1RbDBXTndLc1NmekdZejdSaTZLM3k3UFNfQjZ1SmsySF9sdkVqSG1EODdrZUZsSDdycW1vVGRVMTVqM2RScG8tMWpYVldB?oc=5) (Sat, 26 Dec 2026 17:01:48 GMT)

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
