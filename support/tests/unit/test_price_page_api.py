"""N5 without the console login (TD-009): GET /price/page/{screen} - client mode only, every price from the engine."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from calculator_engine.app.main import app
from calculator_engine.pricing_v1 import cli, page_model

client = TestClient(app)


@pytest.fixture(autouse=True)
def committed(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(cli, "engine_revision", lambda: "abc")


def test_the_route_gives_the_same_body_as_the_page_model() -> None:
    data = cli.load(cli.DEFAULT_DATA)
    for screen in page_model.SCREENS:
        body = client.get(f"/price/page/{screen}").json()
        assert body["contract"] == "calculator.engine_quote.v0_1" and body["engine_revision"] == "abc"
        assert body["body"] == page_model.page(data, screen)
    card = client.get("/price/page/card", params={"variant": "BCV-0001", "own_run": 300}).json()["body"]
    assert [r["run"] for r in card["runs"]] == [100, 500, 1000, 300]


def test_the_manager_mode_waits_for_the_login() -> None:
    assert client.get("/price/page/variants", params={"mode": "manager"}).status_code == 403


def test_a_hidden_or_unknown_variant_and_a_bad_screen_are_refused() -> None:
    data = cli.load(cli.DEFAULT_DATA)
    hidden = next(v["id"] for v in data.variants["variants"] if v["status"] != "shown")
    assert client.get("/price/page/card", params={"variant": hidden}).status_code == 400
    assert client.get("/price/page/card", params={"variant": "BCV-9999"}).status_code == 400
    assert client.get("/price/page/card", params={"own_run": 0}).status_code == 400
    assert client.get("/price/page/basket").status_code == 404


def test_an_uncommitted_checkout_is_503(monkeypatch: pytest.MonkeyPatch) -> None:
    def dirty() -> str:
        raise RuntimeError("the checkout has uncommitted changes")

    monkeypatch.setattr(cli, "engine_revision", dirty)
    assert client.get("/price/page/sections").status_code == 503
