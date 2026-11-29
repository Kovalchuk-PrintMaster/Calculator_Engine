#!/usr/bin/env python3
"""The one-chain plan, the condition before step 1 (the analyst 2026-11-29 19:30): the old price against pricing_v1 on a
fixed set of orders, every difference explained, the big ones to the owner before the switch.

The fixed set: every shown ready business card variant x the runs 100, 500, 1000 on the order date 2026-12-01.
Columns: the old POST /price/quote (the stub core: 10 UAH a piece), the Django quote (catalog build_price_quote -
needs the calculator's database calc_pg, not readable here: a question), pricing_v1 (the engine). Writes
docs/one_chain/price_table_v0_1.md with --write; without flags checks the file is current.
"""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "apps" / "api" / "backend"))

from calculator_engine.domain.pricing.core import QuoteInput, compute_quote  # noqa: E402
from calculator_engine.pricing_v1 import cli, load  # noqa: E402
from calculator_engine.pricing_v1.engine import quote_ready_variant  # noqa: E402

OUT = REPO / "docs" / "one_chain" / "price_table_v0_1.md"
RUNS = (100, 500, 1000)
ON = date(2026, 12, 1)
BIG = 0.30          # a difference above 30 % goes to the owner before the switch


def rows() -> list[dict]:
    data = load(cli.DEFAULT_DATA)
    out = []
    for variant in sorted(data.variants["variants"], key=lambda v: v["order"]):
        if variant["status"] != "shown":
            continue
        for run in RUNS:
            new = quote_ready_variant(data, variant["id"], run, mode="client", order_date=ON)["items"][0]["price_total"]
            old = compute_quote(QuoteInput(product_id=variant["id"], qty=run, audience="b2c")).total
            out.append({"variant": variant["id"], "name": variant["name_uk"], "run": run, "old_stub": old,
                        "django": None, "pricing_v1": new, "diff": (old - new) / new if new else None})
    return out


def render(table: list[dict]) -> str:
    big = sum(1 for r in table if r["diff"] is not None and abs(r["diff"]) > BIG)
    lines = [
        "# Стара ціна проти `pricing_v1` — перед кроком 1 «один ланцюжок»",
        "",
        "Згенеровано `support/tools/one_chain_price_table_v0_1.py` — руками не правити. Набір сталий: показані готові",
        f"варіанти візиток × тиражі {', '.join(map(str, RUNS))}, дата замовлення {ON.isoformat()}, ціна клієнта, грн.",
        "",
        "**Пояснення різниць.**",
        "- `/price/quote` — заглушка старого ядра: 10 грн за штуку на будь-що, без матеріалу, друку й тиражу. Ця ціна ніде",
        "  не справжня, тож різниця з `pricing_v1` пояснюється тим, що заглушка нічого не рахує. Споживачів у коді немає",
        "  (лише сам маршрут, позначений застарілим).",
        "- Django (`build_price_quote`, ціни `MaterialPrice`/`OperationPrice`) — **не пораховано**: дані в базі калькулятора",
        "  `calc_pg`, доступу на читання в мене немає. Це питання (див. звіт доглядачки).",
        f"- Рядків із різницею понад {int(BIG * 100)} %: {big} — усі через заглушку; власникові — до перемикання.",
        "",
        "| Варіант | Тираж | `/price/quote` (заглушка) | Django | `pricing_v1` | Різниця заглушки |",
        "|---|---|---|---|---|---|",
    ]
    for r in table:
        diff = f"{r['diff'] * 100:+.0f} %" if r["diff"] is not None else "—"
        lines.append(f"| `{r['variant']}` {r['name']} | {r['run']} | {r['old_stub']:.2f} | не пораховано | "
                     f"{r['pricing_v1']:.2f} | {diff} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    text = render(rows())
    if args.write:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(text, encoding="utf-8")
        print("ONE_CHAIN_PRICE_TABLE=WRITTEN")
        return 0
    if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
        print("ONE_CHAIN_PRICE_TABLE=STALE - run with --write")
        return 1
    print("ONE_CHAIN_PRICE_TABLE=CURRENT")
    return 0


if __name__ == "__main__":
    sys.exit(main())
