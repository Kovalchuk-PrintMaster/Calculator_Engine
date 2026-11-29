"""Design tariffs (K348): three base tariffs and the designer's hour as the market average + 50 %.

Data in settings/design_tariffs_v0_1.yaml; the market average is an assumption reviewed every quarter.
"""

from __future__ import annotations

import math
from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml

SETTINGS = Path(__file__).resolve().parents[5] / "settings" / "design_tariffs_v0_1.yaml"


@lru_cache(maxsize=1)
def tariffs() -> dict[str, Any]:
    return yaml.safe_load(SETTINGS.read_text(encoding="utf-8"))


def hourly_rate() -> float:
    hourly = tariffs()["hourly"]
    return hourly["market_average_uah"] * (1 + hourly["markup"])


def design_price(hours: float, floor_tariff: str | None = None) -> float:
    """max(the base tariff, hours x rate), rounded up to the rounding step."""
    if hours < 0:
        raise ValueError("hours must be >= 0")
    data = tariffs()
    floor = 0.0
    if floor_tariff:
        tariff = next(t for t in data["tariffs"] if t["id"] == floor_tariff)
        floor = float(tariff.get("price_uah") or tariff["price_uah_from"])
    step = data["hourly"]["rounding_uah"]
    return float(math.ceil(max(floor, hours * hourly_rate()) / step) * step)
