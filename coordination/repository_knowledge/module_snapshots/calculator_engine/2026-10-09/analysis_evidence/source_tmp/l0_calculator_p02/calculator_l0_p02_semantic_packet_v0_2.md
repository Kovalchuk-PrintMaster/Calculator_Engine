# Calculator Engine L0 — P02 semantic packet

## Packet identity

- Packet: `P02 quote_intake_normalization_and_calculation_jobs`
- Current HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- HEAD == upstream: `true`
- Canonical worktree clean: `true`
- Canonical mutation performed: `false`
- P01 closeout available: `true`
- P01 status: `SEMANTIC_REVIEW_COMPLETE`

## Classification vocabulary

- `CURRENT_CANONICAL`
- `CURRENT_USEFUL`
- `HISTORICAL_CONTEXT`
- `SUPERSEDED`
- `CONTRADICTS`
- `DUPLICATE`
- `UNCERTAIN_NEEDS_RECONCILIATION`
- `CANDIDATE_RETIREMENT`

## P02 source inventory

- `apps/admin/catalog/admin/admin_calculation_jobs.py` — 42 lines — `sha256:b47a23a930c35a1a5944bc55cfc27844fc44c5ab645548ba43c562351d0e0c70`
- `apps/admin/catalog/models_catalog/model_calculation_jobs.py` — 83 lines — `sha256:92bbd56497f2ffae45152cc721595f3f657e9bbe9a6cebc02496cf5314abfac8`
- `apps/admin/catalog/services/calculation_processor.py` — 234 lines — `sha256:23937824dbb687db2c75db2b8eac6356eeaf7a9eb42a846b6310fb03f0cce08a`
- `apps/api/backend/calculator_engine/app/intake_normalization.py` — 79 lines — `sha256:70f84d429c256ba750423743ff229069a5b5113b9aa7371903e9bf2093e6927e`
- `apps/api/backend/calculator_engine/app/routers/intake.py` — 192 lines — `sha256:a0be3fdb60c347f6ec75219f9a3088f4abe2ffcccfb7bd6d0cc98ffb00e8f13c`
- `apps/api/backend/calculator_engine/app/schemas/intake_v1.py` — 44 lines — `sha256:a73cf9730e06b9e33e873758ddcbfd8b37930851406aff9c22e911d2f2d8a60f`
- `apps/api/backend/calculator_engine/app/services/intake_alerts.py` — 27 lines — `sha256:c2520f3b58c903a9e733caded00655ddd89197de232ae7bedaa30541458b4c36`
- `apps/api/backend/calculator_engine/app/services/intake_application.py` — 174 lines — `sha256:2fa98208e31105e8b3deb8bcd948a906ac04063c1914a18addc814832f609a18`
- `apps/api/backend/calculator_engine/app/services/intake_request_mapper.py` — 81 lines — `sha256:d55b4d5e98544ff20d63a10d50b542ab4af24307faa6904bff6d68077e9df51a`
- `support/fixtures/calculator/calculation_job_snapshot_example.json` — 19 lines — `sha256:90c89154bbab1afeedb66d56e0c384304a7d96b1484c71285d8b39c93cee95e4`
- `support/tests/unit/test_intake_normalization.py` — 31 lines — `sha256:50302df75c5241f17989f06aaf42b6fa0698d8a36915e884e9a642c3d0681b26`
- `support/tests/unit/test_intake_quote_api.py` — 259 lines — `sha256:748e08add516aacec55d3ad1ca7d67e20d3341fc0bcf7e2d1c05d3fa1793fdda`

## Cross-packet evidence inventory

- `support/tests/unit/test_price_quote.py` — 196 lines — `sha256:7dc30c5e79057632996a052a5d58cc118d1e656ca6f2d8c7aeec796e4248f9ce`

---

## Source 01 [P02_SOURCE]: `apps/admin/catalog/admin/admin_calculation_jobs.py`

- SHA256: `b47a23a930c35a1a5944bc55cfc27844fc44c5ab645548ba43c562351d0e0c70`
- Size: `1018` bytes
- Lines: `42`
- Python parse: `PASS`
- Classes: `CalculationJobAdmin`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from django.contrib import admin

from ..models import CalculationJob


@admin.register(CalculationJob)
class CalculationJobAdmin(admin.ModelAdmin):
    list_display = (
        "public_id",
        "source",
        "status",
        "brand_code",
        "external_order_id",
        "product_template_code",
        "material_code",
        "quantity",
        "currency",
        "total",
        "created_at",
        "finished_at",
    )
    list_filter = ("source", "status", "brand_code", "currency", "locale")
    search_fields = (
        "public_id",
        "external_order_id",
        "external_customer_id",
        "customer_ref",
        "product_template_code",
        "material_code",
        "idempotency_key",
    )
    ordering = ("-created_at",)
    readonly_fields = (
        "public_id",
        "created_at",
        "finished_at",
        "request_payload_json",
        "normalized_request_json",
        "human_report_json",
        "external_report_json",
        "error_message",
    )
