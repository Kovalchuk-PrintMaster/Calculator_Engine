"""Stage N4 of the calculator narrow scope: offset and wide format in the answer of calculator.engine_quote.v0_1.

Both are priced from the library's tariff data (K214, synthetic, K73): the sborka total times the lever "about twice"
(LEV-0001, K205), the default corridor (POL-0004, K176), the rounding with ranges (POL-0003) and the standard term
only - the term ladder and the faster term are off (K254, K253, K268). Every assumption is named in the answer.
"""

from __future__ import annotations

from datetime import date
from typing import Any

from calculator_engine.pricing_v1 import policies
from calculator_engine.pricing_v1.data import CalculatorData
from calculator_engine.pricing_v1.engine import add_working_days
from calculator_engine.pricing_v1.prices import offset_total, r2, wide_format_total

ROUNDING_RANGES = [{"below": 200.0, "step": 10.0}, {"step": 50.0}]
OFFSET_STANDARD = ("5d", (5, 6))
WIDE_STANDARD = ("3d", (2, 3))
ASSUMPTIONS = {
    "rounding": "POL-0003 with ranges - step 10 below 200 UAH, step 50 above (EX-0305) - ПРИПУЩЕННЯ (N4)",
    "offset_term": "offset - only the 5-day row of the grid (the ladder is off); our term 5-6 working days - ПРИПУЩЕННЯ (N4)",
    "wide_term": "wide format - only the 3-day rate (the 3-hour term is a speed surcharge, off); our term 2-3 working days - ПРИПУЩЕННЯ (N4)",
}


def _item(
    data: CalculatorData, sborka: float, run: int, term_days: tuple[int, int], start: date, mode: str,
    extra: dict[str, Any],
) -> dict[str, Any]:
    lever = float(data.lever("LEV-0001")["value"])
    exact = r2(sborka * lever)
    total = policies.round_with_ranges(exact, ROUNDING_RANGES)
    item: dict[str, Any] = {
        "run": run,
        "billed_run": run,  # the run priced (the analyst 2026-12-03 01:25: billed_run beside run; a minimum or multiples raise it)
        "term": f"standard - {term_days[0]}-{term_days[1]} working days",
        "ready_date_from": add_working_days(start, term_days[0]).isoformat(),
        "ready_date_to": add_working_days(start, term_days[1]).isoformat(),
        "components": [
            {"kind": "subcontractor", "ref": "sborka", "amount": r2(sborka)},
            {"kind": "lever", "ref": "LEV-0001", "amount": r2(exact - sborka)},
            {"kind": "rounding", "ref": "POL-0003", "amount": r2(total - exact)},
        ],
        "price_exact": exact,
        "price_total": total,
        "price_per_piece": r2(total / run),
        "checks": [
            {"rule": "POL-0004", "flag": policies.corridor_flag(total, sborka), "needs_confirmation": False}
        ],
        **extra,
    }
    if mode == "manager":
        item["manager_only"] = {"cost": r2(sborka), "comparison": {"sborka": r2(sborka)}}
    return item


def _answer(data: CalculatorData, items: list[dict[str, Any]], blocked: list[dict[str, Any]], keys: list[str]) -> dict[str, Any]:
    status = "out_of_bounds" if blocked and not items else ("partly_blocked" if blocked else "ok")
    return {
        "status": status,
        "items": items,
        "blocked": blocked,
        "advice": [],
        "assumptions": [ASSUMPTIONS[k] for k in keys],
        "data_revisions": {name: data.revision(name) for name in ("offset_wide", "prices", "policies")},
    }


def quote_offset(
    data: CalculatorData, grid_id: str, runs: list[int], mode: str = "client", order_date: date | None = None
) -> dict[str, Any]:
    start = order_date or date.today()
    term, days = OFFSET_STANDARD
    items, blocked = [], []
    for run in runs:
        try:
            sborka = offset_total(data, grid_id, term, run)
        except ValueError:
            blocked.append({"option": f"run {run}", "rule": grid_id, "text_uk": f"тираж {run} більший за сітку {grid_id}"})
            continue
        items.append(_item(data, sborka, run, days, start, mode, {"layout": {"engine": "subcontractor", "grid": grid_id}}))
    return _answer(data, items, blocked, ["offset_term", "rounding"])


def quote_wide_format(
    data: CalculatorData, size_m: str, pieces: int = 1, mode: str = "client", order_date: date | None = None
) -> dict[str, Any]:
    start = order_date or date.today()
    term, days = WIDE_STANDARD
    wide = data.offset_wide["wide_format"]
    width, height = (float(x) for x in size_m.split("x"))
    if min(width, height) > float(wide["material"]["max_width_m"]):
        blocked = [{
            "option": size_m,
            "rule": "WFM-0001 max width",
            "text_uk": f"ширше за {wide['material']['max_width_m']} м з обох боків - не вміщується на наш принтер",
        }]
        return _answer(data, [], blocked, ["wide_term"])
    sborka = wide_format_total(data, size_m, pieces, term)
    extra = {"layout": {"engine": "EQP-wide", "material": wide["material"]["id"], "size_m": size_m}}
    return _answer(data, [_item(data, sborka, pieces, days, start, mode, extra)], [], ["wide_term", "rounding"])
