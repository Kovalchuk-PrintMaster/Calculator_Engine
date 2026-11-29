"""Stage N2.A2 of the calculator narrow scope: stickers v0 in the answer of calculator.engine_quote.v0_1.

The owner's start products are business cards and three stickers by their 1C keys (K123); the 1C products carry no size
or material, so the calculator gives the parameters. A sticker is a sheet product on a self-adhesive film: the house
sheets of the run (the geometry rule on our print area, a reserve for defects), the film and the print per sheet with the
volume steps of sheet products (LEV-0003), the plotter cut per piece (OPS-0011) and the lever "about twice" (LEV-0001,
K205), then the rounding with ranges (POL-0003) and the default corridor against sborka (POL-0004, K176). Only on
pricing_v1 (the one-chain plan, the analyst's condition 4). Every choice the data does not settle is named in the answer
as an assumption (K194) - the numbers are synthetic (K73).
"""

from __future__ import annotations

import math
import re
from datetime import date
from typing import Any

from calculator_engine.pricing_v1 import policies
from calculator_engine.pricing_v1.data import CalculatorData, UnknownId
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
CUT = "OPS-0011"
STICKER_MATERIALS = {"MAT-0026", "MAT-0027", "MAT-0028"}
ROUNDING_RANGES = [{"below": 200.0, "step": 10.0}, {"step": 50.0}]
SUPPORTED_SHAPES = ("rectangle", "round")
ASSUMPTIONS = {
    "reserve": "the reserve for defects of stickers is the business card rule (4 spare pieces, LAY-0001) - ПРИПУЩЕННЯ (N2.A2)",
    "round": "a round sticker is laid out by its square and cut at the simple plotter rate - ПРИПУЩЕННЯ (N2.A2)",
    "cut": "the plotter cut OPS-0011 is priced per piece for every size (its rate was taken at 50 x 50) - ПРИПУЩЕННЯ (N2.A2)",
    "markup": "the minimal markup table POL-0005 is named for business cards only; for stickers it is not checked - ПРИПУЩЕННЯ (N2.A2)",
    "rounding": "POL-0003 with ranges - step 10 below 200 UAH, step 50 above (as N4) - ПРИПУЩЕННЯ (N2.A2)",
    "term": "the standard term of stickers 2-3 working days (POL-0010, marked ПРИПУЩЕННЯ in the policies)",
}
NOT_YET = {
    "SKV-0005": "фігурні за контуром - складна форма ще не окрема операція; рахує менеджер",
    "SKV-0006": "аркуш наліпок - порізка за аркушем для наліпок ще не підтверджена; рахує менеджер",
}


class StickerRequestError(ValueError):
    """A sticker request the engine cannot read (a bad size, an unknown shape or material)."""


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
    raise StickerRequestError(f"unknown sticker size {text!r} - give 'W x H' or 'd D' in mm")


def sticker_variants(data: CalculatorData) -> list[dict[str, Any]]:
    return list(data.rollout["sticker_variants"]["variants"])


def sticker_variant(data: CalculatorData, variant_id: str) -> dict[str, Any]:
    for variant in sticker_variants(data):
        if variant["id"] == variant_id:
            return variant
    raise UnknownId(variant_id)


def _house_area(data: CalculatorData) -> tuple[float, float]:
    return reference_area(data, HOUSE_ENGINE)


def sborka_sticker_total(data: CalculatorData, size_mm: tuple[float, float], run: int, material: str, print_id: str) -> float:
    """sborka's reference: its print area, no reserve, the sheet steps and the same cut (the comparison only)."""
    per_sheet = fit(reference_area(data), size_mm, BLEED_MM).per_sheet
    sheets = math.ceil(run / per_sheet)
    sheet_part = sheets * sheet_unit(data, material, print_id) * sheet_product_steps(data, sheets)
    return sheet_part + operation_cost(data, CUT, run, sheets)


