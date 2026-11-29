"""Stage N5 without the console login (TD-009): the data of the calculator's phone page.

The console renders these models later; the calculator owns what they say (the screens of
calculator_console_phone_page_v0_1 in Blueprint). Every price comes from the engine, never from the page.
Client mode shows only what is shown and active; manager mode adds the hidden variants (grey, with the reason),
the manager fields of the engine and the inactive functions with their state (K268).
"""

from __future__ import annotations

from datetime import date
from typing import Any

from calculator_engine.pricing_v1.data import CalculatorData
from calculator_engine.pricing_v1.engine import quote_ready_variant

SECTIONS = [  # the rollout order: business cards first; the others show when their variants exist
    {"id": "business_card", "name_uk": "Візитки"},
    {"id": "sticker", "name_uk": "Наліпки"},
    {"id": "leaflet", "name_uk": "Листівки й флаєри"},
]
RUN_SWITCH = (100, 500, 1000)
# the first rows of the Blueprint feature registry for this page (feature_state_registry_v0_1.yaml, FEAT-0003..0007)
INACTIVE_FUNCTIONS = [
    {"id": "FEAT-0003", "name_uk": "Зберегти як мій", "state": "planned"},
    {"id": "FEAT-0004", "name_uk": "Повторити", "state": "planned"},
    {"id": "FEAT-0005", "name_uk": "Порівняти", "state": "planned"},
    {"id": "FEAT-0006", "name_uk": "Поділитися посиланням", "state": "planned"},
    {"id": "FEAT-0007", "name_uk": "Розкладка «кубиками» для клієнта", "state": "planned"},
]


def _total(data: CalculatorData, variant_id: str, run: int, mode: str, on: date | None) -> dict[str, Any]:
    return quote_ready_variant(data, variant_id, run, mode=mode, order_date=on)["items"][0]


def sections(data: CalculatorData, mode: str = "client", on: date | None = None) -> list[dict[str, Any]]:
    """Screen 1 - a tile per section with «from ... UAH for 100 pcs» from the cheapest shown variant."""
    out = []
    shown = [v for v in data.variants["variants"] if v["status"] == "shown"]
    for section in SECTIONS:
        if section["id"] != "business_card" or not shown:
            if mode == "manager":
                out.append(section | {"active": False, "state": "in_development", "hint_uk": "варіантів ще немає"})
            continue
        price = min(_total(data, v["id"], 100, "client", on)["price_total"] for v in shown)
        out.append(section | {"active": True, "from_uah_for_100": price})
    return out


def variants(data: CalculatorData, mode: str = "client", on: date | None = None) -> list[dict[str, Any]]:
    """Screen 2 - up to ten cards; hidden ones only for the manager, grey with the reason."""
    out = []
    for v in sorted(data.variants["variants"], key=lambda v: v["order"]):
        hidden = v["status"] != "shown"
        if hidden and mode != "manager":
            continue
        card = {"id": v["id"], "name_uk": v["name_uk"], "what_uk": v["what_uk"], "default_run": v["default_run"]}
        if hidden:
            card |= {"active": False, "state": "in_development", "hint_uk": "прайси ще не рахують цей варіант"}
        else:
            card |= {"active": True, "price_uah": _total(data, v["id"], int(v["default_run"]), "client", on)["price_total"]}
        out.append(card)
    return out


def variant_card(
    data: CalculatorData, variant_id: str, mode: str = "client", on: date | None = None, own_run: int | None = None
) -> dict[str, Any]:
    """Screen 3 (and 6 for the manager) - the run switch with prices and ready dates, the price per piece."""
    runs = list(RUN_SWITCH) + ([own_run] if own_run and own_run not in RUN_SWITCH else [])
    rows = []
    for run in runs:
        item = _total(data, variant_id, run, mode, on)
        row = {"run": run, "price_total": item["price_total"], "price_per_piece": item["price_per_piece"],
               "ready_date_from": item["ready_date_from"], "ready_date_to": item["ready_date_to"]}
        if mode == "manager":
            row |= {"manager_only": item.get("manager_only"), "checks": item["checks"],
                    "components": item["components"], "layout": item["layout"]}
        rows.append(row)
    card: dict[str, Any] = {"variant": variant_id, "runs": rows, "buttons": ["Замовити", "Змінити щось"]}
    if mode == "manager":
        card["inactive_functions"] = INACTIVE_FUNCTIONS
    return card


SCREENS = ("sections", "variants", "card")


def page(
    data: CalculatorData, screen: str, mode: str = "client", variant: str = "BCV-0001", own_run: int | None = None,
    on: date | None = None,
) -> Any:
    """One screen's body - the same for the local command and the HTTP route."""
    if screen == "sections":
        return sections(data, mode, on)
    if screen == "variants":
        return variants(data, mode, on)
    if screen == "card":
        if mode != "manager" and data.variant(variant)["status"] != "shown":
            raise ValueError(f"variant {variant!r} is not shown to the client")   # K268: hidden ones - manager only
        return variant_card(data, variant, mode, on, own_run)
    raise ValueError(f"unknown screen {screen!r}; one of {', '.join(SCREENS)}")
