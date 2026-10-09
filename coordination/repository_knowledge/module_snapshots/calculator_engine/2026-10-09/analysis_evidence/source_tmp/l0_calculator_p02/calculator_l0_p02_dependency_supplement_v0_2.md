# Calculator Engine L0 — P02 dependency supplement

## Identity

- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- HEAD == upstream: `true`
- Canonical worktree clean: `true`
- Base packet: `tmp/l0_calculator_p02/calculator_l0_p02_semantic_packet_manifest_v0_2.json`
- Dependency files: **6**

## Why this supplement exists

The base P02 packet exposed direct semantic dependencies that are required before P02 can be closed safely: calculation request normalization/idempotency identity, brand runtime defaults, request-context fallback, API error projection, and Telegram alert side effects.

## Dependency inventory

- `apps/admin/catalog/services/calculation_contracts.py` — 62 lines — `sha256:a17ce61be77ea1e8b583b03c61095eccf81a76e3041dd7c819007e85a194d08c`
- `apps/admin/catalog/services/brand_runtime.py` — 61 lines — `sha256:0b3581aa9171ece3fb754b7a5c78205a2caa634c2c30d1c7486ab4490bb2993e`
- `apps/admin/catalog/services/brand_projection.py` — 72 lines — `sha256:2109729abba7efbae7cf9942a13ef5e3082dfeb7ee4d225b466264923829977c`
- `apps/api/backend/calculator_engine/shared/request_context.py` — 105 lines — `sha256:b7c0fcd8397566d9b42b2915329b2086e6b7b8b6c0aca272b637908478f4d915`
- `apps/api/backend/calculator_engine/app/api_errors.py` — 125 lines — `sha256:ccf96fd0a49b9d49a7fa1cf2678fc1c28687848c0e1652d2c98cb2fec7e944a6`
- `apps/api/backend/calculator_engine/adapters/alerts/telegram.py` — 74 lines — `sha256:a5d13dd4ce9b76f39f0fbc4b5f4ca87917eaa233d9da50db1e5dadda3124ce05`

---

## Dependency 01: `apps/admin/catalog/services/calculation_contracts.py`

- SHA256: `a17ce61be77ea1e8b583b03c61095eccf81a76e3041dd7c819007e85a194d08c`
- Size: `1673` bytes
- Lines: `62`
- Python parse: `PASS`
- Classes: `CalculationRequest`, `CalculationResult`
- Functions: `to_normalized_payload`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal


@dataclass(frozen=True, slots=True)
class CalculationRequest:
    source: str
    brand_code: str = ""
    customer_ref: str = ""
    external_order_id: str | None = None
    external_customer_id: str | None = None
    idempotency_key: str | None = None

    product_template_code: str = ""
    material_code: str = ""
    quantity: int = 1
    selected_operation_codes: tuple[str, ...] = ()

    locale: str = "en"
    currency: str = "USD"

    input_payload_json: dict = field(default_factory=dict)

    def to_normalized_payload(self) -> dict:
        return {
            "source": self.source,
            "brand_code": self.brand_code,
            "customer_ref": self.customer_ref,
            "external_order_id": self.external_order_id,
            "external_customer_id": self.external_customer_id,
            "idempotency_key": self.idempotency_key,
            "product_template_code": self.product_template_code,
            "material_code": self.material_code,
            "quantity": self.quantity,
            "selected_operation_codes": list(self.selected_operation_codes),
            "locale": self.locale,
            "currency": self.currency,
        }


@dataclass(frozen=True, slots=True)
class CalculationResult:
    calculation_id: str | None
    source: str

    template_code: str
    material_code: str
    quantity: int
    selected_operation_codes: tuple[str, ...]

    locale: str
    currency: str

    route: list
    lines: list
    subtotal: Decimal
    total: Decimal

    human_report_json: dict
    external_report_json: dict
