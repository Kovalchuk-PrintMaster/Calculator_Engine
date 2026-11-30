#!/usr/bin/env python3
"""The one-chain plan, the condition before step 1 (the analyst 2026-11-29 19:30): the old price against pricing_v1 on a
fixed set of orders, every difference explained, the big ones to the owner before the switch.

The fixed set: every shown ready business card variant x the runs 100, 500, 1000 on the order date 2026-12-01.
Columns: the old POST /price/quote (the stub core: 10 UAH a piece), the Django quote (catalog build_price_quote),
pricing_v1 (the engine). Writes docs/one_chain/price_table_v0_1.md with --write; without flags checks the file is
current.

The Django column: the owner's read-only dump of calc_pg (2026-11-30 10:32, package calc_pg_price_tables_dump_v0_4)
holds exactly the demo seed apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py - one material
(tintoretto_neve_300, 6.00 a sheet, 5 % waste, note "Demo price for pricing foundation v1"), the nine operation
prices of the seed, and the catalog of the fake library client. So the column is computed here from the seed in git
(DJANGO_DEMO, checked against the seed file by a test), not from the dump outside git: build_price_quote for
business_card_standard on that one material with its default route (guillotine_cut required, digital_print on by
default). It is the same for every variant - the demo knows one paper only.
"""

from __future__ import annotations

import argparse
import sys
from datetime import date
from decimal import ROUND_UP, Decimal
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

# The demo seed (seed_catalog_pricing_demo.py) as build_price_quote reads it; a test checks these against the file.
DJANGO_DEMO = {
    "material": {"code": "tintoretto_neve_300", "price": Decimal("6.00"), "waste_percent": Decimal("5.00")},
    "route": {  # business_card_standard: guillotine_cut required, digital_print default_enabled
        "guillotine_cut": (Decimal("0.00"), Decimal("0.20")),
        "digital_print": (Decimal("0.00"), Decimal("1.50")),
    },
}


def django_demo_quote(run: int) -> Decimal:
    """build_price_quote of apps/admin/catalog/services/pricing.py on the demo seed: the material is billed per piece
    with waste (the run x 1.05 rounded up, x the sheet price - the old code does not lay pieces out on a sheet), every
    route step as setup + unit price x the run."""
    material = DJANGO_DEMO["material"]
    pieces = (Decimal(run) * (1 + material["waste_percent"] / 100)).quantize(Decimal("1"), rounding=ROUND_UP)
    total = material["price"] * pieces
    for setup, unit in DJANGO_DEMO["route"].values():
        total += setup + unit * run
    return total.quantize(Decimal("0.01"))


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
                        "django": float(django_demo_quote(run)), "pricing_v1": new, "diff": (old - new) / new if new else None})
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
        "- Django (`build_price_quote`) — **демо, а не ціни друкарні.** Дамп бази `calc_pg` (власник, 30.11 10:32) містить",
        "  рівно демонстраційне заповнення `seed_catalog_pricing_demo`: один папір Tintoretto Neve 300 по 6 грн за аркуш",
        "  («Demo price for pricing foundation v1»), дев'ять цін операцій без джерел і каталог підставної бібліотеки.",
        "  Тому стовпець однаковий для всіх варіантів, а стара формула бере папір за кожну візитку, а не за аркуш",
        "  (100 візиток = 105 аркушів). Переносити з цієї бази нічого: робочих цін у ній немає.",
        f"- Рядків із різницею заглушки понад {int(BIG * 100)} %: {big} — усі через заглушку; власникові — до перемикання.",
        "",
        "| Варіант | Тираж | `/price/quote` (заглушка) | Django | `pricing_v1` | Різниця заглушки |",
        "|---|---|---|---|---|---|",
    ]
    for r in table:
        diff = f"{r['diff'] * 100:+.0f} %" if r["diff"] is not None else "—"
        lines.append(f"| `{r['variant']}` {r['name']} | {r['run']} | {r['old_stub']:.2f} | {r['django']:.2f} (демо) | "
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
