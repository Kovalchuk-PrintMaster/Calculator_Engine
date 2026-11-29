"""Stage N4: offset and wide format in the answer of calculator.engine_quote.v0_1 (K214, synthetic, K73)."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest

from calculator_engine.pricing_v1 import load, policies as pol
from calculator_engine.pricing_v1.data import CalculatorData
from calculator_engine.pricing_v1.prices import offset_total, wide_format_total
from calculator_engine.pricing_v1.subcontract import (
    ROUNDING_RANGES,
    quote_offset,
    quote_wide_format,
)

DATA_DIR = Path(__file__).resolve().parents[2] / "fixtures" / "pricing_v1" / "library_calculator_v0"
TUESDAY = date(2026, 12, 1)


@pytest.fixture(scope="module")
def data() -> CalculatorData:
    return load(DATA_DIR)


def test_offset_is_twice_the_five_day_grid_rounded(data: CalculatorData) -> None:
    answer = quote_offset(data, "OFS-0001", [1000], order_date=TUESDAY)
    item = answer["items"][0]
    want = pol.round_with_ranges(round(offset_total(data, "OFS-0001", "5d", 1000) * 2, 2), ROUNDING_RANGES)
    assert answer["status"] == "ok"
    assert item["price_total"] == want
    assert item["checks"][0]["rule"] == "POL-0004"
    assert item["ready_date_from"] == "2026-12-08"
    assert len(answer["assumptions"]) == 2


def test_offset_run_above_the_grid_is_blocked_not_an_error(data: CalculatorData) -> None:
    answer = quote_offset(data, "OFS-0001", [1000, 10**7], order_date=TUESDAY)
    assert answer["status"] == "partly_blocked"
    assert [i["run"] for i in answer["items"]] == [1000]
    assert answer["blocked"][0]["rule"] == "OFS-0001"


def test_wide_format_is_twice_the_three_day_rate(data: CalculatorData) -> None:
    item = quote_wide_format(data, "2x1", 1, order_date=TUESDAY)["items"][0]
    want = pol.round_with_ranges(round(wide_format_total(data, "2x1", 1, "3d") * 2, 2), ROUNDING_RANGES)
    assert item["price_total"] == want
    assert item["ready_date_from"] == "2026-12-03"


def test_wide_format_wider_than_the_printer_is_out_of_bounds(data: CalculatorData) -> None:
    answer = quote_wide_format(data, "2x2", 1)
    assert answer["status"] == "out_of_bounds"
    assert answer["items"] == []
    assert answer["blocked"][0]["text_uk"]


def test_client_mode_hides_the_manager_fields(data: CalculatorData) -> None:
    assert "manager_only" not in quote_offset(data, "OFS-0001", [1000])["items"][0]
    assert "manager_only" in quote_offset(data, "OFS-0001", [1000], mode="manager")["items"][0]
