"""Stage N5 without the console login (TD-009): the data of the calculator's phone page.

The console renders these models later; the calculator owns what they say (the screens of
calculator_console_phone_page_v0_1 in Blueprint). Every price comes from the engine, never from the page.
Client mode shows only what is shown and active; manager mode adds the hidden variants (grey, with the reason),
the manager fields of the engine and the inactive functions with their state by the library standard (K268).
"""

from __future__ import annotations

from datetime import date
from typing import Any

from calculator_engine.pricing_v1 import feature_states
from calculator_engine.pricing_v1.data import CalculatorData
from calculator_engine.pricing_v1.engine import quote_ready_variant

SECTIONS = [  # the rollout order: business cards first; the others show when their variants exist
    {"id": "business_card", "name_uk": "Візитки"},
    {"id": "sticker", "name_uk": "Наліпки"},
    {"id": "leaflet", "name_uk": "Листівки й флаєри"},
]
RUN_SWITCH = (100, 500, 1000)
# the functions and their states come from the module's own rows by the library standard (feature_states_v0_1, R5)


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
            row = feature_states.data_row_for_variant(v["id"])          # R6: by its data row, grey inside
            state = row["state"] if row else "in_development"
            reason = row["reason_uk"] if row else "прайси ще не рахують цей варіант"
            card |= {"active": False, "state": state, "look": "grey", "mark": "info",
                     "hint_uk": f"{feature_states.standard()[state]['name_uk']}: {reason}"}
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
    functions = feature_states.screen_functions(mode)          # R1 inside every state, R2 outside only active ones
    if functions:
        card["functions"] = functions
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
