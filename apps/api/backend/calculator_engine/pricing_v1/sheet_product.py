"""The digital sheet product of pricing_v1 (stages N2.A2 stickers and N2.A3 leaflets and flyers).

One sheet product of one size: the house sheets of the run (the geometry rule on our print area EQP-0001 with the
bleed, a reserve for defects), the material and the print per sheet with the volume steps of sheet products (LEV-0003),
the per-piece or per-sheet operations of the product, the lever "about twice" (LEV-0001, K205), the product corridor
of small runs (POL-0004: COR-0002 stickers, COR-0003 leaflets - 3-4 x sborka up to 300 pcs, a lower price raised to the
floor; the owner 2026-11-30, section 45), the rounding with ranges (POL-0003, up only after a raise) and the default
corridor against sborka above the small runs (K176), the standard term of the product class (POL-0010). The numbers are synthetic (K73); the choices the data does not settle are assumptions
named in every answer (K194).
"""

from __future__ import annotations

import math
import re
from datetime import date
from typing import Any

from calculator_engine.pricing_v1 import policies
from calculator_engine.pricing_v1.data import CalculatorData
from calculator_engine.pricing_v1.engine import add_working_days
from calculator_engine.pricing_v1.geometry import fit, house_sheets
from calculator_engine.pricing_v1.prices import (
    operation_cost,
    r2,
    reference_area,
    sheet_product_steps,
    sheet_unit,
)

HOUSE_ENGINE = "EQP-0001"
BLEED_MM = 2.0
ROUNDING_RANGES = [{"below": 200.0, "step": 10.0}, {"step": 50.0}]
ASSUMPTIONS = {
    "reserve": "the reserve for defects of a sheet product is the business card rule (4 spare pieces, LAY-0001) - ПРИПУЩЕННЯ (N2.A2)",
    "markup": "the minimal markup table POL-0005 is named for business cards only; for this product it is not checked - ПРИПУЩЕННЯ (N2.A2)",
    "rounding": "POL-0003 with ranges - step 10 below 200 UAH, step 50 above (as N4) - ПРИПУЩЕННЯ (N2.A2)",
}


class SheetRequestError(ValueError):
    """A sheet product request the engine cannot read (a bad size, a wrong material)."""


def parse_size(text: str) -> tuple[tuple[float, float], str]:
    """'50 x 50' -> ((50, 50), 'rectangle'); 'd 40' -> ((40, 40), 'round')."""
    value = str(text).strip().lower()
    round_match = re.fullmatch(r"(?:d|ø)\s*(\d+(?:\.\d+)?)", value)
    if round_match:
        d = float(round_match.group(1))
        return (d, d), "round"
    rect = re.fullmatch(r"(\d+(?:\.\d+)?)\s*[x×]\s*(\d+(?:\.\d+)?)", value)
    if rect:
        return (float(rect.group(1)), float(rect.group(2))), "rectangle"
    # The library's descriptive sizes: «own, up to 100 x 100» (a figured sticker, laid out by its bounding box) and
    # «210 x 297 sheet» (a sheet of stickers).
    bounded = re.fullmatch(r"own, up to (\d+(?:\.\d+)?)\s*[x×]\s*(\d+(?:\.\d+)?)", value)
    if bounded:
        return (float(bounded.group(1)), float(bounded.group(2))), "figured"
    sheet = re.fullmatch(r"(\d+(?:\.\d+)?)\s*[x×]\s*(\d+(?:\.\d+)?) sheet", value)
    if sheet:
        return (float(sheet.group(1)), float(sheet.group(2))), "sheet"
    raise SheetRequestError(f"unknown size {text!r} - give 'W x H' or 'd D' in mm")


def standard_term(data: CalculatorData, product_class: str) -> tuple[int, int]:
    policy = next(p for p in data.policies["policies"] if p["id"] == "POL-0010")
    for row in policy["standard_terms"]:
        if row["product_class"] == product_class:
            return int(row["term_working_days"]["from"]), int(row["term_working_days"]["to"])
    raise KeyError(product_class)


def product_corridor(data: CalculatorData, product_class: str) -> dict[str, Any] | None:
    """POL-0004 product corridor of the class (COR-0002 stickers, COR-0003 leaflets; the owner 30.11, section 45)."""
    policy = next(p for p in data.policies["policies"] if p["id"] == "POL-0004")
    for row in policy.get("product_corridors", []):
        if row["product"] == product_class:
            low, high = (int(x) for x in str(row["runs"]).split("-"))
            return {
                "id": row["id"],
                "min_run": low,
                "max_run": high,
                "floor_x": float(str(row["floor"]).split(" x ")[0]),
                "ceiling_x": float(str(row["ceiling"]).split(" x ")[0]),
            }
    return None


def round_with_ranges(value: float, up_only: bool = False) -> float:
    """POL-0003 with ranges; up only when the price was raised to the corridor floor (EX-0307)."""
    for item in ROUNDING_RANGES:
        if "below" not in item or value < item["below"]:
            return policies.round_step(value, item["step"], up_only=up_only)
    return value


def sborka_total(
    data: CalculatorData, size_mm: tuple[float, float], run: int, material: str, print_id: str, operations: list[str]
) -> float:
    """sborka's reference: its print area, no reserve, the sheet steps and the same operations (the comparison only)."""
    per_sheet = fit(reference_area(data), size_mm, BLEED_MM).per_sheet
    sheets = math.ceil(run / per_sheet)
    total = sheets * sheet_unit(data, material, print_id) * sheet_product_steps(data, sheets)
    return total + sum(operation_cost(data, op, run, sheets) for op in operations)


