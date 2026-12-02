# Stablecoin Tracker

<!-- START_dashboard -->

### 📊 Market Overview
*Last Updated: 2026-12-01 13:17:09 (UTC)*

| Total Market Cap | 24h Change | 7d Change |
| :--- | :--- | :--- |
| **$269,524,285,753** | 🔴 -0.29% | 🔴 -0.78% |

### 📈 Charts
| Market Cap History | Market Dominance |
| :---: | :---: |
| ![History](data/stablecoin_marketcap_plot.png) | ![Dominance](data/stablecoin_dominance_plot.png) |

### 📰 Latest News
- [ACU Seeks To Preserve CU Flexibility As Fed Implements GENIUS Act - CU Today](https://news.google.com/rss/articles/CBMipAFBVV95cUxOd0xjVnlpOFU1eVBUeGN4Y2FCQW1FdzRaWTlUMmhyeHdaVlpGY21xZW9qSlRRSVNLOVVtYlBwRGJ1N3JlSGpXX0lfXzd5c1A1dklZWmRxdjNnaGNKaGE4dDdpWVY1bHBoMzBjMWhrM0NfZnkySGdYUmxWWWhmTnRnSmtBbVZyN3RrcnB3TDJoeTZ3dzRMLVQ1RVljV3FJY3gxd1Z5aw?oc=5) (Tue, 01 Dec 2026 13:17:01 GMT)
- [AMINA Bank adds institutional access to Open USD stablecoin - ATM Marketplace](https://news.google.com/rss/articles/CBMinAFBVV95cUxPb3k3RVBXQ0txVndTdFpUZ3NIV1F0NUtGT3o2bXJuRk9FLVlPWGV1bUIwdDFZcjRmVGNTLTY3TXExbEhCYkJfVEZXWFAyQ29hQXZZZzAzSnZIYm1XbEtRcWwwRS1Eb3FKb0sxaDNUVUpRZG9lTy1EWFNKM2RfMWZpd2J0NzFfaVBrbXdjRnZ1TFBnOEJ6c3cwVW1YLTg?oc=5) (Tue, 01 Dec 2026 13:09:04 GMT)
- [Binance eyes a comeback in the Philippines with a $29.7 billion stablecoin opportunity - CryptoSlate](https://news.google.com/rss/articles/CBMirwFBVV95cUxNMDdEcjNkRkxCclZIWkhxQ01MbEZpX29UWC1pc3ZrNDFqYzJHYnA5Y19TcWtxQURUa0c3YTZBSzg4QzJpcDdOaDczOC1vT1lGelhxUm9qUU85T3ZGLUlQTnpkLWtnUkdJU1Y1bEd3bXlJVldwTGZBaV9aZ2M1WHVpbUdubzNFTFZmYmFhYmRUUVZ4YkR2V2xiNnp4TlI2djRBZWpsSERCMlJXTTI5Rjdj?oc=5) (Tue, 01 Dec 2026 12:50:40 GMT)
- [Toss Bank tests USDC transfers with Zodia - The Paypers](https://news.google.com/rss/articles/CBMisgFBVV95cUxNZFBna2FLTEFRc0x6MGVWR0tDSVJDeThOekhaN193alB6el9HTGVHaHo5U1ZCRGwtNVdGcGg3Y3dxM2NROWlJNVp0WGwwYnNnMDB1d25uTUQwcHJWcnVoU2FYNjNQSWdwLVFSQm50T1pqZEZoSWJvQ0dxRXR4dU5oVTVfRUVOUldvbVprZ0hLVVVESVZLZkRFY3dkODhMVVZzU2M5YnZha3d1UTB0Tl85eUNB?oc=5) (Tue, 01 Dec 2026 12:19:59 GMT)
- [Netmarble, Kakao Team Up to Build Won-Backed Stablecoin Payments for Video Games - BigGo Finance](https://news.google.com/rss/articles/CBMidkFVX3lxTE5yMnZrQ3B4NHNNZU0ybnl1UkNxazFndGJ1VENHd2l5NEJNRXRWbkpFTGxnR2lyZ0dPMnlOUnE1di10dWRqdjdIdi1EWVp4c19CQzdtUVlxdUU4Rkc3b0xQNEthS0ZkQWlmbVVhUTllU1lMeUNaLVE?oc=5) (Tue, 01 Dec 2026 11:35:00 GMT)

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
