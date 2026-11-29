"""Stage N2.A3: leaflets and flyers v0 in the answer of calculator.engine_quote.v0_1 (synthetic K73, assumptions K194)."""

from __future__ import annotations

from datetime import date

import pytest

from calculator_engine.pricing_v1 import cli, load
from calculator_engine.pricing_v1.data import CalculatorData, UnknownId
from calculator_engine.pricing_v1.leaflet import quote_leaflet, quote_leaflet_variant
from calculator_engine.pricing_v1.sheet_product import sborka_total

TUESDAY = date(2026, 12, 1)


@pytest.fixture(scope="module")
def data() -> CalculatorData:
    return load(cli.DEFAULT_DATA)


@pytest.mark.parametrize(("size", "run", "want"), [((105, 148), 16, 38.38), ((148, 210), 100, 410.4),
                                                   ((210, 297), 1000, 6534.0)])
def test_the_sborka_comparison_reproduces_refs_020_022(data: CalculatorData, size: tuple, run: int, want: float) -> None:
    assert sborka_total(data, size, run, "MAT-0003", "PRN-0001", []) == pytest.approx(want, rel=0.005)


def test_an_a6_flyer_is_twice_its_cost_above_300(data: CalculatorData) -> None:
    answer = quote_leaflet(data, "105 x 148", "MAT-0003", "PRN-0001", [500], mode="manager", order_date=TUESDAY)
    item = answer["items"][0]
    assert answer["status"] == "ok"
    assert item["layout"]["per_sheet"] == 8 and item["layout"]["sheets"] == 63
    assert item["price_exact"] == pytest.approx(2 * item["manager_only"]["cost"], abs=0.01)
    assert item["price_total"] == 2050.0
    assert item["checks"][0]["flag"] == "in_corridor"
    assert item["term"].startswith("standard - 2-3")
    assert not [c for c in item["components"] if c["kind"] == "operation"]


def test_a_small_run_is_raised_to_three_times_sborka_cor_0003(data: CalculatorData) -> None:
    item = quote_leaflet(data, "105 x 148", "MAT-0003", "PRN-0001", [100], mode="manager", order_date=TUESDAY)["items"][0]
    assert item["layout"]["sheets"] == 13
    assert item["price_exact"] == pytest.approx(3 * item["manager_only"]["comparison"]["sborka"], abs=0.01)
    assert item["price_total"] == 750.0
    assert item["checks"][0]["flag"] == "raised_to_floor"


def test_two_sides_cost_more_than_one(data: CalculatorData) -> None:
    one = quote_leaflet_variant(data, "LFV-0001", [100], order_date=TUESDAY)["items"][0]["price_total"]
    two = quote_leaflet_variant(data, "LFV-0002", [100], order_date=TUESDAY)["items"][0]["price_total"]
    assert two > one


def test_every_shown_digital_variant_is_priced_inside_the_corridor(data: CalculatorData) -> None:
    for variant in ("LFV-0001", "LFV-0002", "LFV-0003", "LFV-0004", "LFV-0005", "LFV-0006"):
        answer = quote_leaflet_variant(data, variant, [50, 500], order_date=TUESDAY)
        assert answer["status"] == "ok", variant
        assert [i["checks"][0]["flag"] for i in answer["items"]] == ["raised_to_floor", "in_corridor"]


def test_the_offset_flyer_goes_by_its_grid(data: CalculatorData) -> None:
    answer = quote_leaflet_variant(data, "LFV-0007", order_date=TUESDAY)
    assert answer["items"][0]["layout"] == {"engine": "subcontractor", "grid": "OFS-0002"}
    assert answer["items"][0]["run"] == 1000
    assert any(a.startswith("LFV-0007:") for a in answer["assumptions"])


def test_the_booklet_with_two_folds_is_priced_but_never_as_a_working_price(data: CalculatorData) -> None:
    answer = quote_leaflet_variant(data, "LFV-0008", [100], order_date=TUESDAY)
    item = answer["items"][0]
    assert answer["status"] == "ok" and item["working_price"] is False
    assert any(c["ref"] == "OPS-0014" for c in item["components"])
    assert any(c["flag"] == "synthetic_operation_not_a_working_price" for c in item["checks"])
    assert quote_leaflet_variant(data, "LFV-0001", [100], order_date=TUESDAY)["items"][0]["working_price"] is True
    with pytest.raises(UnknownId):
        quote_leaflet_variant(data, "LFV-9999")


def test_the_command_quotes_leaflets_by_variant_and_by_parameters(data: CalculatorData) -> None:
    by_variant = cli.quote(data, {"request_id": "l1", "ready_variant": "LFV-0001", "runs": [100],
                                  "order_date": "2026-12-01"}, "abc")
    by_params = cli.quote(data, {"request_id": "l2", "runs": [100], "order_date": "2026-12-01",
                                 "parameters": {"product": "leaflet", "size": "105 x 148", "material": "MAT-0003",
                                                "print": "PRN-0001"}}, "abc")
    assert by_variant["items"][0]["price_total"] == by_params["items"][0]["price_total"] == 750.0
    assert by_variant["ready_variant"] == "LFV-0001"
