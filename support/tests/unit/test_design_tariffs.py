"""Design tariffs (K348): the owner's three base tariffs and the hourly formula."""

from __future__ import annotations

import pytest

from calculator_engine.pricing_v1 import design


def test_the_owners_three_base_tariffs() -> None:
    by_id = {t["id"]: t for t in design.tariffs()["tariffs"]}
    assert by_id["DES-0001"]["price_uah"] == 200
    assert (by_id["DES-0002"]["price_uah_from"], by_id["DES-0002"]["price_uah_to"]) == (400, 500)
    assert by_id["DES-0003"]["price_uah"] == 1000


def test_the_rate_is_the_market_average_plus_half() -> None:
    hourly = design.tariffs()["hourly"]
    assert design.hourly_rate() == hourly["market_average_uah"] * 1.5 == hourly["rate_uah"]


def test_the_price_is_the_tariff_floor_or_the_hours_rounded_up() -> None:
    assert design.design_price(0.5, "DES-0001") == 200          # the floor holds
    assert design.design_price(1.1, "DES-0001") == 350          # 330 rounded up to 50
    assert design.design_price(3.33, "DES-0003") == 1000
    with pytest.raises(ValueError):
        design.design_price(-1)


def test_the_base_tariffs_agree_with_the_rate() -> None:
    # each tariff's estimated hours at the rate lands within 50 UAH of its price (the formula fits the owner's numbers)
    rate = design.hourly_rate()
    for t in design.tariffs()["tariffs"]:
        price = t.get("price_uah") or (t["price_uah_from"] + t["price_uah_to"]) / 2
        assert abs(t["est_hours"] * rate - price) <= 50, t["id"]