```

---

## Source 02 [P02_SOURCE]: `apps/admin/catalog/models_catalog/model_calculation_jobs.py`

- SHA256: `92bbd56497f2ffae45152cc721595f3f657e9bbe9a6cebc02496cf5314abfac8`
- Size: `2928` bytes
- Lines: `83`
- Python parse: `PASS`
- Classes: `CalculationJob`, `CalculationSource`, `CalculationStatus`, `Meta`
- Functions: `__str__`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

from uuid import uuid4

from django.db import models


class CalculationSource(models.TextChoices):
    MANUAL = "manual", "Manual"
    EXTERNAL = "external", "External"


class CalculationStatus(models.TextChoices):
    PENDING = "pending", "Pending"
    COMPLETED = "completed", "Completed"
    FAILED = "failed", "Failed"


class CalculationJob(models.Model):
    public_id = models.UUIDField(default=uuid4, unique=True, editable=False, db_index=True)

    source = models.CharField(
        max_length=16,
        choices=CalculationSource.choices,
        default=CalculationSource.MANUAL,
        db_index=True,
    )
    status = models.CharField(
        max_length=16,
        choices=CalculationStatus.choices,
        default=CalculationStatus.PENDING,
        db_index=True,
    )

    brand_code = models.CharField(max_length=64, blank=True, default="", db_index=True)
    customer_ref = models.CharField(max_length=128, blank=True, default="", db_index=True)

    external_order_id = models.CharField(max_length=128, blank=True, default="", db_index=True)
    external_customer_id = models.CharField(max_length=128, blank=True, default="", db_index=True)
    idempotency_key = models.CharField(
        max_length=128,
        null=True,
        blank=True,
        unique=True,
        db_index=True,
    )

    product_template_code = models.CharField(max_length=64, db_index=True)
    material_code = models.CharField(max_length=64, db_index=True)
    quantity = models.PositiveIntegerField()

    selected_operation_codes_json = models.JSONField(default=list, blank=True)

    locale = models.CharField(max_length=16, default="en")
    currency = models.CharField(max_length=8, default="USD")

    request_payload_json = models.JSONField(default=dict, blank=True)
    normalized_request_json = models.JSONField(default=dict, blank=True)

    human_report_json = models.JSONField(default=dict, blank=True)
    external_report_json = models.JSONField(default=dict, blank=True)

    subtotal = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    total = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)

    error_message = models.TextField(blank=True, default="")

    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    finished_at = models.DateTimeField(null=True, blank=True, db_index=True)

    class Meta:
        db_table = "calculation_jobs"
        verbose_name = "Calculation job"
        verbose_name_plural = "Calculation jobs"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["source", "status", "created_at"]),
            models.Index(fields=["external_order_id", "created_at"]),
            models.Index(fields=["brand_code", "created_at"]),
        ]

    def __str__(self) -> str:
        return f"{self.public_id} [{self.source}:{self.status}]"
```

---

## Source 03 [P02_SOURCE]: `apps/admin/catalog/services/calculation_processor.py`

- SHA256: `23937824dbb687db2c75db2b8eac6356eeaf7a9eb42a846b6310fb03f0cce08a`
- Size: `7281` bytes
- Lines: `234`
- Python parse: `PASS`
- Classes: `CalculationIdempotencyConflictError`, `CalculationProcessingError`
- Functions: `build_calculation_result_from_job`, `create_calculation_job`, `fail_calculation_job`, `finalize_calculation_job`, `get_reused_calculation_job`, `process_calculation_request`, `run_calculation_request`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from catalog.models import CalculationJob, Material, ProductTemplate
from catalog.services.calculation_contracts import CalculationRequest, CalculationResult
from catalog.services.pricing import PricingDataError, build_price_quote
from catalog.services.report_projection import (
    build_external_quote_response,
    build_human_quote_report,
)
from catalog.services.route_builder import RouteValidationError


class CalculationProcessingError(ValueError):
    """Raised when calculation request cannot be processed."""


class CalculationIdempotencyConflictError(CalculationProcessingError):
    """Raised when idempotency key is reused with different payload."""


VALID_CALCULATION_SOURCES = {"manual", "external"}


def build_calculation_result_from_job(job: CalculationJob) -> CalculationResult:
    human_report = job.human_report_json or {}
    external_report = job.external_report_json or {}

    return CalculationResult(
        calculation_id=str(job.public_id),
        source=job.source,
        template_code=job.product_template_code,
        material_code=job.material_code,
        quantity=job.quantity,
        selected_operation_codes=tuple(job.selected_operation_codes_json or []),
        locale=job.locale,
        currency=job.currency,
        route=human_report.get("route", []),
        lines=human_report.get("lines", []),
        subtotal=job.subtotal or Decimal("0.00"),
        total=job.total or Decimal("0.00"),
        human_report_json=human_report,
        external_report_json=external_report,
    )


def create_calculation_job(request: CalculationRequest) -> CalculationJob:
    return CalculationJob.objects.create(
        source=request.source,
        status="pending",
        brand_code=request.brand_code,
        customer_ref=request.customer_ref,
        external_order_id=request.external_order_id or "",
        external_customer_id=request.external_customer_id or "",
        idempotency_key=request.idempotency_key,
        product_template_code=request.product_template_code,
        material_code=request.material_code,
        quantity=request.quantity,
        selected_operation_codes_json=list(request.selected_operation_codes),
        locale=request.locale,
        currency=request.currency,
        request_payload_json=request.input_payload_json,
        normalized_request_json=request.to_normalized_payload(),
    )


def finalize_calculation_job(
    job: CalculationJob,
    result: CalculationResult,
) -> CalculationJob:
    job.status = "completed"
    job.subtotal = result.subtotal
    job.total = result.total
    job.human_report_json = result.human_report_json
    job.external_report_json = result.external_report_json
    job.finished_at = timezone.now()
    job.save(
        update_fields=[
            "status",
            "subtotal",
            "total",
            "human_report_json",
            "external_report_json",
            "finished_at",
        ]
    )
    return job


def fail_calculation_job(
    job: CalculationJob,
    exc: Exception,
) -> CalculationJob:
    job.status = "failed"
    job.error_message = str(exc)
    job.finished_at = timezone.now()
    job.save(update_fields=["status", "error_message", "finished_at"])
    return job


def run_calculation_request(
    request: CalculationRequest,
    *,
    calculation_id: str | None = None,
) -> CalculationResult:
    if request.source not in VALID_CALCULATION_SOURCES:
        raise CalculationProcessingError(
            f"Unsupported calculation source: {request.source}"
        )

    if request.quantity <= 0:
        raise CalculationProcessingError("Quantity must be greater than zero.")

    try:
        template = ProductTemplate.objects.get(
            code=request.product_template_code,
            active=True,
        )
    except ProductTemplate.DoesNotExist as exc:
        raise CalculationProcessingError(
            f"ProductTemplate not found: {request.product_template_code}"
        ) from exc

    try:
        material = Material.objects.get(
            code=request.material_code,
            active=True,
        )
    except Material.DoesNotExist as exc:
        raise CalculationProcessingError(
            f"Material not found: {request.material_code}"
        ) from exc

    try:
        quote = build_price_quote(
            product_template=template,
            material=material,
            quantity=request.quantity,
            selected_operation_codes=list(request.selected_operation_codes),
            strict=True,
            locale=request.locale,
        )
    except (PricingDataError, RouteValidationError) as exc:
        raise CalculationProcessingError(str(exc)) from exc

    human_report_json = build_human_quote_report(
        request=request,
        quote=quote,
        calculation_id=calculation_id,
    )
    external_report_json = build_external_quote_response(
        request=request,
        quote=quote,
        calculation_id=calculation_id,
    )

    return CalculationResult(
        calculation_id=calculation_id,
        source=request.source,
        template_code=request.product_template_code,
        material_code=request.material_code,
        quantity=request.quantity,
        selected_operation_codes=request.selected_operation_codes,
        locale=request.locale,
        currency=request.currency,
        route=quote.route,
        lines=quote.lines,
        subtotal=quote.subtotal,
        total=quote.total,
        human_report_json=human_report_json,
        external_report_json=external_report_json,
    )


