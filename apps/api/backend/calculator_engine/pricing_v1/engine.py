"""The answer of the engine (CALCULATOR_ENGINE-H04.G2, the draft contract calculator.engine_quote.v0_1).

quote_business_card counts one business card for our client: the house layout (LAY-0001, 24 per
sheet with a reserve, K251), the sborka rates of the price lists (synthetic, K73), the lever
"about twice" (LEV-0001, K205), the business card corridor COR-0001 (3-4 x sborka up to 300 pcs),
the rounding (step 50, up only near the floor), the two-sided ratio on the rounded price (K250),
the minimal markup and the below-cost grade, the compatibility rules and the standard term (K252).
Stage N3 adds the client layer: the group and promotion layers (POL-0001) and the client fixed price
(POL-0002), each one visible as a component and a check.
"""

from __future__ import annotations

from datetime import date, timedelta
from typing import Any

from calculator_engine.pricing_v1 import policies
from calculator_engine.pricing_v1.compatibility import evaluate
from calculator_engine.pricing_v1.data import CalculatorData
from calculator_engine.pricing_v1.geometry import fit, house_sheets
from calculator_engine.pricing_v1.prices import (
    business_card_curve,
    business_card_reference_total,
    coating_cost,
    operation_cost,
    r2,
)

ONE_SIDED = {"PRN-0002": "PRN-0001", "PRN-0004": "PRN-0003"}
ROUNDING_STEP = 50.0
SMALL_RUN_CORRIDOR = {"floor_x": 3.0, "ceiling_x": 4.0, "max_run": 300}  # COR-0001
STANDARD_TERM_DAYS = (2, 3)  # K252
LAYER_ASSUMPTION = (
    "POL-0001 applies to the exact price before the rounding, the rounding then goes to the nearest step;"
    " a discount is not raised back to the corridor floor - ПРИПУЩЕННЯ (N3)"
)


def add_working_days(start: date, days: int) -> date:
    current = start
    while days > 0:
        current += timedelta(days=1)
        if current.weekday() < 5:
            days -= 1
    return current


def fits_sheet_engine(data: CalculatorData, size_mm: tuple[float, float], bleed: float = 2) -> bool:
    """False - out of bounds of every sheet engine (V7); the answer names the geometry rule."""
    for area in data.geometry["print_areas"]:
        if str(area["engine"]).startswith("EQP-"):
            w, h = (float(x) for x in area["print_area_mm"].split(" x "))
            if fit((w, h), size_mm, bleed).per_sheet > 0:
                return True
    return False


def _one_sided(
    data: CalculatorData, material: str, print_id: str, coating: str | None, run: int
) -> dict[str, Any]:
    layout = data.house_layout("LAY-0001")
    per_sheet = int(layout["per_sheet"])
    sheets = house_sheets(run, per_sheet, int(layout["reserve_rule"]["min_spare_pieces"]))
    material_amount = r2(sheets * data.material(material)["base_uah"])
    print_amount = r2(sheets * data.print_mode(print_id)["base_uah"])
    raw = material_amount + print_amount
    factor = business_card_curve(data, sheets)
    base = r2(raw * factor)
    coat = r2(coating_cost(data, coating, sheets))
    cost = r2(base + coat)
    components: list[dict[str, Any]] = [
        {"kind": "material", "ref": material, "amount": material_amount},
        {"kind": "print", "ref": print_id, "amount": print_amount},
    ]
    if factor != 1.0:
        components.append({"kind": "lever", "ref": "LEV-0004", "amount": r2(base - raw)})
    if coating:
        components.append({"kind": "coating", "ref": coating, "amount": coat})
    lever = float(data.lever("LEV-0001")["value"])
    ours = r2(cost * lever)
    components.append({"kind": "lever", "ref": "LEV-0001", "amount": r2(ours - cost)})
    sborka = r2(business_card_reference_total(data, run, material, print_id, coating))
    raised = False
    if run <= SMALL_RUN_CORRIDOR["max_run"]:
        floor = r2(SMALL_RUN_CORRIDOR["floor_x"] * sborka)
        if ours < floor:
            components.append({"kind": "policy", "ref": "POL-0004", "amount": r2(floor - ours)})
            ours, raised = floor, True
        flag = policies.corridor_flag(ours, sborka, floor_x=3.0, ceiling_x=4.0)
    else:
        flag = policies.corridor_flag(ours, sborka)
    if raised:
        flag = "raised_to_floor"
    return {
        "sheets": sheets,
        "per_sheet": per_sheet,
        "grid": layout["grid"],
        "orientation": layout["orientation"],
        "cost": cost,
        "exact": ours,
        "raised": raised,
        "flag": flag,
        "sborka": sborka,
        "components": components,
    }


