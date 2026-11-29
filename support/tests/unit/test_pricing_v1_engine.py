"""The engine of stage N2 beyond the reference: the geometry examples, the policies, the compatibility
rules and the answer of calculator.engine_quote.v0_1 (the owner's numbers of 2026-11-29 01:10)."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest
import yaml

from calculator_engine.pricing_v1 import fit, house_sheets, load, policies as pol
from calculator_engine.pricing_v1.compatibility import evaluate
from calculator_engine.pricing_v1.data import CalculatorData
from calculator_engine.pricing_v1.engine import fits_sheet_engine, quote_ready_variant

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures" / "pricing_v1"
DATA_DIR = FIXTURES / "library_calculator_v0"
GEOMETRY = yaml.safe_load((DATA_DIR / "calculator_sheet_geometry_v0_1.yaml").read_text("utf-8"))
AREAS = {
    a["engine"]: tuple(float(x) for x in a["print_area_mm"].split(" x "))
    for a in GEOMETRY["print_areas"]
}
TUESDAY = date(2026, 12, 1)


@pytest.fixture(scope="module")
def data() -> CalculatorData:
    return load(DATA_DIR)


@pytest.mark.parametrize("example", GEOMETRY["examples"], ids=[e["id"] for e in GEOMETRY["examples"]])
def test_geometry_example(example: dict) -> None:
    w, h = (float(x) for x in example["piece_mm"].split("x"))
    layout = fit(AREAS[example["engine"]], (w, h), example["bleed_mm"])
    assert layout.per_sheet == example["per_sheet"]
    assert layout.orientation == example["orientation"]
    assert layout.grid == example["grid"]


def test_house_layout_examples(data: CalculatorData) -> None:
    layout = data.house_layout("LAY-0001")
    for example in layout["examples"]:
        assert house_sheets(example["run"], 24, 4) == example["sheets"]


@pytest.mark.parametrize(
    ("value", "step", "up_only", "want"),
    [(347.00, 50, False, 350.00), (318.00, 50, False, 300.00), (325.00, 50, False, 350.00),
     (318.00, 50, True, 350.00), (255.87, 50, True, 300.00), (300.00, 50, True, 300.00)],
)
def test_rounding(value: float, step: float, up_only: bool, want: float) -> None:
    assert pol.round_step(value, step, up_only) == want


def test_rounding_with_ranges() -> None:
    ranges = [{"below": 200, "step": 10}, {"step": 50}]
    assert pol.round_with_ranges(187.40, ranges) == 190.00
    assert pol.round_with_ranges(347.00, ranges) == 350.00


def test_layers() -> None:
    group = pol.GroupPolicy(10)
    promo = pol.GroupPolicy(5, True, date(2026, 12, 20), date(2026, 12, 31))
    assert pol.apply_layers(100, [group], TUESDAY) == 90.00
    assert pol.apply_layers(100, [group], TUESDAY, ignore_group_policies=True) == 100.00
    assert pol.apply_layers(100, [group, promo], date(2026, 12, 25)) == 95.00
    assert pol.apply_layers(100, [group, promo], date(2027, 1, 5)) == 90.00
    two = [pol.GroupPolicy(15, True, TUESDAY, TUESDAY), pol.GroupPolicy(20, True, TUESDAY, TUESDAY)]
    assert pol.apply_layers(100, two, TUESDAY) == 80.00


def test_client_fixed_price() -> None:
    assert pol.client_fixed_price(320, 330) == (320, False)
    assert pol.client_fixed_price(320, 410) == (320, True)
    assert pol.client_fixed_price(320, 250) == (320, False)
    assert pol.client_fixed_price(320, 360, threshold=0.10) == (320, True)


def test_minimal_markup_and_below_cost(data: CalculatorData) -> None:
    table = next(p for p in data.policies["policies"] if p["id"] == "POL-0005")["table_business_cards"]
    assert pol.markup_check(100, 160, 200, table) == "issued"
    assert pol.markup_check(100, 140, 200, table) == "held"
    assert pol.markup_check(400, 480, 1000, table) == "held"
    assert pol.markup_check(1000, 1200, 5000, table) == "issued"
    assert pol.below_cost_grade(300, 300) == "confirmation_required"
    assert pol.below_cost_grade(300, 0) == "confirmation_required"
    assert pol.below_cost_grade(300, 330) == "warning"
    assert pol.below_cost_grade(300, 420) == "none"


def test_two_sided_on_the_rounded_price() -> None:
    assert pol.two_sided_price(300.00, 1.25, 50) == 400.00  # K250: 375 -> 400
    assert pol.two_sided_price(900.00, 1.25, 50) == 1150.00


@pytest.mark.parametrize(
    ("product", "material", "print_id", "operations", "blocked", "required", "advice"),
    [("business_card", "MAT-0003", "PRN-0001", ["OPS-0001"], ["OPS-0001"], [], []),
     ("business_card", "MAT-0009", "PRN-0001", ["OPS-0001"], [], [], []),
     ("business_card", "MAT-0009", "PRN-0001", ["OPS-0009"], [], ["OPS-0003"], []),
     ("sticker", "MAT-0009", "PRN-0001", ["OPS-0011"], ["OPS-0011"], [], []),
     ("sticker", "MAT-0028", "PRN-0001", [], [], [], ["print_white"]),
     ("sticker", "MAT-0026", "PRN-0002", [], ["PRN-0002"], [], [])],
)
def test_compatibility(
    data: CalculatorData, product: str, material: str, print_id: str, operations: list[str],
    blocked: list[str], required: list[str], advice: list[str],
) -> None:
    verdict = evaluate(data, product, material, print_id, operations)
    assert [b["option"] for b in verdict.blocked] == blocked
    assert [r["option"] for r in verdict.required] == required
    assert [a["option"] for a in verdict.advice] == advice
    assert all(b["text_uk"] for b in verdict.blocked)


def test_simple_card_100_is_300_and_holds_the_minimal_markup(data: CalculatorData) -> None:
    answer = quote_ready_variant(data, "BCV-0001", 100, mode="manager", order_date=TUESDAY)
    item = answer["items"][0]
    assert answer["status"] == "ok"
    assert item["price_total"] == 300.00
    assert item["layout"]["per_sheet"] == 24 and item["layout"]["sheets"] == 5
    assert item["layout"]["reserve_pieces"] == 20
    assert {"rule": "POL-0005", "flag": "issued", "needs_confirmation": False} in item["checks"]
    assert item["ready_date_from"] == "2026-12-03" and item["ready_date_to"] == "2026-12-04"
    assert item["manager_only"]["margin_pct"] > 50


def test_two_sided_card_100_is_400(data: CalculatorData) -> None:
    assert quote_ready_variant(data, "BCV-0002", 100)["items"][0]["price_total"] == 400.00


def test_corners_on_thin_paper_are_blocked_not_an_error(data: CalculatorData) -> None:
    from calculator_engine.pricing_v1.engine import quote_business_card

    answer = quote_business_card(data, "MAT-0003", "PRN-0001", 100, operations=["OPS-0001"])
    assert answer["status"] == "partly_blocked"
    assert answer["blocked"][0]["rule"] == "CMP-0001"
    assert answer["items"][0]["price_total"] == 250.00
    assert all(c["ref"] != "OPS-0001" for c in answer["items"][0]["components"])


def test_client_mode_hides_the_manager_fields(data: CalculatorData) -> None:
    assert "manager_only" not in quote_ready_variant(data, "BCV-0001", 100)["items"][0]


def test_poster_is_out_of_bounds_of_the_sheet_engines(data: CalculatorData) -> None:
    assert fits_sheet_engine(data, (210, 297))
    assert not fits_sheet_engine(data, (340, 500))


def _policy_refs(item: dict) -> list[str]:
    return [c["ref"] for c in item["components"] if c["kind"] == "policy"]


def test_n3_group_layer_applies_before_the_rounding(data: CalculatorData) -> None:
    answer = quote_ready_variant(data, "BCV-0001", 100, order_date=TUESDAY, layers=[pol.GroupPolicy(10)])
    item = answer["items"][0]
    assert item["price_total"] == 250.00
    assert "POL-0001" in _policy_refs(item)
    assert answer["assumptions"]


def test_n3_the_product_tick_ignores_the_group_layer(data: CalculatorData) -> None:
    answer = quote_ready_variant(
        data, "BCV-0001", 100, order_date=TUESDAY, layers=[pol.GroupPolicy(10)],
        ignore_group_policies=True,
    )
    assert answer["items"][0]["price_total"] == 300.00
    assert "POL-0001" not in _policy_refs(answer["items"][0])
    assert answer["assumptions"] == []


def test_n3_a_promotion_replaces_the_permanent_group_policy(data: CalculatorData) -> None:
    promo = pol.GroupPolicy(5, True, date(2026, 11, 25), date(2026, 12, 5))
    plain = quote_ready_variant(data, "BCV-0001", 100, order_date=TUESDAY)["items"][0]
    item = quote_ready_variant(
        data, "BCV-0001", 100, order_date=TUESDAY, layers=[pol.GroupPolicy(10), promo]
    )["items"][0]
    assert item["price_exact"] == round(plain["price_exact"] * 0.95, 2)


@pytest.mark.parametrize(("fixed", "flag"), [(320.00, "kept"), (230.00, "review_standard_price")])
def test_n3_the_client_fixed_price_is_kept(data: CalculatorData, fixed: float, flag: str) -> None:
    item = quote_ready_variant(data, "BCV-0001", 100, order_date=TUESDAY, client_fixed_total=fixed)[
        "items"
    ][0]
    assert item["price_total"] == fixed
    assert {"rule": "POL-0002", "flag": flag, "needs_confirmation": False} in item["checks"]


def test_n3_the_fixed_price_is_not_discounted_again(data: CalculatorData) -> None:
    item = quote_ready_variant(
        data, "BCV-0001", 100, order_date=TUESDAY, client_fixed_total=320.00,
        layers=[pol.GroupPolicy(10)],
    )["items"][0]
    assert item["price_total"] == 320.00
    assert "POL-0001" not in _policy_refs(item)


def test_bcv_0004_is_the_matt_board_with_the_gloss_lamination_and_keeps_its_price() -> None:
    """K346, the analyst's front 37 item 6: MAT-0056 -> MAT-0009; the sheet price is the same, so the price is too."""
    data = load(DATA_DIR)
    variant = data.variant("BCV-0004")
    assert (variant["material"], variant["coating"]) == ("MAT-0009", "COT-0002")
    assert data.material("MAT-0009")["base_uah"] == data.material("MAT-0056")["base_uah"]
    item = quote_ready_variant(data, "BCV-0004", 100, order_date=date(2026, 12, 1))["items"][0]
    assert item["price_total"] == 500.0
