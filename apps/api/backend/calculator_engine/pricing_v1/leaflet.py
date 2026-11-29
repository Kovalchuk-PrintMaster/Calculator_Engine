"""Stage N2.A3 of the calculator narrow scope: leaflets and flyers v0 in the answer of calculator.engine_quote.v0_1.

The third product of the rollout order (sheet products, 287 thousand UAH a year): a digital sheet product
(sheet_product.py) on coated paper without operations, or the offset grid OFS-0002 for a large run of A6 flyers
(subcontract.quote_offset, N4). Only on pricing_v1 (the one-chain plan, the analyst's condition 4). The booklet's two
folds are the synthetic OPS-0014 - its price is never a working one. Assumptions are named in every answer (K194).
"""

from __future__ import annotations

from datetime import date
from typing import Any

from calculator_engine.pricing_v1 import sheet_product
from calculator_engine.pricing_v1.data import CalculatorData, UnknownId
from calculator_engine.pricing_v1.subcontract import quote_offset

SECTION = "leaflet_variants"
SYNTHETIC = "an operation from the analyst's notes (OPS-0014, СИНТЕТИКА) - the price is not a working one (K73)"
TERM = "the standard term of leaflets 2-3 working days (POL-0010, ПРИПУЩЕННЯ - the same digital sheet engine)"


def quote_leaflet(
    data: CalculatorData,
    size: str,
    material: str,
    print_id: str,
    runs: list[int],
    mode: str = "client",
    order_date: date | None = None,
    operations: list[str] | None = None,
) -> dict[str, Any]:
    """Digital leaflets of one size for one or more runs (a fold - OPS-0014, synthetic)."""
    operations = list(operations or [])
    notes = [TERM]
    if any("СИНТЕТИКА" in str(data.operation(op).get("mark", "")) for op in operations):
        notes.append(SYNTHETIC)
    return sheet_product.quote(data, "leaflet_flyer", size, material, print_id, runs, operations, notes, mode, order_date)


def quote_leaflet_variant(
    data: CalculatorData, variant_id: str, runs: list[int] | None = None, mode: str = "client",
    order_date: date | None = None,
) -> dict[str, Any]:
    """A ready leaflet variant of the library (LFV-...); the offset one goes by its grid, a hidden one is never priced."""
    variant = sheet_product.find_variant(data, SECTION, variant_id)
    if variant is None:
        raise UnknownId(variant_id)
    runs = runs or [int(variant["default_run"])]
    if variant["status"] != "shown":
        answer = sheet_product.hidden_answer(data, variant, mode)
    elif variant.get("grid"):
        answer = quote_offset(data, variant["grid"], runs, mode=mode, order_date=order_date)
    else:
        answer = quote_leaflet(
            data, variant["size_mm"], variant["material"], variant["print"], runs, mode=mode, order_date=order_date,
            operations=[op for op in variant["operations"] if str(op).startswith("OPS-")],
        )
    if variant.get("assumption"):
        answer["assumptions"].append(f"{variant_id}: {variant['assumption']}")
    answer["ready_variant"] = variant_id
    return answer
