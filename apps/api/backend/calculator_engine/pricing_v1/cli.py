"""The local command of the calculator for the bot (the first game slice, before the gateway; K197 later).

    python -m calculator_engine.pricing_v1.cli variants [--mode client|manager] [--product business_card|sticker]
    python -m calculator_engine.pricing_v1.cli quote < request.json
    python -m calculator_engine.pricing_v1.cli page sections|variants|card [--variant BCV-...] [--mode ...]

JSON in, JSON out, by the draft contract calculator.engine_quote.v0_1. The command answers only from a committed
revision of the module: a checkout with uncommitted changes is refused (K19 - services read committed revisions; the
protection against wrong actions, K269). Every answer names the engine revision and the data revisions, and the same
request gives the same calculation_id. A forbidden combination is an answer, never a crash (V7); a bad request is an
answer with status "bad_request" and exit code 2.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from datetime import date
from pathlib import Path
from typing import Any

from calculator_engine.pricing_v1 import leaflet, load, policies, sticker
from calculator_engine.pricing_v1.data import CalculatorData, UnknownId
from calculator_engine.pricing_v1.engine import quote_business_card, quote_ready_variant
from calculator_engine.pricing_v1.sheet_product import SheetRequestError

REPO = Path(__file__).resolve().parents[5]
DEFAULT_DATA = REPO / "support" / "fixtures" / "pricing_v1" / "library_calculator_v0"
CONTRACT = "calculator.engine_quote.v0_1"
STATUS_ORDER = ["ok", "partly_blocked", "out_of_bounds"]


class BadRequest(ValueError):
    pass


def engine_revision(repo: Path = REPO) -> str:
    """The commit of the checkout; refuses a dirty tree so an answer always maps to a commit."""
    def git(*args: str) -> str:
        return subprocess.run(["git", "-C", str(repo), *args], text=True, capture_output=True, check=True).stdout

    try:
        commit = git("rev-parse", "HEAD").strip()
        dirty = git("status", "--porcelain").strip()
    except (OSError, subprocess.CalledProcessError) as error:
        raise RuntimeError(f"not a git checkout of the calculator: {error}") from error
    if dirty:
        raise RuntimeError("the checkout has uncommitted changes - the command answers only from a committed revision")
    return commit


PRODUCTS = ("business_card", "sticker")


def variants(data: CalculatorData, mode: str = "client", product: str = "business_card") -> dict[str, Any]:
    """The ready variants of one product - outside only the shown ones (K268); the manager also sees the rest with
    their status. Stickers (the game 2, front 91): the library's ready sticker variants SKV-..., priced by `quote`."""
    if product not in PRODUCTS:
        raise BadRequest(f"unknown product {product}")
    source = data.variants["variants"] if product == "business_card" else data.rollout["sticker_variants"]["variants"]
    rows = []
    for v in sorted(source, key=lambda v: v["order"]):
        if mode == "client" and v["status"] != "shown":
            continue
        row = {k: v[k] for k in ("id", "order", "name_uk", "default_run")}
        row["what_uk"] = v.get("what_uk") or v.get("size_mm") or ""
        row["product"] = product
        # the unit of a run: a sheet of stickers is ordered by sheets (the owner 2026-12-01: 1, 5, 10, 20)
        row["unit"] = "sheet" if "sheet" in str(v.get("size_mm") or "") else "piece"
        if mode == "manager":
            row["status"] = v["status"]
        rows.append(row)
    return {"contract": CONTRACT, "product": product, "variants": rows}


def _layers(raw: list[dict[str, Any]]) -> list[policies.GroupPolicy]:
    out = []
    for item in raw:
        start, end = item.get("start"), item.get("end")
        out.append(policies.GroupPolicy(
            float(item["pct"]), bool(item.get("temporary", False)),
            date.fromisoformat(start) if start else None, date.fromisoformat(end) if end else None,
        ))
    return out


