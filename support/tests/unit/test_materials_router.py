"""GET /materials - the library materials of pricing_v1, one chain step 2 (no database, no prices)."""

from fastapi.testclient import TestClient

from calculator_engine.app.main import app
from calculator_engine.pricing_v1 import cli as engine_cli, load as load_engine_data


def test_materials_are_the_library_materials_without_prices() -> None:
    response = TestClient(app).get("/materials")
    assert response.status_code == 200
    body = response.json()
    items = load_engine_data(engine_cli.DEFAULT_DATA).prices["materials"]["items"]
    assert [row["id"] for row in body] == [item["id"] for item in items]
    assert body[0] == {
        "id": "MAT-0001",
        "name": "Крейд МАТ 90",
        "family": "Крейд МАТ",
        "density_gsm": 90,
        "unit": "sheet_sborka_digital",
        "source_revision": "calculator_price_lists_v0_1 r4",
    }
    assert all("base_uah" not in row and "price_per_unit" not in row for row in body)


def test_materials_need_no_database(monkeypatch) -> None:
    import calculator_engine.adapters.db.engine as db_engine

    def no_database():
        raise AssertionError("the materials route must not open the database")

    monkeypatch.setattr(db_engine, "get_engine", no_database)
    assert TestClient(app).get("/materials").status_code == 200
