"""The 57 reference calculations of the calculator narrow scope (stage N2, CALCULATOR_ENGINE-H08).

The engine reproduces sborka first (the lever LEV-0001 = 1.0) on the library's price lists, within
the tolerance of each case; the corridor cases expect a flag. Every number is synthetic (K73).
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from calculator_engine.pricing_v1 import load
from calculator_engine.pricing_v1.data import CalculatorData
from calculator_engine.pricing_v1.policies import corridor_flag
from calculator_engine.pricing_v1.prices import (
    REFERENCE_PER_SHEET,
    business_card_reference_total,
    offset_total,
    operation_cost,
    sheet_product_reference_total,
    wide_format_total,
)

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures" / "pricing_v1"
CASES = yaml.safe_load(
    (FIXTURES / "calculator_reference_calculations_v0_1.yaml").read_text(encoding="utf-8")
)["cases"]
PRINTS = {"4+0": "PRN-0001", "4+4": "PRN-0002"}
SIMPLE_350 = "MAT-0009"  # "MAT for coated matt 350" of the cases


@pytest.fixture(scope="module")
def data() -> CalculatorData:
    return load(FIXTURES / "library_calculator_v0")


def _size(text: str) -> tuple[float, float]:
    w, h = (float(x) for x in text.split("x"))
    return w, h


def _material(data: CalculatorData, text: str) -> str:
    if text == "MAT for coated matt 350":
        return SIMPLE_350
    if text == "coated matt 130":
        return "MAT-0003"
    return data.material_by_name(text)["id"]


def _business_card(data: CalculatorData, inp: dict) -> float:
    coating = inp.get("coating")
    coating_id = None if coating in (None, "none") else data.coating_by_name(coating)["id"]
    return business_card_reference_total(
        data, inp["run"], _material(data, inp["material"]), PRINTS[inp["print"]], coating_id,
        inp.get("term", "3d"),
    )


def _operation(data: CalculatorData, inp: dict) -> float:
    op = data.operation_by_name(inp["operation"])["id"]
    sheets = -(-inp["run"] // REFERENCE_PER_SHEET)
    return operation_cost(data, op, inp["run"], sheets)


def reproduce(data: CalculatorData, case: dict) -> float | str | None:
    kind, inp = case["kind"], case["input"]
    if kind in ("volume_curve", "term_ladder", "material_swap", "coating"):
        return _business_card(data, inp)
    if kind in ("sheet_steps", "geometry"):
        size = (297.0, 420.0) if kind == "sheet_steps" else _size(inp["size_mm"])
        total, per_sheet = sheet_product_reference_total(
            data, size, inp["run"], _material(data, inp["material"]), PRINTS[inp["print"]]
        )
        expected = case["expected"].get("pieces_per_sheet")
        assert expected is None or per_sheet == expected, case["id"]
        return total
    if kind in ("operation_formula", "sticker_plotter_cut"):
        return _operation(data, inp)
    if kind == "price_with_operation":
        return _business_card(data, inp) + _operation(data, inp)
    if kind == "offset_grid":
        return offset_total(data, inp["grid"], inp["term"], inp["run"])
    if kind == "wide_format_m2":
        return wide_format_total(data, inp["size_m"], inp["pieces"], inp["term"])
    if kind == "corridor_check":
        sborka = _business_card(data, inp)
        ours = sborka * inp["lever_synthetic_coefficient"]
        comparison = case["expected"].get("comparison", {})
        subs = [v for k, v in comparison.items() if k != "sborka"]
        if inp["corridor"].startswith("COR-0001"):
            return corridor_flag(ours, sborka, floor_x=3.0, ceiling_x=4.0)
        return corridor_flag(ours, sborka, subs)
    if kind == "brochure_from_parts":
        return None
    raise AssertionError(f"unknown kind {kind}")


def test_there_are_57_cases() -> None:
    assert len(CASES) == 57


@pytest.mark.parametrize("case", CASES, ids=[c["id"] for c in CASES])
def test_reference_case(data: CalculatorData, case: dict) -> None:
    got = reproduce(data, case)
    expected = case["expected"]
    if expected.get("status") == "waits_data":
        pytest.skip(f"{case['id']}: {case['note']}")
    if case["kind"] == "corridor_check":
        assert got == expected["flag"], case["id"]
        return
    want = expected.get("total_uah", expected.get("post_cost_uah"))
    assert isinstance(got, float)
    assert abs(got - want) <= case["tolerance"] * want + 0.011, (case["id"], round(got, 2), want)