def quote(data: CalculatorData, request: dict[str, Any], revision: str) -> dict[str, Any]:
    if not isinstance(request, dict) or not request.get("request_id"):
        raise BadRequest("request_id is required")
    runs = request.get("runs") or []
    if not runs or not all(isinstance(r, int) and r > 0 for r in runs):
        raise BadRequest("runs must be a list of positive integers")
    mode = request.get("mode", "client")
    if mode not in ("client", "manager"):
        raise BadRequest("mode is client or manager")
    order_date = date.fromisoformat(str(request["order_date"])[:10]) if request.get("order_date") else None
    terms = request.get("client_terms") or {}
    kwargs: dict[str, Any] = {
        "mode": mode,
        "order_date": order_date,
        "layers": _layers(terms.get("layers", [])),
        "ignore_group_policies": bool(terms.get("ignore_group_policies", False)),
        "client_fixed_total": terms.get("client_fixed_total"),
    }
    params = request.get("parameters") or {}
    variant_id = str(request.get("ready_variant") or "")
    if variant_id.startswith("SKV-") or params.get("product") == "sticker":
        return _envelope(request, revision, [_sheet(data, request, params, runs, mode, order_date, "sticker")])
    if variant_id.startswith("LFV-") or params.get("product") == "leaflet":
        return _envelope(request, revision, [_sheet(data, request, params, runs, mode, order_date, "leaflet")])
    answers = []
    for run in runs:
        if request.get("ready_variant"):
            try:
                data.variant(request["ready_variant"])
            except (KeyError, StopIteration, ValueError) as error:
                raise BadRequest(f"unknown ready_variant {request['ready_variant']}") from error
            answers.append(quote_ready_variant(data, request["ready_variant"], run, **kwargs))
        elif params.get("material") and params.get("print"):
            answers.append(quote_business_card(
                data, params["material"], params["print"], run, coating=params.get("coating"),
                operations=params.get("operations") or [], **kwargs,
            ))
        else:
            raise BadRequest("give ready_variant or parameters.material and parameters.print")
    return _envelope(request, revision, answers)


def _sheet(
    data: CalculatorData, request: dict[str, Any], params: dict[str, Any], runs: list[int], mode: str,
    order_date: date | None, product: str,
) -> dict[str, Any]:
    """Stickers (N2.A2) and leaflets (N2.A3): a ready variant or parameters size, material, print."""
    by_variant = {"sticker": sticker.quote_sticker_variant, "leaflet": leaflet.quote_leaflet_variant}[product]
    by_params = {"sticker": sticker.quote_sticker, "leaflet": leaflet.quote_leaflet}[product]
    try:
        if request.get("ready_variant"):
            return by_variant(data, request["ready_variant"], runs, mode, order_date)
        if not (params.get("size") and params.get("material") and params.get("print")):
            raise BadRequest(f"a {product} needs parameters.size, parameters.material and parameters.print")
        return by_params(data, params["size"], params["material"], params["print"], runs, mode, order_date)
    except UnknownId as error:
        raise BadRequest(f"unknown id {error}") from error
    except SheetRequestError as error:
        raise BadRequest(str(error)) from error


def _envelope(request: dict[str, Any], revision: str, answers: list[dict[str, Any]]) -> dict[str, Any]:
    status = max((a["status"] for a in answers), key=STATUS_ORDER.index)
    canonical = json.dumps({"request": {k: v for k, v in request.items() if k != "request_id"},
                            "data": answers[0]["data_revisions"], "engine": revision},
                           sort_keys=True, ensure_ascii=False)
    return {
        "contract": CONTRACT,
        "request_id": request["request_id"],
        "calculation_id": "calc-" + hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16],
        "engine_revision": revision,
        "status": status,
        "items": [item for a in answers for item in a["items"]],
        "blocked": answers[0]["blocked"],
        "advice": answers[0]["advice"],
        "assumptions": sorted({x for a in answers for x in a["assumptions"]}),
        "data_revisions": answers[0]["data_revisions"],
        "ready_variant": request.get("ready_variant"),
    }


def main(argv: list[str] | None = None, stdin: Any = None, stdout: Any = None) -> int:
    stdin, stdout = stdin or sys.stdin, stdout or sys.stdout
    parser = argparse.ArgumentParser(prog="calculator_engine.pricing_v1.cli")
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    sub = parser.add_subparsers(dest="command", required=True)
    v = sub.add_parser("variants")
    v.add_argument("--mode", choices=["client", "manager"], default="client")
    v.add_argument("--product", choices=list(PRODUCTS), default="business_card")
    sub.add_parser("quote")
    pg = sub.add_parser("page")
    pg.add_argument("screen", choices=["sections", "variants", "card"])
    pg.add_argument("--mode", choices=["client", "manager"], default="client")
    pg.add_argument("--variant", default="BCV-0001")
    args = parser.parse_args(argv)
    try:
        revision = engine_revision()
    except RuntimeError as error:
        json.dump({"contract": CONTRACT, "status": "refused", "error": str(error)}, stdout, ensure_ascii=False)
        stdout.write("\n")
        return 3
    data = load(args.data)
    try:
        if args.command == "variants":
            answer = variants(data, args.mode, args.product) | {"engine_revision": revision}
        elif args.command == "page":
            from calculator_engine.pricing_v1 import page_model
            body = page_model.page(data, args.screen, args.mode, args.variant)
            answer = {"contract": CONTRACT, "page": args.screen, "mode": args.mode, "body": body,
                      "engine_revision": revision}
        else:
            answer = quote(data, json.load(stdin), revision)
    except (BadRequest, json.JSONDecodeError) as error:
        json.dump({"contract": CONTRACT, "status": "bad_request", "error": str(error)}, stdout, ensure_ascii=False)
        stdout.write("\n")
        return 2
    json.dump(answer, stdout, ensure_ascii=False, sort_keys=True)
    stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