def quote(
    data: CalculatorData,
    product_class: str,
    size: str,
    material: str,
    print_id: str,
    runs: list[int],
    operations: list[str],
    assumptions: list[str],
    mode: str = "client",
    order_date: date | None = None,
) -> dict[str, Any]:
    """One size of a sheet product for one or more runs - the items of calculator.engine_quote.v0_1."""
    data.material(material)
    data.print_mode(print_id)
    for op in operations:
        data.operation(op)
    size_mm, shape = parse_size(size)
    start = order_date or date.today()
    days = standard_term(data, product_class)
    notes = [ASSUMPTIONS[k] for k in ("reserve", "markup", "rounding")] + assumptions
    layout = fit(reference_area(data, HOUSE_ENGINE), size_mm, BLEED_MM)
    if layout.per_sheet == 0:
        blocked = [{
            "option": size,
            "rule": f"geometry {HOUSE_ENGINE}",
            "text_uk": f"розмір {size} мм не вміщується на наш аркуш - рахує менеджер",
        }]
        return answer(data, [], blocked, notes)
    lever = float(data.lever("LEV-0001")["value"])
    corridor = product_corridor(data, product_class)
    spare = int(data.house_layout("LAY-0001")["reserve_rule"]["min_spare_pieces"])
    items = []
    for run in runs:
        sheets = house_sheets(run, layout.per_sheet, spare)
        steps = sheet_product_steps(data, sheets)
        components: list[dict[str, Any]] = [
            {"kind": "material", "ref": material, "amount": r2(sheets * data.material(material)["base_uah"] * steps)},
            {"kind": "print", "ref": print_id, "amount": r2(sheets * data.print_mode(print_id)["base_uah"] * steps)},
        ]
        for op in operations:
            components.append({"kind": "operation", "ref": op, "amount": r2(operation_cost(data, op, run, sheets))})
        cost = r2(sum(c["amount"] for c in components))
        synthetic = [op for op in operations if "СИНТЕТИКА" in str(data.operation(op).get("mark", ""))]
        exact = r2(cost * lever)
        components.append({"kind": "lever", "ref": "LEV-0001", "amount": r2(exact - cost)})
        sborka = r2(sborka_total(data, size_mm, run, material, print_id, operations))
        raised = False
        if corridor and corridor["min_run"] <= run <= corridor["max_run"]:
            floor = r2(corridor["floor_x"] * sborka)
            if exact < floor:
                components.append({"kind": "policy", "ref": "POL-0004", "amount": r2(floor - exact)})
                exact, raised = floor, True
            flag = policies.corridor_flag(exact, sborka, floor_x=corridor["floor_x"], ceiling_x=corridor["ceiling_x"])
        else:
            flag = None
        total = round_with_ranges(exact, up_only=raised)
        components.append({"kind": "rounding", "ref": "POL-0003", "amount": r2(total - exact)})
        if flag is None:
            flag = policies.corridor_flag(total, sborka)
        if raised:
            flag = "raised_to_floor"
        checks = [{"rule": "POL-0004", "flag": flag, "needs_confirmation": False}]
        if synthetic:
            # An operation taken from a note, not from a price table (K73): the price is shown, never as a working one
            # (the analyst 2026-11-30 01:40 - the bot must not show it as a working price).
            checks.append({"rule": "K73", "flag": "synthetic_operation_not_a_working_price", "needs_confirmation": True})
        grade = policies.below_cost_grade(cost, total)
        if grade != "none":
            checks.append({"rule": "POL-0006", "flag": grade, "needs_confirmation": True})
        item: dict[str, Any] = {
            "run": run,
            "billed_run": run,  # the run priced (the analyst 2026-12-03 01:25: billed_run beside run; a minimum or multiples raise it)
            "term": f"standard - {days[0]}-{days[1]} working days (POL-0010)",
            "ready_date_from": add_working_days(start, days[0]).isoformat(),
            "ready_date_to": add_working_days(start, days[1]).isoformat(),
            "components": components,
            "price_exact": exact,
            "price_total": total,
            "price_per_piece": r2(total / run),
            "layout": {
                "engine": HOUSE_ENGINE,
                "shape": shape,
                "per_sheet": layout.per_sheet,
                "orientation": layout.orientation,
                "grid": layout.grid,
                "sheets": sheets,
                "reserve_pieces": sheets * layout.per_sheet - run,
                "cubes_visible_to_client": False,
            },
            "checks": checks,
            "working_price": not synthetic,
        }
        if mode == "manager":
            item["manager_only"] = {
                "cost": cost,
                "margin_pct": r2((total - cost) / cost * 100),
                "comparison": {"sborka": sborka},
            }
        items.append(item)
    return answer(data, items, [], notes)


def find_variant(data: CalculatorData, section: str, variant_id: str) -> dict[str, Any] | None:
    for variant in data.rollout[section]["variants"]:
        if variant["id"] == variant_id:
            return variant
    return None


def hidden_answer(data: CalculatorData, variant: dict[str, Any], mode: str) -> dict[str, Any]:
    """A hidden variant is hidden for a reason of the data (no price yet): never priced; the manager sees why (K268)."""
    text = "цей варіант зараз не пропонується"
    if mode == "manager" and variant.get("hidden_reason"):
        text = f"прихований: {variant['hidden_reason']}"
    return answer(data, [], [{"option": variant["id"], "rule": "K268", "text_uk": text}], [])


def answer(data: CalculatorData, items: list[dict[str, Any]], blocked: list[dict[str, Any]], notes: list[str]) -> dict[str, Any]:
    status = "out_of_bounds" if blocked and not items else ("partly_blocked" if blocked else "ok")
    return {
        "status": status,
        "items": items,
        "blocked": blocked,
        "advice": [],
        "assumptions": notes,
        "data_revisions": {name: data.revision(name) for name in ("prices", "policies", "geometry", "rollout")},
    }
