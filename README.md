# Stablecoin Tracker

<!-- START_dashboard -->

### 📊 Market Overview
*Last Updated: 2026-11-29 04:47:50 (UTC)*

| Total Market Cap | 24h Change | 7d Change |
| :--- | :--- | :--- |
| **$270,612,373,610** | 🔴 -0.06% | 🔴 -0.11% |

### 📈 Charts
| Market Cap History | Market Dominance |
| :---: | :---: |
| ![History](data/stablecoin_marketcap_plot.png) | ![Dominance](data/stablecoin_dominance_plot.png) |

### 📰 Latest News
- [3 Japanese Financial Stocks Tied To Stablecoin Rails Investors Should Watch - Yahoo Finance](https://news.google.com/rss/articles/CBMingFBVV95cUxNa3RfSW5DSzllR2ZRcFczNzRTbVlmTFEtYWJtM0NoWTRrWnBQOHZIWkI3b0RBYVU1NXVyc2g1RXJVOVBoclJMSllYdEIyY2FwdXNSczA5U0p3RUN2QS1SemN3ME9BSFRHa1VTenpFTFhBeFdWYWJDSXZTNzlDUGlVYTk5Nl81TkJKeTZtdUJRVWhtM2MyX0tmRGdUc1FfZw?oc=5) (Sun, 29 Nov 2026 04:10:00 GMT)
- [Ukraine passes crypto tax bill, leaving a question for stablecoin recipients - CryptoSlate](https://news.google.com/rss/articles/CBMiogFBVV95cUxOWkZqZ0RnampuUkgtWDNBVEJyUXhCcDVpY0pRV0VZVzFuUk1WQWFYUEpCXzZDTmxQLVA0Q3JHa05RWlZaOE95X0hzT1FVUEJiQURkNXhmbmhrT2h6SmJWNWNqZ201X1U1Z3hMOXFpQ0ZCeUp4Y1JxcWZIZWh6MEJ1YlRYdUhYLUZxVWVCU3RocGQ1bV9fN3Z1Rng3RTNOVjJDZlE?oc=5) (Sat, 28 Nov 2026 23:30:29 GMT)
- [Bank of Japan maps stablecoin links to central bank money - Cryptonews](https://news.google.com/rss/articles/CBMifkFVX3lxTE5KTVJOTGpxb0tGSm5xY1Y2bUxSa3laWFFyNVBpa3RnUmpxUlV1WTJ4R2tyM1pMOF9vLVh0NjAzX1FObWNlNHU5SUZXZmNsbExyMzNPbzIzd2lWSWkzQmpaX2JiU2xEVmIyckV0UE9aLXB5eFotNl9zbFBjNFIwdw?oc=5) (Sat, 28 Nov 2026 23:21:03 GMT)
- [Trumps’ Crypto Token Sinks 50% as Billionaire Ups Attack - Bloomberg.com](https://news.google.com/rss/articles/CBMitAFBVV95cUxPd0hoekpQejZBQm1kR3pDUGRUYVBMZlhjb1EyTnpNWkxNVWpPeVlDQ2Q5VHphSTVrX0IzMzhqMThBTFR0aGd5SjB3X3Z1d1ZJbFpYeGIwRGRzUTdjc1BmU3FBUW9UaEZ0WkYtc09RVENzelJhZTVzTU1aNG15UXh0eEtqX0lNQWVlaHBfRk1QR3ZGVllXZms2R25EV01Mc0J6RDhMYVRaMjJWMlZTdlJGdzluTkw?oc=5) (Sat, 28 Nov 2026 20:27:25 GMT)
- [Norwegian Digital Asset Platform NBX Teams Up with Visa for Stablecoin linked Payments Card - Crowdfund Insider](https://news.google.com/rss/articles/CBMi1wFBVV95cUxQV3dqN0FFcXZVeVEtN180eVVSUEIxYUhQR1Z6emZ1QnBOalVjTkY1bTBCZ193VzBISDZ0TXZ0elIxdm5RSlFkQUhaODJIUGNFMEh6Zi1kb1FJcHc2OGpzMmJRMi1yTzVtQW1YcGg3SnFha3huc3BXVjgxQ0NHeE94RXphQ09kYjZEYWRTc3hvdzlxb3ZRRFdqZTFTaXBGQnNzaVZOTnhsdDVvTXdoWHNfTmFGNlhtc2EtLWlfd0NkY1FveW45bjNZcUltTWNjRWtCNXRxc19lNA?oc=5) (Sat, 28 Nov 2026 18:44:05 GMT)

<!-- END_dashboard -->

주요 스테이블코인의 시가총액(Market Cap) 변화를 추적하고 시각화하는 프로젝트입니다.
매일 자동으로 CoinGecko 데이터를 수집하여 시장 흐름을 한눈에 파악할 수 있습니다.

## 📂 프로젝트 구조

- **`data/`**: 수집된 데이터(`csv`)와 시각화 결과물(`png`)이 저장되는 폴더입니다.
- **`src/`**: 데이터 수집 및 시각화 스크립트가 위치합니다.
    - `fetch_daily_data.py`: 현재 시점의 상위 10개 스테이블코인 시가총액을 가져와 CSV에 추가합니다.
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

- **Cloudscraper 적용**: 일반적인 요청과 달리 실제 브라우저처럼 위장하여 Cloudflare 봇 감지를 우회합니다.
- **안전한 수집**: CoinGecko의 IP 차단을 방지하기 위해 요청 간에 적절한 대기 시간(`time.sleep`)을 둡니다.
- **데이터 인코딩**: CSV 파일은 엑셀 호환성을 위해 `utf-8-sig` 인코딩(또는 호환 형식)을 사용합니다.