```

---

## Dependency 02: `apps/admin/catalog/services/brand_runtime.py`

- SHA256: `0b3581aa9171ece3fb754b7a5c78205a2caa634c2c30d1c7486ab4490bb2993e`
- Size: `1638` bytes
- Lines: `61`
- Python parse: `PASS`
- Classes: `BrandRuntimeDefaults`
- Functions: `resolve_brand_runtime_defaults`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

from dataclasses import dataclass

from catalog.models import UiBrand


@dataclass(frozen=True, slots=True)
class BrandRuntimeDefaults:
    brand_code: str
    locale: str
    currency: str
    source_locale: str
    source_currency: str


def resolve_brand_runtime_defaults(
    *,
    brand_code: str,
    explicit_locale: str | None,
    explicit_currency: str | None,
    fallback_locale: str,
    fallback_currency: str,
) -> BrandRuntimeDefaults:
    """Resolve effective locale/currency for intake flow.

    Priority:
        locale: explicit -> brand default -> fallback
        currency: explicit -> brand default -> fallback
    """
    brand = UiBrand.objects.filter(code=brand_code, active=True).first()
    if brand is None:
        raise ValueError(f"UiBrand not found: {brand_code}")

    if explicit_locale:
        locale = explicit_locale
        source_locale = "explicit"
    elif brand.default_locale:
        locale = brand.default_locale
        source_locale = "brand-default"
    else:
        locale = fallback_locale
        source_locale = "request-context"

    if explicit_currency:
        currency = explicit_currency.upper()
        source_currency = "explicit"
    elif brand.default_currency:
        currency = brand.default_currency
        source_currency = "brand-default"
    else:
        currency = fallback_currency
        source_currency = "request-context"

    return BrandRuntimeDefaults(
        brand_code=brand.code,
        locale=locale,
        currency=currency,
        source_locale=source_locale,
        source_currency=source_currency,
    )
```

---

## Dependency 03: `apps/admin/catalog/services/brand_projection.py`

- SHA256: `2109729abba7efbae7cf9942a13ef5e3082dfeb7ee4d225b466264923829977c`
- Size: `2000` bytes
- Lines: `72`
- Python parse: `PASS`
- Classes: `BrandCatalogProjection`, `BrandTemplateOption`
- Functions: `build_brand_catalog_projection`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

from dataclasses import dataclass

from catalog.models import UiBrand


@dataclass(frozen=True, slots=True)
class BrandTemplateOption:
    code: str
    name: str
    product_type_code: str
    product_type_name: str
    default_enabled: bool
    sort_order: int


@dataclass(frozen=True, slots=True)
class BrandCatalogProjection:
    brand_code: str
    brand_name: str
    region_code: str
    default_locale: str
    default_currency: str
    default_skin_code: str | None
    templates: list[BrandTemplateOption]


def build_brand_catalog_projection(
    brand: UiBrand,
    *,
    locale: str,
) -> BrandCatalogProjection:
    visibilities = (
        brand.template_visibilities.select_related(
            "product_template",
            "product_template__product_type",
        )
        .filter(
            active=True,
            is_visible=True,
            product_template__active=True,
            product_template__product_type__active=True,
        )
        .order_by("sort_order", "product_template__sort_order", "product_template__name_uk")
    )

    templates: list[BrandTemplateOption] = []
    for item in visibilities:
        template = item.product_template
        product_type = template.product_type

        templates.append(
            BrandTemplateOption(
                code=template.code,
                name=template.get_name(locale),
                product_type_code=product_type.code,
                product_type_name=product_type.get_name(locale),
                default_enabled=item.default_enabled,
                sort_order=item.sort_order,
            )
        )

    return BrandCatalogProjection(
        brand_code=brand.code,
        brand_name=brand.name,
        region_code=brand.region_code,
        default_locale=brand.default_locale,
        default_currency=brand.default_currency,
        default_skin_code=brand.default_skin.code if brand.default_skin else None,
        templates=templates,
    )
```

---

## Dependency 04: `apps/api/backend/calculator_engine/shared/request_context.py`

- SHA256: `b7c0fcd8397566d9b42b2915329b2086e6b7b8b6c0aca272b637908478f4d915`
- Size: `2764` bytes
- Lines: `105`
- Python parse: `PASS`
- Classes: `ResolvedRequestContext`
- Functions: `normalize_locale`, `resolve_currency_by_country`, `resolve_locale_by_country`, `resolve_request_context`

### Git provenance

- `cbddf17a2cbc` — 2026-05-14T16:35:35+03:00 — feat: add multilingual catalog preview and quote api foundation
- `dacb91be1d13` — 2026-05-09T13:39:44+03:00 — ci: align workflow with current project structure
- `840534ba1c95` — 2025-12-01T09:57:46+00:00 — Rename app-level infra -> django_infra; keep root infra for ops

### Current content

```python
from __future__ import annotations

from contextvars import ContextVar
from dataclasses import dataclass

REQUEST_ID_VAR: ContextVar[str] = ContextVar("request_id", default="-")