def get_reused_calculation_job(
    request: CalculationRequest,
) -> tuple[CalculationJob, CalculationResult] | None:
    if not request.idempotency_key:
        return None

    job = CalculationJob.objects.filter(
        idempotency_key=request.idempotency_key
    ).first()

    if job is None:
        return None

    expected_payload = request.to_normalized_payload()
    actual_payload = job.normalized_request_json or {}

    if actual_payload != expected_payload:
        raise CalculationIdempotencyConflictError(
            "Idempotency key already exists for different request payload."
        )

    if job.status == "completed":
        return job, build_calculation_result_from_job(job)

    if job.status == "failed":
        raise CalculationProcessingError(
            "Idempotency key belongs to failed calculation job."
        )

    raise CalculationProcessingError(
        "Idempotency key belongs to unfinished calculation job."
    )


@transaction.atomic
def process_calculation_request(
    request: CalculationRequest,
) -> tuple[CalculationJob, CalculationResult, bool]:
    reused = get_reused_calculation_job(request)
    if reused is not None:
        job, result = reused
        return job, result, True

    job = create_calculation_job(request)

    try:
        result = run_calculation_request(
            request=request,
            calculation_id=str(job.public_id),
        )
    except Exception as exc:
        fail_calculation_job(job, exc)
        raise

    finalize_calculation_job(job, result)
    return job, result, False
```

---

## Source 04 [P02_SOURCE]: `apps/api/backend/calculator_engine/app/intake_normalization.py`

- SHA256: `70f84d429c256ba750423743ff229069a5b5113b9aa7371903e9bf2093e6927e`
- Size: `2867` bytes
- Lines: `79`
- Python parse: `PASS`
- Classes: `IntakeNormalizationError`
- Functions: `_clean_nullable_text`, `_clean_operation_code`, `_clean_text`, `normalize_quote_intake_payload`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

from typing import Any

from calculator_engine.shared.request_context import normalize_locale


class IntakeNormalizationError(ValueError):
    """Raised when intake payload cannot be normalized safely."""


def _clean_text(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def _clean_nullable_text(value: Any) -> str | None:
    cleaned = _clean_text(value)
    return cleaned or None


def _clean_operation_code(value: Any) -> str | None:
    cleaned = _clean_text(value).lower().replace(" ", "_")
    return cleaned or None


def normalize_quote_intake_payload(payload: dict[str, Any]) -> dict[str, Any]:
    """Normalize external intake payload into stable internal form."""
    if not isinstance(payload, dict):
        raise IntakeNormalizationError("Intake payload must be an object.")

    normalized = dict(payload)

    normalized["source"] = _clean_text(payload.get("source") or "external").lower() or "external"
    normalized["brand_code"] = _clean_text(payload.get("brand_code")).lower()
    normalized["customer_ref"] = _clean_text(payload.get("customer_ref"))
    normalized["external_order_id"] = _clean_nullable_text(payload.get("external_order_id"))
    normalized["external_customer_id"] = _clean_nullable_text(payload.get("external_customer_id"))
    normalized["idempotency_key"] = _clean_nullable_text(payload.get("idempotency_key"))

    normalized["product_template_code"] = _clean_text(
        payload.get("product_template_code")
    ).lower()
    normalized["material_code"] = _clean_text(payload.get("material_code")).lower()

    locale = normalize_locale(payload.get("locale"))
    normalized["locale"] = locale

    currency = _clean_text(payload.get("currency")).upper()
    normalized["currency"] = currency or None

    raw_quantity = payload.get("quantity")
    if raw_quantity in (None, ""):
        raise IntakeNormalizationError("Quantity is required.")
    try:
        normalized["quantity"] = int(raw_quantity)
    except (TypeError, ValueError) as exc:
        raise IntakeNormalizationError("Quantity must be an integer.") from exc

    raw_operations = payload.get("selected_operation_codes") or []
    if not isinstance(raw_operations, list):
        raise IntakeNormalizationError("selected_operation_codes must be a list.")

    cleaned_operations: list[str] = []
    seen: set[str] = set()
    for item in raw_operations:
        code = _clean_operation_code(item)
        if not code or code in seen:
            continue
        cleaned_operations.append(code)
        seen.add(code)

    normalized["selected_operation_codes"] = cleaned_operations

    input_payload_json = payload.get("input_payload_json")
    normalized["input_payload_json"] = input_payload_json if isinstance(input_payload_json, dict) else {}

    return normalized
```

---

## Source 05 [P02_SOURCE]: `apps/api/backend/calculator_engine/app/routers/intake.py`

- SHA256: `a0be3fdb60c347f6ec75219f9a3088f4abe2ffcccfb7bd6d0cc98ffb00e8f13c`
- Size: `5996` bytes
- Lines: `192`
- Python parse: `PASS`
- Classes: `CalculationQuoteIntakeData`, `CalculationQuoteIntakeEnvelope`, `CalculationQuoteIntakeRequest`, `IntakeResolvedContextResponse`
- Functions: `intake_quote`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

from decimal import Decimal
from typing import Literal,Any

from fastapi import APIRouter, Depends, Body
from pydantic import BaseModel, Field

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.api_errors import (
    build_api_error_response,
    build_intake_processing_error_response,
)
from calculator_engine.app.dependencies.context import get_request_context
from calculator_engine.app.services.intake_alerts import notify_intake_alert
from calculator_engine.app.services.intake_application import (
    IntakeApplicationBrandError,
    IntakeApplicationIdempotencyConflictError,
    IntakeApplicationNormalizationError,
    IntakeApplicationProcessingError,
    process_quote_intake,
)
from calculator_engine.shared.request_context import ResolvedRequestContext

from calculator_engine.app.schemas.reports import (
    ExternalQuoteReportSchema,
    HumanQuoteReportSchema,
)

from calculator_engine.app.api_errors import (
    ApiMeta,
    build_api_error_response,
    build_api_meta,
    build_intake_processing_error_response,
)
from calculator_engine.app.schemas.reports import (
    ExternalQuoteReportSchema,
    HumanQuoteReportSchema,
)
from calculator_engine.app.schemas.intake_v1 import ExternalQuoteIntakeRequestV1

