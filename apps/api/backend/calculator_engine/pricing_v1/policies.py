"""The price policies of calculator_price_policies_v0_1.yaml (POL-0001 ... POL-0010).

Every function is pure; the numbers in the data are synthetic (K73). The readings the analyst
accepted as they are (2026-11-28 22:15) are kept: a temporary promotion replaces the permanent group
policy while active, of two the better for the client applies; the rounding is to the nearest step,
exactly half goes up, and near the corridor floor it goes up only.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import date


def round_step(value: float, step: float, up_only: bool = False) -> float:
    """POL-0003 - the rounding with a step (K200); up_only near the corridor floor (EX-0307)."""
    units = value / step
    rounded = math.ceil(units - 1e-9) if up_only else math.floor(units + 0.5 + 1e-9)
    return round(rounded * step, 2)


def round_with_ranges(value: float, ranges: list[dict[str, float]]) -> float:
    """POL-0003 with ranges: the first range whose bound lies above the value gives the step."""
    for item in ranges:
        if "below" not in item or value < item["below"]:
            return round_step(value, item["step"])
    return value


@dataclass(frozen=True)
class GroupPolicy:
    pct: float
    temporary: bool = False
    start: date | None = None
    end: date | None = None

    def active(self, on: date) -> bool:
        if not self.temporary:
            return True
        return bool(self.start and self.end and self.start <= on <= self.end)


def apply_layers(
    base: float, groups: list[GroupPolicy], on: date, ignore_group_policies: bool = False
) -> float:
    """POL-0001 - group and promotion layers (K198, K221)."""
    if ignore_group_policies:
        return base
    active = [g for g in groups if g.active(on)]
    temporary = [g for g in active if g.temporary]
    chosen = temporary or active
    if not chosen:
        return base
    return round(base * (1 - max(g.pct for g in chosen) / 100), 2)


def client_fixed_price(fixed: float, average: float, threshold: float = 0.25) -> tuple[float, bool]:
    """POL-0002 - the client keeps his price; beyond the threshold a notice asks to review it."""
    return fixed, abs(average - fixed) / fixed > threshold


def minimal_markup(run: int, table: list[dict[str, object]]) -> float:
    """POL-0005 - the minimal markup of the run from the table of the data."""
    for row in table:
        low, high = (int(x) for x in str(row["runs"]).split("-"))
        if low <= run <= high:
            return float(row["min_markup"])  # type: ignore[arg-type]
    raise ValueError(f"no minimal markup for the run {run}")


def markup_check(cost: float, price: float, run: int, table: list[dict[str, object]]) -> str:
    return "issued" if (price - cost) / cost >= minimal_markup(run, table) - 1e-9 else "held"


def below_cost_grade(cost: float, price: float, accepted_margin: float = 0.25) -> str:
    """POL-0006 - at or below cost only with the confirmation of the responsible person (K207)."""
    if price <= cost:
        return "confirmation_required"
    if (price - cost) / cost < accepted_margin:
        return "warning"
    return "none"


def two_sided_price(one_sided_total: float, lever: float, step: float) -> float:
    """POL-0009 r2 - on the rounded one-sided price, then rounded again (K250: 300 -> 375 -> 400)."""
    return round_step(one_sided_total * lever, step)


def corridor_flag(
    ours: float,
    sborka: float,
    subcontractors: list[float] | None = None,
    floor_x: float | None = None,
    ceiling_x: float = 3.0,
) -> str:
    """POL-0004 - the default corridor (K176) or a product corridor (COR-0001, K205)."""
    if floor_x is None:
        floor = max([sborka, *(subcontractors or [])])
        if ours < floor - 1e-9:
            return "below_subcontractor_floor"
    elif ours < floor_x * sborka - 1e-9:
        return "below_corridor_floor"
    if ours > ceiling_x * sborka + 1e-9:
        return "above_corridor"
    return "in_corridor"
