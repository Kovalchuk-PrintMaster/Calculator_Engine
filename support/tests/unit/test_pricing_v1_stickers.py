"""Stage N2.A2: stickers v0 in the answer of calculator.engine_quote.v0_1 (K123, synthetic K73, assumptions K194)."""

from __future__ import annotations

import io
import json
from datetime import date

import pytest

from calculator_engine.pricing_v1 import cli, load, policies as pol
from calculator_engine.pricing_v1.data import CalculatorData
from calculator_engine.pricing_v1.prices import operation_cost
from calculator_engine.pricing_v1.sticker import (
    ROUNDING_RANGES,
    StickerRequestError,
    parse_size,
    quote_sticker,
    quote_sticker_variant,
    sborka_sticker_total,
)

TUESDAY = date(2026, 12, 1)


@pytest.fixture(scope="module")
def data() -> CalculatorData:
    return load(cli.DEFAULT_DATA)


def test_sizes_are_read_as_rectangles_or_rounds() -> None:
    assert parse_size("50 x 50") == ((50.0, 50.0), "rectangle")
    assert parse_size("100×70") == ((100.0, 70.0), "rectangle")
    assert parse_size("d 40") == ((40.0, 40.0), "round")
    assert parse_size("own, up to 100 x 100") == ((100.0, 100.0), "figured")
    assert parse_size("210 x 297 sheet") == ((210.0, 297.0), "sheet")
    with pytest.raises(StickerRequestError):
        parse_size("big")


def test_the_cut_alone_reproduces_sborka_refs_034_037(data: CalculatorData) -> None:
    # REF-034..037: the plotter cut of a 50 x 50 sticker for 10, 100, 1000, 5000 pieces.
    for run, want in ((10, 20.58), (100, 33.12), (1000, 331.20), (5000, 1656.00)):
        assert operation_cost(data, "OPS-0011", run, 1) == pytest.approx(want, abs=0.02)


def test_a_large_run_is_twice_its_cost_rounded(data: CalculatorData) -> None:
    answer = quote_sticker(data, "50 x 50", "MAT-0026", "PRN-0001", [1000], mode="manager", order_date=TUESDAY)
    item = answer["items"][0]
    assert answer["status"] == "ok"
    assert item["layout"]["per_sheet"] == 40
    assert item["layout"]["sheets"] == 26  # ceil((1000 + 4) / 40)
    parts = {c["ref"]: c["amount"] for c in item["components"]}
    assert item["manager_only"]["cost"] == pytest.approx(parts["MAT-0026"] + parts["PRN-0001"] + parts["OPS-0011"])
    assert item["price_exact"] == pytest.approx(2 * item["manager_only"]["cost"], abs=0.01)
    assert item["price_total"] == pol.round_with_ranges(item["price_exact"], ROUNDING_RANGES)
    assert item["price_total"] == 2700.0
    assert item["ready_date_from"] == "2026-12-03" and item["ready_date_to"] == "2026-12-04"
    assert item["checks"][0] == {"rule": "POL-0004", "flag": "in_corridor", "needs_confirmation": False}
    assert len(answer["assumptions"]) == 5


def test_a_small_run_is_raised_to_three_times_sborka_cor_0002(data: CalculatorData) -> None:
    # The owner 2026-11-30 00:44 (section 45): stickers 3-4 x sborka up to 300 pcs, like business cards.
    answer = quote_sticker(data, "50 x 50", "MAT-0026", "PRN-0001", [100, 300, 301], mode="manager",
                           order_date=TUESDAY)
    small, edge, above = answer["items"]
    for item in (small, edge):
        sborka = item["manager_only"]["comparison"]["sborka"]
        assert item["price_exact"] == pytest.approx(3 * sborka, abs=0.01)
        assert item["price_total"] >= item["price_exact"]  # up only after the raise
        assert item["checks"][0]["flag"] == "raised_to_floor"
        assert any(c["ref"] == "POL-0004" for c in item["components"])
    assert small["price_total"] == 550.0
    assert not any(c["ref"] == "POL-0004" for c in above["components"])