router = APIRouter(
    prefix="/intake/orders",
    tags=["intake"],
    responses={404: {"description": "Not found"}},
)


class CalculationQuoteIntakeRequest(BaseModel):
    source: Literal["manual", "external"] = "external"

    brand_code: str = ""
    customer_ref: str = ""
    external_order_id: str | None = None
    external_customer_id: str | None = None
    idempotency_key: str | None = None

    product_template_code: str
    material_code: str
    quantity: int = Field(ge=1)
    selected_operation_codes: list[str] = Field(default_factory=list)

    locale: str | None = None
    currency: str | None = None

    input_payload_json: dict = Field(default_factory=dict)
    
class IntakeResolvedContextResponse(BaseModel):
    locale: str
    currency: str
    source_locale: str
    source_currency: str
    brand_code: str

    
class CalculationQuoteIntakeData(BaseModel):
    job_public_id: str
    status: str
    source: str
    reused: bool
    locale: str
    currency: str
    subtotal: Decimal
    total: Decimal
    context: IntakeResolvedContextResponse
    human_report: HumanQuoteReportSchema
    external_report: ExternalQuoteReportSchema


class CalculationQuoteIntakeEnvelope(BaseModel):
    status: Literal["ok"]
    data: CalculationQuoteIntakeData
    meta: ApiMeta


@router.post(
    "/quote",
    summary="Process automated quote intake request",
    response_model=CalculationQuoteIntakeEnvelope,
)
def intake_quote(
    payload: CalculationQuoteIntakeRequest | ExternalQuoteIntakeRequestV1 = Body(...),
    context: ResolvedRequestContext = Depends(get_request_context),
):
    
    setup_django()

    raw_payload = payload.model_dump(mode="python")
    
    try:
        result = process_quote_intake(
            raw_payload=raw_payload,
            request_context_locale=context.locale,
            request_context_currency=context.currency,
        )
    except IntakeApplicationNormalizationError as exc:
        notify_intake_alert(
            event_type="intake_normalization_error",
            detail=str(exc),
            payload=raw_payload,
        )
        return build_api_error_response(
            status_code=400,
            code="intake_normalization_error",
            message="Intake payload normalization failed.",
            detail=str(exc),
            retryable=False,
        )
    except IntakeApplicationBrandError as exc:
        notify_intake_alert(
            event_type="intake_brand_resolution_error",
            detail=str(exc),
            payload=raw_payload,
        )
        return build_intake_processing_error_response(str(exc))
    except IntakeApplicationIdempotencyConflictError as exc:
        notify_intake_alert(
            event_type="intake_idempotency_conflict",
            detail=str(exc),
            payload=raw_payload,
        )
        return build_api_error_response(
            status_code=409,
            code="idempotency_conflict",
            message="Idempotency key already exists for different request payload.",
            detail=str(exc),
            retryable=False,
        )
    except IntakeApplicationProcessingError as exc:
        notify_intake_alert(
            event_type="intake_processing_error",
            detail=str(exc),
            payload=raw_payload,
        )
        return build_intake_processing_error_response(str(exc))
    except Exception as exc:
        notify_intake_alert(
            event_type="intake_unexpected_error",
            detail=str(exc),
            payload=raw_payload,
        )
        return build_api_error_response(
            status_code=500,
            code="intake_internal_error",
            message="Internal error while processing intake request.",
            detail=str(exc),
            retryable=True,
        )

    return CalculationQuoteIntakeEnvelope(
        status="ok",
        data=CalculationQuoteIntakeData(
            job_public_id=result.job_public_id,
            status=result.status,
            source=result.source,
            reused=result.reused,
            locale=result.locale,
            currency=result.currency,
            subtotal=result.subtotal,
            total=result.total,
            context=IntakeResolvedContextResponse(
                locale=result.context.locale,
                currency=result.context.currency,
                source_locale=result.context.source_locale,
                source_currency=result.context.source_currency,
                brand_code=result.context.brand_code,
            ),
            human_report=result.human_report,
            external_report=result.external_report,
        ),
        meta=build_api_meta(),
    )
```

---

## Source 06 [P02_SOURCE]: `apps/api/backend/calculator_engine/app/schemas/intake_v1.py`

- SHA256: `a73cf9730e06b9e33e873758ddcbfd8b37930851406aff9c22e911d2f2d8a60f`
- Size: `1241` bytes
- Lines: `44`
- Python parse: `PASS`
- Classes: `ExternalClientMetaSchema`, `ExternalQuoteIntakeDataV1`, `ExternalQuoteIntakeRequestV1`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class ExternalClientMetaSchema(BaseModel):
    model_config = ConfigDict(extra="ignore")

    channel: Literal["web", "mobile", "site", "api"] = "web"
    device: Literal["desktop", "mobile", "tablet", "unknown"] = "unknown"
    app_version: str | None = None
    platform: str | None = None


class ExternalQuoteIntakeDataV1(BaseModel):
    model_config = ConfigDict(extra="ignore")

    source: Literal["manual", "external"] = "external"

    brand_code: str = ""
    customer_ref: str = ""
    external_order_id: str | None = None
    external_customer_id: str | None = None
    idempotency_key: str | None = None

    product_template_code: str
    material_code: str
    quantity: int
    selected_operation_codes: list[str] = Field(default_factory=list)

    locale: str | None = None
    currency: str | None = None

    input_payload_json: dict = Field(default_factory=dict)


class ExternalQuoteIntakeRequestV1(BaseModel):
    model_config = ConfigDict(extra="ignore")

    schema_version: str
    client: ExternalClientMetaSchema = Field(default_factory=ExternalClientMetaSchema)
    data: ExternalQuoteIntakeDataV1
```

---

## Source 07 [P02_SOURCE]: `apps/api/backend/calculator_engine/app/services/intake_alerts.py`

- SHA256: `c2520f3b58c903a9e733caded00655ddd89197de232ae7bedaa30541458b4c36`
- Size: `661` bytes
- Lines: `27`
- Python parse: `PASS`
- Functions: `notify_intake_alert`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from calculator_engine.adapters.alerts.telegram import (
    build_intake_alert_message,
    send_telegram_alert,
)


