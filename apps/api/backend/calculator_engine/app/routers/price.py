"""
Price router.

Purpose:
    Expose HTTP endpoints to calculate quotes for product configurations.
    This module handles request/response schemas and delegates math to domain.

Contract:
    POST /price/engine-quote - the one price of the calculator (the one-chain plan, step 1; K309): the answer of
        calculator.engine_quote.v0_1 from the engine pricing_v1, the same as the local command for the bot.
    GET /price/page/{screen} - the phone page data (N5 without the console login, TD-009): client mode only; the
        manager mode waits for the login and is refused with 403.
    POST /price/quote - DEPRECATED, the old stub core (domain/pricing/core.py); kept working until its consumers move,
        then it goes to the module archive (nothing deleted, K264).

Notes:
    - Pydantic v2 models are used for input/output validation.
    - Domain is responsible for pure calculation; router must stay I/O-free.
"""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from calculator_engine.domain.pricing.core import QuoteInput, compute_quote
from calculator_engine.pricing_v1 import cli as engine_cli, load as load_engine_data, page_model
from calculator_engine.pricing_v1.data import UnknownId
from calculator_engine.shared.constants import SUPPORTED_AUDIENCES

router = APIRouter(
    prefix="/price",
    tags=["price"],
    responses={404: {"description": "Not found"}},
)


# ------------------------- Schemas (Pydantic v2) -------------------------------


class QuoteRequest(BaseModel):
    """Input schema for POST /price/quote."""

    product_id: str = Field(..., description="Product identifier (SKU/code).")
    qty: int = Field(..., ge=1, description="Ordered quantity (>= 1).")
    audience: str = Field("b2c", description="Audience segment affects modifiers/output")

    attributes: dict[str, Any] | None = Field(
        default=None, description="Variant attributes (color/size/material/...)"
    )
    options: dict[str, Any] | None = Field(
        default=None, description="Extra options (rush/delivery/finishes/...)"
    )


class QuoteResponse(BaseModel):
    """Output schema for POST /price/quote (stable minimal contract)."""

    unit_price: float
    subtotal: float
    vat: float
    total: float
    lead_time_days: int


# ----------------------------- Endpoints --------------------------------------


@router.post("/engine-quote", summary="The price from the engine pricing_v1 (calculator.engine_quote.v0_1)")
def post_engine_quote(request: dict[str, Any]) -> dict[str, Any]:
    """One answer per request: the contract fields of the engine, its commit and the data revisions.

    A bad request is 400 with the reason; a checkout with uncommitted changes is 503 (answers come only from a
    committed revision, K19).
    """
    try:
        revision = engine_cli.engine_revision()
    except RuntimeError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    try:
        return engine_cli.quote(load_engine_data(engine_cli.DEFAULT_DATA), request, revision)
    except engine_cli.BadRequest as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@router.get("/page/{screen}", summary="The phone page data from the engine (N5, client mode until TD-009)")
def get_page(screen: str, mode: str = "client", variant: str = "BCV-0001", own_run: int | None = None) -> dict[str, Any]:
    """The body of one screen of the calculator's phone page; every price from the engine (K268, K269).

    The manager mode shows costs and hidden variants, so without the console login it is refused (403, TD-009).
    """
    if mode != "client":
        raise HTTPException(status_code=403, detail="the manager mode waits for the console login (TD-009)")
    if screen not in page_model.SCREENS:
        raise HTTPException(status_code=404, detail=f"unknown screen {screen!r}")
    if own_run is not None and own_run < 1:
        raise HTTPException(status_code=400, detail="own_run must be >= 1")
    try:
        revision = engine_cli.engine_revision()
    except RuntimeError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    data = load_engine_data(engine_cli.DEFAULT_DATA)
    try:
        body = page_model.page(data, screen, mode, variant, own_run)
    except (UnknownId, ValueError) as error:
        raise HTTPException(status_code=400, detail=str(error) or f"unknown variant {variant!r}") from error
    return {"contract": engine_cli.CONTRACT, "page": screen, "mode": mode, "body": body, "engine_revision": revision}


@router.post("/quote", summary="DEPRECATED - the old stub core; use /price/engine-quote", response_model=QuoteResponse,
             deprecated=True)
def post_quote(req: QuoteRequest) -> QuoteResponse:
    """Compute a quote for the given configuration (temporary stub).

    Validation:
        - Ensures audience is supported.
        - qty validated by Pydantic (>= 1).

    Raises:
        HTTPException(400): if audience is unsupported (defensive).
    """
    if req.audience not in SUPPORTED_AUDIENCES:
        raise HTTPException(status_code=400, detail="Unsupported audience")

    out = compute_quote(
        QuoteInput(
            product_id=req.product_id,
            qty=req.qty,
            audience=req.audience,
            attributes=req.attributes or {},
            options=req.options or {},
        )
    )

    # NOTE: Router does not return domain dataclass directly to keep HTTP schema explicit.
    return QuoteResponse(
        unit_price=out.unit_price,
        subtotal=out.subtotal,
        vat=out.vat,
        total=out.total,
        lead_time_days=out.lead_time_days,
    )