def quote_business_card(
    data: CalculatorData,
    material: str,
    print_id: str,
    run: int,
    coating: str | None = None,
    operations: list[str] | None = None,
    mode: str = "client",
    order_date: date | None = None,
    layers: list[policies.GroupPolicy] | None = None,
    ignore_group_policies: bool = False,
    client_fixed_total: float | None = None,
    fixed_threshold: float = 0.25,
) -> dict[str, Any]:
    """One business card for one run - an item of calculator.engine_quote.v0_1."""
    operations = list(operations or [])
    start = order_date or date.today()
    assumptions: list[str] = []
    verdict = evaluate(data, "business_card", material, print_id, operations, coating)
    blocked = {b["option"] for b in verdict.blocked}
    priced_operations = [op for op in operations if op not in blocked] + [
        r["option"] for r in verdict.required
    ]
    base_print = ONE_SIDED.get(print_id, print_id)
    one = _one_sided(data, material, base_print, coating, run)
    components = list(one["components"])
    sheets = one["sheets"]
    for op in priced_operations:
        amount = r2(operation_cost(data, op, run, sheets))
        components.append({"kind": "operation", "ref": op, "amount": amount})
        one["exact"] = r2(one["exact"] + amount * float(data.lever("LEV-0001")["value"]))
        one["cost"] = r2(one["cost"] + amount)
    up_only = one["raised"]
    if layers and client_fixed_total is None:
        layered = policies.apply_layers(one["exact"], layers, start, ignore_group_policies)
        if layered != one["exact"]:
            components.append({"kind": "policy", "ref": "POL-0001", "amount": r2(layered - one["exact"])})
            assumptions.append(LAYER_ASSUMPTION)
            one["exact"], up_only = layered, False
    total = policies.round_step(one["exact"], ROUNDING_STEP, up_only=up_only)
    components.append({"kind": "rounding", "ref": "POL-0003", "amount": r2(total - one["exact"])})
    exact = one["exact"]
    if base_print != print_id:
        ratio = float(data.lever("LEV-0005")["value"])
        two = policies.two_sided_price(total, ratio, ROUNDING_STEP)
        components.append({"kind": "lever", "ref": "LEV-0005", "amount": r2(two - total)})
        exact, total = r2(total * ratio), two
    fixed_check: dict[str, Any] | None = None
    if client_fixed_total is not None:
        fixed, review = policies.client_fixed_price(client_fixed_total, total, fixed_threshold)
        components.append({"kind": "policy", "ref": "POL-0002", "amount": r2(fixed - total)})
        fixed_check = {
            "rule": "POL-0002",
            "flag": "review_standard_price" if review else "kept",
            "needs_confirmation": False,
        }
        total = fixed
    table = next(p for p in data.policies["policies"] if p["id"] == "POL-0005")["table_business_cards"]
    checks = [
        {"rule": "POL-0004", "flag": one["flag"], "needs_confirmation": False},
        {
            "rule": "POL-0005",
            "flag": policies.markup_check(one["cost"], total, run, table),
            "needs_confirmation": False,
        },
    ]
    if fixed_check:
        checks.append(fixed_check)
    grade = policies.below_cost_grade(one["cost"], total)
    if grade != "none":
        checks.append({"rule": "POL-0006", "flag": grade, "needs_confirmation": True})
    item: dict[str, Any] = {
        "run": run,
        "billed_run": run,  # the run priced (the analyst 2026-12-03 01:25: billed_run beside run; a minimum or multiples raise it)
        "term": "standard - 2-3 working days (K252)",
        "ready_date_from": add_working_days(start, STANDARD_TERM_DAYS[0]).isoformat(),
        "ready_date_to": add_working_days(start, STANDARD_TERM_DAYS[1]).isoformat(),
        "components": components,
        "price_exact": exact,
        "price_total": total,
        "price_per_piece": r2(total / run),
        "layout": {
            "engine": "EQP-0001",
            "per_sheet": one["per_sheet"],
            "orientation": one["orientation"],
            "grid": one["grid"],
            "sheets": sheets,
            "reserve_pieces": sheets * one["per_sheet"] - run,
            "cubes_visible_to_client": False,
        },
        "checks": checks,
    }
    if mode == "manager":
        item["manager_only"] = {
            "cost": one["cost"],
            "margin_pct": r2((total - one["cost"]) / one["cost"] * 100),
            "comparison": {"sborka": one["sborka"]},
        }
    return {
        "status": "partly_blocked" if verdict.blocked else "ok",
        "items": [item],
        "blocked": verdict.blocked,
        "advice": verdict.advice,
        "assumptions": assumptions,
        "data_revisions": {name: data.revision(name) for name in ("prices", "policies", "geometry")},
    }


def quote_ready_variant(
    data: CalculatorData, variant_id: str, run: int | None = None, **kwargs: Any
) -> dict[str, Any]:
    variant = data.variant(variant_id)
    answer = quote_business_card(
        data,
        variant["material"],
        variant["print"],
        run or int(variant["default_run"]),
        coating=variant["coating"],
        operations=[op for op in variant["operations"] if str(op).startswith("OPS-")],
        **kwargs,
    )
    answer["ready_variant"] = variant_id
    return answer