EUROPEAN_COUNTRY_CODES = {
    "AL", "AD", "AT", "BE", "BA", "BG", "HR", "CY", "CZ", "DK", "EE", "FI",
    "FR", "DE", "GR", "HU", "IS", "IE", "IT", "LV", "LI", "LT", "LU", "MT",
    "MD", "MC", "ME", "NL", "MK", "NO", "PL", "PT", "RO", "SM", "RS", "SK",
    "SI", "ES", "SE", "CH", "UA", "GB", "VA",
}

COUNTRY_TO_LOCALE = {
    "UA": "uk",
    "PL": "pl",
    "DE": "de",
    "FR": "fr",
    "ES": "es",
    "IT": "it",
    "GB": "en",
    "US": "en",
}


@dataclass(frozen=True, slots=True)
class ResolvedRequestContext:
    locale: str
    currency: str
    country_code: str | None
    source_locale: str
    source_currency: str


def normalize_locale(value: str | None) -> str | None:
    if not value:
        return None
    value = value.strip().lower()
    if not value:
        return None

    primary = value.split(",")[0].split(";")[0].strip()
    if not primary:
        return None

    return primary.split("-")[0]


def resolve_currency_by_country(country_code: str | None) -> str:
    if not country_code:
        return "USD"
    return "EUR" if country_code.upper() in EUROPEAN_COUNTRY_CODES else "USD"


def resolve_locale_by_country(country_code: str | None) -> str:
    if not country_code:
        return "en"
    return COUNTRY_TO_LOCALE.get(country_code.upper(), "en")


def resolve_request_context(
    *,
    explicit_locale: str | None = None,
    explicit_currency: str | None = None,
    accept_language: str | None = None,
    country_code: str | None = None,
) -> ResolvedRequestContext:
    locale = normalize_locale(explicit_locale)
    currency = explicit_currency.upper() if explicit_currency else None
    country_code = country_code.upper() if country_code else None

    if locale:
        source_locale = "explicit"
    else:
        locale = normalize_locale(accept_language)
        if locale:
            source_locale = "accept-language"
        else:
            locale = resolve_locale_by_country(country_code)
            source_locale = "geoip-default"

    if currency:
        source_currency = "explicit"
    else:
        currency = resolve_currency_by_country(country_code)
        source_currency = "geoip-default"

    return ResolvedRequestContext(
        locale=locale or "en",
        currency=currency or "USD",
        country_code=country_code,
        source_locale=source_locale,
        source_currency=source_currency,
    )


__all__ = [
    "REQUEST_ID_VAR",
    "ResolvedRequestContext",
    "normalize_locale",
    "resolve_currency_by_country",
    "resolve_locale_by_country",
    "resolve_request_context",
]
```

---

## Dependency 05: `apps/api/backend/calculator_engine/app/api_errors.py`

- SHA256: `ccf96fd0a49b9d49a7fa1cf2678fc1c28687848c0e1652d2c98cb2fec7e944a6`
- Size: `3321` bytes
- Lines: `125`
- Python parse: `PASS`
- Classes: `ApiErrorBody`, `ApiErrorEnvelope`, `ApiMeta`
- Functions: `build_api_error_response`, `build_api_meta`, `build_intake_processing_error_response`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

from typing import Literal

from fastapi.responses import JSONResponse
from pydantic import BaseModel

from calculator_engine.shared.request_context import REQUEST_ID_VAR


class ApiMeta(BaseModel):
    schema_version: str
    request_id: str


class ApiErrorBody(BaseModel):
    code: str
    message: str
    detail: str
    request_id: str
    retryable: bool


class ApiErrorEnvelope(BaseModel):
    status: Literal["error"]
    error: ApiErrorBody
    meta: ApiMeta


def build_api_meta() -> ApiMeta:
    request_id = REQUEST_ID_VAR.get("-")
    return ApiMeta(
        schema_version="v1",
        request_id=request_id,
    )


def build_api_error_response(
    *,
    status_code: int,
    code: str,
    message: str,
    detail: str,
    retryable: bool = False,
) -> JSONResponse:
    request_id = REQUEST_ID_VAR.get("-")
    payload = ApiErrorEnvelope(
        status="error",
        error=ApiErrorBody(
            code=code,
            message=message,
            detail=detail,
            request_id=request_id,
            retryable=retryable,
        ),
        meta=build_api_meta(),
    )
    return JSONResponse(
        status_code=status_code,
        content=payload.model_dump(mode="json"),
    )


def build_intake_processing_error_response(detail: str) -> JSONResponse:
    if detail.startswith("UiBrand not found:"):
        return build_api_error_response(
            status_code=400,
            code="brand_not_found",
            message="Brand not found.",
            detail=detail,
            retryable=False,
        )

    if detail.startswith("Material not found:"):
        return build_api_error_response(
            status_code=400,
            code="material_not_found",
            message="Material not found.",
            detail=detail,
            retryable=False,
        )

    if detail.startswith("ProductTemplate not found:"):
        return build_api_error_response(
            status_code=400,
            code="product_template_not_found",
            message="Product template not found.",
            detail=detail,
            retryable=False,
        )

    if detail.startswith("Invalid selected operations"):
        return build_api_error_response(
            status_code=400,
            code="invalid_selected_operations",
            message="Selected operations are invalid for current configuration.",
            detail=detail,
            retryable=False,
        )

    if detail.startswith("Quantity is required.") or detail.startswith("Quantity must"):
        return build_api_error_response(
            status_code=400,
            code="invalid_quantity",
            message="Quantity is invalid.",
            detail=detail,
            retryable=False,
        )

    if detail.startswith("selected_operation_codes must be a list."):
        return build_api_error_response(
            status_code=400,
            code="invalid_selected_operation_codes",
            message="selected_operation_codes must be a list.",
            detail=detail,
            retryable=False,
        )

    return build_api_error_response(
        status_code=400,
        code="intake_processing_error",
        message="Intake request cannot be processed.",
        detail=detail,
        retryable=False,
    )
```

