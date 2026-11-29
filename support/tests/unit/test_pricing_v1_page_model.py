"""N5 without the console login (TD-009): the phone page model takes every price from the engine (K268, K269)."""

from __future__ import annotations

import io
import json
from datetime import date

import pytest

from calculator_engine.pricing_v1 import cli, load, page_model
from calculator_engine.pricing_v1.data import CalculatorData
from calculator_engine.pricing_v1.engine import quote_ready_variant

ON = date(2026, 12, 1)


@pytest.fixture(scope="module")
def data() -> CalculatorData:
    return load(cli.DEFAULT_DATA)


def _engine_total(data: CalculatorData, variant_id: str, run: int) -> float:
    return quote_ready_variant(data, variant_id, run, mode="client", order_date=ON)["items"][0]["price_total"]


def test_client_sections_show_only_active_ones_with_the_engine_price(data: CalculatorData) -> None:
    client = page_model.sections(data, on=ON)
    assert [s["id"] for s in client] == ["business_card"]
    shown = [v["id"] for v in data.variants["variants"] if v["status"] == "shown"]
    assert client[0]["from_uah_for_100"] == min(_engine_total(data, v, 100) for v in shown)
    manager = page_model.sections(data, "manager", ON)
    assert [s["id"] for s in manager] == ["business_card", "sticker", "leaflet"]
    assert all(not s["active"] and s["state"] == "in_development" for s in manager[1:])


def test_hidden_variants_are_for_the_manager_only_grey_with_the_reason(data: CalculatorData) -> None:
    client = page_model.variants(data, on=ON)
    manager = page_model.variants(data, "manager", ON)
    hidden = {v["id"] for v in data.variants["variants"] if v["status"] != "shown"}
    assert hidden and not hidden & {c["id"] for c in client}
    assert all(c["active"] and "price_uah" in c for c in client)
    grey = [c for c in manager if c["id"] in hidden]
    assert grey and all(not c["active"] and c["hint_uk"] and "price_uah" not in c for c in grey)
    first = client[0]
    assert first["price_uah"] == _engine_total(data, first["id"], int(first["default_run"]))


def test_variant_card_has_the_run_switch_and_manager_extras(data: CalculatorData) -> None:
    card = page_model.variant_card(data, "BCV-0001", on=ON)
    assert [r["run"] for r in card["runs"]] == [100, 500, 1000]
    assert card["runs"][0]["price_total"] == _engine_total(data, "BCV-0001", 100)
    assert "functions" not in card and "checks" not in card["runs"][0]
    own = page_model.variant_card(data, "BCV-0001", "manager", ON, own_run=300)
    assert [r["run"] for r in own["runs"]] == [100, 500, 1000, 300]
    assert {"checks", "components", "layout", "manager_only"} <= set(own["runs"][0])
    assert all(f["state"] == "planned" and f["look"] == "grey" and f["hint_uk"] for f in own["functions"])
    assert page_model.variant_card(data, "BCV-0001", "manager", ON, own_run=500)["runs"][1]["run"] == 500


def test_the_page_command_answers_by_the_contract(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(cli, "engine_revision", lambda: "abc")
    out = io.StringIO()
    assert cli.main(["page", "sections"], stdout=out) == 0
    answer = json.loads(out.getvalue())
    assert answer["contract"] == "calculator.engine_quote.v0_1" and answer["page"] == "sections"
    assert answer["engine_revision"] == "abc" and answer["body"][0]["id"] == "business_card"
    out = io.StringIO()
    assert cli.main(["page", "card", "--variant", "BCV-0001", "--mode", "manager"], stdout=out) == 0
    assert "functions" in json.loads(out.getvalue())["body"]
