"""The price assembly (CALC-ENGINE-V2-ASSEMBLY): material + print + coating + operations, with levers.

The functions here reproduce the reference calculator (sborka) on the library's price lists - the
reference mode the engine must pass first (calculator_reference_calculations_v0_1.yaml, lever 1.0).
"""

from __future__ import annotations

import math
from typing import Any

from calculator_engine.pricing_v1.data import CalculatorData
from calculator_engine.pricing_v1.geometry import fit, reference_sheets

REFERENCE_PER_SHEET = 25  # sborka's business cards per sheet (the comparison only, K251)


def r2(value: float) -> float:
    return round(value + 1e-9, 2)


def sheet_unit(data: CalculatorData, material_id: str, print_id: str) -> float:
    """The price of one sheet before any volume step: the material part plus the print."""
    return data.material(material_id)["base_uah"] + data.print_mode(print_id)["base_uah"]


def _step_factor(points: list[dict[str, Any]], sheets: int, key: str) -> float:
    factor = 1.0
    for point in points:
        if sheets >= point[key]:
            factor = point["factor"]
    return factor


def business_card_curve(data: CalculatorData, sheets: int) -> float:
    """LEV-0004: one sheet of business cards by the number of sheets (step at or below)."""
    return _step_factor(data.lever("LEV-0004")["points"], sheets, "sheets")


def sheet_product_steps(data: CalculatorData, sheets: int) -> float:
    """LEV-0003: the volume steps of sheet products."""
    return _step_factor(data.lever("LEV-0003")["steps"], sheets, "from_sheets")


def term_ratio(data: CalculatorData, term: str) -> float:
    """LEV-0002 - hidden and off for every digital product (K254); used to reproduce sborka only."""
    return float(data.lever("LEV-0002")["ratio_to_3d"][term])


def coating_cost(data: CalculatorData, coating_id: str | None, sheets: int) -> float:
    if coating_id is None:
        return 0.0
    coating = data.coating(coating_id)
    return coating["setup_uah"] + coating["rate_uah_per_sheet"] * sheets


def operation_cost(data: CalculatorData, operation_id: str, quantity: int, sheets: int) -> float:
    """Setup + rate x quantity (or x sheets, or once per set), never below the minimum (K179)."""
    operation = data.operation(operation_id)
    unit = str(operation["unit"])
    rate = float(operation["rate_uah"])
    if unit.startswith("per sheet"):
        value = operation["setup_uah"] + rate * sheets
    elif unit.startswith("per set") or unit.startswith("flat"):
        value = operation["setup_uah"] + rate
    else:
        value = operation["setup_uah"] + rate * quantity
    minimum = operation.get("minimum_uah")
    return max(value, float(minimum)) if minimum is not None else value


def business_card_reference_total(
    data: CalculatorData,
    run: int,
    material_id: str,
    print_id: str,
    coating_id: str | None = None,
    term: str = "3d",
) -> float:
    """sborka's total for business cards: 25 per sheet, the curve, the term, the coating."""
    sheets = reference_sheets(run, REFERENCE_PER_SHEET)
    base = sheets * sheet_unit(data, material_id, print_id) * business_card_curve(data, sheets)
    return base * term_ratio(data, term) + coating_cost(data, coating_id, sheets)


def reference_area(data: CalculatorData, engine: str = "REF-SBORKA") -> tuple[float, float]:
    for area in data.geometry["print_areas"]:
        if area["engine"] == engine:
            w, h = (float(x) for x in area["print_area_mm"].split(" x "))
            return w, h
    raise KeyError(engine)


def sheet_product_reference_total(
    data: CalculatorData, size_mm: tuple[float, float], run: int, material_id: str, print_id: str
) -> tuple[float, int]:
    """sborka's total for a sheet product and its pieces per sheet."""
    per_sheet = fit(reference_area(data), size_mm, 2).per_sheet
    sheets = math.ceil(run / per_sheet)
    total = sheets * sheet_unit(data, material_id, print_id) * sheet_product_steps(data, sheets)
    return total, per_sheet


def offset_total(data: CalculatorData, grid_id: str, term: str, run: int) -> float:
    """K214 - the offset tariff grid; a run between grid runs takes the next one up."""
    grid = next(g for g in data.offset_wide["offset"]["grids"] if g["id"] == grid_id)
    row = next(r for r in grid["totals_uah"] if r["term"] == term)
    runs = sorted(int(k) for k in row if k != "term")
    chosen = next((r for r in runs if r >= run), None)
    if chosen is None:
        raise ValueError(f"run {run} is above the grid {grid_id}")
    return float(row[chosen])


def wide_format_total(data: CalculatorData, size_m: str, pieces: int = 1, term: str = "3d") -> float:
    """K214 - a rate per m² by the area step, the pieces factor and the term ratio."""
    wide = data.offset_wide["wide_format"]
    width, height = (float(x) for x in size_m.split("x"))
    area = width * height
    rate = 0.0
    for step in wide["area_steps_3d"]:
        if area >= step["from_m2"]:
            rate = step["uah_per_m2"]
    factor = 1.0
    for point in wide["pieces_factor_1x1_3d"]:
        if pieces >= point["pieces"]:
            factor = point["factor_per_piece"]
    ratio = wide["term_ratio"]["3h_to_3d"] if term == "3h" else 1.0
    return area * rate * pieces * factor * ratio