def notify_intake_alert(
    *,
    event_type: str,
    detail: str,
    payload: Mapping[str, Any] | None = None,
) -> bool:
    """Send best-effort intake alert to Telegram."""
    message = build_intake_alert_message(
        event_type=event_type,
        detail=detail,
        payload=dict(payload or {}),
    )
    return send_telegram_alert(message)

#== End of file: app/apps/api/backend/calculator_engine/app/services/intake_alerts.py
```

---

## Source 08 [P02_SOURCE]: `apps/api/backend/calculator_engine/app/services/intake_application.py`

- SHA256: `2fa98208e31105e8b3deb8bcd948a906ac04063c1914a18addc814832f609a18`
- Size: `5940` bytes
- Lines: `174`
- Python parse: `PASS`
- Classes: `IntakeApplicationBrandError`, `IntakeApplicationError`, `IntakeApplicationIdempotencyConflictError`, `IntakeApplicationNormalizationError`, `IntakeApplicationProcessingError`, `IntakeQuoteSuccess`, `IntakeResolvedContext`
- Functions: `process_quote_intake`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any

from calculator_engine.app.intake_normalization import (
    IntakeNormalizationError,
    normalize_quote_intake_payload,
)
from calculator_engine.app.services.intake_request_mapper import (
    IntakeRequestMappingError,
    map_external_quote_intake_request,
)


@dataclass(frozen=True, slots=True)
class IntakeResolvedContext:
    locale: str
    currency: str
    source_locale: str
    source_currency: str
    brand_code: str


@dataclass(frozen=True, slots=True)
class IntakeQuoteSuccess:
    job_public_id: str
    status: str
    source: str
    reused: bool
    locale: str
    currency: str
    subtotal: Decimal
    total: Decimal
    context: IntakeResolvedContext
    human_report: dict
    external_report: dict


class IntakeApplicationError(ValueError):
    """Base application-layer error for intake flow."""


class IntakeApplicationNormalizationError(IntakeApplicationError):
    """Raised when raw payload cannot be normalized."""


class IntakeApplicationBrandError(IntakeApplicationError):
    """Raised when brand resolution fails."""


class IntakeApplicationProcessingError(IntakeApplicationError):
    """Raised when calculation processing fails."""


class IntakeApplicationIdempotencyConflictError(IntakeApplicationError):
    """Raised when idempotency key conflicts with existing payload."""


def process_quote_intake(
    *,
    raw_payload: dict[str, Any],
    request_context_locale: str,
    request_context_currency: str,
) -> IntakeQuoteSuccess:
    """Run full intake flow and return HTTP-agnostic result."""
    from catalog.services import (
        CalculationIdempotencyConflictError,
        CalculationProcessingError,
        CalculationRequest,
        process_calculation_request,
        resolve_brand_runtime_defaults,
    )

    try:
        mapped_request = map_external_quote_intake_request(raw_payload)
    except IntakeRequestMappingError as exc:
        raise IntakeApplicationNormalizationError(str(exc)) from exc

    try:
        normalized_payload = normalize_quote_intake_payload(
            mapped_request.processing_payload
        )
    except IntakeNormalizationError as exc:
        raise IntakeApplicationNormalizationError(str(exc)) from exc

    if normalized_payload["brand_code"]:
        try:
            resolved = resolve_brand_runtime_defaults(
                brand_code=normalized_payload["brand_code"],
                explicit_locale=normalized_payload["locale"],
                explicit_currency=normalized_payload["currency"],
                fallback_locale=request_context_locale,
                fallback_currency=request_context_currency,
            )
            effective_locale = resolved.locale
            effective_currency = resolved.currency
            resolved_brand_code = resolved.brand_code
            source_locale = resolved.source_locale
            source_currency = resolved.source_currency
        except ValueError as exc:
            raise IntakeApplicationBrandError(str(exc)) from exc
    else:
        effective_locale = normalized_payload["locale"] or request_context_locale
        effective_currency = (
            normalized_payload["currency"] or request_context_currency
        ).upper()
        resolved_brand_code = ""
        source_locale = (
            "explicit" if normalized_payload["locale"] else "request-context"
        )
        source_currency = (
            "explicit" if normalized_payload["currency"] else "request-context"
        )

    audit_payload = {
        "raw_payload": raw_payload,
        "mapped_payload": mapped_request.processing_payload,
        "request_shape": mapped_request.request_shape,
        "schema_version": mapped_request.schema_version,
        "client": mapped_request.client_meta,
        "normalized_payload": normalized_payload,
        "resolved_context": {
            "locale": effective_locale,
            "currency": effective_currency,
            "source_locale": source_locale,
            "source_currency": source_currency,
            "brand_code": resolved_brand_code,
        },
    }

    request = CalculationRequest(
        source=normalized_payload["source"],
        brand_code=normalized_payload["brand_code"],
        customer_ref=normalized_payload["customer_ref"],
        external_order_id=normalized_payload["external_order_id"],
        external_customer_id=normalized_payload["external_customer_id"],
        idempotency_key=normalized_payload["idempotency_key"],
        product_template_code=normalized_payload["product_template_code"],
        material_code=normalized_payload["material_code"],
        quantity=normalized_payload["quantity"],
        selected_operation_codes=tuple(normalized_payload["selected_operation_codes"]),
        locale=effective_locale,
        currency=effective_currency,
        input_payload_json=audit_payload,
    )

    try:
        job, result, reused = process_calculation_request(request)
    except CalculationIdempotencyConflictError as exc:
        raise IntakeApplicationIdempotencyConflictError(str(exc)) from exc
    except CalculationProcessingError as exc:
        raise IntakeApplicationProcessingError(str(exc)) from exc

    return IntakeQuoteSuccess(
        job_public_id=str(job.public_id),
        status=job.status,
        source=request.source,
        reused=reused,
        locale=result.locale,
        currency=result.currency,
        subtotal=result.subtotal,
        total=result.total,
        context=IntakeResolvedContext(
            locale=effective_locale,
            currency=effective_currency,
            source_locale=source_locale,
            source_currency=source_currency,
            brand_code=resolved_brand_code,
        ),
        human_report=result.human_report_json,
        external_report=result.external_report_json,
    )
```

---

## Source 09 [P02_SOURCE]: `apps/api/backend/calculator_engine/app/services/intake_request_mapper.py`

- SHA256: `d55b4d5e98544ff20d63a10d50b542ab4af24307faa6904bff6d68077e9df51a`
- Size: `2581` bytes
- Lines: `81`
- Python parse: `PASS`
- Classes: `IntakeRequestMappingError`, `IntakeRequestMappingResult`
- Functions: `_extract_validation_message`, `map_external_quote_intake_request`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from pydantic import ValidationError