def test_the_price_per_piece_falls_with_the_run(data: CalculatorData) -> None:
    answer = quote_sticker(data, "50 x 50", "MAT-0027", "PRN-0001", [10, 100, 500, 1000], order_date=TUESDAY)
    per_piece = [i["price_per_piece"] for i in answer["items"]]
    assert per_piece == sorted(per_piece, reverse=True)
    assert all("manager_only" not in i for i in answer["items"])


def test_the_sborka_comparison_stays_inside_the_corridors(data: CalculatorData) -> None:
    for size in ("50 x 50", "d 40", "100 x 70"):
        for run, low, high in ((500, 1, 3), (100, 3, 4)):
            sborka = sborka_sticker_total(data, parse_size(size)[0], run, "MAT-0026", "PRN-0001")
            item = quote_sticker(data, size, "MAT-0026", "PRN-0001", [run], order_date=TUESDAY)["items"][0]
            assert low * sborka - 0.01 <= item["price_total"] <= high * sborka


def test_a_round_sticker_names_its_assumption(data: CalculatorData) -> None:
    answer = quote_sticker_variant(data, "SKV-0003", order_date=TUESDAY)
    assert answer["items"][0]["layout"]["shape"] == "round"
    assert any("round sticker" in a for a in answer["assumptions"])
    assert any(a.startswith("SKV-0003:") for a in answer["assumptions"])


def test_synthetic_operations_give_a_price_that_is_never_a_working_one(data: CalculatorData) -> None:
    # OPS-0012 (figured) and OPS-0013 (a sheet of stickers) come from the analyst's notes (СИНТЕТИКА, K73).
    for variant, op in (("SKV-0005", "OPS-0012"), ("SKV-0006", "OPS-0013")):
        answer = quote_sticker_variant(data, variant, order_date=TUESDAY)
        item = answer["items"][0]
        assert answer["status"] == "ok" and item["working_price"] is False
        assert any(c["ref"] == op for c in item["components"])
        assert {"rule": "K73", "flag": "synthetic_operation_not_a_working_price",
                "needs_confirmation": True} in item["checks"]
        assert any("not a working one" in a for a in answer["assumptions"])
    assert quote_sticker_variant(data, "SKV-0001", order_date=TUESDAY)["items"][0]["working_price"] is True


def test_hidden_variants_are_answers_without_a_price(data: CalculatorData) -> None:
    for variant in ("SKV-0007", "SKV-0008"):
        for mode in ("client", "manager"):
            answer = quote_sticker_variant(data, variant, mode=mode, order_date=TUESDAY)
            assert answer["status"] == "out_of_bounds" and answer["items"] == []
    client = quote_sticker_variant(data, "SKV-0007")["blocked"][0]["text_uk"]
    manager = quote_sticker_variant(data, "SKV-0007", mode="manager")["blocked"][0]["text_uk"]
    assert "white print" not in client and "white print" in manager


def test_a_sticker_larger_than_the_sheet_is_blocked_not_an_error(data: CalculatorData) -> None:
    answer = quote_sticker(data, "500 x 500", "MAT-0026", "PRN-0001", [10])
    assert answer["status"] == "out_of_bounds"
    assert answer["blocked"][0]["rule"] == "geometry EQP-0001"


def test_only_a_sticker_film_is_accepted(data: CalculatorData) -> None:
    with pytest.raises(StickerRequestError):
        quote_sticker(data, "50 x 50", "MAT-0003", "PRN-0001", [100])


