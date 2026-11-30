"""The one-chain plan, the condition before step 1: the price table is current and covers the fixed set."""

from __future__ import annotations

import importlib.util
import re
from decimal import Decimal
from pathlib import Path

TOOL = Path(__file__).resolve().parents[2] / "tools" / "one_chain_price_table_v0_1.py"
spec = importlib.util.spec_from_file_location("one_chain_price_table", TOOL)
table = importlib.util.module_from_spec(spec)
spec.loader.exec_module(table)


def test_the_fixed_set_is_every_shown_variant_times_three_runs() -> None:
    rows = table.rows()
    assert len(rows) == 21 and {r["run"] for r in rows} == {100, 500, 1000}
    assert all(r["django"] and r["pricing_v1"] > 0 for r in rows)
    # 100 cards: 105 sheets x 6.00 + guillotine 0.20 x 100 + digital print 1.50 x 100
    assert {r["run"]: r["django"] for r in rows} == {100: 800.0, 500: 4000.0, 1000: 8000.0}
    assert rows[0]["old_stub"] == 1000.0 and rows[0]["pricing_v1"] == 300.0


def test_the_committed_table_is_current() -> None:
    assert table.main([]) == 0


def test_the_django_demo_constants_are_the_seed_and_the_template_route() -> None:
    root = Path(__file__).resolve().parents[3]
    seed = (root / "apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py").read_text(encoding="utf-8")
    prices = {code: (Decimal(setup), Decimal(unit)) for code, setup, unit in re.findall(
        r'OperationPriceSeed\("(\w+)", Decimal\("([\d.]+)"\), Decimal\("([\d.]+)"\), "item"\)', seed)}
    assert len(prices) == 9
    for code, pair in table.DJANGO_DEMO["route"].items():
        assert prices[code] == pair
    material = table.DJANGO_DEMO["material"]
    assert f'code="{material["code"]}"' in seed
    assert f'"price": Decimal("{material["price"]}")' in seed
    assert f'"waste_percent": Decimal("{material["waste_percent"]}")' in seed
