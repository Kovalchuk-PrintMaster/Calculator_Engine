"""The one price of the calculator (the one-chain plan, step 1): POST /price/engine-quote answers from pricing_v1."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from calculator_engine.app.main import app
from calculator_engine.pricing_v1 import cli

client = TestClient(app)
REQUEST = {"request_id": "r1", "ready_variant": "BCV-0001", "runs": [100], "order_date": "2026-12-01"}


@pytest.fixture(autouse=True)
def committed(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(cli, "engine_revision", lambda: "abc")


def test_engine_quote_gives_the_engine_answer() -> None:
    response = client.post("/price/engine-quote", json=REQUEST)
    assert response.status_code == 200
    body = response.json()
    assert body["contract"] == "calculator.engine_quote.v0_1"
    assert body["items"][0]["price_total"] == 300.00
    assert body["engine_revision"] == "abc"


def test_engine_quote_is_the_same_as_the_local_command() -> None:
    api = client.post("/price/engine-quote", json=REQUEST).json()
    local = cli.quote(cli.load(cli.DEFAULT_DATA), REQUEST, "abc")
    assert api["calculation_id"] == local["calculation_id"]


def test_a_bad_request_is_400() -> None:
    assert client.post("/price/engine-quote", json={"runs": [100]}).status_code == 400


def test_an_uncommitted_checkout_is_503(monkeypatch: pytest.MonkeyPatch) -> None:
    def dirty() -> str:
        raise RuntimeError("the checkout has uncommitted changes")

    monkeypatch.setattr(cli, "engine_revision", dirty)
    assert client.post("/price/engine-quote", json=REQUEST).status_code == 503


def test_the_old_route_still_works_and_is_marked_deprecated() -> None:
    schema = client.get("/openapi.json").json()
    assert schema["paths"]["/price/quote"]["post"].get("deprecated") is True
    assert "/price/engine-quote" in schema["paths"]
