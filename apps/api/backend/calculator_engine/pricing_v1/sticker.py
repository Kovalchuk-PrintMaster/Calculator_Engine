"""Stage N2.A2 of the calculator narrow scope: stickers v0 in the answer of calculator.engine_quote.v0_1.

The owner's start products are business cards and three stickers by their 1C keys (K123); the 1C products carry no size
or material, so the calculator gives the parameters. A sticker is a digital sheet product (sheet_product.py) on a
self-adhesive film with the plotter cut per piece (OPS-0011). Only on pricing_v1 (the one-chain plan, the analyst's
condition 4). Every choice the data does not settle is named in the answer as an assumption (K194).
"""

from __future__ import annotations

import math
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction
from typing import Any

from calculator_engine.pricing_v1 import sheet_product
from calculator_engine.pricing_v1.data import CalculatorData, UnknownId
from calculator_engine.pricing_v1.sheet_product import (  # noqa: F401 - the names of the N2.A2 tests and callers
    ROUNDING_RANGES,
    SheetRequestError as StickerRequestError,
    parse_size,
)

CUT = "OPS-0011"
STICKER_MATERIALS = {"MAT-0026", "MAT-0027", "MAT-0028"}
SECTION = "sticker_variants"
ASSUMPTIONS = {
    "round": "a round sticker is laid out by its square and cut at the simple plotter rate - ПРИПУЩЕННЯ (N2.A2)",
    "cut": "the plotter cut OPS-0011 is priced per piece for every size (its rate was taken at 50 x 50) - ПРИПУЩЕННЯ (N2.A2)",
    "term": "the standard term of stickers 2-3 working days (POL-0010, marked ПРИПУЩЕННЯ in the policies)",
}
SYNTHETIC = "an operation from the analyst's notes (OPS-0012..0014, СИНТЕТИКА) - the price is not a working one (K73)"


def owner_run_factor(tiers: list[dict[str, Any]] | None, run: int) -> Decimal:
    """The factor of the owner's sheet price for a run: the last tier whose from_run the run reaches (1 without tiers).

    The tiers are the library's owner_price_run_tiers (the owner 2026-12-02 23:10, Blueprint words 75: the sheet price
    falls with the run, a temporary base on sborka.ua's progression; TD-089).
    """
    factor = Decimal(1)
    for tier in sorted(tiers or [], key=lambda t: int(t["from_run"])):
        if run >= int(tier["from_run"]):
            factor = Decimal(str(tier["factor"]))
    return factor


