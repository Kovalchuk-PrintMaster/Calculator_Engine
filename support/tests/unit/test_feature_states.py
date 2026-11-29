"""The calculator's functions by the library standard feature_states_v0_1 (K268, K269, K75)."""

from __future__ import annotations

import hashlib

import pytest
import yaml

from calculator_engine.pricing_v1 import feature_states as fs


def test_the_standard_is_the_library_copy_byte_for_byte() -> None:
    record = yaml.safe_load((fs.STANDARD.parent / "provenance.yaml").read_text(encoding="utf-8"))
    for item in record["files"]:
        assert hashlib.sha256((fs.STANDARD.parent / item["file"]).read_bytes()).hexdigest() == item["sha256"]


def test_every_row_has_the_required_fields_and_a_state_of_the_standard() -> None:
    assert {"FEAT-0003", "FEAT-0007", "FEAT-0008"} <= set(fs.rows())
    assert all(row["state"] in fs.standard() for row in fs.rows().values())


def test_inside_every_function_is_grey_with_its_hint_outside_nothing_inactive() -> None:
    inside = fs.screen_functions("manager")
    assert [f["id"] for f in inside] == ["FEAT-0003", "FEAT-0004", "FEAT-0005", "FEAT-0006", "FEAT-0007"]
    assert all(not f["active"] and f["look"] == "grey" and f["mark"] == "info" for f in inside)
    assert inside[0]["hint_uk"] == "Заплановано: запропоновано на екран; вмикає власник"
    assert fs.screen_functions("client") == []                        # R2: no grey button for clients


def test_an_active_function_is_shown_to_both_and_an_inactive_one_refuses(monkeypatch: pytest.MonkeyPatch) -> None:
    rows = dict(fs.rows())
    rows["FEAT-0003"] = rows["FEAT-0003"] | {"state": "active"}
    monkeypatch.setattr(fs, "rows", lambda: rows)
    assert fs.view("FEAT-0003", "manager")["active"] is True and "hint_uk" not in fs.view("FEAT-0003", "manager")
    assert fs.view("FEAT-0003", "client") is None                     # active, but «when meant for clients»
    fs.require_active("FEAT-0003")
    with pytest.raises(fs.FeatureInactive, match="Заплановано"):
        fs.require_active("FEAT-0004")                                 # R4 (K269)


def test_a_hidden_variant_reads_by_its_data_row() -> None:
    assert fs.data_row_for_variant("BCV-0009")["id"] == "FEAT-0008"
    assert fs.data_row_for_variant("BCV-0001") is None