def test_the_command_quotes_stickers_by_variant_and_by_parameters(data: CalculatorData) -> None:
    by_variant = cli.quote(data, {"request_id": "s1", "ready_variant": "SKV-0001", "runs": [100],
                                  "order_date": "2026-12-01"}, "abc")
    by_params = cli.quote(data, {"request_id": "s2", "runs": [100], "order_date": "2026-12-01",
                                 "parameters": {"product": "sticker", "size": "50 x 50", "material": "MAT-0026",
                                                "print": "PRN-0001"}}, "abc")
    assert by_variant["items"][0]["price_total"] == by_params["items"][0]["price_total"] == 550.0
    assert by_variant["contract"] == "calculator.engine_quote.v0_1"
    assert by_variant["ready_variant"] == "SKV-0001"
    assert "rollout" in by_variant["data_revisions"]


@pytest.mark.parametrize("request_", [
    {"request_id": "x", "runs": [100], "ready_variant": "SKV-9999"},
    {"request_id": "x", "runs": [100], "parameters": {"product": "sticker", "size": "50 x 50"}},
    {"request_id": "x", "runs": [100], "parameters": {"product": "sticker", "size": "big", "material": "MAT-0026",
                                                      "print": "PRN-0001"}},
    {"request_id": "x", "runs": [100], "parameters": {"product": "sticker", "size": "50 x 50", "material": "MAT-0003",
                                                      "print": "PRN-0001"}},
])
def test_bad_sticker_requests_are_answers_not_crashes(monkeypatch: pytest.MonkeyPatch, request_: dict) -> None:
    monkeypatch.setattr(cli, "engine_revision", lambda: "abc")
    out = io.StringIO()
    assert cli.main(["quote"], stdin=io.StringIO(json.dumps(request_)), stdout=out) == 2
    assert json.loads(out.getvalue())["status"] == "bad_request"


def test_the_a4_sheet_price_falls_with_the_run_on_the_sborka_tiers(data: CalculatorData) -> None:
    # The owner 2026-12-02 23:10 (Blueprint words 75, answer 113): a temporary base on sborka.ua's progression (TD-089).
    runs = [1, 4, 5, 9, 10, 15, 16, 18, 19, 20, 49, 50, 97, 98, 99, 100, 835, 836, 999, 1000]
    answer = quote_sticker_variant(data, "SKV-0006", runs=runs, order_date=TUESDAY)
    per_sheet = {i["run"]: i["price_per_piece"] for i in answer["items"]}
    totals = {i["run"]: i["price_total"] for i in answer["items"]}
    # The measured tier starts and the bot's buttons 1/5/10/20 are exact; 19, 98-99 and 836-999 are capped at the next tier.
    assert {r: per_sheet[r] for r in (1, 4, 5, 9, 10, 15, 16, 18, 20, 49, 50, 97, 100, 835, 1000)} == {
        1: 150.0, 4: 150.0, 5: 147.53, 9: 147.53, 10: 145.07, 15: 145.07, 16: 142.25, 18: 142.25, 20: 128.31,
        49: 128.31, 50: 125.93, 97: 125.93, 100: 122.19, 835: 122.19, 1000: 102.15}
    assert totals[1] == 150.0 and totals[5] == 737.65 and totals[10] == 1450.7 and totals[20] == 2566.2
    assert totals[19] == totals[20] and per_sheet[19] == 135.06
    assert totals[98] == totals[99] == totals[100] == 12219.0
    assert totals[836] == totals[999] == totals[1000] == 102150.0 and totals[835] == 102028.65
    assert all(totals[a] <= totals[b] for a, b in zip(runs, runs[1:], strict=False))  # a larger run never costs less in total
    assert any("ТИМЧАСОВА БАЗА" in a and "words 75" in a for a in answer["assumptions"])


def test_without_run_tiers_the_owner_price_stays_flat() -> None:
    from calculator_engine.pricing_v1.sticker import owner_price_per_unit, owner_run_total

    assert owner_price_per_unit(150, None, 1000) == 150.0
    assert owner_price_per_unit(150, [{"from_run": 5, "factor": 0.9671}], 4) == 150.0
    assert owner_price_per_unit(150, [{"from_run": 5, "factor": 0.9671}], 5) == 145.07  # half up, not 145.06
    assert owner_run_total(150, None, 30) == (4500.0, 150.0)


