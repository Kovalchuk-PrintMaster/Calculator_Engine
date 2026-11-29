"""The one-chain plan, the condition before step 1: the price table is current and covers the fixed set."""

from __future__ import annotations

import importlib.util
from pathlib import Path

TOOL = Path(__file__).resolve().parents[2] / "tools" / "one_chain_price_table_v0_1.py"
spec = importlib.util.spec_from_file_location("one_chain_price_table", TOOL)
table = importlib.util.module_from_spec(spec)
spec.loader.exec_module(table)


def test_the_fixed_set_is_every_shown_variant_times_three_runs() -> None:
    rows = table.rows()
    assert len(rows) == 21 and {r["run"] for r in rows} == {100, 500, 1000}
    assert all(r["django"] is None and r["pricing_v1"] > 0 for r in rows)
    assert rows[0]["old_stub"] == 1000.0 and rows[0]["pricing_v1"] == 300.0


def test_the_committed_table_is_current() -> None:
    assert table.main([]) == 0