def quote_sticker(
    data: CalculatorData,
    size: str,
    material: str,
    print_id: str,
    runs: list[int],
    mode: str = "client",
    order_date: date | None = None,
) -> dict[str, Any]:
    """Stickers of one size for one or more runs - the items of calculator.engine_quote.v0_1."""
    if material not in STICKER_MATERIALS:
        raise StickerRequestError(f"{material} is not a sticker film ({', '.join(sorted(STICKER_MATERIALS))})")
    data.material(material)
    data.print_mode(print_id)
    size_mm, shape = parse_size(size)
    start = order_date or date.today()
    keys = ["reserve", "cut", "markup", "rounding", "term"] + (["round"] if shape == "round" else [])
    layout = fit(_house_area(data), size_mm, BLEED_MM)
    if layout.per_sheet == 0:
        blocked = [{
            "option": size,
            "rule": f"geometry {HOUSE_ENGINE}",
            "text_uk": f"наліпка {size} мм не вміщується на наш аркуш - рахує менеджер",
        }]
        return _answer(data, [], blocked, keys)
    lever = float(data.lever("LEV-0001")["value"])
    spare = int(data.house_layout("LAY-0001")["reserve_rule"]["min_spare_pieces"])
    items = []
    for run in runs:
        sheets = house_sheets(run, layout.per_sheet, spare)
        steps = sheet_product_steps(data, sheets)
        material_amount = r2(sheets * data.material(material)["base_uah"] * steps)
        print_amount = r2(sheets * data.print_mode(print_id)["base_uah"] * steps)
        cut_amount = r2(operation_cost(data, CUT, run, sheets))
        cost = r2(material_amount + print_amount + cut_amount)
        exact = r2(cost * lever)
        total = policies.round_with_ranges(exact, ROUNDING_RANGES)
        sborka = r2(sborka_sticker_total(data, size_mm, run, material, print_id))
        checks = [{"rule": "POL-0004", "flag": policies.corridor_flag(total, sborka), "needs_confirmation": False}]
        grade = policies.below_cost_grade(cost, total)
        if grade != "none":
            checks.append({"rule": "POL-0006", "flag": grade, "needs_confirmation": True})
        item: dict[str, Any] = {
            "run": run,
            "term": "standard - 2-3 working days (POL-0010)",
            "ready_date_from": add_working_days(start, 2).isoformat(),
            "ready_date_to": add_working_days(start, 3).isoformat(),
            "components": [
                {"kind": "material", "ref": material, "amount": material_amount},
                {"kind": "print", "ref": print_id, "amount": print_amount},
                {"kind": "operation", "ref": CUT, "amount": cut_amount},
                {"kind": "lever", "ref": "LEV-0001", "amount": r2(exact - cost)},
                {"kind": "rounding", "ref": "POL-0003", "amount": r2(total - exact)},
            ],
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
        }
        if mode == "manager":
            item["manager_only"] = {
                "cost": cost,
                "margin_pct": r2((total - cost) / cost * 100),
                "comparison": {"sborka": sborka},
            }
        items.append(item)
    return _answer(data, items, [], keys)


def quote_sticker_variant(
    data: CalculatorData, variant_id: str, runs: list[int] | None = None, mode: str = "client",
    order_date: date | None = None,
) -> dict[str, Any]:
    """A ready sticker variant of the library (SKV-...); a hidden one is never priced (K268)."""
    variant = sticker_variant(data, variant_id)
    keys = ["term"]
    if variant["status"] != "shown":
        # A hidden variant is hidden for a reason of the data (no price yet): the client never sees it (K268), the
        # manager sees the reason instead of a price that would miss a part.
        text = "цей варіант зараз не пропонується"
        if mode == "manager" and variant.get("hidden_reason"):
            text = f"прихований: {variant['hidden_reason']}"
        blocked = [{"option": variant_id, "rule": "K268", "text_uk": text}]
        answer = _answer(data, [], blocked, keys)
    elif variant_id in NOT_YET:
        blocked = [{"option": variant_id, "rule": "N2.A2", "text_uk": NOT_YET[variant_id]}]
        answer = _answer(data, [], blocked, keys)
    elif not variant.get("material"):
        blocked = [{"option": variant_id, "rule": "N2.A2", "text_uk": "матеріалу немає в прайсах v0"}]
        answer = _answer(data, [], blocked, keys)
    else:
        answer = quote_sticker(
            data, variant["size_mm"], variant["material"], variant["print"],
            runs or [int(variant["default_run"])], mode=mode, order_date=order_date,
        )
        if variant.get("assumption"):
            answer["assumptions"].append(f"{variant_id}: {variant['assumption']}")
    answer["ready_variant"] = variant_id
    return answer


def _answer(data: CalculatorData, items: list[dict[str, Any]], blocked: list[dict[str, Any]], keys: list[str]) -> dict[str, Any]:
    status = "out_of_bounds" if blocked and not items else ("partly_blocked" if blocked else "ok")
    return {
        "status": status,
        "items": items,
        "blocked": blocked,
        "advice": [],
        "assumptions": [ASSUMPTIONS[k] for k in keys],
        "data_revisions": {name: data.revision(name) for name in ("prices", "policies", "geometry", "rollout")},
    }