def test_sheet_formats_follow_the_owners_base_a3_300_a4_150_a5_75(data: CalculatorData) -> None:
    # The owner 2026-12-02 23:34 (Blueprint words 77): A3 300, A4 150, A5 75 and so on, halving (agreed, words 79-80).
    from calculator_engine.pricing_v1.sticker import sticker_sheet_format_price as price

    one_a4 = {"A3": 1, "A4": 1, "A5": 2, "A6": 4, "A7": 8}
    per_unit = {f: price(data, f, n)["price_per_unit"] for f, n in one_a4.items()}
    assert per_unit == {"A3": 300.0, "A4": 150.0, "A5": 75.0, "A6": 37.5, "A7": 18.75}
    assert price(data, "A3", 1)["a4_sheets"] == 2 and price(data, "A3", 1)["price_total"] == 300.0


def test_a_smaller_format_rounds_up_to_whole_a4_sheets(data: CalculatorData) -> None:
    from calculator_engine.pricing_v1.sticker import sticker_sheet_format_price as price

    one = price(data, "A5", 1)
    assert (one["requested"], one["billed"], one["a4_sheets"], one["price_total"]) == (1, 2, 1, 150.0)
    five_a6 = price(data, "A6", 5)
    assert (five_a6["billed"], five_a6["a4_sheets"], five_a6["price_total"]) == (8, 2, 300.0)
    assert price(data, "A7", 9)["billed"] == 16
    assert any(a.startswith("AGREED") and "words 80" in a for a in one["assumptions"])
    two_a7 = price(data, "A7", 2)  # the owner's own example (words 80): two A7 stickers are counted as one A4 sheet
    assert (two_a7["billed"], two_a7["a4_sheets"], two_a7["price_total"]) == (8, 1, 150.0)


def test_sheet_formats_count_the_run_tiers_in_a4_sheets(data: CalculatorData) -> None:
    from calculator_engine.pricing_v1.sticker import (
        StickerRequestError,
        sticker_sheet_format_price as price,
    )

    three_a3 = price(data, "A3", 3)  # 6 A4 sheets reach the 5-sheet tier (x0.9835) - ПРИПУЩЕННЯ in the library's data
    assert three_a3["a4_sheets"] == 6 and three_a3["price_total"] == 885.18
    assert price(data, "A4", 20)["price_total"] == 2566.2  # the same total as the variant SKV-0006
    with pytest.raises(StickerRequestError):
        price(data, "A5", 0)


def test_the_minimum_is_one_a4_sheet_and_a_smaller_order_is_priced_as_it(data: CalculatorData) -> None:
    # The owner 2026-12-03 00:46 (Blueprint words 79, question 120 - yes): less than one A4 sheet is never sold.
    from calculator_engine.pricing_v1.sticker import (
        apply_minimum,
        sticker_sheet_format_price as price,
    )

    one_a7 = price(data, "A7", 1)
    assert (one_a7["billed"], one_a7["a4_sheets"], one_a7["price_total"], one_a7["minimum_applied"]) == (8, 1, 150.0, True)
    assert price(data, "A4", 1)["minimum_applied"] is False and price(data, "A7", 9)["minimum_applied"] is False
    assert any(a.startswith("minimum: 1 A4 sheet") for a in one_a7["assumptions"])
    assert apply_minimum(3, {"quantity": 5}) == 5 and apply_minimum(7, {"quantity": 5}) == 7 and apply_minimum(2, None) == 2


def test_a_minimum_in_another_unit_is_refused(data: CalculatorData) -> None:
    from calculator_engine.pricing_v1.sticker import (
        StickerRequestError,
        sticker_sheet_format_price as price,
    )

    table = data.rollout["sticker_sheet_formats"]
    saved = table["minimum_order"]
    table["minimum_order"] = {**saved, "unit": "piece"}
    try:
        with pytest.raises(StickerRequestError, match="not in A4 sheets"):
            price(data, "A5", 1)
    finally:
        table["minimum_order"] = saved