from calculator_engine.app.schemas.intake_v1 import ExternalQuoteIntakeRequestV1


class IntakeRequestMappingError(ValueError):
    """Raised when external intake request cannot be mapped."""


@dataclass(frozen=True, slots=True)
class IntakeRequestMappingResult:
    processing_payload: dict[str, Any]
    schema_version: str
    request_shape: str
    client_meta: dict[str, Any]


def _extract_validation_message(exc: ValidationError) -> str:
    errors = exc.errors()
    if not errors:
        return "Invalid external intake request."

    first = errors[0]
    loc = ".".join(str(part) for part in first.get("loc", []))
    msg = first.get("msg", "Invalid value.")
    if loc:
        return f"Invalid external intake request field '{loc}': {msg}"
    return f"Invalid external intake request: {msg}"


def map_external_quote_intake_request(
    raw_payload: dict[str, Any],
) -> IntakeRequestMappingResult:
    """Map external intake payload into internal flat payload.

    Supports:
        - legacy flat payload
        - versioned envelope with schema_version='v1'
    """
    if not isinstance(raw_payload, dict):
        raise IntakeRequestMappingError("Intake payload must be a JSON object.")

    schema_version = raw_payload.get("schema_version")
    if schema_version is None:
        return IntakeRequestMappingResult(
            processing_payload=dict(raw_payload),
            schema_version="legacy-flat",
            request_shape="flat",
            client_meta={},
        )

    if schema_version != "v1":
        raise IntakeRequestMappingError(
            f"Unsupported intake schema_version: {schema_version}"
        )

    try:
        parsed = ExternalQuoteIntakeRequestV1.model_validate(raw_payload)
    except ValidationError as exc:
        raise IntakeRequestMappingError(_extract_validation_message(exc)) from exc

    processing_payload = parsed.data.model_dump(mode="python")
    existing_input_payload = processing_payload.get("input_payload_json") or {}

    processing_payload["input_payload_json"] = {
        **existing_input_payload,
        "_external_schema_version": parsed.schema_version,
        "_client": parsed.client.model_dump(mode="python"),
    }

    return IntakeRequestMappingResult(
        processing_payload=processing_payload,
        schema_version=parsed.schema_version,
        request_shape="external-envelope",
        client_meta=parsed.client.model_dump(mode="python"),
    )
```

---

## Source 10 [P02_SOURCE]: `support/fixtures/calculator/calculation_job_snapshot_example.json`

- SHA256: `90c89154bbab1afeedb66d56e0c384304a7d96b1484c71285d8b39c93cee95e4`
- Size: `570` bytes
- Lines: `19`
- Python parse: `NOT_PYTHON`

### Git provenance

- `3f76efc6b485` — 2026-05-29T18:20:15+03:00 — Harden Calculator result projection snapshots

### Current content

```json
{
  "job_public_id": "example-job-001",
  "source": "external",
  "status": "completed",
  "brand_code": "printmaster_pl",
  "customer_ref": "site:SITE-CUSTOMER-777",
  "external_order_id": "SITE-ORDER-2001",
  "external_customer_id": "SITE-CUSTOMER-777",
  "product_template_code": "business_card_standard",
  "material_code": "tintoretto_neve_300",
  "quantity": 100,
  "locale": "pl",
  "currency": "EUR",
  "subtotal": "1100.00",
  "total": "1100.00",
  "error_message": "",
  "created_at": "2026-05-29T00:00:00+00:00",
  "finished_at": "2026-05-29T00:00:01+00:00"
}
```

---

## Source 11 [P02_SOURCE]: `support/tests/unit/test_intake_normalization.py`

- SHA256: `50302df75c5241f17989f06aaf42b6fa0698d8a36915e884e9a642c3d0681b26`
- Size: `1289` bytes
- Lines: `31`
- Python parse: `PASS`
- Functions: `test_normalize_quote_intake_payload_trims_and_deduplicates`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

from calculator_engine.app.intake_normalization import normalize_quote_intake_payload


def test_normalize_quote_intake_payload_trims_and_deduplicates() -> None:
    payload = normalize_quote_intake_payload(
        {
            "source": " EXTERNAL ",
            "brand_code": " PrintMaster_PL ",
            "external_order_id": "  ORDER-1  ",
            "external_customer_id": "  CUSTOMER-1  ",
            "product_template_code": " Business_Card_Standard ",
            "material_code": " Tintoretto_Neve_300 ",
            "quantity": "100",
            "locale": "pl-PL",
            "currency": " eur ",
            "selected_operation_codes": [" foil ", "FOIL", " digital_print ", "", None],
        }
    )

    assert payload["source"] == "external"
    assert payload["brand_code"] == "printmaster_pl"
    assert payload["external_order_id"] == "ORDER-1"
    assert payload["external_customer_id"] == "CUSTOMER-1"
    assert payload["product_template_code"] == "business_card_standard"
    assert payload["material_code"] == "tintoretto_neve_300"
    assert payload["quantity"] == 100
    assert payload["locale"] == "pl"
    assert payload["currency"] == "EUR"
    assert payload["selected_operation_codes"] == ["foil", "digital_print"]
```

---

## Source 12 [P02_SOURCE]: `support/tests/unit/test_intake_quote_api.py`

- SHA256: `748e08add516aacec55d3ad1ca7d67e20d3341fc0bcf7e2d1c05d3fa1793fdda`
- Size: `8827` bytes
- Lines: `259`
- Python parse: `PASS`
- Functions: `test_external_intake_quote_accepts_schema_v1_mobile_envelope`, `test_external_intake_quote_explicit_values_override_brand_defaults`, `test_external_intake_quote_rejects_bad_material`, `test_external_intake_quote_rejects_idempotency_conflict`, `test_external_intake_quote_rejects_invalid_quantity_format`, `test_external_intake_quote_rejects_unknown_brand`, `test_external_intake_quote_rejects_unknown_schema_version`, `test_external_intake_quote_reuses_existing_job_by_idempotency_key`, `test_external_intake_quote_uses_brand_defaults`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow

### Current content

