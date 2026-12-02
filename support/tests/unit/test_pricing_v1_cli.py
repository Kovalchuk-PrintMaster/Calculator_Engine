"""The local command of the calculator for the bot: variants and quote, JSON in and out, committed revisions only."""

from __future__ import annotations

import io
import json
import subprocess
from pathlib import Path

import pytest

from calculator_engine.pricing_v1 import cli, load
from calculator_engine.pricing_v1.data import CalculatorData

REQUEST = {"request_id": "r1", "ready_variant": "BCV-0001", "runs": [100, 300], "order_date": "2026-12-01"}


@pytest.fixture(scope="module")
def data() -> CalculatorData:
    return load(cli.DEFAULT_DATA)


def test_client_variants_hide_what_is_not_shown(data: CalculatorData) -> None:
    ids = [v["id"] for v in cli.variants(data)["variants"]]
    assert ids[0] == "BCV-0001"
    assert "BCV-0008" not in ids
    manager = cli.variants(data, "manager")["variants"]
    assert len(manager) == 10 and {"status"} <= set(manager[7])


def test_sticker_variants_for_the_game_2(data: CalculatorData) -> None:
    """Front 91: the bot lists the library's shown sticker variants; each one is priced by quote."""
    answer = cli.variants(data, product="sticker")
    ids = [v["id"] for v in answer["variants"]]
    assert answer["product"] == "sticker" and ids[:2] == ["SKV-0001", "SKV-0002"]
    assert "SKV-0007" not in ids and "SKV-0008" not in ids  # hidden: no price (K268)
    assert all(v["product"] == "sticker" and v["what_uk"] for v in answer["variants"])
    units = {v["id"]: v["unit"] for v in answer["variants"]}
    assert units["SKV-0006"] == "sheet" and units["SKV-0001"] == "piece"
    assert {v["unit"] for v in cli.variants(data)["variants"]} == {"piece"}
    quoted = cli.quote(data, {"request_id": "s1", "ready_variant": ids[0], "runs": [100],
                              "order_date": "2026-12-01"}, "abc")  # fmt: skip
    assert quoted["items"][0]["price_total"] > 0
    assert cli.variants(data)["product"] == "business_card"  # the default stays
    with pytest.raises(cli.BadRequest):
        cli.variants(data, product="banner")


def test_the_a4_sticker_sheet_has_the_owner_conditional_price(data: CalculatorData) -> None:
    """The owner 2026-12-02 16:31 (words 73): 150 UAH an A4 sheet - the library's data, not the formula."""
    quoted = cli.quote(data, {"request_id": "s6", "ready_variant": "SKV-0006", "runs": [1, 10],
                              "order_date": "2026-12-02"}, "abc")  # fmt: skip
    # The sheet price falls with the run (the owner 2026-12-02 23:10, words 75; the sborka.ua tiers, TD-089): 10 -> x0.9671.
    assert [(i["run"], i["price_total"]) for i in quoted["items"]] == [(1, 150.0), (10, 1450.7)]
    assert any("one A4 sheet 150 UAH" in a for a in quoted["assumptions"])


def test_quote_gives_one_item_per_run_and_a_stable_calculation_id(data: CalculatorData) -> None:
    first = cli.quote(data, REQUEST, "abc")
    again = cli.quote(data, REQUEST | {"request_id": "r2"}, "abc")
    assert [i["run"] for i in first["items"]] == [100, 300]
    assert first["items"][0]["price_total"] == 300.00
    assert first["calculation_id"] == again["calculation_id"]
    assert cli.quote(data, REQUEST, "def")["calculation_id"] != first["calculation_id"]
    assert first["contract"] == "calculator.engine_quote.v0_1"


def test_quote_takes_the_client_terms(data: CalculatorData) -> None:
    answer = cli.quote(data, REQUEST | {"runs": [100], "client_terms": {"client_fixed_total": 320}}, "abc")
    assert answer["items"][0]["price_total"] == 320


@pytest.mark.parametrize("request_", [{"runs": [100]}, {"request_id": "x", "runs": []},
                                      {"request_id": "x", "runs": [100]},
                                      {"request_id": "x", "runs": [100], "ready_variant": "BCV-9999"}])
def test_bad_requests_are_answers_not_crashes(
    monkeypatch: pytest.MonkeyPatch, request_: dict,
) -> None:
    monkeypatch.setattr(cli, "engine_revision", lambda: "abc")
    out = io.StringIO()
    assert cli.main(["quote"], stdin=io.StringIO(json.dumps(request_)), stdout=out) == 2
    assert json.loads(out.getvalue())["status"] == "bad_request"


def test_main_quote_prints_json(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(cli, "engine_revision", lambda: "abc")
    out = io.StringIO()
    assert cli.main(["quote"], stdin=io.StringIO(json.dumps(REQUEST)), stdout=out) == 0
    assert json.loads(out.getvalue())["engine_revision"] == "abc"


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], text=True, capture_output=True, check=True).stdout


def test_engine_revision_refuses_an_uncommitted_tree(tmp_path: Path) -> None:
    _git(tmp_path, "init", "-q")
    (tmp_path / "a.txt").write_text("1\n", encoding="utf-8")
    _git(tmp_path, "add", "a.txt")
    _git(tmp_path, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "one")
    assert cli.engine_revision(tmp_path) == _git(tmp_path, "rev-parse", "HEAD").strip()
    (tmp_path / "a.txt").write_text("2\n", encoding="utf-8")
    with pytest.raises(RuntimeError, match="uncommitted"):
        cli.engine_revision(tmp_path)


def test_main_refuses_without_a_committed_revision(monkeypatch: pytest.MonkeyPatch) -> None:
    def dirty() -> str:
        raise RuntimeError("the checkout has uncommitted changes")

    monkeypatch.setattr(cli, "engine_revision", dirty)
    out = io.StringIO()
    assert cli.main(["variants"], stdout=out) == 3
    assert json.loads(out.getvalue())["status"] == "refused"


def test_every_quote_item_names_its_billed_run(data: CalculatorData) -> None:
    # The analyst 2026-12-03 01:25: billed_run beside run in calculator.engine_quote (ordered and priced may differ - the
    # product's minimum and multiples, the owner's words 79-80); today every path prices the ordered run.
    for request in (REQUEST, {"request_id": "s7", "ready_variant": "SKV-0006", "runs": [1, 20], "order_date": "2026-12-02"}):
        quoted = cli.quote(data, request, "abc")
        assert quoted["items"] and all(i["billed_run"] == i["run"] for i in quoted["items"])