---

## Dependency 06: `apps/api/backend/calculator_engine/adapters/alerts/telegram.py`

- SHA256: `a5d13dd4ce9b76f39f0fbc4b5f4ca87917eaa233d9da50db1e5dadda3124ce05`
- Size: `2455` bytes
- Lines: `74`
- Python parse: `PASS`
- Functions: `_truncate`, `build_intake_alert_message`, `send_telegram_alert`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

import html
import logging
import os
from typing import Any
from urllib import parse, request

logger = logging.getLogger(__name__)


def _truncate(value: Any, limit: int = 200) -> str:
    text = "" if value is None else str(value)
    text = text.strip()
    if len(text) <= limit:
        return text
    return text[: limit - 3] + "..."


def build_intake_alert_message(
    *,
    event_type: str,
    detail: str,
    payload: dict[str, Any] | None = None,
) -> str:
    payload = payload or {}

    lines = [
        "⚠️ <b>Calculator intake alert</b>",
        f"<b>event:</b> {html.escape(_truncate(event_type, 64))}",
        f"<b>detail:</b> {html.escape(_truncate(detail, 300))}",
        f"<b>brand:</b> {html.escape(_truncate(payload.get('brand_code') or '-', 64))}",
        f"<b>external_order_id:</b> {html.escape(_truncate(payload.get('external_order_id') or '-', 128))}",
        f"<b>external_customer_id:</b> {html.escape(_truncate(payload.get('external_customer_id') or '-', 128))}",
        f"<b>idempotency_key:</b> {html.escape(_truncate(payload.get('idempotency_key') or '-', 128))}",
        f"<b>template:</b> {html.escape(_truncate(payload.get('product_template_code') or '-', 64))}",
        f"<b>material:</b> {html.escape(_truncate(payload.get('material_code') or '-', 64))}",
        f"<b>quantity:</b> {html.escape(_truncate(payload.get('quantity') or '-', 32))}",
    ]
    return "\n".join(lines)


def send_telegram_alert(message: str) -> bool:
    """Send best-effort Telegram alert. Returns False if disabled or failed."""
    bot_token = os.getenv("CALC_TELEGRAM_ALERT_BOT_TOKEN", "").strip()
    chat_id = os.getenv("CALC_TELEGRAM_ALERT_CHAT_ID", "").strip()

    if not bot_token or not chat_id:
        return False

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    data = parse.urlencode(
        {
            "chat_id": chat_id,
            "text": message,
            "parse_mode": "HTML",
            "disable_web_page_preview": "true",
        }
    ).encode("utf-8")

    req = request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )

    try:
        with request.urlopen(req, timeout=5) as response:
            response.read()
        return True
    except Exception:
        logger.exception("Failed to send Telegram alert.")
        return False
```

---

## Questions to resolve before P02 closeout

1. What exact fields participate in idempotency equality?
2. Are raw/audit/client metadata part of identity or only audit evidence?
3. Are brand locale/currency defaults local projection/config semantics rather than Calculator-owned brand truth?
4. What fallback values come from request context?
5. Are API error builders transport projection only?
6. Is Telegram alerting best-effort and should its direct coupling be deferred to P09 reconciliation?

## Next

Return this supplement together with the base P02 packet for final semantic classification. Do not mutate Calculator canonical files.
