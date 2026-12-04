"""Unit tests for FYERS broker utility behavior without live credentials."""

from contextlib import redirect_stdout
from io import StringIO
import unittest
from unittest.mock import Mock, patch

import BrokerUtility.broker_platform.fyers.fyers_utility as fyers_utility_module
from BrokerUtility.broker_platform.fyers.fyers_utility import fyers_utitlity


class FyersUtilityOutputTests(unittest.TestCase):
    def test_routine_symbol_and_candle_calls_do_not_print(self):
        broker = object.__new__(fyers_utitlity)
        broker.fetchOHLC = lambda **kwargs: {}
        output = StringIO()

        with redirect_stdout(output), patch.object(fyers_utility_module.time, "sleep"):
            broker.get_option_name("NIFTY", "05-DEC-2026", False, "25000", "CE")
            broker.fetchCandleMultipleStocks(
                ["NIFTY"],
                "2026-12-04 09:15:00",
                "2026-12-04 15:30:00",
                "5minute",
            )

        self.assertEqual(output.getvalue(), "")

    def test_fetch_ohlc_does_not_print_request_on_success(self):
        broker = object.__new__(fyers_utitlity)
        broker.fyers = Mock()
        broker.fyers.history.return_value = {
            "s": "ok",
            "candles": [[1796355900, 100.0, 102.0, 99.0, 101.0, 1000]],
        }
        output = StringIO()

        with redirect_stdout(output), patch.object(
            fyers_utility_module, "_wait_for_fyers_history_slot"
        ):
            broker.fetchOHLC(
                "NIFTY26DECFUT",
                "2026-12-04 09:15:00",
                "2026-12-04 15:30:00",
                "5minute",
                all_data=True,
                market_type="FUT",
            )

        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