def owner_price_per_unit(owner_price: Any, tiers: list[dict[str, Any]] | None, run: int) -> float:
    """The owner's per-unit price at a run, rounded half up to a kopiyka."""
    exact = Decimal(str(owner_price)) * owner_run_factor(tiers, run)
    return float(exact.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def owner_run_total(owner_price: Any, tiers: list[dict[str, Any]] | None, run: int) -> tuple[float, float]:
    """The total and the per-unit price of a run at the owner's price; a run never costs more in total than the start of
    a larger tier (the cap, ПРИПУЩЕННЯ in the library's rule) - the per-unit price then is the capped total / run."""
    total = round(owner_price_per_unit(owner_price, tiers, run) * run, 2)
    for tier in tiers or []:
        start = int(tier["from_run"])
        if start > run:
            total = min(total, round(owner_price_per_unit(owner_price, tiers, start) * start, 2))
    per_unit = owner_price_per_unit(owner_price, tiers, run)
    if total < round(per_unit * run, 2):
        per_unit = float((Decimal(str(total)) / run).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
    return total, per_unit


def apply_minimum(requested: int, minimum: dict[str, Any] | None) -> int:
    """The owner's general rule (2026-12-03 00:46 and 00:52, Blueprint words 79-80): almost every product has a minimum below which the
    price does not fall - a smaller order is priced as the minimum. The library holds it as minimum_order {quantity, unit,
    basis}; the quantity is in the unit the caller prices in."""
    if not minimum:
        return requested
    return max(requested, int(minimum["quantity"]))


def sticker_sheet_format_price(data: CalculatorData, sheet_format: str, requested: int) -> dict[str, Any]:
    """A sticker sheet of a paper format (A3..A7) priced as whole A4 sheets of the library's price base (the owner's
    words 77, 79 and 80 - agreed; the run tiers on the base stay TD-089's temporary sborka.ua base). Returns the requested and the billed quantity - a smaller format rounds up to whole A4
    sheets. Not part of the quote answer yet: no variant uses the formats until the owner assigns the assortment."""
    table = data.rollout["sticker_sheet_formats"]
    row = next((f for f in table["formats"] if f["format"] == sheet_format), None)
    if row is None:
        raise UnknownId(sheet_format)
    if requested < 1:
        raise StickerRequestError(f"the quantity {requested} is below one sheet")
    per_a4 = Fraction(str(row["units_per_a4_sheet"]))
    minimum = table.get("minimum_order")
    if minimum and minimum.get("unit") != "A4 sheet":
        raise StickerRequestError(f"the minimum of the sticker formats is in {minimum.get('unit')!r}, not in A4 sheets")
    least = math.ceil(apply_minimum(0, minimum) * per_a4)  # the minimum in units of this format
    step = max(1, math.ceil(per_a4))  # above the minimum - whole A4 sheets (words 80, question 120-a)
    billed = math.ceil(max(requested, least) / step) * step
    a4_sheets = billed / per_a4
    if a4_sheets.denominator != 1:
        raise StickerRequestError(f"{sheet_format}: {billed} units are not whole A4 sheets")
    base = sheet_product.find_variant(data, SECTION, table["price_base_variant"])
    if base is None:
        raise UnknownId(table["price_base_variant"])
    tiers = (base.get("owner_price_run_tiers") or {}).get("tiers")
    total, _ = owner_run_total(base["owner_price_uah_per_unit"], tiers, int(a4_sheets))
    per_unit = float((Decimal(str(total)) / billed).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
    return {
        "format": sheet_format, "requested": requested, "billed": billed, "a4_sheets": int(a4_sheets),
        "price_total": total, "price_per_unit": per_unit,
        "minimum_applied": billed > requested and requested < least,
        "assumptions": [table["basis"], table["rounding"], table["tiers_counted_in"]]
        + ([f"minimum: {minimum['quantity']} {minimum['unit']} - {minimum['basis']}"] if minimum else []),
    }


def sborka_sticker_total(data: CalculatorData, size_mm: tuple[float, float], run: int, material: str, print_id: str) -> float:
    return sheet_product.sborka_total(data, size_mm, run, material, print_id, [CUT])


def quote_sticker(
    data: CalculatorData,
    size: str,
    material: str,
    print_id: str,
    runs: list[int],
    mode: str = "client",
    order_date: date | None = None,
    operations: list[str] | None = None,
) -> dict[str, Any]:
    """Stickers of one size for one or more runs - the items of calculator.engine_quote.v0_1."""
    if material not in STICKER_MATERIALS:
        raise StickerRequestError(f"{material} is not a sticker film ({', '.join(sorted(STICKER_MATERIALS))})")
    _, shape = parse_size(size)
    operations = operations or [CUT]
    notes = [ASSUMPTIONS["cut"], ASSUMPTIONS["term"]] + ([ASSUMPTIONS["round"]] if shape == "round" else [])
    if any("СИНТЕТИКА" in str(data.operation(op).get("mark", "")) for op in operations):
        notes.append(SYNTHETIC)
    return sheet_product.quote(data, "sticker", size, material, print_id, runs, operations, notes, mode, order_date)


def quote_sticker_variant(
    data: CalculatorData, variant_id: str, runs: list[int] | None = None, mode: str = "client",
    order_date: date | None = None,
) -> dict[str, Any]:
    """A ready sticker variant of the library (SKV-...); a hidden one is never priced (K268)."""
    variant = sheet_product.find_variant(data, SECTION, variant_id)
    if variant is None:
        raise UnknownId(variant_id)
    if variant["status"] != "shown":
        answer = sheet_product.hidden_answer(data, variant, mode)
    else:
        answer = quote_sticker(
            data, variant["size_mm"], variant["material"], variant["print"],
            runs or [int(variant["default_run"])], mode=mode, order_date=order_date,
            operations=[op for op in variant["operations"] if str(op).startswith("OPS-")],
        )
        if variant.get("assumption"):
            answer["assumptions"].append(f"{variant_id}: {variant['assumption']}")
        owner_price = variant.get("owner_price_uah_per_unit")
        if owner_price is not None:  # the owner's conditional price wins over the formula (the library's data)
            run_tiers = variant.get("owner_price_run_tiers") or {}
            for item in answer["items"]:
                total, per_unit = owner_run_total(owner_price, run_tiers.get("tiers"), int(item["run"]))
                item.update(price_total=total, price_exact=total, price_per_piece=per_unit)
            answer["assumptions"].append(f"{variant_id}: {variant.get('owner_price_note') or 'the owner price'}")
            if run_tiers:
                answer["assumptions"].append(f"{variant_id}: the run tiers - {run_tiers.get('basis')}; {run_tiers.get('rule')}")
    answer["ready_variant"] = variant_id
    return answer