```python
from __future__ import annotations

from uuid import uuid4

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)


def test_external_intake_quote_uses_brand_defaults() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "brand_code": "printmaster_pl",
            "external_order_id": "SITE-ORDER-1001",
            "external_customer_id": "SITE-CUSTOMER-501",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "selected_operation_codes": ["foil"],
        },
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    assert data["status"] == "completed"
    assert data["source"] == "external"
    assert data["reused"] is False
    assert data["locale"] == "pl"
    assert data["currency"] == "EUR"
    assert data["total"] == "1100.00"

    assert data["context"]["locale"] == "pl"
    assert data["context"]["currency"] == "EUR"
    assert data["context"]["source_locale"] == "brand-default"
    assert data["context"]["source_currency"] == "brand-default"
    assert data["context"]["brand_code"] == "printmaster_pl"

    assert data["human_report"]["report_type"] == "human_quote"
    assert data["human_report"]["schema_version"] == "v1"
    assert data["external_report"]["report_type"] == "external_quote"
    assert data["external_report"]["schema_version"] == "v1"
    assert data["external_report"]["status"] == "ok"
    assert data["external_report"]["external_order_id"] == "SITE-ORDER-1001"


def test_external_intake_quote_explicit_values_override_brand_defaults() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "brand_code": "printmaster_pl",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "locale": "en",
            "currency": "USD",
        },
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    assert data["locale"] == "en"
    assert data["currency"] == "USD"
    assert data["reused"] is False
    assert data["context"]["source_locale"] == "explicit"
    assert data["context"]["source_currency"] == "explicit"


def test_external_intake_quote_reuses_existing_job_by_idempotency_key() -> None:
    idem_key = f"idem-order-{uuid4()}"

    request_payload = {
        "source": "external",
        "brand_code": "printmaster_pl",
        "external_order_id": "SITE-ORDER-IDEMP-1",
        "external_customer_id": "SITE-CUSTOMER-IDEMP-1",
        "idempotency_key": idem_key,
        "product_template_code": "business_card_standard",
        "material_code": "tintoretto_neve_300",
        "quantity": 100,
        "selected_operation_codes": ["foil"],
    }

    first = client.post("/intake/orders/quote", json=request_payload)
    assert first.status_code == 200
    first_payload = first.json()
    assert first_payload["status"] == "ok"
    assert first_payload["meta"]["schema_version"] == "v1"
    assert first_payload["data"]["reused"] is False

    second = client.post("/intake/orders/quote", json=request_payload)
    assert second.status_code == 200
    second_payload = second.json()
    assert second_payload["status"] == "ok"
    assert second_payload["meta"]["schema_version"] == "v1"

    assert second_payload["data"]["reused"] is True
    assert second_payload["data"]["job_public_id"] == first_payload["data"]["job_public_id"]
    assert second_payload["data"]["total"] == first_payload["data"]["total"]


def test_external_intake_quote_rejects_idempotency_conflict() -> None:
    idem_key = f"idem-conflict-{uuid4()}"

    first_payload = {
        "source": "external",
        "brand_code": "printmaster_pl",
        "idempotency_key": idem_key,
        "product_template_code": "business_card_standard",
        "material_code": "tintoretto_neve_300",
        "quantity": 100,
    }
    second_payload = {
        "source": "external",
        "brand_code": "printmaster_pl",
        "idempotency_key": idem_key,
        "product_template_code": "business_card_standard",
        "material_code": "tintoretto_neve_300",
        "quantity": 200,
    }

    first = client.post("/intake/orders/quote", json=first_payload)
    assert first.status_code == 200

    second = client.post("/intake/orders/quote", json=second_payload)
    assert second.status_code == 409

    payload = second.json()
    assert payload["status"] == "error"
    assert payload["meta"]["schema_version"] == "v1"
    assert payload["error"]["code"] == "idempotency_conflict"
    assert payload["error"]["retryable"] is False


def test_external_intake_quote_rejects_unknown_brand() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "brand_code": "missing_brand",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
        },
    )
    assert response.status_code == 400

    payload = response.json()
    assert payload["status"] == "error"
    assert payload["meta"]["schema_version"] == "v1"
    assert payload["error"]["code"] == "brand_not_found"
    assert payload["error"]["retryable"] is False


def test_external_intake_quote_rejects_bad_material() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "product_template_code": "business_card_standard",
            "material_code": "missing_material",
            "quantity": 100,
        },
    )
    assert response.status_code == 400

    payload = response.json()
    assert payload["status"] == "error"
    assert payload["meta"]["schema_version"] == "v1"
    assert payload["error"]["code"] == "material_not_found"
    assert payload["error"]["retryable"] is False


def test_external_intake_quote_rejects_invalid_quantity_format() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": "abc",
        },
    )
    assert response.status_code == 422
    
def test_external_intake_quote_accepts_schema_v1_mobile_envelope() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "schema_version": "v1",
            "client": {
                "channel": "web",
                "device": "mobile",
                "platform": "ios",
                "app_version": "1.0.0",
            },
            "data": {
                "source": "external",
                "brand_code": "printmaster_pl",
                "external_order_id": "SITE-ORDER-MOBILE-1",
                "external_customer_id": "SITE-CUSTOMER-MOBILE-1",
                "product_template_code": "business_card_standard",
                "material_code": "tintoretto_neve_300",
                "quantity": 100,
                "selected_operation_codes": ["foil"],
                "locale": "pl",
            },
        },
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    assert data["status"] == "completed"
    assert data["source"] == "external"
    assert data["locale"] == "pl"
    assert data["currency"] == "EUR"
    assert data["human_report"]["schema_version"] == "v1"
    assert data["external_report"]["schema_version"] == "v1"


def test_external_intake_quote_rejects_unknown_schema_version() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "schema_version": "v2",
            "client": {
                "channel": "mobile",
                "device": "mobile",
            },
            "data": {
                "source": "external",
                "product_template_code": "business_card_standard",
                "material_code": "tintoretto_neve_300",
                "quantity": 100,
            },
        },
    )
    assert response.status_code == 400

    payload = response.json()
    assert payload["status"] == "error"
    assert payload["meta"]["schema_version"] == "v1"
    assert payload["error"]["code"] == "intake_normalization_error"
```

---

## Source 13 [CROSS_EVIDENCE]: `support/tests/unit/test_price_quote.py`

