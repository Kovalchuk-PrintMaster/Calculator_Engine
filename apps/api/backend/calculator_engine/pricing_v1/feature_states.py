"""The calculator's functions by the library standard feature_states_v0_1 (K268, K269, K75).

The standard (a byte copy from the library) says how each state looks inside and outside; the module's own rows
(coordination/module/feature_registry_v0_1.yaml, rule R5) say which function is in which state and why.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml

REPO = Path(__file__).resolve().parents[5]
STANDARD = REPO / "support" / "fixtures" / "library_standards" / "feature_states_v0_1.yaml"
REGISTRY = REPO / "coordination" / "module" / "feature_registry_v0_1.yaml"


class FeatureInactive(RuntimeError):
    """R4 (K269): an inactive function refuses its action even when it is called directly."""


@lru_cache(maxsize=1)
def standard() -> dict[str, Any]:
    data = yaml.safe_load(STANDARD.read_text(encoding="utf-8"))
    return {state["id"]: state for state in data["states"]}


@lru_cache(maxsize=1)
def rows() -> dict[str, dict[str, Any]]:
    data = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
    known = standard()
    out: dict[str, dict[str, Any]] = {}
    for row in data["rows"]:
        if row["state"] not in known:
            raise ValueError(f"{row['id']}: state {row['state']!r} is not in the standard")
        for field in ("id", "module", "name_uk", "state", "reason_uk", "basis"):
            if not row.get(field):
                raise ValueError(f"{row.get('id')}: the required field {field} is empty")
        out[row["id"]] = row
    return out


def view(feature_id: str, mode: str) -> dict[str, Any] | None:
    """One function as a screen shows it: inside (manager) every state, grey with the hint unless active (R1);
    outside (client) only an active one, nothing else (R2). None means: not shown."""
    row = rows()[feature_id]
    state = standard()[row["state"]]
    side = state["inside"] if mode == "manager" else state["outside"]
    if side.get("shown") is not True:
        return None
    active = side.get("active", True) is True if mode == "manager" else True
    out = {"id": row["id"], "name_uk": row["name_uk"], "state": row["state"], "active": active,
           "look": side.get("look", "normal"), "mark": side.get("mark", "none")}
    if not active:
        out["hint_uk"] = f"{state['name_uk']}: {row['reason_uk']}"
    return out


def screen_functions(mode: str) -> list[dict[str, Any]]:
    """The calculator's own functions (not the variants' data rows) in the order of the registry."""
    return [v for fid, row in rows().items() if not row.get("data_ref") and (v := view(fid, mode))]


def data_row_for_variant(variant_id: str) -> dict[str, Any] | None:
    """R6: a hidden ready variant reads by its data row (FEAT-0008 for BCV-0008..BCV-0010)."""
    for row in rows().values():
        ref = str(row.get("data_ref") or "")
        if "BCV-" in ref and _in_range(variant_id, ref):
            return row
    return None


def _in_range(variant_id: str, ref: str) -> bool:
    import re

    found = re.search(r"BCV-(\d{4})\.\.BCV-(\d{4})", ref)
    number = re.fullmatch(r"BCV-(\d{4})", variant_id)
    return bool(found and number and int(found.group(1)) <= int(number.group(1)) <= int(found.group(2)))


def require_active(feature_id: str) -> None:
    """R4: call before doing a function's action."""
    row = rows()[feature_id]
    if row["state"] != "active":
        raise FeatureInactive(f"{row['name_uk']}: {standard()[row['state']]['name_uk']} - {row['reason_uk']}")
