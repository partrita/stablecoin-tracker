"""Offline unit tests for src/fetch_daily_data.py.

Run with: uv run python -m unittest discover -s tests -v
No network access is needed: every parser is exercised against fixtures.
"""

import json
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import fetch_daily_data as fetcher  # noqa: E402


class NameNormalizationTests(unittest.TestCase):
    def test_known_slug_uses_display_name(self):
        self.assertEqual(fetcher.normalize_name("usd-coin"), "USDC")
        self.assertEqual(fetcher.normalize_name("falcon-finance"), "Falcon USD")

    def test_unknown_slug_is_title_cased(self):
        self.assertEqual(fetcher.normalize_name("united-stables"), "United Stables")

    def test_formula_injection_is_escaped(self):
        self.assertEqual(fetcher.sanitize_csv_value("=HYPERLINK()"), "'=HYPERLINK()")
        self.assertEqual(fetcher.sanitize_csv_value("  @cmd"), "'@cmd")
        self.assertEqual(fetcher.sanitize_csv_value("Tether"), "Tether")


class CoinGeckoApiParserTests(unittest.TestCase):
    def test_rows_keep_display_names_and_order(self):
        payload = [
            {"id": "tether", "market_cap": 100.0},
            {"id": "usd-coin", "market_cap": 50.0},
            {"id": "new-coin", "market_cap": 1.0},
        ]
        rows = fetcher.parse_coingecko_api(payload)
        self.assertEqual(
            [row["coin_name"] for row in rows], ["Tether", "USDC", "New Coin"]
        )
        self.assertEqual([row["market_cap"] for row in rows], [100.0, 50.0, 1.0])

    def test_unusable_entries_are_skipped(self):
        payload = [
            {"id": "tether", "market_cap": None},
            {"id": None, "market_cap": 10},
            {"id": "usd-coin", "market_cap": "42.5"},
            "not-a-dict",
        ]
        rows = fetcher.parse_coingecko_api(payload)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["coin_name"], "USDC")

    def test_at_most_ten_rows(self):
        payload = [{"id": f"coin-{i}", "market_cap": 100 - i} for i in range(15)]
        self.assertEqual(len(fetcher.parse_coingecko_api(payload)), fetcher.TOP_N)

    def test_bad_payload_raises(self):
        with self.assertRaises(ValueError):
            fetcher.parse_coingecko_api({"error": "429 Too Many Requests"})
        with self.assertRaises(ValueError):
            fetcher.parse_coingecko_api([])


class DefiLlamaParserTests(unittest.TestCase):
    def test_only_usd_pegged_assets_are_kept_and_sorted(self):
        payload = {
            "peggedAssets": [
                {
                    "name": "Tether",
                    "symbol": "USDT",
                    "gecko_id": "tether",
                    "pegType": "peggedUSD",
                    "circulating": {"peggedUSD": 200.0},
                },
                {
                    "name": "USD Coin",
                    "symbol": "USDC",
                    "gecko_id": "usd-coin",
                    "pegType": "peggedUSD",
                    "circulating": {"peggedUSD": 300.0},
                },
                {
                    "name": "Euro Coin",
                    "symbol": "EURC",
                    "gecko_id": "euro-coin",
                    "pegType": "peggedEUR",
                    "circulating": {"peggedEUR": 999.0},
                },
                {
                    "name": "SKY Dollar",
                    "symbol": "USDS",
                    "gecko_id": "usds",
                    "pegType": "peggedUSD",
                    "circulating": {"peggedUSD": 100.0},
                },
            ]
        }
        rows = fetcher.parse_defillama(payload)
        self.assertEqual([row["coin_name"] for row in rows], ["USDC", "Tether", "USDS"])

    def test_asset_without_gecko_id_falls_back_to_symbol(self):
        payload = {
            "peggedAssets": [
                {
                    "name": "Unlisted Dollar",
                    "symbol": "ULD",
                    "gecko_id": None,
                    "pegType": "peggedUSD",
                    "circulating": {"peggedUSD": 5.0},
                }
            ]
        }
        rows = fetcher.parse_defillama(payload)
        self.assertEqual(rows[0]["coin_name"], "ULD")

    def test_bad_payload_raises(self):
        with self.assertRaises(ValueError):
            fetcher.parse_defillama([])
        with self.assertRaises(ValueError):
            fetcher.parse_defillama({"peggedAssets": "nope"})


class CoinGeckoHtmlParserTests(unittest.TestCase):
    def _page(self, rows):
        body = "".join(rows)
        return f"<html><body><table><tbody>{body}</tbody></table></body></html>"

    def _row(self, slug, market_cap):
        props = json.dumps({"coin_name": slug}).replace('"', "&quot;")
        # star cell + 9 filler cells, so market cap lands on index 10 (real page)
        cells = "".join("<td>0</td>" for _ in range(9))
        return (
            "<tr>"
            f'<td><i class="fa-star" data-analytics-event-properties="{props}"></i></td>'
            f"{cells}"
            f'<td data-sort="{market_cap}">${market_cap}</td>'
            "</tr>"
        )

    def test_legacy_html_rows_are_parsed(self):
        html = self._page(
            [self._row("tether", 1000.0), self._row("usd-coin", "not-a-number")]
        )
        rows = fetcher.parse_coingecko_html(html)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["coin_name"], "Tether")
        self.assertEqual(rows[0]["market_cap"], 1000.0)

    def test_missing_table_raises(self):
        with self.assertRaises(ValueError):
            fetcher.parse_coingecko_html("<html><body>403 Forbidden</body></html>")


class SourceFallbackTests(unittest.TestCase):
    def test_falls_through_to_the_next_source(self):
        def broken():
            raise RuntimeError("403 Client Error: Forbidden")

        def works():
            return [{"coin_name": "Tether", "market_cap": 1.0}]

        with mock.patch.object(
            fetcher, "SOURCES", [("broken", broken), ("works", works)]
        ):
            rows = fetcher.collect_rows()
        self.assertEqual(rows[0]["coin_name"], "Tether")

    def test_all_sources_failing_raises(self):
        def broken():
            raise RuntimeError("403 Client Error: Forbidden")

        with mock.patch.object(fetcher, "SOURCES", [("broken", broken)]):
            with self.assertRaises(RuntimeError):
                fetcher.collect_rows()


if __name__ == "__main__":
    unittest.main()
