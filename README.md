# Stablecoin Tracker

<!-- START_dashboard -->

### 📊 Market Overview
*Last Updated: 2026-12-02 21:43:08 (UTC)*

| Total Market Cap | 24h Change | 7d Change |
| :--- | :--- | :--- |
| **$269,800,173,565** | 🟢 +0.10% | 🔴 -0.68% |

### 📈 Charts
| Market Cap History | Market Dominance |
| :---: | :---: |
| ![History](data/stablecoin_marketcap_plot.png) | ![Dominance](data/stablecoin_dominance_plot.png) |

### 📰 Latest News
- [Jamaica Eyes JAM-DEX Rule for Stablecoin Cash-Outs and Spending - The Defiant](https://news.google.com/rss/articles/CBMiqAFBVV95cUxOaHJwYWVGcldmcTlRMktqalB6dFF1ejQxUGlxNzFaUzhZc2ZCMWNfWDRtMUZBOGJncXhiaG45ZlZJZWNRdU9mMXY4d2xsQ2FjemdkOFp4cE11bTVCdWlNMlgxX3pBalNkM1cyUzhaT0p4YlRLM2JWNEt1amFnbUZZTEVzUEJLaWwtb3pBeHFBZTV5NjZyMzBXTlZ3SVpmbEM5QTZweWhNWE4?oc=5) (Wed, 02 Dec 2026 21:28:17 GMT)
- [US Stablecoin Regulation: The Race to Meet the GENIUS Act 2027 Deadline - FF News](https://news.google.com/rss/articles/CBMirAFBVV95cUxOOTRIM0dNUEdDOF9BNVh4enhIeERfQWNkOHhYcm9uZWwtckZMaFF1MWZKTEViZXRuT1J1QVFldEw1TXJ3WWdVN0t5ZWgtV0RhUEJDQkhhZERIRE5jLXBUVEFVMTdxSjV0c1FTVF91VWlLaDhTVUpfWnU4elNRQ3ZoUG1uRS1nQjE5U0Y3V3h3dXEwS1RuSkFkMTZlYmhNQmxPV3haTC1sNi1PUmx2?oc=5) (Wed, 02 Dec 2026 21:14:59 GMT)
- [Why Coinbase took its stablecoin rewards case to the Fed - TradingView](https://news.google.com/rss/articles/CBMivAFBVV95cUxPaWJkTC1RSS04LVJIeVVvNVNRaDNfcUwtYXVrQkh0SlVLOGJrTnp3a3NOd05jTnRoamRPVzBGVDN1Sko0U3NuRW9neTZwa3YxV1IySTh3STNIZkkzeXludWxSUnNFdzNycndrRnFmNmp3UDVhbXhmWGhpTU5aTF9PWlhYLW52WkFjeHAzQTYzODBaRTBGcTBsN1RHZ1JoYlByV19iSmc0aWV1cVZucnJheHNvdWNrQ1Jmb2RCQw?oc=5) (Wed, 02 Dec 2026 20:18:37 GMT)
- [Aptos stablecoin supply tops $1 billion as USDC and USDT surge - Crypto Briefing](https://news.google.com/rss/articles/CBMidEFVX3lxTE9lbFUyYUhUUUh5elUxZi0yZHptaFQyQ3BOdmdXMUFKZExiYnFGbjBEbTBFWDU1akExQThCbFJDX2twXzFUaF92a0FoZFFtdEdGN0RXMGxBSmdzeWl5SWFiWXhLYzcyVERhQ19yRmdEVU9yOF9m?oc=5) (Wed, 02 Dec 2026 20:04:58 GMT)
- [Bank groups urge Fed to ease stablecoin capital rules - Crypto News](https://news.google.com/rss/articles/CBMibkFVX3lxTFBITmZkVnNKX19objZ2aDRUbC0zTGJ1WFZXcGtHSEcwb3FQQlhCT2ZIM1hhVWFZX2x4SXdzeUc1cmZtUElfMUl2YjJEMWctS2NpZ3J4ajY5X2QxX2l1cTZxaGZBMW9EdzdOVWtpV0tB?oc=5) (Wed, 02 Dec 2026 19:56:29 GMT)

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