- SHA256: `7dc30c5e79057632996a052a5d58cc118d1e656ca6f2d8c7aeec796e4248f9ce`
- Size: `6707` bytes
- Lines: `196`
- Python parse: `PASS`
- Functions: `test_external_intake_quote_explicit_values_override_brand_defaults`, `test_external_intake_quote_rejects_bad_material`, `test_external_intake_quote_rejects_idempotency_conflict`, `test_external_intake_quote_rejects_invalid_quantity_format`, `test_external_intake_quote_rejects_unknown_brand`, `test_external_intake_quote_reuses_existing_job_by_idempotency_key`, `test_external_intake_quote_uses_brand_defaults`

### Git provenance

- `361e4659f552` — 2026-05-20T16:23:42+03:00 — feat: add configurator draft context and submit flow
- `39be349d390f` — 2026-05-09T12:47:11+03:00 — chore: stabilize project structure and api backend layout
- `b753fddfafc8` — 2025-10-10T16:32:52+00:00 — chore: bootstrap project (src-layout, configs, tests, CI)

### Current content

```python
from __future__ import annotations

from uuid import uuid4

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)


def test_external_intake_quote_uses_brand_defaults() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "brand_code": "printmaster_pl",
            "external_order_id": "SITE-ORDER-1001",
            "external_customer_id": "SITE-CUSTOMER-501",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "selected_operation_codes": ["foil"],
        },
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    assert data["status"] == "completed"
    assert data["source"] == "external"
    assert data["reused"] is False
    assert data["locale"] == "pl"
    assert data["currency"] == "EUR"
    assert data["total"] == "1100.00"

    assert data["context"]["locale"] == "pl"
    assert data["context"]["currency"] == "EUR"
    assert data["context"]["source_locale"] == "brand-default"
    assert data["context"]["source_currency"] == "brand-default"
    assert data["context"]["brand_code"] == "printmaster_pl"

    assert data["human_report"]["report_type"] == "human_quote"
    assert data["human_report"]["schema_version"] == "v1"
    assert data["external_report"]["report_type"] == "external_quote"
    assert data["external_report"]["schema_version"] == "v1"
    assert data["external_report"]["status"] == "ok"
    assert data["external_report"]["external_order_id"] == "SITE-ORDER-1001"


def test_external_intake_quote_explicit_values_override_brand_defaults() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "brand_code": "printmaster_pl",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "locale": "en",
            "currency": "USD",
        },
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    assert data["locale"] == "en"
    assert data["currency"] == "USD"
    assert data["reused"] is False
    assert data["context"]["source_locale"] == "explicit"
    assert data["context"]["source_currency"] == "explicit"


def test_external_intake_quote_reuses_existing_job_by_idempotency_key() -> None:
    idem_key = f"idem-order-{uuid4()}"

    request_payload = {
        "source": "external",
        "brand_code": "printmaster_pl",
        "external_order_id": "SITE-ORDER-IDEMP-1",
        "external_customer_id": "SITE-CUSTOMER-IDEMP-1",
        "idempotency_key": idem_key,
        "product_template_code": "business_card_standard",
        "material_code": "tintoretto_neve_300",
        "quantity": 100,
        "selected_operation_codes": ["foil"],
    }

    first = client.post("/intake/orders/quote", json=request_payload)
    assert first.status_code == 200
    first_payload = first.json()
    assert first_payload["status"] == "ok"
    assert first_payload["meta"]["schema_version"] == "v1"
    assert first_payload["data"]["reused"] is False

    second = client.post("/intake/orders/quote", json=request_payload)
    assert second.status_code == 200
    second_payload = second.json()
    assert second_payload["status"] == "ok"
    assert second_payload["meta"]["schema_version"] == "v1"

    assert second_payload["data"]["reused"] is True
    assert second_payload["data"]["job_public_id"] == first_payload["data"]["job_public_id"]
    assert second_payload["data"]["total"] == first_payload["data"]["total"]


def test_external_intake_quote_rejects_idempotency_conflict() -> None:
    idem_key = f"idem-conflict-{uuid4()}"

    first_payload = {
        "source": "external",
        "brand_code": "printmaster_pl",
        "idempotency_key": idem_key,
        "product_template_code": "business_card_standard",
        "material_code": "tintoretto_neve_300",
        "quantity": 100,
    }
    second_payload = {
        "source": "external",
        "brand_code": "printmaster_pl",
        "idempotency_key": idem_key,
        "product_template_code": "business_card_standard",
        "material_code": "tintoretto_neve_300",
        "quantity": 200,
    }

    first = client.post("/intake/orders/quote", json=first_payload)
    assert first.status_code == 200

    second = client.post("/intake/orders/quote", json=second_payload)
    assert second.status_code == 409

    payload = second.json()
    assert payload["status"] == "error"
    assert payload["meta"]["schema_version"] == "v1"
    assert payload["error"]["code"] == "idempotency_conflict"
    assert payload["error"]["retryable"] is False


def test_external_intake_quote_rejects_unknown_brand() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "brand_code": "missing_brand",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
        },
    )
    assert response.status_code == 400

    payload = response.json()
    assert payload["status"] == "error"
    assert payload["meta"]["schema_version"] == "v1"
    assert payload["error"]["code"] == "brand_not_found"
    assert payload["error"]["retryable"] is False


def test_external_intake_quote_rejects_bad_material() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "product_template_code": "business_card_standard",
            "material_code": "missing_material",
            "quantity": 100,
        },
    )
    assert response.status_code == 400

    payload = response.json()
    assert payload["status"] == "error"
    assert payload["meta"]["schema_version"] == "v1"
    assert payload["error"]["code"] == "material_not_found"
    assert payload["error"]["retryable"] is False


def test_external_intake_quote_rejects_invalid_quantity_format() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": "abc",
        },
    )
    assert response.status_code == 422
```

---

## Semantic-review questions

1. What is the exact current lifecycle from external intake request to calculation result/job snapshot?
2. Which normalization rules are current business semantics versus API hygiene?
3. Where is idempotency enforced, what identity is reused, and what constitutes a conflict?
4. Does CalculationJob represent Calculator-local execution state or accidentally assume canonical order/customer truth?
5. Which request fields are snapshots/references versus domain authority?
6. How are brand locale/currency defaults resolved, and does Calculator own those defaults?
7. Which alerts are operational side effects only and which failures affect the quote result?
8. How does `calculation_processor.py` depend on P01 current pricing and P06 reporting?
9. Which paths are REUSE / EXTEND / ADAPT / REPLACE / NEW candidates?
10. Are there duplicate intake/job pipelines or legacy generations that must be reconciled?

## Next

Return this packet for manual P02 semantic classification. Do not mutate Calculator canonical files during review.
