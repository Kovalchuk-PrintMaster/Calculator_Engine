# Calculator Engine L0 — P06 Semantic Packet v0.1

## Packet identity

- Packet: `P06 calculation_output_package_reporting_and_provenance`
- Known bounded gap: `provenance_reference_versions`
- L0 treatment: evidence only; do not implement during semantic review
- Branch: `main`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Upstream: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Canonical mutation performed: `false`
- Primary files: **22**
- Supporting dependency files: **23**
- Focused test files: **6**

## Semantic review questions

1. What is the exact Calculator-owned meaning of CalculationOutputPackage: result contract, order draft, execution instruction, or something else?
2. Which report forms are Calculator-owned projections versus external/accounting/order/production truth?
3. What are the exact human_report and external_report semantics, and which one is normative for machine consumers?
4. Which identifiers and timestamps are stable/replayable versus regenerated projections?
5. What warnings are produced, where are they sourced, and can warnings alter success/completion semantics?
6. How are material-consumption estimates embedded, and does P06 duplicate P05 construction logic?
7. Which source_system/catalog/reference/version fields are real provenance and which are placeholders, inferred, hard-coded, or absent?
8. Is the known `provenance_reference_versions` gap implemented, partially represented, or still absent?
9. Does any output package or report claim canonical order, customer, warehouse, accounting, prepress, or production authority?
10. Which values are snapshots from P01–P05 inputs and which are newly derived Calculator outputs?
11. Are report/output fixtures aligned with current schemas/services or preserving stale generations?
12. Are there duplicate, shadowed, legacy, placeholder, sandbox, demo, or manual-only report paths?
13. What idempotency/reproducibility semantics exist for regenerated output packages and reports?
14. What error/partial/failure semantics exist when optional report material, warnings, or references are unavailable?
15. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW after semantic reconciliation?

## Focused test collection

```text
support/tests/unit/test_calculation_output_package.py::test_calculation_output_package_can_be_created
support/tests/unit/test_calculation_output_package.py::test_quote_draft_and_order_draft_are_generated_from_submit_payload
support/tests/unit/test_calculation_output_package.py::test_warnings_and_manual_custom_operations_are_preserved
support/tests/unit/test_calculation_output_package.py::test_output_package_is_json_serializable
support/tests/unit/test_calculation_output_package.py::test_output_package_fixtures_validate_successfully
support/tests/unit/test_calculation_output_package_api.py::test_get_calculation_output_package_for_job
support/tests/unit/test_calculation_output_package_api.py::test_get_calculation_output_package_for_missing_job
support/tests/unit/test_calculation_output_package_contracts.py::test_output_package_response_fixture_validates
support/tests/unit/test_calculation_output_package_contracts.py::test_output_package_warning_response_fixture_validates
support/tests/unit/test_calculation_output_package_contracts.py::test_output_package_endpoint_contract_shape
support/tests/unit/test_calculation_output_package_contracts.py::test_output_package_endpoint_preserves_warning_contract_shape
support/tests/unit/test_calculation_output_package_warnings.py::test_output_package_generates_default_warnings_for_foil_and_waste
support/tests/unit/test_calculation_output_package_warnings.py::test_output_package_generates_waste_warning_without_foil
support/tests/unit/test_calculation_output_package_warnings.py::test_explicit_warning_is_merged_without_duplicates
support/tests/unit/test_calculation_result_projections.py::test_calculation_job_snapshot_fixture_shape
support/tests/unit/test_calculation_result_projections.py::test_human_report_fixture_is_calculator_projection
support/tests/unit/test_calculation_result_projections.py::test_external_report_fixture_is_calculator_projection
support/tests/unit/test_calculation_result_projections.py::test_price_breakdown_remains_explicit_and_separate_from_material_estimate
support/tests/unit/test_calculation_result_projections.py::test_reports_endpoint_returns_calculator_owned_projection_shapes
support/tests/unit/test_reports_api.py::test_get_job_report_after_intake
support/tests/unit/test_reports_api.py::test_get_job_report_returns_404_for_missing_job

21 tests collected in 0.82s
```

## Supporting-symbol discovery

### `CalculationJob`

- `apps/admin/catalog/admin/admin_calculation_jobs.py`
- `apps/admin/catalog/migrations/0006_calculationjob.py`
- `apps/admin/catalog/models_catalog/model_calculation_jobs.py`
- `apps/admin/catalog/services/calculation_processor.py`
- `apps/api/backend/calculator_engine/app/routers/reports.py`
- `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`
- `support/tests/unit/test_reports_api.py`

### `CalculationRequest`

- `apps/admin/catalog/services/__init__.py`
- `apps/admin/catalog/services/calculation_contracts.py`
- `apps/admin/catalog/services/calculation_processor.py`
- `apps/admin/catalog/services/report_projection.py`
- `apps/api/backend/calculator_engine/app/services/intake_application.py`
- `support/tests/unit/test_material_consumption.py`

### `CalculationResult`

- `apps/admin/catalog/services/__init__.py`
- `apps/admin/catalog/services/calculation_contracts.py`
- `apps/admin/catalog/services/calculation_processor.py`

### `build_calculation_output_package`

- `apps/api/backend/calculator_engine/app/routers/reports.py`
- `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`
- `support/tests/unit/test_calculation_output_package.py`
- `support/tests/unit/test_calculation_output_package_warnings.py`

### `build_material_consumption_estimate`

- `apps/admin/catalog/services/__init__.py`
- `apps/admin/catalog/services/material_consumption.py`
- `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`
- `support/tests/unit/test_material_consumption.py`

### `build_material_consumption_estimate_from_submit_payload`

- `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`

### `build_report_projection`

- no tracked hit

### `human_report`

- `apps/admin/catalog/admin/admin_calculation_jobs.py`
- `apps/admin/catalog/migrations/0006_calculationjob.py`
- `apps/admin/catalog/models_catalog/model_calculation_jobs.py`
- `apps/admin/catalog/services/calculation_contracts.py`
- `apps/admin/catalog/services/calculation_processor.py`
- `apps/api/backend/calculator_engine/app/routers/configurator_drafts.py`
- `apps/api/backend/calculator_engine/app/routers/intake.py`
- `apps/api/backend/calculator_engine/app/routers/reports.py`
- `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/services/configurator_submit.py`
- `apps/api/backend/calculator_engine/app/services/intake_application.py`
- `docs/architecture/configurator_submit_consistency.md`
- `support/tests/unit/test_boundary_docs.py`
- `support/tests/unit/test_calculation_result_projections.py`
- `support/tests/unit/test_calculation_scenario_matrix.py`
- `support/tests/unit/test_configurator_flow_consistency.py`
- `support/tests/unit/test_configurator_submit_consistency.py`
- `support/tests/unit/test_intake_quote_api.py`
- `support/tests/unit/test_price_quote.py`
- `support/tests/unit/test_reports_api.py`

### `external_report`

- `apps/admin/catalog/admin/admin_calculation_jobs.py`
- `apps/admin/catalog/migrations/0006_calculationjob.py`
- `apps/admin/catalog/models_catalog/model_calculation_jobs.py`
- `apps/admin/catalog/services/calculation_contracts.py`
- `apps/admin/catalog/services/calculation_processor.py`
- `apps/api/backend/calculator_engine/app/routers/configurator_drafts.py`
- `apps/api/backend/calculator_engine/app/routers/intake.py`
- `apps/api/backend/calculator_engine/app/routers/reports.py`
- `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/services/configurator_submit.py`
- `apps/api/backend/calculator_engine/app/services/intake_application.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`
- `docs/architecture/configurator_submit_consistency.md`
- `support/tests/unit/test_boundary_docs.py`
- `support/tests/unit/test_calculation_result_projections.py`
- `support/tests/unit/test_calculation_scenario_matrix.py`
- `support/tests/unit/test_configurator_submit_consistency.py`
- `support/tests/unit/test_intake_quote_api.py`
- `support/tests/unit/test_price_quote.py`
- `support/tests/unit/test_reports_api.py`

### `warning`

- `apps/admin/catalog/services/material_consumption.py`
- `apps/admin/catalog/services/material_consumption_contracts.py`
- `apps/api/backend/calculator_engine/app/schemas/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/schemas/material_consumption.py`
- `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`
- `docs/architecture/calculation_output_package.md`
- `support/tests/unit/test_calculation_output_package.py`
- `support/tests/unit/test_calculation_output_package_contracts.py`
- `support/tests/unit/test_calculation_output_package_warnings.py`

### `provenance`

- no tracked hit

### `reference_version`

- no tracked hit

### `source_system`

- `apps/admin/catalog/migrations/0008_catalogsyncrun_material_external_id_and_more.py`
- `apps/admin/catalog/models_catalog/model_catalog_sync.py`
- `apps/admin/catalog/models_catalog/model_sync_metadata.py`
- `apps/admin/catalog/services/catalog_sync.py`
- `apps/admin/catalog/services/catalog_sync_alerts.py`
- `apps/admin/catalog/services/projection_boundaries.py`
- `apps/api/backend/calculator_engine/app/routers/catalog_sync.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`
- `support/tests/unit/test_catalog_sync_alerts.py`
- `support/tests/unit/test_catalog_sync_api.py`
- `support/tests/unit/test_projection_boundaries.py`

### `used_catalog_source`

- `apps/api/backend/calculator_engine/app/schemas/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`

## Primary P06 files

## `apps/admin/catalog/services/report_projection.py`

- packet_role: `PRIMARY`
- sha256: `66e33a3e1ec5ec9af03e1d05505e93d724b533292c33044261e03300bb656f60`

```python
from __future__ import annotations

from catalog.services.calculation_contracts import CalculationRequest
from catalog.services.pricing import QuoteResult


def _serialize_route_step(step) -> dict:
    return {
        "operation_code": step.operation_code,
        "operation_name": step.operation_name,
        "operation_group": step.operation_group,
        "handler_code": step.handler_code,
        "sequence_order": step.sequence_order,
        "source": step.source,
    }


def _serialize_quote_line(line) -> dict:
    return {
        "code": line.code,
        "name": line.name,
        "category": line.category,
        "quantity": line.quantity,
        "unit": line.unit,
        "unit_price": str(line.unit_price),
        "total": str(line.total),
        "meta": line.meta,
    }


def build_human_quote_report(
    request: CalculationRequest,
    quote: QuoteResult,
    *,
    calculation_id: str | None = None,
) -> dict:
    return {
        "report_type": "human_quote",
        "schema_version": "v1",
        "calculation_id": calculation_id,
        "source": request.source,
        "brand_code": request.brand_code,
        "customer_ref": request.customer_ref,
        "external_order_id": request.external_order_id,
        "product_template_code": request.product_template_code,
        "material_code": request.material_code,
        "quantity": request.quantity,
        "selected_operation_codes": list(request.selected_operation_codes),
        "locale": request.locale,
        "currency": request.currency,
        "route": [_serialize_route_step(step) for step in quote.route],
        "lines": [_serialize_quote_line(line) for line in quote.lines],
        "subtotal": str(quote.subtotal),
        "total": str(quote.total),
    }


def build_external_quote_response(
    request: CalculationRequest,
    quote: QuoteResult,
    *,
    calculation_id: str | None = None,
) -> dict:
    return {
        "report_type": "external_quote",
        "schema_version": "v1",
        "status": "ok",
        "calculation_id": calculation_id,
        "source": request.source,
        "brand_code": request.brand_code,
        "external_order_id": request.external_order_id,
        "external_customer_id": request.external_customer_id,
        "product_template_code": request.product_template_code,
        "material_code": request.material_code,
        "quantity": request.quantity,
        "selected_operation_codes": list(request.selected_operation_codes),
        "route_codes": [step.operation_code for step in quote.route],
        "lines": [_serialize_quote_line(line) for line in quote.lines],
        "subtotal": str(quote.subtotal),
        "total": str(quote.total),
        "currency": request.currency,

    }
```

## `apps/api/backend/calculator_engine/app/routers/reports.py`

- packet_role: `PRIMARY`
- sha256: `c9f282b6aee0f64f8d49b3b7ebbf5f2489da2b15f2904f10cbd1acd7e4dd2b05`

```python
from __future__ import annotations

from dataclasses import asdict
from decimal import Decimal
from typing import Literal
from uuid import UUID

from fastapi import APIRouter
from pydantic import BaseModel

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.api_errors import (
    ApiMeta,
    build_api_error_response,
    build_api_meta,
)
from calculator_engine.app.schemas.material_consumption import (
    MaterialConsumptionEstimateSchema,
)
from calculator_engine.app.schemas.reports import (
    ExternalQuoteReportSchema,
    HumanQuoteReportSchema,
)
from calculator_engine.app.services.material_consumption_projection import (
    MaterialConsumptionProjectionNotFoundError,
    MaterialConsumptionProjectionValidationError,
    build_calculation_job_material_consumption_estimate,
)

router = APIRouter(
    prefix="/reports/jobs",
    tags=["reports"],
    responses={404: {"description": "Not found"}},
)

from calculator_engine.app.schemas.calculation_output_package import (
    CalculationOutputPackageSchema,
)
from calculator_engine.app.services.calculation_output_package import (
    CalculationOutputPackageNotFoundError,
    build_calculation_output_package_for_job,
)

class CalculationJobMetaResponse(BaseModel):
    job_public_id: str
    source: str
    status: str
    brand_code: str
    customer_ref: str
    external_order_id: str
    external_customer_id: str
    product_template_code: str
    material_code: str
    quantity: int
    locale: str
    currency: str
    subtotal: Decimal | None
    total: Decimal | None
    error_message: str
    created_at: str
    finished_at: str | None


class CalculationJobReportData(BaseModel):
    job: CalculationJobMetaResponse
    human_report: HumanQuoteReportSchema
    external_report: ExternalQuoteReportSchema


class CalculationJobReportEnvelope(BaseModel):
    status: Literal["ok"]
    data: CalculationJobReportData
    meta: ApiMeta

class CalculationOutputPackageEnvelope(BaseModel):
    status: Literal["ok"]
    data: CalculationOutputPackageSchema
    meta: ApiMeta

class MaterialConsumptionEstimateEnvelope(BaseModel):
    status: Literal["ok"]
    data: MaterialConsumptionEstimateSchema
    meta: ApiMeta


def _material_consumption_estimate_to_dict(result) -> dict:
    payload = asdict(result)
    payload["waste_percent"] = str(result.waste_percent)
    return payload


def get_calculation_job_report(*, job_public_id: str):
    setup_django()

    from catalog.models import CalculationJob

    job = CalculationJob.objects.filter(public_id=UUID(job_public_id)).first()
    if job is None:
        raise CalculationJobReportNotFoundError(
            f"CalculationJob not found: {job_public_id}"
        )

    return CalculationJobReportResult(
        job=CalculationJobMetaResponse(
            job_public_id=str(job.public_id),
            source=job.source,
            status=job.status,
            brand_code=job.brand_code,
            customer_ref=job.customer_ref,
            external_order_id=job.external_order_id,
            external_customer_id=job.external_customer_id,
            product_template_code=job.product_template_code,
            material_code=job.material_code,
            quantity=job.quantity,
            locale=job.locale,
            currency=job.currency,
            subtotal=job.subtotal,
            total=job.total,
            error_message=job.error_message,
            created_at=job.created_at.isoformat(),
            finished_at=job.finished_at.isoformat() if job.finished_at else None,
        ),
        human_report=HumanQuoteReportSchema.model_validate(job.human_report_json),
        external_report=ExternalQuoteReportSchema.model_validate(job.external_report_json),
    )


class CalculationJobReportNotFoundError(ValueError):
    pass


class CalculationJobReportResult(BaseModel):
    job: CalculationJobMetaResponse
    human_report: HumanQuoteReportSchema
    external_report: ExternalQuoteReportSchema


@router.get(
    "/{job_public_id}",
    summary="Get saved calculation job report",
    response_model=CalculationJobReportEnvelope,
)
def get_job_report(job_public_id: str):
    try:
        result = get_calculation_job_report(job_public_id=job_public_id)
    except CalculationJobReportNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="calculation_job_not_found",
            message="Calculation job not found.",
            detail=str(exc),
            retryable=False,
        )

    return CalculationJobReportEnvelope(
        status="ok",
        data=CalculationJobReportData(
            job=result.job,
            human_report=result.human_report,
            external_report=result.external_report,
        ),
        meta=build_api_meta(),
    )


@router.get(
    "/{job_public_id}/material-consumption-estimate",
    response_model=MaterialConsumptionEstimateEnvelope,
    summary="Get calculation job material consumption estimate",
)
def get_job_material_consumption_estimate(job_public_id: str):
    try:
        result = build_calculation_job_material_consumption_estimate(
            job_public_id=job_public_id
        )
    except MaterialConsumptionProjectionValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="material_consumption_estimate_unavailable",
            message="Material consumption estimate is unavailable.",
            detail=str(exc),
            retryable=False,
        )
    except MaterialConsumptionProjectionNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="calculation_job_not_found",
            message="Calculation job not found.",
            detail=str(exc),
            retryable=False,
        )

    return MaterialConsumptionEstimateEnvelope(
        status="ok",
        data=MaterialConsumptionEstimateSchema.model_validate(
            _material_consumption_estimate_to_dict(result)
        ),
        meta=build_api_meta(),
    )

@router.get(
    "/{job_public_id}/output-package",
    response_model=CalculationOutputPackageEnvelope,
    summary="Get calculation output package for saved calculation job",
)
def get_job_output_package(job_public_id: str):
    try:
        result = build_calculation_output_package_for_job(
            job_public_id=job_public_id
        )
    except CalculationOutputPackageNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="calculation_job_not_found",
            message="Calculation job not found.",
            detail=str(exc),
            retryable=False,
        )

    return CalculationOutputPackageEnvelope(
        status="ok",
        data=result,
        meta=build_api_meta(),
    )
```

## `apps/api/backend/calculator_engine/app/schemas/calculation_output_package.py`

- packet_role: `PRIMARY`
- sha256: `ff7d299a648c6e058307e74832fe3149e2348c9c354ddc0e39822289005a18ad`

```python
from __future__ import annotations

from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, Field

from calculator_engine.app.schemas.material_consumption import (
    MaterialConsumptionEstimateSchema,
)
from calculator_engine.app.schemas.reports import (
    QuoteLineSchema,
    QuoteRouteStepSchema,
)


class ValidationWarningSchema(BaseModel):
    code: str
    message: str
    severity: Literal["info", "warning", "error"] = "warning"
    field: str | None = None


class ManualCustomOperationDraftSchema(BaseModel):
    operation_code: str
    display_name: str
    reason: str
    price_impact: Decimal | str
    currency: str
    notes: str | None = None


class PriceBreakdownSchema(BaseModel):
    currency: str
    subtotal: Decimal | str
    total: Decimal | str
    route: list[QuoteRouteStepSchema]
    lines: list[QuoteLineSchema]


class QuoteDraftSchema(BaseModel):
    quote_id: str
    calculation_id: str
    source: str
    brand_code: str
    product_template_code: str
    material_code: str
    quantity: int
    currency: str
    subtotal: Decimal | str
    total: Decimal | str
    selected_operation_codes: list[str]
    route_codes: list[str]
    summary_lines: list[str] = Field(default_factory=list)


class OrderDraftSchema(BaseModel):
    order_draft_id: str
    calculation_id: str
    source: str
    brand_code: str
    customer_ref: str | None = None
    external_order_ref: str | None = None
    external_customer_ref: str | None = None
    product_template_code: str
    material_code: str
    quantity: int
    currency: str
    estimated_total: Decimal | str
    selected_operation_codes: list[str]
    downstream_refs: dict[str, str | None] = Field(default_factory=dict)


class ProductionMethodPlanSchema(BaseModel):
    method_code: str
    method_name: str
    route_codes: list[str]
    assumptions: list[str] = Field(default_factory=list)


class OperationSequenceSchema(BaseModel):
    route_codes: list[str]
    steps: list[QuoteRouteStepSchema]


class AccountingLineDraftSchema(BaseModel):
    code: str
    name: str
    category: str
    amount: Decimal | str
    currency: str
    quantity: int
    unit: str


class PrepressRequirementDraftSchema(BaseModel):
    requirement_code: str
    title: str
    description: str
    required: bool
    source: str


class SourceContextSchema(BaseModel):
    origin: str
    source: str
    brand_code: str
    used_catalog_source: str
    calculation_mode: str
    source_locale: str | None = None
    source_currency: str | None = None


class CalculationOutputPackageSchema(BaseModel):
    package_id: str
    calculation_id: str
    quote_draft: QuoteDraftSchema
    order_draft: OrderDraftSchema
    price_breakdown: PriceBreakdownSchema
    material_consumption_estimate: MaterialConsumptionEstimateSchema
    production_method_plan: ProductionMethodPlanSchema
    operation_sequence: OperationSequenceSchema
    accounting_line_drafts: list[AccountingLineDraftSchema]
    prepress_requirement_drafts: list[PrepressRequirementDraftSchema]
    validation_warnings: list[ValidationWarningSchema] = Field(default_factory=list)
    manual_custom_operation_drafts: list[ManualCustomOperationDraftSchema] = Field(
        default_factory=list
    )
    source_context: SourceContextSchema
    created_at: str
```

## `apps/api/backend/calculator_engine/app/schemas/reports.py`

- packet_role: `PRIMARY`
- sha256: `f371b46b42672bde84297072dc428d9efc96177bd1df95041e5aa7eb23ffc664`

```python
from __future__ import annotations

from decimal import Decimal

from pydantic import BaseModel


class QuoteRouteStepSchema(BaseModel):
    operation_code: str
    operation_name: str
    operation_group: str
    handler_code: str
    sequence_order: int
    source: str


class QuoteLineSchema(BaseModel):
    code: str
    name: str
    category: str
    quantity: int
    unit: str
    unit_price: Decimal | str
    total: Decimal | str
    meta: dict


class HumanQuoteReportSchema(BaseModel):
    report_type: str
    schema_version: str
    calculation_id: str | None
    source: str
    brand_code: str
    customer_ref: str
    external_order_id: str | None
    product_template_code: str
    material_code: str
    quantity: int
    selected_operation_codes: list[str]
    locale: str
    currency: str
    route: list[QuoteRouteStepSchema]
    lines: list[QuoteLineSchema]
    subtotal: Decimal | str
    total: Decimal | str


class ExternalQuoteReportSchema(BaseModel):
    report_type: str
    schema_version: str
    status: str
    calculation_id: str | None
    source: str
    brand_code: str
    external_order_id: str | None
    external_customer_id: str | None
    product_template_code: str
    material_code: str
    quantity: int
    selected_operation_codes: list[str]
    route_codes: list[str]
    lines: list[QuoteLineSchema]
    subtotal: Decimal | str
    total: Decimal | str
    currency: str
```

## `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`

- packet_role: `PRIMARY`
- sha256: `94dff0d6d795e3a45bd53a4a5ee87687f42b48f01a74661ec7002399e2a2cfd1`

```python
from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4
from uuid import UUID
from calculator_engine.adapters.django_bootstrap import setup_django
from decimal import Decimal

from calculator_engine.app.schemas.calculation_output_package import (
    AccountingLineDraftSchema,
    CalculationOutputPackageSchema,
    ManualCustomOperationDraftSchema,
    OperationSequenceSchema,
    OrderDraftSchema,
    PrepressRequirementDraftSchema,
    PriceBreakdownSchema,
    ProductionMethodPlanSchema,
    QuoteDraftSchema,
    SourceContextSchema,
    ValidationWarningSchema,
)

class CalculationOutputPackageError(ValueError):
    """Base calculation output package error."""


class CalculationOutputPackageNotFoundError(CalculationOutputPackageError):
    """Raised when source calculation job does not exist."""

def _as_list(value: Any) -> list[Any]:
    if isinstance(value, list):
        return value
    return []


def _as_dict(value: Any) -> dict[str, Any]:
    if isinstance(value, dict):
        return value
    return {}


def _route_codes_from_human_report(human_report: dict[str, Any]) -> list[str]:
    return [
        str(item.get("operation_code", ""))
        for item in _as_list(human_report.get("route"))
        if str(item.get("operation_code", "")).strip()
    ]


def _summary_lines_from_human_report(
    human_report: dict[str, Any],
    *,
    currency: str,
) -> list[str]:
    summary: list[str] = []
    for line in _as_list(human_report.get("lines"))[:3]:
        name = str(line.get("name", "")).strip()
        total = str(line.get("total", "")).strip()
        if not name:
            continue
        summary.append(f"{name}: {total} {currency}".strip())
    return summary


def _find_material_line(human_report: dict[str, Any]) -> dict[str, Any]:
    for line in _as_list(human_report.get("lines")):
        if str(line.get("code", "")).startswith("material:"):
            return _as_dict(line)
    raise ValueError("Material line not found in human_report.")


def build_price_breakdown_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> PriceBreakdownSchema:
    human_report = _as_dict(submit_payload.get("human_report"))

    return PriceBreakdownSchema.model_validate(
        {
            "currency": str(submit_payload.get("currency", "")),
            "subtotal": str(submit_payload.get("subtotal", "")),
            "total": str(submit_payload.get("total", "")),
            "route": _as_list(human_report.get("route")),
            "lines": _as_list(human_report.get("lines")),
        }
    )


def build_quote_draft_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> QuoteDraftSchema:
    human_report = _as_dict(submit_payload.get("human_report"))
    route_codes = _route_codes_from_human_report(human_report)
    currency = str(submit_payload.get("currency", ""))

    return QuoteDraftSchema.model_validate(
        {
            "quote_id": str(uuid4()),
            "calculation_id": str(submit_payload.get("job_public_id", "")),
            "source": str(submit_payload.get("source", "")),
            "brand_code": str(human_report.get("brand_code", "")),
            "product_template_code": str(human_report.get("product_template_code", "")),
            "material_code": str(human_report.get("material_code", "")),
            "quantity": int(human_report.get("quantity", 0)),
            "currency": currency,
            "subtotal": str(submit_payload.get("subtotal", "")),
            "total": str(submit_payload.get("total", "")),
            "selected_operation_codes": list(
                human_report.get("selected_operation_codes") or []
            ),
            "route_codes": route_codes,
            "summary_lines": _summary_lines_from_human_report(
                human_report,
                currency=currency,
            ),
        }
    )


def build_order_draft_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> OrderDraftSchema:
    human_report = _as_dict(submit_payload.get("human_report"))
    external_report = _as_dict(submit_payload.get("external_report"))

    return OrderDraftSchema.model_validate(
        {
            "order_draft_id": str(uuid4()),
            "calculation_id": str(submit_payload.get("job_public_id", "")),
            "source": str(submit_payload.get("source", "")),
            "brand_code": str(human_report.get("brand_code", "")),
            "customer_ref": str(human_report.get("customer_ref", "")) or None,
            "external_order_ref": str(external_report.get("external_order_id", "")) or None,
            "external_customer_ref": str(
                external_report.get("external_customer_id", "")
            )
            or None,
            "product_template_code": str(human_report.get("product_template_code", "")),
            "material_code": str(human_report.get("material_code", "")),
            "quantity": int(human_report.get("quantity", 0)),
            "currency": str(submit_payload.get("currency", "")),
            "estimated_total": str(submit_payload.get("total", "")),
            "selected_operation_codes": list(
                human_report.get("selected_operation_codes") or []
            ),
            "downstream_refs": {
                "operational_registry_order_ref": None,
                "accounting_package_ref": None,
                "prepress_package_ref": None,
            },
        }
    )


def build_material_consumption_estimate_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> dict[str, Any]:
    human_report = _as_dict(submit_payload.get("human_report"))
    material_line = _find_material_line(human_report)
    meta = _as_dict(material_line.get("meta"))

    calculation_id = str(submit_payload.get("job_public_id", ""))
    requested_quantity = int(
        meta.get("requested_quantity", human_report.get("quantity", 0))
    )
    actual_material_quantity = int(material_line.get("quantity", 0))
    waste_quantity = max(actual_material_quantity - requested_quantity, 0)

    return {
        "estimate_id": str(uuid4()),
        "context_type": "calculation_job",
        "source_ref": calculation_id,
        "draft_ref": None,
        "quote_ref": calculation_id,
        "calculation_job_ref": calculation_id,
        "material_ref": str(human_report.get("material_code", "")),
        "material_name_snapshot": str(material_line.get("name", "")),
        "requested_quantity": requested_quantity,
        "actual_material_quantity": actual_material_quantity,
        "waste_quantity": waste_quantity,
        "unit": str(material_line.get("unit", "")),
        "waste_percent": str(meta.get("waste_percent", "0.00")),
        "confidence_level": "high",
        "calculation_basis": "submit_human_report",
        "warnings": [],
        "metadata": meta,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }


def build_production_method_plan_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> ProductionMethodPlanSchema:
    human_report = _as_dict(submit_payload.get("human_report"))
    route_codes = _route_codes_from_human_report(human_report)
    selected_ops = list(human_report.get("selected_operation_codes") or [])

    assumptions = [
        "route_based_production_plan",
        f"selected_operations={','.join(selected_ops) if selected_ops else 'none'}",
        "catalog_source=local_projection",
    ]

    return ProductionMethodPlanSchema(
        method_code="route_based_production_plan",
        method_name="Route-based production plan",
        route_codes=route_codes,
        assumptions=assumptions,
    )


def build_operation_sequence_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> OperationSequenceSchema:
    human_report = _as_dict(submit_payload.get("human_report"))
    route = _as_list(human_report.get("route"))
    route_codes = _route_codes_from_human_report(human_report)

    return OperationSequenceSchema.model_validate(
        {
            "route_codes": route_codes,
            "steps": route,
        }
    )


def build_accounting_line_drafts_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> list[AccountingLineDraftSchema]:
    human_report = _as_dict(submit_payload.get("human_report"))
    currency = str(submit_payload.get("currency", ""))

    drafts: list[AccountingLineDraftSchema] = []
    for line in _as_list(human_report.get("lines")):
        drafts.append(
            AccountingLineDraftSchema.model_validate(
                {
                    "code": str(line.get("code", "")),
                    "name": str(line.get("name", "")),
                    "category": str(line.get("category", "")),
                    "amount": str(line.get("total", "")),
                    "currency": currency,
                    "quantity": int(line.get("quantity", 0)),
                    "unit": str(line.get("unit", "")),
                }
            )
        )
    return drafts


def build_prepress_requirement_drafts_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> list[PrepressRequirementDraftSchema]:
    human_report = _as_dict(submit_payload.get("human_report"))
    selected_ops = list(human_report.get("selected_operation_codes") or [])

    items = [
        {
            "requirement_code": "print_ready_pdf",
            "title": "Print-ready PDF",
            "description": "Provide final print-ready PDF export for production.",
            "required": True,
            "source": "calculator_default",
        }
    ]

    if "foil" in selected_ops:
        items.append(
            {
                "requirement_code": "foil_layer_required",
                "title": "Foil layer file",
                "description": "Provide separate foil mask/layer for foil finishing.",
                "required": True,
                "source": "calculator_selected_operation",
            }
        )

    return [
        PrepressRequirementDraftSchema.model_validate(item)
        for item in items
    ]


def build_source_context_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> SourceContextSchema:
    context = _as_dict(submit_payload.get("context"))
    human_report = _as_dict(submit_payload.get("human_report"))

    return SourceContextSchema.model_validate(
        {
            "origin": "configurator_submit",
            "source": str(submit_payload.get("source", "")),
            "brand_code": str(
                context.get("brand_code", "") or human_report.get("brand_code", "")
            ),
            "used_catalog_source": "local_projection",
            "calculation_mode": "sandbox",
            "source_locale": str(context.get("source_locale", "")) or None,
            "source_currency": str(context.get("source_currency", "")) or None,
        }
    )


def build_calculation_output_package_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
    validation_warnings: list[dict[str, Any]] | None = None,
    manual_custom_operation_drafts: list[dict[str, Any]] | None = None,
) -> CalculationOutputPackageSchema:
    price_breakdown = build_price_breakdown_from_submit_payload(
        submit_payload=submit_payload
    )
    quote_draft = build_quote_draft_from_submit_payload(
        submit_payload=submit_payload
    )
    order_draft = build_order_draft_from_submit_payload(
        submit_payload=submit_payload
    )
    material_consumption_estimate = (
        build_material_consumption_estimate_from_submit_payload(
            submit_payload=submit_payload
        )
    )
    production_method_plan = build_production_method_plan_from_submit_payload(
        submit_payload=submit_payload
    )
    operation_sequence = build_operation_sequence_from_submit_payload(
        submit_payload=submit_payload
    )
    accounting_line_drafts = build_accounting_line_drafts_from_submit_payload(
        submit_payload=submit_payload
    )
    prepress_requirement_drafts = build_prepress_requirement_drafts_from_submit_payload(
        submit_payload=submit_payload
    )
    source_context = build_source_context_from_submit_payload(
        submit_payload=submit_payload
    )

    merged_warnings = merge_validation_warnings(
        generated=build_default_validation_warnings_from_submit_payload(
            submit_payload=submit_payload
        ),
        explicit=validation_warnings,
    )

    warnings_models = [
        ValidationWarningSchema.model_validate(item)
        for item in merged_warnings
    ]
    manual_ops_models = [
        ManualCustomOperationDraftSchema.model_validate(item)
        for item in (manual_custom_operation_drafts or [])
    ]

    payload = {
        "package_id": str(uuid4()),
        "calculation_id": str(submit_payload.get("job_public_id", "")),
        "quote_draft": price_breakdown_to_quote_draft_dict(quote_draft),
        "order_draft": order_draft.model_dump(mode="python"),
        "price_breakdown": price_breakdown.model_dump(mode="python"),
        "material_consumption_estimate": material_consumption_estimate,
        "production_method_plan": production_method_plan.model_dump(mode="python"),
        "operation_sequence": operation_sequence.model_dump(mode="python"),
        "accounting_line_drafts": [
            item.model_dump(mode="python") for item in accounting_line_drafts
        ],
        "prepress_requirement_drafts": [
            item.model_dump(mode="python") for item in prepress_requirement_drafts
        ],
        "validation_warnings": [
            item.model_dump(mode="python") for item in warnings_models
        ],
        "manual_custom_operation_drafts": [
            item.model_dump(mode="python") for item in manual_ops_models
        ],
        "source_context": source_context.model_dump(mode="python"),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }

    return CalculationOutputPackageSchema.model_validate(payload)


def price_breakdown_to_quote_draft_dict(
    quote_draft: QuoteDraftSchema,
) -> dict[str, Any]:
    return quote_draft.model_dump(mode="python")


def calculation_output_package_to_dict(
    package: CalculationOutputPackageSchema,
) -> dict[str, Any]:
    return json.loads(package.model_dump_json())

def _build_submit_payload_like_from_job(job) -> dict[str, Any]:
    human_report = _as_dict(job.human_report_json)
    external_report = _as_dict(job.external_report_json)

    return {
        "job_public_id": str(job.public_id),
        "status": job.status,
        "source": job.source,
        "reused": False,
        "locale": str(job.locale),
        "currency": str(job.currency),
        "subtotal": str(job.subtotal or ""),
        "total": str(job.total or ""),
        "context": {
            "locale": str(job.locale),
            "currency": str(job.currency),
            "source_locale": str(job.locale),
            "source_currency": str(job.currency),
            "brand_code": str(job.brand_code),
        },
        "human_report": human_report,
        "external_report": external_report,
    }


def build_calculation_output_package_for_job(
    *,
    job_public_id: str,
    validation_warnings: list[dict[str, Any]] | None = None,
    manual_custom_operation_drafts: list[dict[str, Any]] | None = None,
) -> CalculationOutputPackageSchema:
    setup_django()

    from catalog.models import CalculationJob

    try:
        UUID(str(job_public_id))
    except ValueError as exc:
        raise CalculationOutputPackageNotFoundError(
            f"Invalid calculation job id: {job_public_id}"
        ) from exc

    job = CalculationJob.objects.filter(public_id=job_public_id).first()
    if job is None:
        raise CalculationOutputPackageNotFoundError(
            f"CalculationJob not found: {job_public_id}"
        )

    submit_payload = _build_submit_payload_like_from_job(job)

    return build_calculation_output_package_from_submit_payload(
        submit_payload=submit_payload,
        validation_warnings=validation_warnings,
        manual_custom_operation_drafts=manual_custom_operation_drafts,
    )

def build_default_validation_warnings_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> list[dict[str, Any]]:
    human_report = _as_dict(submit_payload.get("human_report"))
    selected_ops = list(human_report.get("selected_operation_codes") or [])

    warnings: list[dict[str, Any]] = []

    if "foil" in selected_ops:
        warnings.append(
            {
                "code": "manual_price_confirmation_recommended",
                "message": "Recommended manual review for foil finishing before final order creation.",
                "severity": "warning",
                "field": "selected_operation_codes",
            }
        )

    material_line = _find_material_line(human_report)
    meta = _as_dict(material_line.get("meta"))
    waste_percent = Decimal(str(meta.get("waste_percent", "0.00")))

    if waste_percent > Decimal("0.00"):
        warnings.append(
            {
                "code": "waste_assumption_applied",
                "message": "Material estimate includes configured waste assumption.",
                "severity": "info",
                "field": "material_consumption_estimate",
            }
        )

    return warnings


def merge_validation_warnings(
    *,
    generated: list[dict[str, Any]],
    explicit: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    seen: set[tuple[str, str | None]] = set()

    for item in [*(generated or []), *(explicit or [])]:
        code = str(item.get("code", "")).strip()
        field = item.get("field")
        key = (code, str(field) if field is not None else None)
        if not code or key in seen:
            continue
        seen.add(key)
        result.append(item)

    return result
```

## `docs/architecture/calculation_output_package.md`

- packet_role: `PRIMARY`
- sha256: `454aa7492f1078f4c404afd253a81b7357482a9ed212473857ce2d63f16f7b60`

```markdown
# Calculation Output Package

## Purpose

Calculator Engine is the formalization point between raw calculation input and downstream-ready structured output.

The purpose of the Calculation Output Package is to group calculator-owned outputs into one explicit machine-readable package.

## What Calculator owns here

Calculator owns:

- calculation logic
- calculation snapshots
- price breakdown
- material consumption estimate
- quote draft / commercial offer draft
- calculation report projections
- order draft / order creation draft structures
- calculation output package

## What Calculator does not own

Calculator does not own:

- canonical product/material catalog
- canonical client registry
- canonical order registry
- accounting truth
- warehouse truth
- CRM workflow ownership
- prepress lifecycle ownership
- Gateway runtime routing

## Quote draft vs order draft

### Quote draft
Quote draft is the commercial/calculator-facing summary of the calculation result.

It answers:

- what was priced
- for what quantity
- with which material
- with which route
- for which subtotal/total

### Order draft
Order draft is not a canonical order registry record.

It is only an order creation draft / formalized downstream-ready draft structure.

It helps later systems understand:

- what should be created downstream
- which product/material/quantity was calculated
- which estimated total should be propagated
- which downstream references may later be attached

## Local catalog projections

Current local catalog data may be used as:

- projection
- cache
- fixture
- sandbox data
- development helper

It is not canonical truth.

Canonical product/service/material/operation definitions are expected to belong to ForPrint Library in the future.

## How future modules may consume the package

Future consumers may include:

- Operational Registry
- Accounting
- Prepress

The package is designed to help those future consumers read structured calculator outputs without transferring ownership away from Calculator.

## Saved calculation job access

Calculation Output Package may be built from a saved Calculator job snapshot.

This gives Calculator a stable report-facing output for downstream-safe structured access.

Current intended access pattern:

- saved calculation job
- output package builder
- report-facing output package endpoint

This still does not create direct runtime integration with Operational Registry, Accounting, or Prepress.

## Validation warnings and manual custom operations

Calculation Output Package may include validation warnings.

Warnings are used for calculator-level caution signals such as:

- manual review recommendation
- configured waste assumption notice
- non-standard finishing attention

Manual custom operation drafts are preserved as explicit downstream-safe draft structures.

They do not create production workflow ownership.
They only keep calculator-side structured intent.

## Contract stability

Calculation Output Package is intended to become a stable calculator-facing output contract.

The contract should remain explicit for:

- quote_draft
- order_draft
- price_breakdown
- material_consumption_estimate
- production_method_plan
- operation_sequence
- accounting_line_drafts
- prepress_requirement_drafts
- validation_warnings
- manual_custom_operation_drafts
- source_context

This contract is designed for future downstream consumption without giving Calculator ownership of downstream registries.
```

## `support/fixtures/calculator/business_card_quote_package_example.json`

- packet_role: `PRIMARY`
- sha256: `59ebd8dadadd23637dcb292c2fddd152cd36858f357b46c30dca0a71edf6ab1d`

```json
{
  "package_id": "pkg-business-card-001",
  "calculation_id": "job-business-card-001",
  "quote_draft": {
    "quote_id": "quote-business-card-001",
    "calculation_id": "job-business-card-001",
    "source": "external",
    "brand_code": "printmaster_pl",
    "product_template_code": "business_card_standard",
    "material_code": "tintoretto_neve_300",
    "quantity": 100,
    "currency": "EUR",
    "subtotal": "1100.00",
    "total": "1100.00",
    "selected_operation_codes": ["foil"],
    "route_codes": ["guillotine_cut", "digital_print", "foil"],
    "summary_lines": [
      "Tintoretto Neve 300: 630.00 EUR"
    ]
  },
  "order_draft": {
    "order_draft_id": "order-draft-business-card-001",
    "calculation_id": "job-business-card-001",
    "source": "external",
    "brand_code": "printmaster_pl",
    "customer_ref": "site:SITE-CUSTOMER-777",
    "external_order_ref": "SITE-ORDER-2001",
    "external_customer_ref": "SITE-CUSTOMER-777",
    "product_template_code": "business_card_standard",
    "material_code": "tintoretto_neve_300",
    "quantity": 100,
    "currency": "EUR",
    "estimated_total": "1100.00",
    "selected_operation_codes": ["foil"],
    "downstream_refs": {
      "operational_registry_order_ref": null,
      "accounting_package_ref": null,
      "prepress_package_ref": null
    }
  },
  "price_breakdown": {
    "currency": "EUR",
    "subtotal": "1100.00",
    "total": "1100.00",
    "route": [
      {
        "operation_code": "guillotine_cut",
        "operation_name": "Cięcie gilotynowe",
        "operation_group": "cutting",
        "handler_code": "guillotine_cut",
        "sequence_order": 10,
        "source": "required"
      },
      {
        "operation_code": "digital_print",
        "operation_name": "Druk cyfrowy",
        "operation_group": "print",
        "handler_code": "digital_print",
        "sequence_order": 20,
        "source": "default"
      },
      {
        "operation_code": "foil",
        "operation_name": "Złocenie folią",
        "operation_group": "finishing",
        "handler_code": "foil",
        "sequence_order": 50,
        "source": "selected"
      }
    ],
    "lines": [
      {
        "code": "material:tintoretto_neve_300",
        "name": "Tintoretto Neve 300",
        "category": "material",
        "quantity": 105,
        "unit": "sheet",
        "unit_price": "6.00",
        "total": "630.00",
        "meta": {
          "requested_quantity": 100,
          "waste_percent": "5.00"
        }
      }
    ]
  },
"material_consumption_estimate": {
  "estimate_id": "estimate-business-card-001",
  "context_type": "calculation_job",
  "source_ref": "job-business-card-001",
  "draft_ref": null,
  "quote_ref": "job-business-card-001",
  "calculation_job_ref": "job-business-card-001",
  "material_ref": "tintoretto_neve_300",
  "material_name_snapshot": "Tintoretto Neve 300",
  "requested_quantity": 100,
  "actual_material_quantity": 105,
  "waste_quantity": 5,
  "unit": "sheet",
  "waste_percent": "5.00",
  "confidence_level": "high",
  "calculation_basis": "submit_human_report",
  "warnings": [],
  "metadata": {
    "requested_quantity": 100,
    "waste_percent": "5.00"
  },
  "created_at": "2026-06-02T00:00:00+00:00"
},
  "production_method_plan": {
    "method_code": "route_based_production_plan",
    "method_name": "Route-based production plan",
    "route_codes": ["guillotine_cut", "digital_print", "foil"],
    "assumptions": [
      "route_based_production_plan",
      "selected_operations=foil",
      "catalog_source=local_projection"
    ]
  },
  "operation_sequence": {
    "route_codes": ["guillotine_cut", "digital_print", "foil"],
    "steps": [
      {
        "operation_code": "guillotine_cut",
        "operation_name": "Cięcie gilotynowe",
        "operation_group": "cutting",
        "handler_code": "guillotine_cut",
        "sequence_order": 10,
        "source": "required"
      },
      {
        "operation_code": "digital_print",
        "operation_name": "Druk cyfrowy",
        "operation_group": "print",
        "handler_code": "digital_print",
        "sequence_order": 20,
        "source": "default"
      },
      {
        "operation_code": "foil",
        "operation_name": "Złocenie folią",
        "operation_group": "finishing",
        "handler_code": "foil",
        "sequence_order": 50,
        "source": "selected"
      }
    ]
  },
  "accounting_line_drafts": [
    {
      "code": "material:tintoretto_neve_300",
      "name": "Tintoretto Neve 300",
      "category": "material",
      "amount": "630.00",
      "currency": "EUR",
      "quantity": 105,
      "unit": "sheet"
    }
  ],
  "prepress_requirement_drafts": [
    {
      "requirement_code": "print_ready_pdf",
      "title": "Print-ready PDF",
      "description": "Provide final print-ready PDF export for production.",
      "required": true,
      "source": "calculator_default"
    },
    {
      "requirement_code": "foil_layer_required",
      "title": "Foil layer file",
      "description": "Provide separate foil mask/layer for foil finishing.",
      "required": true,
      "source": "calculator_selected_operation"
    }
  ],
  "validation_warnings": [],
  "manual_custom_operation_drafts": [],
  "source_context": {
    "origin": "configurator_submit",
    "source": "external",
    "brand_code": "printmaster_pl",
    "used_catalog_source": "local_projection",
    "calculation_mode": "sandbox",
    "source_locale": "pl",
    "source_currency": "EUR"
  },
  "created_at": "2026-06-02T00:00:00+00:00"
}
```

## `support/fixtures/calculator/calculation_output_package_response_example.json`

- packet_role: `PRIMARY`
- sha256: `d67f030e7f7402b348c9ccf4a081c2891a5540dd22f86188fb7bcad1a442e2f2`

```json
{
  "status": "ok",
  "data": {
    "package_id": "pkg-business-card-001",
    "calculation_id": "job-business-card-001",
    "quote_draft": {
      "quote_id": "quote-business-card-001",
      "calculation_id": "job-business-card-001",
      "source": "external",
      "brand_code": "printmaster_pl",
      "product_template_code": "business_card_standard",
      "material_code": "tintoretto_neve_300",
      "quantity": 100,
      "currency": "EUR",
      "subtotal": "1100.00",
      "total": "1100.00",
      "selected_operation_codes": ["foil"],
      "route_codes": ["guillotine_cut", "digital_print", "foil"],
      "summary_lines": ["Tintoretto Neve 300: 630.00 EUR"]
    },
    "order_draft": {
      "order_draft_id": "order-draft-business-card-001",
      "calculation_id": "job-business-card-001",
      "source": "external",
      "brand_code": "printmaster_pl",
      "customer_ref": "site:SITE-CUSTOMER-777",
      "external_order_ref": "SITE-ORDER-2001",
      "external_customer_ref": "SITE-CUSTOMER-777",
      "product_template_code": "business_card_standard",
      "material_code": "tintoretto_neve_300",
      "quantity": 100,
      "currency": "EUR",
      "estimated_total": "1100.00",
      "selected_operation_codes": ["foil"],
      "downstream_refs": {
        "operational_registry_order_ref": null,
        "accounting_package_ref": null,
        "prepress_package_ref": null
      }
    },
    "price_breakdown": {
      "currency": "EUR",
      "subtotal": "1100.00",
      "total": "1100.00",
      "route": [
        {
          "operation_code": "guillotine_cut",
          "operation_name": "Cięcie gilotynowe",
          "operation_group": "cutting",
          "handler_code": "guillotine_cut",
          "sequence_order": 10,
          "source": "required"
        },
        {
          "operation_code": "digital_print",
          "operation_name": "Druk cyfrowy",
          "operation_group": "print",
          "handler_code": "digital_print",
          "sequence_order": 20,
          "source": "default"
        },
        {
          "operation_code": "foil",
          "operation_name": "Złocenie folią",
          "operation_group": "finishing",
          "handler_code": "foil",
          "sequence_order": 50,
          "source": "selected"
        }
      ],
      "lines": [
        {
          "code": "material:tintoretto_neve_300",
          "name": "Tintoretto Neve 300",
          "category": "material",
          "quantity": 105,
          "unit": "sheet",
          "unit_price": "6.00",
          "total": "630.00",
          "meta": {
            "requested_quantity": 100,
            "waste_percent": "5.00"
          }
        }
      ]
    },
    "material_consumption_estimate": {
      "estimate_id": "estimate-business-card-001",
      "context_type": "calculation_job",
      "source_ref": "job-business-card-001",
      "draft_ref": null,
      "quote_ref": "job-business-card-001",
      "calculation_job_ref": "job-business-card-001",
      "material_ref": "tintoretto_neve_300",
      "material_name_snapshot": "Tintoretto Neve 300",
      "requested_quantity": 100,
      "actual_material_quantity": 105,
      "waste_quantity": 5,
      "unit": "sheet",
      "waste_percent": "5.00",
      "confidence_level": "high",
      "calculation_basis": "submit_human_report",
      "warnings": [],
      "metadata": {
        "requested_quantity": 100,
        "waste_percent": "5.00"
      },
      "created_at": "2026-06-02T00:00:00+00:00"
    },
    "production_method_plan": {
      "method_code": "route_based_production_plan",
      "method_name": "Route-based production plan",
      "route_codes": ["guillotine_cut", "digital_print", "foil"],
      "assumptions": [
        "route_based_production_plan",
        "selected_operations=foil",
        "catalog_source=local_projection"
      ]
    },
    "operation_sequence": {
      "route_codes": ["guillotine_cut", "digital_print", "foil"],
      "steps": [
        {
          "operation_code": "guillotine_cut",
          "operation_name": "Cięcie gilotynowe",
          "operation_group": "cutting",
          "handler_code": "guillotine_cut",
          "sequence_order": 10,
          "source": "required"
        },
        {
          "operation_code": "digital_print",
          "operation_name": "Druk cyfrowy",
          "operation_group": "print",
          "handler_code": "digital_print",
          "sequence_order": 20,
          "source": "default"
        },
        {
          "operation_code": "foil",
          "operation_name": "Złocenie folią",
          "operation_group": "finishing",
          "handler_code": "foil",
          "sequence_order": 50,
          "source": "selected"
        }
      ]
    },
    "accounting_line_drafts": [
      {
        "code": "material:tintoretto_neve_300",
        "name": "Tintoretto Neve 300",
        "category": "material",
        "amount": "630.00",
        "currency": "EUR",
        "quantity": 105,
        "unit": "sheet"
      }
    ],
    "prepress_requirement_drafts": [
      {
        "requirement_code": "print_ready_pdf",
        "title": "Print-ready PDF",
        "description": "Provide final print-ready PDF export for production.",
        "required": true,
        "source": "calculator_default"
      },
      {
        "requirement_code": "foil_layer_required",
        "title": "Foil layer file",
        "description": "Provide separate foil mask/layer for foil finishing.",
        "required": true,
        "source": "calculator_selected_operation"
      }
    ],
    "validation_warnings": [],
    "manual_custom_operation_drafts": [],
    "source_context": {
      "origin": "configurator_submit",
      "source": "external",
      "brand_code": "printmaster_pl",
      "used_catalog_source": "local_projection",
      "calculation_mode": "sandbox",
      "source_locale": "pl",
      "source_currency": "EUR"
    },
    "created_at": "2026-06-02T00:00:00+00:00"
  },
  "meta": {
    "schema_version": "v1",
    "request_id": "example-request-id"
  }
}
```

## `support/fixtures/calculator/calculation_output_package_with_warning_response_example.json`

- packet_role: `PRIMARY`
- sha256: `c7222e75f67659ff614a28912a5c8060ccc568f73b7b0e7dcb27a5d6363009ac`

```json
{
  "status": "ok",
  "data": {
    "package_id": "pkg-warning-001",
    "calculation_id": "job-warning-001",
    "quote_draft": {
      "quote_id": "quote-warning-001",
      "calculation_id": "job-warning-001",
      "source": "external",
      "brand_code": "printmaster_pl",
      "product_template_code": "business_card_standard",
      "material_code": "tintoretto_neve_300",
      "quantity": 100,
      "currency": "EUR",
      "subtotal": "1100.00",
      "total": "1100.00",
      "selected_operation_codes": ["foil"],
      "route_codes": ["guillotine_cut", "digital_print", "foil"],
      "summary_lines": ["Tintoretto Neve 300: 630.00 EUR"]
    },
    "order_draft": {
      "order_draft_id": "order-draft-warning-001",
      "calculation_id": "job-warning-001",
      "source": "external",
      "brand_code": "printmaster_pl",
      "customer_ref": null,
      "external_order_ref": null,
      "external_customer_ref": null,
      "product_template_code": "business_card_standard",
      "material_code": "tintoretto_neve_300",
      "quantity": 100,
      "currency": "EUR",
      "estimated_total": "1100.00",
      "selected_operation_codes": ["foil"],
      "downstream_refs": {
        "operational_registry_order_ref": null,
        "accounting_package_ref": null,
        "prepress_package_ref": null
      }
    },
    "price_breakdown": {
      "currency": "EUR",
      "subtotal": "1100.00",
      "total": "1100.00",
      "route": [
        {
          "operation_code": "guillotine_cut",
          "operation_name": "Cięcie gilotynowe",
          "operation_group": "cutting",
          "handler_code": "guillotine_cut",
          "sequence_order": 10,
          "source": "required"
        },
        {
          "operation_code": "digital_print",
          "operation_name": "Druk cyfrowy",
          "operation_group": "print",
          "handler_code": "digital_print",
          "sequence_order": 20,
          "source": "default"
        },
        {
          "operation_code": "foil",
          "operation_name": "Złocenie folią",
          "operation_group": "finishing",
          "handler_code": "foil",
          "sequence_order": 50,
          "source": "selected"
        }
      ],
      "lines": [
        {
          "code": "material:tintoretto_neve_300",
          "name": "Tintoretto Neve 300",
          "category": "material",
          "quantity": 105,
          "unit": "sheet",
          "unit_price": "6.00",
          "total": "630.00",
          "meta": {
            "requested_quantity": 100,
            "waste_percent": "5.00"
          }
        }
      ]
    },
    "material_consumption_estimate": {
      "estimate_id": "estimate-warning-001",
      "context_type": "calculation_job",
      "source_ref": "job-warning-001",
      "draft_ref": null,
      "quote_ref": "job-warning-001",
      "calculation_job_ref": "job-warning-001",
      "material_ref": "tintoretto_neve_300",
      "material_name_snapshot": "Tintoretto Neve 300",
      "requested_quantity": 100,
      "actual_material_quantity": 105,
      "waste_quantity": 5,
      "unit": "sheet",
      "waste_percent": "5.00",
      "confidence_level": "high",
      "calculation_basis": "submit_human_report",
      "warnings": [],
      "metadata": {
        "requested_quantity": 100,
        "waste_percent": "5.00"
      },
      "created_at": "2026-06-02T00:00:00+00:00"
    },
    "production_method_plan": {
      "method_code": "route_based_production_plan",
      "method_name": "Route-based production plan",
      "route_codes": ["guillotine_cut", "digital_print", "foil"],
      "assumptions": [
        "route_based_production_plan",
        "selected_operations=foil",
        "catalog_source=local_projection"
      ]
    },
    "operation_sequence": {
      "route_codes": ["guillotine_cut", "digital_print", "foil"],
      "steps": [
        {
          "operation_code": "guillotine_cut",
          "operation_name": "Cięcie gilotynowe",
          "operation_group": "cutting",
          "handler_code": "guillotine_cut",
          "sequence_order": 10,
          "source": "required"
        },
        {
          "operation_code": "digital_print",
          "operation_name": "Druk cyfrowy",
          "operation_group": "print",
          "handler_code": "digital_print",
          "sequence_order": 20,
          "source": "default"
        },
        {
          "operation_code": "foil",
          "operation_name": "Złocenie folią",
          "operation_group": "finishing",
          "handler_code": "foil",
          "sequence_order": 50,
          "source": "selected"
        }
      ]
    },
    "accounting_line_drafts": [
      {
        "code": "material:tintoretto_neve_300",
        "name": "Tintoretto Neve 300",
        "category": "material",
        "amount": "630.00",
        "currency": "EUR",
        "quantity": 105,
        "unit": "sheet"
      }
    ],
    "prepress_requirement_drafts": [
      {
        "requirement_code": "print_ready_pdf",
        "title": "Print-ready PDF",
        "description": "Provide final print-ready PDF export for production.",
        "required": true,
        "source": "calculator_default"
      },
      {
        "requirement_code": "foil_layer_required",
        "title": "Foil layer file",
        "description": "Provide separate foil mask/layer for foil finishing.",
        "required": true,
        "source": "calculator_selected_operation"
      }
    ],
    "validation_warnings": [
      {
        "code": "manual_price_confirmation_recommended",
        "message": "Recommended manual review for foil finishing before final order creation.",
        "severity": "warning",
        "field": "selected_operation_codes"
      },
      {
        "code": "waste_assumption_applied",
        "message": "Material estimate includes configured waste assumption.",
        "severity": "info",
        "field": "material_consumption_estimate"
      }
    ],
    "manual_custom_operation_drafts": [],
    "source_context": {
      "origin": "configurator_submit",
      "source": "external",
      "brand_code": "printmaster_pl",
      "used_catalog_source": "local_projection",
      "calculation_mode": "sandbox",
      "source_locale": "pl",
      "source_currency": "EUR"
    },
    "created_at": "2026-06-02T00:00:00+00:00"
  },
  "meta": {
    "schema_version": "v1",
    "request_id": "example-request-id"
  }
}
```

## `support/fixtures/calculator/calculation_with_warning_example.json`

- packet_role: `PRIMARY`
- sha256: `75bd42054f8e49ff91194057244daf5e02e8df50f19063f5115b53ca378945cf`

```json
{
  "package_id": "pkg-warning-001",
  "calculation_id": "job-warning-001",
  "quote_draft": {
    "quote_id": "quote-warning-001",
    "calculation_id": "job-warning-001",
    "source": "external",
    "brand_code": "printmaster_pl",
    "product_template_code": "business_card_standard",
    "material_code": "tintoretto_neve_300",
    "quantity": 100,
    "currency": "EUR",
    "subtotal": "1100.00",
    "total": "1100.00",
    "selected_operation_codes": ["foil"],
    "route_codes": ["guillotine_cut", "digital_print", "foil"],
    "summary_lines": [
      "Tintoretto Neve 300: 630.00 EUR"
    ]
  },
  "order_draft": {
    "order_draft_id": "order-draft-warning-001",
    "calculation_id": "job-warning-001",
    "source": "external",
    "brand_code": "printmaster_pl",
    "customer_ref": null,
    "external_order_ref": null,
    "external_customer_ref": null,
    "product_template_code": "business_card_standard",
    "material_code": "tintoretto_neve_300",
    "quantity": 100,
    "currency": "EUR",
    "estimated_total": "1100.00",
    "selected_operation_codes": ["foil"],
    "downstream_refs": {
      "operational_registry_order_ref": null,
      "accounting_package_ref": null,
      "prepress_package_ref": null
    }
  },
  "price_breakdown": {
    "currency": "EUR",
    "subtotal": "1100.00",
    "total": "1100.00",
    "route": [
      {
        "operation_code": "guillotine_cut",
        "operation_name": "Cięcie gilotynowe",
        "operation_group": "cutting",
        "handler_code": "guillotine_cut",
        "sequence_order": 10,
        "source": "required"
      },
      {
        "operation_code": "digital_print",
        "operation_name": "Druk cyfrowy",
        "operation_group": "print",
        "handler_code": "digital_print",
        "sequence_order": 20,
        "source": "default"
      },
      {
        "operation_code": "foil",
        "operation_name": "Złocenie folią",
        "operation_group": "finishing",
        "handler_code": "foil",
        "sequence_order": 50,
        "source": "selected"
      }
    ],
    "lines": [
      {
        "code": "material:tintoretto_neve_300",
        "name": "Tintoretto Neve 300",
        "category": "material",
        "quantity": 105,
        "unit": "sheet",
        "unit_price": "6.00",
        "total": "630.00",
        "meta": {
          "requested_quantity": 100,
          "waste_percent": "5.00"
        }
      }
    ]
  },
  "material_consumption_estimate": {
    "estimate_id": "estimate-calculation-with-warning-001",  
    "context_type": "calculation_job",
    "source_ref": "job-warning-001",
    "draft_ref": null,
    "quote_ref": "job-warning-001",
    "calculation_job_ref": "job-warning-001",
    "material_ref": "tintoretto_neve_300",
    "material_name_snapshot": "Tintoretto Neve 300",
    "requested_quantity": 100,
    "actual_material_quantity": 105,
    "waste_quantity": 5,
    "unit": "sheet",
    "waste_percent": "5.00",
    "confidence_level": "high",
    "calculation_basis": "submit_human_report",
    "warnings": [],
    "metadata": {
      "requested_quantity": 100,
      "waste_percent": "5.00"
    },
      "created_at": "2026-06-02T00:00:00+00:00"
  },
  "production_method_plan": {
    "method_code": "route_based_production_plan",
    "method_name": "Route-based production plan",
    "route_codes": ["guillotine_cut", "digital_print", "foil"],
    "assumptions": [
      "route_based_production_plan",
      "selected_operations=foil",
      "catalog_source=local_projection"
    ]
  },
  "operation_sequence": {
    "route_codes": ["guillotine_cut", "digital_print", "foil"],
    "steps": [
      {
        "operation_code": "guillotine_cut",
        "operation_name": "Cięcie gilotynowe",
        "operation_group": "cutting",
        "handler_code": "guillotine_cut",
        "sequence_order": 10,
        "source": "required"
      },
      {
        "operation_code": "digital_print",
        "operation_name": "Druk cyfrowy",
        "operation_group": "print",
        "handler_code": "digital_print",
        "sequence_order": 20,
        "source": "default"
      },
      {
        "operation_code": "foil",
        "operation_name": "Złocenie folią",
        "operation_group": "finishing",
        "handler_code": "foil",
        "sequence_order": 50,
        "source": "selected"
      }
    ]
  },
  "accounting_line_drafts": [
    {
      "code": "material:tintoretto_neve_300",
      "name": "Tintoretto Neve 300",
      "category": "material",
      "amount": "630.00",
      "currency": "EUR",
      "quantity": 105,
      "unit": "sheet"
    }
  ],
  "prepress_requirement_drafts": [
    {
      "requirement_code": "print_ready_pdf",
      "title": "Print-ready PDF",
      "description": "Provide final print-ready PDF export for production.",
      "required": true,
      "source": "calculator_default"
    },
    {
      "requirement_code": "foil_layer_required",
      "title": "Foil layer file",
      "description": "Provide separate foil mask/layer for foil finishing.",
      "required": true,
      "source": "calculator_selected_operation"
    }
  ],
  "validation_warnings": [
    {
      "code": "manual_price_confirmation_recommended",
      "message": "Recommended manual review for foil finishing before final order creation.",
      "severity": "warning",
      "field": "selected_operation_codes"
    }
  ],
  "manual_custom_operation_drafts": [],
  "source_context": {
    "origin": "configurator_submit",
    "source": "external",
    "brand_code": "printmaster_pl",
    "used_catalog_source": "local_projection",
    "calculation_mode": "sandbox",
    "source_locale": "pl",
    "source_currency": "EUR"
  },
  "created_at": "2026-06-02T00:00:00+00:00"
}
```

## `support/fixtures/calculator/external_report_example.json`

- packet_role: `PRIMARY`
- sha256: `952012fc8dff94bd30c687a55f50c5ead5bc2a464d98c6d4bfeb93d4d5b067ff`

```json
{
  "report_type": "external_quote",
  "schema_version": "v1",
  "status": "ok",
  "calculation_id": "example-job-001",
  "source": "external",
  "brand_code": "printmaster_pl",
  "external_order_id": "SITE-ORDER-2001",
  "external_customer_id": "SITE-CUSTOMER-777",
  "product_template_code": "business_card_standard",
  "material_code": "tintoretto_neve_300",
  "quantity": 100,
  "selected_operation_codes": ["foil"],
  "route_codes": ["guillotine_cut", "digital_print", "foil"],
  "lines": [
    {
      "code": "material:tintoretto_neve_300",
      "name": "Tintoretto Neve 300",
      "category": "material",
      "quantity": 105,
      "unit": "sheet",
      "unit_price": "6.00",
      "total": "630.00",
      "meta": {
        "requested_quantity": 100,
        "waste_percent": "5.00"
      }
    }
  ],
  "subtotal": "1100.00",
  "total": "1100.00",
  "currency": "EUR"
}
```

## `support/fixtures/calculator/flyer_quote_package_example.json`

- packet_role: `PRIMARY`
- sha256: `5443dfa96c01a915cf84667f95e3865d70177a5f40c8a4eb0d6897b7688b7cbd`

```json
{
  "package_id": "pkg-flyer-001",
  "calculation_id": "job-flyer-001",
  "quote_draft": {
    "quote_id": "quote-flyer-001",
    "calculation_id": "job-flyer-001",
    "source": "external",
    "brand_code": "printmaster_pl",
    "product_template_code": "flyer_a5_standard",
    "material_code": "glossy_art_150",
    "quantity": 1000,
    "currency": "EUR",
    "subtotal": "4200.00",
    "total": "4200.00",
    "selected_operation_codes": [],
    "route_codes": ["guillotine_cut", "digital_print"],
    "summary_lines": [
      "Glossy Art 150: 2400.00 EUR"
    ]
  },
  "order_draft": {
    "order_draft_id": "order-draft-flyer-001",
    "calculation_id": "job-flyer-001",
    "source": "external",
    "brand_code": "printmaster_pl",
    "customer_ref": "site:SITE-CUSTOMER-888",
    "external_order_ref": "SITE-ORDER-FLYER-001",
    "external_customer_ref": "SITE-CUSTOMER-888",
    "product_template_code": "flyer_a5_standard",
    "material_code": "glossy_art_150",
    "quantity": 1000,
    "currency": "EUR",
    "estimated_total": "4200.00",
    "selected_operation_codes": [],
    "downstream_refs": {
      "operational_registry_order_ref": null,
      "accounting_package_ref": null,
      "prepress_package_ref": null
    }
  },
  "price_breakdown": {
    "currency": "EUR",
    "subtotal": "4200.00",
    "total": "4200.00",
    "route": [
      {
        "operation_code": "guillotine_cut",
        "operation_name": "Cutting",
        "operation_group": "cutting",
        "handler_code": "guillotine_cut",
        "sequence_order": 10,
        "source": "required"
      },
      {
        "operation_code": "digital_print",
        "operation_name": "Digital print",
        "operation_group": "print",
        "handler_code": "digital_print",
        "sequence_order": 20,
        "source": "default"
      }
    ],
    "lines": [
      {
        "code": "material:glossy_art_150",
        "name": "Glossy Art 150",
        "category": "material",
        "quantity": 1050,
        "unit": "sheet",
        "unit_price": "2.2857",
        "total": "2400.00",
        "meta": {
          "requested_quantity": 1000,
          "waste_percent": "5.00"
        }
      }
    ]
  },
  "material_consumption_estimate": {
    "estimate_id": "estimate-flyer-quote-packagele-001",
    "context_type": "calculation_job",
    "source_ref": "job-flyer-001",
    "draft_ref": null,
    "quote_ref": "job-flyer-001",
    "calculation_job_ref": "job-flyer-001",
    "material_ref": "glossy_art_150",
    "material_name_snapshot": "Glossy Art 150",
    "requested_quantity": 1000,
    "actual_material_quantity": 1050,
    "waste_quantity": 5,
    "unit": "sheet",
    "waste_percent": "5.00",
    "confidence_level": "high",
    "calculation_basis": "submit_human_report",
    "warnings": [],
    "metadata": {
      "requested_quantity": 1000,
      "waste_percent": "5.00"
    },
    "created_at": "2026-06-02T00:00:00+00:00"
  },
  "production_method_plan": {
    "method_code": "route_based_production_plan",
    "method_name": "Route-based production plan",
    "route_codes": ["guillotine_cut", "digital_print"],
    "assumptions": [
      "route_based_production_plan",
      "selected_operations=none",
      "catalog_source=local_projection"
    ]
  },
  "operation_sequence": {
    "route_codes": ["guillotine_cut", "digital_print"],
    "steps": [
      {
        "operation_code": "guillotine_cut",
        "operation_name": "Cutting",
        "operation_group": "cutting",
        "handler_code": "guillotine_cut",
        "sequence_order": 10,
        "source": "required"
      },
      {
        "operation_code": "digital_print",
        "operation_name": "Digital print",
        "operation_group": "print",
        "handler_code": "digital_print",
        "sequence_order": 20,
        "source": "default"
      }
    ]
  },
  "accounting_line_drafts": [
    {
      "code": "material:glossy_art_150",
      "name": "Glossy Art 150",
      "category": "material",
      "amount": "2400.00",
      "currency": "EUR",
      "quantity": 1050,
      "unit": "sheet"
    }
  ],
  "prepress_requirement_drafts": [
    {
      "requirement_code": "print_ready_pdf",
      "title": "Print-ready PDF",
      "description": "Provide final print-ready PDF export for production.",
      "required": true,
      "source": "calculator_default"
    }
  ],
  "validation_warnings": [],
  "manual_custom_operation_drafts": [],
  "source_context": {
    "origin": "configurator_submit",
    "source": "external",
    "brand_code": "printmaster_pl",
    "used_catalog_source": "local_projection",
    "calculation_mode": "sandbox",
    "source_locale": "pl",
    "source_currency": "EUR"
  },
  "created_at": "2026-06-02T00:00:00+00:00"
}
```

## `support/fixtures/calculator/human_report_example.json`

- packet_role: `PRIMARY`
- sha256: `137814b0d8cc4579c456cad6e1b24c8014bcb365cdcedc9bb1ef08244508816b`

```json
{
  "report_type": "human_quote",
  "schema_version": "v1",
  "calculation_id": "example-job-001",
  "source": "external",
  "brand_code": "printmaster_pl",
  "customer_ref": "site:SITE-CUSTOMER-777",
  "external_order_id": "SITE-ORDER-2001",
  "product_template_code": "business_card_standard",
  "material_code": "tintoretto_neve_300",
  "quantity": 100,
  "selected_operation_codes": ["foil"],
  "locale": "pl",
  "currency": "EUR",
  "route": [
    {
      "operation_code": "guillotine_cut",
      "operation_name": "Cięcie gilotynowe",
      "operation_group": "cutting",
      "handler_code": "guillotine_cut",
      "sequence_order": 10,
      "source": "required"
    },
    {
      "operation_code": "digital_print",
      "operation_name": "Druk cyfrowy",
      "operation_group": "print",
      "handler_code": "digital_print",
      "sequence_order": 20,
      "source": "default"
    },
    {
      "operation_code": "foil",
      "operation_name": "Złocenie folią",
      "operation_group": "finishing",
      "handler_code": "foil",
      "sequence_order": 50,
      "source": "selected"
    }
  ],
  "lines": [
    {
      "code": "material:tintoretto_neve_300",
      "name": "Tintoretto Neve 300",
      "category": "material",
      "quantity": 105,
      "unit": "sheet",
      "unit_price": "6.00",
      "total": "630.00",
      "meta": {
        "requested_quantity": 100,
        "waste_percent": "5.00"
      }
    }
  ],
  "subtotal": "1100.00",
  "total": "1100.00"
}
```

## `support/fixtures/calculator/manual_custom_operation_example.json`

- packet_role: `PRIMARY`
- sha256: `a3019d0a76fc886a28a19b4606aa8e50b69a1f309bbfa02c29fcf1c2db3d4097`

```json
{
  "operation_code": "custom_corner_rounding",
  "display_name": "Custom corner rounding",
  "reason": "Manager requested non-standard finishing handled outside default catalog route.",
  "price_impact": "120.00",
  "currency": "EUR",
  "notes": "Manual custom operation kept as draft only."
}
```

## `support/fixtures/calculator/order_draft_package_example.json`

- packet_role: `PRIMARY`
- sha256: `2f41919b89aac96a5992bd48db2a79ba53d83a746ffd6a8e052629627018f214`

```json
{
  "package_id": "pkg-order-draft-001",
  "calculation_id": "job-order-draft-001",
  "quote_draft": {
    "quote_id": "quote-order-draft-001",
    "calculation_id": "job-order-draft-001",
    "source": "external",
    "brand_code": "printmaster_pl",
    "product_template_code": "business_card_standard",
    "material_code": "tintoretto_neve_300",
    "quantity": 250,
    "currency": "EUR",
    "subtotal": "2000.00",
    "total": "2300.00",
    "selected_operation_codes": ["foil"],
    "route_codes": ["guillotine_cut", "digital_print", "foil"],
    "summary_lines": [
      "Tintoretto Neve 300: 1575.00 EUR"
    ]
  },
  "order_draft": {
    "order_draft_id": "order-draft-001",
    "calculation_id": "job-order-draft-001",
    "source": "external",
    "brand_code": "printmaster_pl",
    "customer_ref": "manager:QUOTE-SESSION-001",
    "external_order_ref": null,
    "external_customer_ref": null,
    "product_template_code": "business_card_standard",
    "material_code": "tintoretto_neve_300",
    "quantity": 250,
    "currency": "EUR",
    "estimated_total": "2300.00",
    "selected_operation_codes": ["foil"],
    "downstream_refs": {
      "operational_registry_order_ref": null,
      "accounting_package_ref": null,
      "prepress_package_ref": null
    }
  },
  "price_breakdown": {
    "currency": "EUR",
    "subtotal": "2000.00",
    "total": "2300.00",
    "route": [
      {
        "operation_code": "guillotine_cut",
        "operation_name": "Cięcie gilotynowe",
        "operation_group": "cutting",
        "handler_code": "guillotine_cut",
        "sequence_order": 10,
        "source": "required"
      },
      {
        "operation_code": "digital_print",
        "operation_name": "Druk cyfrowy",
        "operation_group": "print",
        "handler_code": "digital_print",
        "sequence_order": 20,
        "source": "default"
      },
      {
        "operation_code": "foil",
        "operation_name": "Złocenie folią",
        "operation_group": "finishing",
        "handler_code": "foil",
        "sequence_order": 50,
        "source": "selected"
      }
    ],
    "lines": [
      {
        "code": "material:tintoretto_neve_300",
        "name": "Tintoretto Neve 300",
        "category": "material",
        "quantity": 263,
        "unit": "sheet",
        "unit_price": "5.9886",
        "total": "1575.00",
        "meta": {
          "requested_quantity": 250,
          "waste_percent": "5.00"
        }
      }
    ]
  },
  "material_consumption_estimate": {
    "estimate_id": "estimate-order-draft-package-001",
    "context_type": "calculation_job",
    "source_ref": "job-order-draft-001",
    "draft_ref": null,
    "quote_ref": "job-order-draft-001",
    "calculation_job_ref": "job-order-draft-001",
    "material_ref": "tintoretto_neve_300",
    "material_name_snapshot": "Tintoretto Neve 300",
    "requested_quantity": 250,
    "actual_material_quantity": 263,
    "waste_quantity": 5,
    "unit": "sheet",
    "waste_percent": "5.00",
    "confidence_level": "high",
    "calculation_basis": "submit_human_report",
    "warnings": [],
    "metadata": {
      "requested_quantity": 250,
      "waste_percent": "5.00"
    },
    "created_at": "2026-06-02T00:00:00+00:00"
  },
  "production_method_plan": {
    "method_code": "route_based_production_plan",
    "method_name": "Route-based production plan",
    "route_codes": ["guillotine_cut", "digital_print", "foil"],
    "assumptions": [
      "route_based_production_plan",
      "selected_operations=foil",
      "catalog_source=local_projection"
    ]
  },
  "operation_sequence": {
    "route_codes": ["guillotine_cut", "digital_print", "foil"],
    "steps": [
      {
        "operation_code": "guillotine_cut",
        "operation_name": "Cięcie gilotynowe",
        "operation_group": "cutting",
        "handler_code": "guillotine_cut",
        "sequence_order": 10,
        "source": "required"
      },
      {
        "operation_code": "digital_print",
        "operation_name": "Druk cyfrowy",
        "operation_group": "print",
        "handler_code": "digital_print",
        "sequence_order": 20,
        "source": "default"
      },
      {
        "operation_code": "foil",
        "operation_name": "Złocenie folią",
        "operation_group": "finishing",
        "handler_code": "foil",
        "sequence_order": 50,
        "source": "selected"
      }
    ]
  },
  "accounting_line_drafts": [
    {
      "code": "material:tintoretto_neve_300",
      "name": "Tintoretto Neve 300",
      "category": "material",
      "amount": "1575.00",
      "currency": "EUR",
      "quantity": 263,
      "unit": "sheet"
    }
  ],
  "prepress_requirement_drafts": [
    {
      "requirement_code": "print_ready_pdf",
      "title": "Print-ready PDF",
      "description": "Provide final print-ready PDF export for production.",
      "required": true,
      "source": "calculator_default"
    },
    {
      "requirement_code": "foil_layer_required",
      "title": "Foil layer file",
      "description": "Provide separate foil mask/layer for foil finishing.",
      "required": true,
      "source": "calculator_selected_operation"
    }
  ],
  "validation_warnings": [],
  "manual_custom_operation_drafts": [],
  "source_context": {
    "origin": "configurator_submit",
    "source": "external",
    "brand_code": "printmaster_pl",
    "used_catalog_source": "local_projection",
    "calculation_mode": "sandbox",
    "source_locale": "pl",
    "source_currency": "EUR"
  },
  "created_at": "2026-06-02T00:00:00+00:00"
}
```

## `support/fixtures/calculator/quote_draft_example.json`

- packet_role: `PRIMARY`
- sha256: `1d8777e0e1ffba29ecd13eb47a00d0a5995735badd4c4b89305f725aee33ca07`

```json
{
  "draft_id": "example-draft-001",
  "status": "draft",
  "step": "configuration",
  "brand_code": "printmaster_pl",
  "product_template_code": "business_card_standard",
  "material_code": "tintoretto_neve_300",
  "quantity": 100,
  "selected_operation_codes": ["foil"],
  "locale": "pl",
  "currency": "EUR",
  "client": {
    "channel": "web",
    "device": "desktop",
    "app_version": null,
    "platform": null
  },
  "state": {
    "note": "Example quote draft fixture"
  },
  "created_at": "2026-05-29T00:00:00+00:00",
  "updated_at": "2026-05-29T00:00:00+00:00"
}
```

## `support/tests/unit/test_calculation_output_package.py`

- packet_role: `PRIMARY`
- sha256: `308a434b409ab4213e20d123b846e60f5e4a9b48e7d757f3e08a955e0236c864`

```python
from __future__ import annotations

import json
from pathlib import Path

from fastapi.testclient import TestClient

from calculator_engine.app.main import app
from calculator_engine.app.schemas.calculation_output_package import (
    CalculationOutputPackageSchema,
    ManualCustomOperationDraftSchema,
)
from calculator_engine.app.services.calculation_output_package import (
    build_calculation_output_package_from_submit_payload,
    calculation_output_package_to_dict,
)

client = TestClient(app)

FIXTURES = Path("support/fixtures/calculator")


def _load_json(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def _build_submit_payload() -> dict:
    created = client.post(
        "/configurator/drafts",
        json={"brand_code": "printmaster_pl"},
    )
    assert created.status_code == 200
    draft_id = created.json()["data"]["draft_id"]

    patched = client.patch(
        f"/configurator/drafts/{draft_id}",
        json={
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "selected_operation_codes": ["foil"],
        },
    )
    assert patched.status_code == 200
    assert patched.json()["data"]["status"] == "quote_ready"

    submitted = client.post(
        f"/configurator/drafts/{draft_id}/submit",
        json={},
    )
    assert submitted.status_code == 200
    return submitted.json()["data"]


def test_calculation_output_package_can_be_created() -> None:
    submit_payload = _build_submit_payload()

    package = build_calculation_output_package_from_submit_payload(
        submit_payload=submit_payload
    )

    assert package.calculation_id == submit_payload["job_public_id"]
    assert package.quote_draft.product_template_code == "business_card_standard"
    assert package.order_draft.product_template_code == "business_card_standard"
    assert package.price_breakdown.total == "1100.00"
    assert package.material_consumption_estimate.actual_material_quantity == 105


def test_quote_draft_and_order_draft_are_generated_from_submit_payload() -> None:
    submit_payload = _build_submit_payload()

    package = build_calculation_output_package_from_submit_payload(
        submit_payload=submit_payload
    )

    assert package.quote_draft.total == "1100.00"
    assert package.order_draft.estimated_total == "1100.00"
    assert package.quote_draft.route_codes == [
        "guillotine_cut",
        "digital_print",
        "foil",
    ]
    assert package.order_draft.selected_operation_codes == ["foil"]


def test_warnings_and_manual_custom_operations_are_preserved() -> None:
    submit_payload = _build_submit_payload()

    package = build_calculation_output_package_from_submit_payload(
        submit_payload=submit_payload,
        validation_warnings=[
            {
                "code": "manual_review",
                "message": "Manual review recommended.",
                "severity": "warning",
                "field": "selected_operation_codes",
            }
        ],
        manual_custom_operation_drafts=[
            {
                "operation_code": "custom_corner_rounding",
                "display_name": "Custom corner rounding",
                "reason": "Manager requested non-standard finishing.",
                "price_impact": "120.00",
                "currency": "EUR",
                "notes": "Manual custom operation kept as draft only.",
            }
        ],
    )

    warning_codes = [item.code for item in package.validation_warnings]

    assert "manual_review" in warning_codes
    assert "manual_price_confirmation_recommended" in warning_codes
    assert "waste_assumption_applied" in warning_codes

    assert package.manual_custom_operation_drafts[0].operation_code == (
        "custom_corner_rounding"
    )

def test_output_package_is_json_serializable() -> None:
    submit_payload = _build_submit_payload()

    package = build_calculation_output_package_from_submit_payload(
        submit_payload=submit_payload
    )
    payload = calculation_output_package_to_dict(package)

    json.dumps(payload)

    assert payload["quote_draft"]["total"] == "1100.00"
    assert payload["order_draft"]["estimated_total"] == "1100.00"
    assert payload["price_breakdown"]["total"] == "1100.00"
    assert payload["material_consumption_estimate"]["actual_material_quantity"] == 105


def test_output_package_fixtures_validate_successfully() -> None:
    fixture_names = [
        "business_card_quote_package_example.json",
        "flyer_quote_package_example.json",
        "calculation_with_warning_example.json",
        "order_draft_package_example.json",
    ]

    for name in fixture_names:
        payload = _load_json(name)
        package = CalculationOutputPackageSchema.model_validate(payload)
        assert package.package_id

    manual_operation = _load_json("manual_custom_operation_example.json")
    draft = ManualCustomOperationDraftSchema.model_validate(manual_operation)
    assert draft.operation_code == "custom_corner_rounding"
```

## `support/tests/unit/test_calculation_output_package_api.py`

- packet_role: `PRIMARY`
- sha256: `be52afc55c8bac2e842be7e9f71c77bf224272c51a6f136d0ec1a91e51e20c61`

```python
from __future__ import annotations

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)


def _create_job() -> str:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "brand_code": "printmaster_pl",
            "external_order_id": "SITE-ORDER-PACKAGE-001",
            "external_customer_id": "SITE-CUSTOMER-PACKAGE-001",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "selected_operation_codes": ["foil"],
            "locale": "pl",
        },
    )
    assert response.status_code == 200
    return response.json()["data"]["job_public_id"]


def test_get_calculation_output_package_for_job() -> None:
    job_public_id = _create_job()

    response = client.get(f"/reports/jobs/{job_public_id}/output-package")
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    assert data["calculation_id"] == job_public_id

    assert data["quote_draft"]["product_template_code"] == "business_card_standard"
    assert data["quote_draft"]["material_code"] == "tintoretto_neve_300"
    assert data["quote_draft"]["total"] == "1100.00"

    assert data["order_draft"]["product_template_code"] == "business_card_standard"
    assert data["order_draft"]["material_code"] == "tintoretto_neve_300"
    assert data["order_draft"]["estimated_total"] == "1100.00"

    assert data["price_breakdown"]["total"] == "1100.00"
    assert data["material_consumption_estimate"]["actual_material_quantity"] == 105

    assert data["production_method_plan"]["method_code"] == "route_based_production_plan"
    assert data["operation_sequence"]["route_codes"] == [
        "guillotine_cut",
        "digital_print",
        "foil",
    ]


def test_get_calculation_output_package_for_missing_job() -> None:
    missing_id = "00000000-0000-0000-0000-000000000000"

    response = client.get(f"/reports/jobs/{missing_id}/output-package")
    assert response.status_code == 404

    payload = response.json()
    assert payload["status"] == "error"
    assert payload["error"]["code"] == "calculation_job_not_found"
```

## `support/tests/unit/test_calculation_output_package_contracts.py`

- packet_role: `PRIMARY`
- sha256: `096974596b263c936742775489f3e81aad8dc414e6aa483a4b999850da21ac45`

```python
from __future__ import annotations

import json
from pathlib import Path

from fastapi.testclient import TestClient

from calculator_engine.app.main import app
from calculator_engine.app.schemas.calculation_output_package import (
    CalculationOutputPackageSchema,
)

client = TestClient(app)

FIXTURES = Path("support/fixtures/calculator")


def _load_json(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def _create_job() -> str:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "brand_code": "printmaster_pl",
            "external_order_id": "SITE-ORDER-CONTRACT-001",
            "external_customer_id": "SITE-CUSTOMER-CONTRACT-001",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "selected_operation_codes": ["foil"],
            "locale": "pl",
        },
    )
    assert response.status_code == 200
    return response.json()["data"]["job_public_id"]


def test_output_package_response_fixture_validates() -> None:
    payload = _load_json("calculation_output_package_response_example.json")
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    package = CalculationOutputPackageSchema.model_validate(payload["data"])
    assert package.quote_draft.product_template_code == "business_card_standard"


def test_output_package_warning_response_fixture_validates() -> None:
    payload = _load_json("calculation_output_package_with_warning_response_example.json")
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    package = CalculationOutputPackageSchema.model_validate(payload["data"])
    warning_codes = [item.code for item in package.validation_warnings]

    assert "manual_price_confirmation_recommended" in warning_codes
    assert "waste_assumption_applied" in warning_codes


def test_output_package_endpoint_contract_shape() -> None:
    job_public_id = _create_job()

    response = client.get(f"/reports/jobs/{job_public_id}/output-package")
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert "data" in payload
    assert "meta" in payload
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    required_keys = {
        "package_id",
        "calculation_id",
        "quote_draft",
        "order_draft",
        "price_breakdown",
        "material_consumption_estimate",
        "production_method_plan",
        "operation_sequence",
        "accounting_line_drafts",
        "prepress_requirement_drafts",
        "validation_warnings",
        "manual_custom_operation_drafts",
        "source_context",
        "created_at",
    }
    assert required_keys.issubset(data.keys())


def test_output_package_endpoint_preserves_warning_contract_shape() -> None:
    job_public_id = _create_job()

    response = client.get(f"/reports/jobs/{job_public_id}/output-package")
    assert response.status_code == 200

    data = response.json()["data"]
    warnings = data["validation_warnings"]

    assert isinstance(warnings, list)
    assert warnings

    first = warnings[0]
    assert "code" in first
    assert "message" in first
    assert "severity" in first
```

## `support/tests/unit/test_calculation_output_package_warnings.py`

- packet_role: `PRIMARY`
- sha256: `9f6b6ca20b365470088f963cc84f236cc01794ba047e89c9c226b9b2950f9556`

```python
from __future__ import annotations

from fastapi.testclient import TestClient

from calculator_engine.app.main import app
from calculator_engine.app.services.calculation_output_package import (
    build_calculation_output_package_from_submit_payload,
)

client = TestClient(app)


def _build_submit_payload(selected_operation_codes: list[str]) -> dict:
    created = client.post(
        "/configurator/drafts",
        json={"brand_code": "printmaster_pl"},
    )
    assert created.status_code == 200
    draft_id = created.json()["data"]["draft_id"]

    patched = client.patch(
        f"/configurator/drafts/{draft_id}",
        json={
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "selected_operation_codes": selected_operation_codes,
        },
    )
    assert patched.status_code == 200

    submitted = client.post(
        f"/configurator/drafts/{draft_id}/submit",
        json={},
    )
    assert submitted.status_code == 200
    return submitted.json()["data"]


def test_output_package_generates_default_warnings_for_foil_and_waste() -> None:
    submit_payload = _build_submit_payload(["foil"])

    package = build_calculation_output_package_from_submit_payload(
        submit_payload=submit_payload
    )

    warning_codes = [item.code for item in package.validation_warnings]

    assert "manual_price_confirmation_recommended" in warning_codes
    assert "waste_assumption_applied" in warning_codes


def test_output_package_generates_waste_warning_without_foil() -> None:
    submit_payload = _build_submit_payload([])

    package = build_calculation_output_package_from_submit_payload(
        submit_payload=submit_payload
    )

    warning_codes = [item.code for item in package.validation_warnings]

    assert "manual_price_confirmation_recommended" not in warning_codes
    assert "waste_assumption_applied" in warning_codes


def test_explicit_warning_is_merged_without_duplicates() -> None:
    submit_payload = _build_submit_payload(["foil"])

    package = build_calculation_output_package_from_submit_payload(
        submit_payload=submit_payload,
        validation_warnings=[
            {
                "code": "manual_price_confirmation_recommended",
                "message": "Recommended manual review for foil finishing before final order creation.",
                "severity": "warning",
                "field": "selected_operation_codes",
            },
            {
                "code": "custom_warning",
                "message": "Custom downstream notice.",
                "severity": "info",
                "field": "order_draft",
            },
        ],
    )

    warning_codes = [item.code for item in package.validation_warnings]

    assert warning_codes.count("manual_price_confirmation_recommended") == 1
    assert "custom_warning" in warning_codes
```

## `support/tests/unit/test_calculation_result_projections.py`

- packet_role: `PRIMARY`
- sha256: `894da2263e77a1b756c412d69d8d1c1358a144bfbd4ec963ee99715722dc4b10`

```python
from __future__ import annotations

import json
from pathlib import Path

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)


FIXTURES = Path("support/fixtures/calculator")


def _load_json(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def test_calculation_job_snapshot_fixture_shape() -> None:
    payload = _load_json("calculation_job_snapshot_example.json")

    assert payload["job_public_id"]
    assert payload["status"] == "completed"
    assert payload["product_template_code"] == "business_card_standard"
    assert payload["material_code"] == "tintoretto_neve_300"
    assert payload["currency"] == "EUR"


def test_human_report_fixture_is_calculator_projection() -> None:
    payload = _load_json("human_report_example.json")

    assert payload["report_type"] == "human_quote"
    assert payload["schema_version"] == "v1"
    assert payload["route"]
    assert payload["lines"]
    assert payload["subtotal"] == "1100.00"
    assert payload["total"] == "1100.00"


def test_external_report_fixture_is_calculator_projection() -> None:
    payload = _load_json("external_report_example.json")

    assert payload["report_type"] == "external_quote"
    assert payload["schema_version"] == "v1"
    assert payload["status"] == "ok"
    assert payload["route_codes"]
    assert payload["lines"]
    assert payload["currency"] == "EUR"


def test_price_breakdown_remains_explicit_and_separate_from_material_estimate() -> None:
    price_breakdown = _load_json("price_breakdown_example.json")
    material_estimate = _load_json("material_consumption_estimate_job_example.json")

    assert "lines" in price_breakdown
    assert "route" in price_breakdown
    assert "subtotal" in price_breakdown
    assert "total" in price_breakdown

    assert material_estimate["context_type"] == "calculation_job"
    assert "lines" not in material_estimate
    assert "route" not in material_estimate


def test_reports_endpoint_returns_calculator_owned_projection_shapes() -> None:
    create_response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "brand_code": "printmaster_pl",
            "external_order_id": "SITE-ORDER-PROJECTION-1",
            "external_customer_id": "SITE-CUSTOMER-PROJECTION-1",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "selected_operation_codes": ["foil"],
            "locale": "pl",
        },
    )
    assert create_response.status_code == 200
    job_public_id = create_response.json()["data"]["job_public_id"]

    report_response = client.get(f"/reports/jobs/{job_public_id}")
    assert report_response.status_code == 200

    payload = report_response.json()
    assert payload["status"] == "ok"
    assert payload["data"]["job"]["job_public_id"] == job_public_id
    assert payload["data"]["human_report"]["report_type"] == "human_quote"
    assert payload["data"]["external_report"]["report_type"] == "external_quote"
```

## `support/tests/unit/test_reports_api.py`

- packet_role: `PRIMARY`
- sha256: `ca81142534b14779c8a8e8568d5a28d0a7f0e2e846e14a2e3b8dd1d4ead1d5df`

```python
from __future__ import annotations

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)


def test_get_job_report_after_intake() -> None:
    create_response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "brand_code": "printmaster_pl",
            "external_order_id": "SITE-ORDER-2001",
            "external_customer_id": "SITE-CUSTOMER-777",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "selected_operation_codes": ["foil"],
            "locale": "pl",
        },
    )
    assert create_response.status_code == 200

    created_payload = create_response.json()
    assert created_payload["status"] == "ok"
    assert created_payload["meta"]["schema_version"] == "v1"

    job_public_id = created_payload["data"]["job_public_id"]

    report_response = client.get(f"/reports/jobs/{job_public_id}")
    assert report_response.status_code == 200

    payload = report_response.json()
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    assert data["job"]["job_public_id"] == job_public_id
    assert data["job"]["status"] == "completed"
    assert data["job"]["source"] == "external"
    assert data["job"]["external_order_id"] == "SITE-ORDER-2001"
    assert data["job"]["currency"] == "EUR"
    assert data["job"]["total"] == "1100.00"

    assert data["human_report"]["currency"] == "EUR"
    assert data["external_report"]["currency"] == "EUR"
    assert data["human_report"]["report_type"] == "human_quote"
    assert data["external_report"]["report_type"] == "external_quote"
    assert data["human_report"]["schema_version"] == "v1"
    assert data["external_report"]["schema_version"] == "v1"


def test_get_job_report_returns_404_for_missing_job() -> None:
    response = client.get("/reports/jobs/00000000-0000-0000-0000-000000000000")
    assert response.status_code == 404
    payload = response.json()
    assert payload["status"] == "error"
    assert payload["error"]["code"] == "calculation_job_not_found"
    assert "CalculationJob not found" in payload["error"]["detail"]
```

# Supporting dependencies

Included only to resolve current P06 semantics and cross-packet boundaries. They are not automatically classified as primary P06 files.

## `apps/admin/catalog/admin/admin_calculation_jobs.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `b47a23a930c35a1a5944bc55cfc27844fc44c5ab645548ba43c562351d0e0c70`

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

## `apps/admin/catalog/migrations/0006_calculationjob.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `1ab3d06eaa44afa678d54746dffcb9e2c25a9a2b74fba66ac1105c73188a30ef`

```python
# Generated by Django 5.2.13 on 2026-05-14 14:48

import uuid
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0005_uiskin_uibrand_uibrandproducttemplatevisibility"),
    ]

    operations = [
        migrations.CreateModel(
            name="CalculationJob",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                (
                    "public_id",
                    models.UUIDField(
                        db_index=True, default=uuid.uuid4, editable=False, unique=True
                    ),
                ),
                (
                    "source",
                    models.CharField(
                        choices=[("manual", "Manual"), ("external", "External")],
                        db_index=True,
                        default="manual",
                        max_length=16,
                    ),
                ),
                (
                    "status",
                    models.CharField(
                        choices=[
                            ("pending", "Pending"),
                            ("completed", "Completed"),
                            ("failed", "Failed"),
                        ],
                        db_index=True,
                        default="pending",
                        max_length=16,
                    ),
                ),
                (
                    "brand_code",
                    models.CharField(blank=True, db_index=True, default="", max_length=64),
                ),
                (
                    "customer_ref",
                    models.CharField(blank=True, db_index=True, default="", max_length=128),
                ),
                (
                    "external_order_id",
                    models.CharField(blank=True, db_index=True, default="", max_length=128),
                ),
                (
                    "external_customer_id",
                    models.CharField(blank=True, db_index=True, default="", max_length=128),
                ),
                (
                    "idempotency_key",
                    models.CharField(
                        blank=True, db_index=True, max_length=128, null=True, unique=True
                    ),
                ),
                ("product_template_code", models.CharField(db_index=True, max_length=64)),
                ("material_code", models.CharField(db_index=True, max_length=64)),
                ("quantity", models.PositiveIntegerField()),
                ("selected_operation_codes_json", models.JSONField(blank=True, default=list)),
                ("locale", models.CharField(default="en", max_length=16)),
                ("currency", models.CharField(default="USD", max_length=8)),
                ("request_payload_json", models.JSONField(blank=True, default=dict)),
                ("normalized_request_json", models.JSONField(blank=True, default=dict)),
                ("human_report_json", models.JSONField(blank=True, default=dict)),
                ("external_report_json", models.JSONField(blank=True, default=dict)),
                (
                    "subtotal",
                    models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True),
                ),
                (
                    "total",
                    models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True),
                ),
                ("error_message", models.TextField(blank=True, default="")),
                ("created_at", models.DateTimeField(auto_now_add=True, db_index=True)),
                ("finished_at", models.DateTimeField(blank=True, db_index=True, null=True)),
            ],
            options={
                "verbose_name": "Calculation job",
                "verbose_name_plural": "Calculation jobs",
                "db_table": "calculation_jobs",
                "ordering": ["-created_at"],
                "indexes": [
                    models.Index(
                        fields=["source", "status", "created_at"],
                        name="calculation_source_1409b8_idx",
                    ),
                    models.Index(
                        fields=["external_order_id", "created_at"],
                        name="calculation_externa_21e649_idx",
                    ),
                    models.Index(
                        fields=["brand_code", "created_at"], name="calculation_brand_c_fe5117_idx"
                    ),
                ],
            },
        ),
    ]

```

## `apps/admin/catalog/migrations/0008_catalogsyncrun_material_external_id_and_more.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `c36b204c7bf75b7b1b63d72bf97530ec5a05b796cc5632e796bca9a80154dde2`

```python
# Generated by Django 5.2.13 on 2026-05-18 16:12

import django.db.models.deletion
import uuid
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0007_configuratordraft"),
    ]

    operations = [
        migrations.CreateModel(
            name="CatalogSyncRun",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                (
                    "public_id",
                    models.UUIDField(
                        db_index=True, default=uuid.uuid4, editable=False, unique=True
                    ),
                ),
                (
                    "source_system",
                    models.CharField(db_index=True, default="library", max_length=32),
                ),
                ("sync_mode", models.CharField(default="full", max_length=32)),
                (
                    "status",
                    models.CharField(
                        choices=[
                            ("started", "Started"),
                            ("success", "Success"),
                            ("partial", "Partial"),
                            ("failed", "Failed"),
                        ],
                        db_index=True,
                        default="started",
                        max_length=16,
                    ),
                ),
                ("created_count", models.PositiveIntegerField(default=0)),
                ("updated_count", models.PositiveIntegerField(default=0)),
                ("skipped_count", models.PositiveIntegerField(default=0)),
                ("error_count", models.PositiveIntegerField(default=0)),
                ("started_at", models.DateTimeField(auto_now_add=True)),
                ("finished_at", models.DateTimeField(blank=True, null=True)),
                ("meta_json", models.JSONField(blank=True, default=dict)),
            ],
            options={
                "db_table": "catalog_sync_runs",
                "ordering": ("-started_at",),
            },
        ),
        migrations.AddField(
            model_name="material",
            name="external_id",
            field=models.CharField(blank=True, db_index=True, default="", max_length=128),
        ),
        migrations.AddField(
            model_name="material",
            name="source_system",
            field=models.CharField(
                choices=[("local", "Local"), ("library", "Library")],
                db_index=True,
                default="local",
                max_length=16,
            ),
        ),
        migrations.AddField(
            model_name="material",
            name="source_updated_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="materialcategory",
            name="external_id",
            field=models.CharField(blank=True, db_index=True, default="", max_length=128),
        ),
        migrations.AddField(
            model_name="materialcategory",
            name="source_system",
            field=models.CharField(
                choices=[("local", "Local"), ("library", "Library")],
                db_index=True,
                default="local",
                max_length=16,
            ),
        ),
        migrations.AddField(
            model_name="materialcategory",
            name="source_updated_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="operationtype",
            name="external_id",
            field=models.CharField(blank=True, db_index=True, default="", max_length=128),
        ),
        migrations.AddField(
            model_name="operationtype",
            name="source_system",
            field=models.CharField(
                choices=[("local", "Local"), ("library", "Library")],
                db_index=True,
                default="local",
                max_length=16,
            ),
        ),
        migrations.AddField(
            model_name="operationtype",
            name="source_updated_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="external_id",
            field=models.CharField(blank=True, db_index=True, default="", max_length=128),
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="source_system",
            field=models.CharField(
                choices=[("local", "Local"), ("library", "Library")],
                db_index=True,
                default="local",
                max_length=16,
            ),
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="source_updated_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="producttype",
            name="external_id",
            field=models.CharField(blank=True, db_index=True, default="", max_length=128),
        ),
        migrations.AddField(
            model_name="producttype",
            name="source_system",
            field=models.CharField(
                choices=[("local", "Local"), ("library", "Library")],
                db_index=True,
                default="local",
                max_length=16,
            ),
        ),
        migrations.AddField(
            model_name="producttype",
            name="source_updated_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="uibrand",
            name="external_id",
            field=models.CharField(blank=True, db_index=True, default="", max_length=128),
        ),
        migrations.AddField(
            model_name="uibrand",
            name="source_system",
            field=models.CharField(
                choices=[("local", "Local"), ("library", "Library")],
                db_index=True,
                default="local",
                max_length=16,
            ),
        ),
        migrations.AddField(
            model_name="uibrand",
            name="source_updated_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.CreateModel(
            name="CatalogSyncIssue",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("entity_type", models.CharField(db_index=True, max_length=64)),
                (
                    "external_id",
                    models.CharField(blank=True, db_index=True, default="", max_length=128),
                ),
                ("code", models.CharField(db_index=True, max_length=64)),
                ("message", models.TextField()),
                ("payload_json", models.JSONField(blank=True, default=dict)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                (
                    "run",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="issues",
                        to="catalog.catalogsyncrun",
                    ),
                ),
            ],
            options={
                "db_table": "catalog_sync_issues",
                "ordering": ("-created_at",),
            },
        ),
    ]

```

## `apps/admin/catalog/models_catalog/model_calculation_jobs.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `92bbd56497f2ffae45152cc721595f3f657e9bbe9a6cebc02496cf5314abfac8`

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

## `apps/admin/catalog/services/calculation_contracts.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `a17ce61be77ea1e8b583b03c61095eccf81a76e3041dd7c819007e85a194d08c`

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

## `apps/admin/catalog/services/calculation_processor.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `23937824dbb687db2c75db2b8eac6356eeaf7a9eb42a846b6310fb03f0cce08a`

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

## `apps/admin/catalog/services/material_consumption.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `4ecfd6daf023dc6110660f2d2746a4a72954195f78f07482eadf2296c1f25005`

```python
from __future__ import annotations

from dataclasses import asdict
from datetime import datetime, timezone
from decimal import Decimal
from uuid import uuid4

from .material_consumption_contracts import MaterialConsumptionEstimate


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def build_material_consumption_estimate(
    *,
    context_type: str,
    source_ref: str,
    material_ref: str,
    material_name_snapshot: str,
    requested_quantity: int,
    actual_material_quantity: int,
    unit: str,
    calculation_basis: str,
    quote_ref: str | None = None,
    draft_ref: str | None = None,
    calculation_job_ref: str | None = None,
    confidence_level: str = "high",
    warnings: list[str] | None = None,
    metadata: dict | None = None,
) -> MaterialConsumptionEstimate:
    actual_qty = int(actual_material_quantity)
    requested_qty = int(requested_quantity)
    waste_qty = max(actual_qty - requested_qty, 0)

    waste_percent = Decimal("0.00")
    if requested_qty > 0:
        waste_percent = (Decimal(waste_qty) / Decimal(requested_qty) * Decimal("100")).quantize(
            Decimal("0.01")
        )

    return MaterialConsumptionEstimate(
        estimate_id=str(uuid4()),
        context_type=context_type,
        source_ref=source_ref,
        quote_ref=quote_ref,
        draft_ref=draft_ref,
        calculation_job_ref=calculation_job_ref,
        material_ref=material_ref,
        material_name_snapshot=material_name_snapshot,
        requested_quantity=requested_qty,
        actual_material_quantity=actual_qty,
        waste_quantity=waste_qty,
        waste_percent=waste_percent,
        unit=unit,
        calculation_basis=calculation_basis,
        confidence_level=confidence_level,
        warnings=list(warnings or []),
        metadata=dict(metadata or {}),
        created_at=_utc_now_iso(),
    )


def material_consumption_estimate_to_dict(
    estimate: MaterialConsumptionEstimate,
) -> dict:
    result = asdict(estimate)
    result["waste_percent"] = str(estimate.waste_percent)
    return result
```

## `apps/admin/catalog/services/material_consumption_contracts.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `9965177e1f7f5c051882f2f8451e05b2a2eb228aface1ac0593d0885b8f94c49`

```python
from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from typing import Literal


MaterialConsumptionContextType = Literal["draft", "quote", "calculation_job", "standalone"]


@dataclass(frozen=True, slots=True)
class MaterialConsumptionEstimate:
    estimate_id: str
    context_type: MaterialConsumptionContextType
    source_ref: str
    quote_ref: str | None
    draft_ref: str | None
    calculation_job_ref: str | None

    material_ref: str
    material_name_snapshot: str

    requested_quantity: int
    actual_material_quantity: int
    waste_quantity: int
    waste_percent: Decimal

    unit: str
    calculation_basis: str
    confidence_level: str

    warnings: list[str] = field(default_factory=list)
    metadata: dict = field(default_factory=dict)
    created_at: str = ""
```

## `apps/admin/catalog/services/projection_boundaries.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `a76915db4809510d50c27e7880e01e0914e8f575798a41466b021b051c280546`

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


ProjectionUsage = Literal[
    "calculation_input",
    "projection_cache",
    "snapshot",
    "canonical_truth",
    "global_registry",
    "library_replacement",
]

ProjectionKind = Literal[
    "library_import_projection",
    "local_projection",
    "calculation_snapshot",
]


NON_CANONICAL_PROJECTION_ENTITIES = frozenset(
    {
        "material_category",
        "material",
        "operation_type",
        "product_type",
        "product_template",
        "ui_brand",
        "ui_skin",
        "template_visibility",
        "imported_catalog_structure",
    }
)

ALLOWED_PROJECTION_USAGES = frozenset(
    {
        "calculation_input",
        "projection_cache",
        "snapshot",
    }
)

FORBIDDEN_PROJECTION_USAGES = frozenset(
    {
        "canonical_truth",
        "global_registry",
        "library_replacement",
    }
)


class ProjectionBoundaryError(ValueError):
    """Raised when non-canonical projection is treated as canonical data."""


@dataclass(frozen=True, slots=True)
class ProjectionBoundaryDescriptor:
    entity_type: str
    code: str
    source_system: str
    is_projection: bool
    is_canonical: bool
    projection_kind: ProjectionKind
    allowed_usages: tuple[str, ...]
    forbidden_usages: tuple[str, ...]


def _normalize(value: str | None) -> str:
    return str(value or "").strip().lower()


def build_projection_boundary_descriptor(
    *,
    entity_type: str,
    code: str,
    source_system: str | None,
) -> ProjectionBoundaryDescriptor:
    normalized_entity_type = _normalize(entity_type)
    normalized_code = str(code or "").strip()
    normalized_source_system = _normalize(source_system)

    if normalized_entity_type not in NON_CANONICAL_PROJECTION_ENTITIES:
        raise ProjectionBoundaryError(
            f"Unsupported non-canonical projection entity type: {entity_type}"
        )

    projection_kind: ProjectionKind
    if normalized_source_system == "library":
        projection_kind = "library_import_projection"
    elif normalized_source_system in {"snapshot", "imported_snapshot"}:
        projection_kind = "calculation_snapshot"
    else:
        projection_kind = "local_projection"

    return ProjectionBoundaryDescriptor(
        entity_type=normalized_entity_type,
        code=normalized_code,
        source_system=normalized_source_system,
        is_projection=True,
        is_canonical=False,
        projection_kind=projection_kind,
        allowed_usages=tuple(sorted(ALLOWED_PROJECTION_USAGES)),
        forbidden_usages=tuple(sorted(FORBIDDEN_PROJECTION_USAGES)),
    )


def assert_projection_usage(
    *,
    entity_type: str,
    code: str,
    source_system: str | None,
    intended_usage: ProjectionUsage,
) -> ProjectionBoundaryDescriptor:
    descriptor = build_projection_boundary_descriptor(
        entity_type=entity_type,
        code=code,
        source_system=source_system,
    )

    if intended_usage in FORBIDDEN_PROJECTION_USAGES:
        raise ProjectionBoundaryError(
            f"{descriptor.entity_type}:{descriptor.code} is a non-canonical "
            f"{descriptor.projection_kind} and cannot be used as {intended_usage}."
        )

    if intended_usage not in ALLOWED_PROJECTION_USAGES:
        raise ProjectionBoundaryError(
            f"Unsupported projection usage: {intended_usage}"
        )

    return descriptor
```

## `apps/api/backend/calculator_engine/app/routers/catalog_sync.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `1b14463536af3d0edc601e7d4432954171e004a433c441ef2d1402a9b011fbdc`

```python
from __future__ import annotations

from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.api_errors import (
    ApiMeta,
    build_api_error_response,
    build_api_meta,
)

router = APIRouter(
    prefix="/catalog-sync/runs",
    tags=["catalog-sync"],
)


class CatalogSyncRunData(BaseModel):
    run_public_id: str
    source_system: str
    sync_mode: str
    status: str
    created_count: int
    updated_count: int
    skipped_count: int
    error_count: int
    started_at: str
    finished_at: str | None


class CatalogSyncRunEnvelope(BaseModel):
    status: Literal["ok"]
    data: CatalogSyncRunData
    meta: ApiMeta


@router.get("/latest", response_model=CatalogSyncRunEnvelope, summary="Get latest catalog sync run")
def get_latest_catalog_sync_run():
    setup_django()

    from catalog.models import CatalogSyncRun

    run = CatalogSyncRun.objects.order_by("-started_at").first()
    if run is None:
        return build_api_error_response(
            status_code=404,
            code="catalog_sync_run_not_found",
            message="Catalog sync run not found.",
            detail="No catalog sync runs available.",
            retryable=False,
        )

    return CatalogSyncRunEnvelope(
        status="ok",
        data=CatalogSyncRunData(
            run_public_id=str(run.public_id),
            source_system=run.source_system,
            sync_mode=run.sync_mode,
            status=run.status,
            created_count=run.created_count,
            updated_count=run.updated_count,
            skipped_count=run.skipped_count,
            error_count=run.error_count,
            started_at=run.started_at.isoformat(),
            finished_at=run.finished_at.isoformat() if run.finished_at else None,
        ),
        meta=build_api_meta(),
    )
```

## `apps/api/backend/calculator_engine/app/routers/configurator_drafts.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `7645b628de876b9b6966c46be632c47d124ad1febfcd04b22376d90ae1345c1e`

```python
from __future__ import annotations

from typing import Any, Literal

from fastapi import APIRouter, Body, Depends
from pydantic import BaseModel, Field
from decimal import Decimal

from dataclasses import asdict

from calculator_engine.app.api_errors import (
    ApiMeta,
    build_api_error_response,
    build_api_meta,
)
from calculator_engine.app.dependencies.context import get_request_context
from calculator_engine.app.services.configurator_drafts import (
    ConfiguratorDraftBrandError,
    ConfiguratorDraftNotFoundError,
    ConfiguratorDraftValidationError,
    create_configurator_draft,
    get_configurator_draft,
    update_configurator_draft,
)
from calculator_engine.shared.request_context import ResolvedRequestContext

from calculator_engine.app.services.configurator_context import (
    ConfiguratorContextNotFoundError,
    ConfiguratorContextValidationError,
    build_configurator_draft_context,
    build_configurator_draft_quote_preview,
)

from calculator_engine.app.schemas.reports import (
    ExternalQuoteReportSchema,
    HumanQuoteReportSchema,
)
from calculator_engine.app.services.configurator_submit import (
    ConfiguratorSubmitNotFoundError,
    ConfiguratorSubmitValidationError,
    submit_configurator_draft,
)

from calculator_engine.app.schemas.material_consumption import MaterialConsumptionEstimateSchema
from calculator_engine.app.services.material_consumption_projection import (
    MaterialConsumptionProjectionNotFoundError,
    MaterialConsumptionProjectionValidationError,
    build_draft_material_consumption_estimate,
)

router = APIRouter(
    prefix="/configurator/drafts",
    tags=["configurator"],
)

class ConfiguratorMaterialOptionSchema(BaseModel):
    code: str
    name: str
    category_code: str
    category_name: str
    form_factor: str
    density_gsm: int | None
    is_printable: bool


class ConfiguratorDraftContextData(BaseModel):
    draft_id: str
    step: str
    brand_code: str
    locale: str
    currency: str
    product_template_code: str | None
    material_code: str | None
    quantity: int | None
    selected_operation_codes: list[str]
    available_operation_codes: list[str]
    default_route_codes: list[str]
    material_options: list[ConfiguratorMaterialOptionSchema]
    missing_fields: list[str]
    can_select_material: bool
    can_quote: bool


class ConfiguratorDraftContextEnvelope(BaseModel):
    status: Literal["ok"]
    data: ConfiguratorDraftContextData
    meta: ApiMeta


class ConfiguratorDraftQuoteRouteStepSchema(BaseModel):
    operation_code: str
    operation_name: str
    operation_group: str
    handler_code: str
    sequence_order: int
    source: str


class ConfiguratorDraftQuoteLineSchema(BaseModel):
    code: str
    name: str
    category: str
    quantity: int
    unit: str
    unit_price: str
    total: str
    meta: dict[str, Any]


class ConfiguratorDraftQuotePreviewData(BaseModel):
    draft_id: str
    step: str
    locale: str
    currency: str
    product_template_code: str
    material_code: str
    quantity: int
    selected_operation_codes: list[str]
    route: list[ConfiguratorDraftQuoteRouteStepSchema]
    lines: list[ConfiguratorDraftQuoteLineSchema]
    subtotal: Decimal
    total: Decimal


class ConfiguratorDraftQuotePreviewEnvelope(BaseModel):
    status: Literal["ok"]
    data: ConfiguratorDraftQuotePreviewData
    meta: ApiMeta

class ConfiguratorDraftSubmitRequest(BaseModel):
    source: str = "manual"
    customer_ref: str = ""


class ConfiguratorDraftSubmitContextSchema(BaseModel):
    locale: str
    currency: str
    source_locale: str
    source_currency: str
    brand_code: str


class ConfiguratorDraftSubmitData(BaseModel):
    draft_id: str
    job_public_id: str
    status: str
    source: str
    reused: bool
    locale: str
    currency: str
    subtotal: Decimal
    total: Decimal
    context: ConfiguratorDraftSubmitContextSchema
    human_report: HumanQuoteReportSchema
    external_report: ExternalQuoteReportSchema


class ConfiguratorDraftSubmitEnvelope(BaseModel):
    status: Literal["ok"]
    data: ConfiguratorDraftSubmitData
    meta: ApiMeta    

class ConfiguratorDraftSubmitRequest(BaseModel):
    source: str = "manual"
    customer_ref: str = ""


class ConfiguratorDraftSubmitContextSchema(BaseModel):
    locale: str
    currency: str
    source_locale: str
    source_currency: str
    brand_code: str


class ConfiguratorDraftSubmitData(BaseModel):
    draft_id: str
    job_public_id: str
    status: str
    source: str
    reused: bool
    locale: str
    currency: str
    subtotal: Decimal
    total: Decimal
    context: ConfiguratorDraftSubmitContextSchema
    human_report: HumanQuoteReportSchema
    external_report: ExternalQuoteReportSchema


class ConfiguratorDraftSubmitEnvelope(BaseModel):
    status: Literal["ok"]
    data: ConfiguratorDraftSubmitData
    meta: ApiMeta


class ConfiguratorClientSchema(BaseModel):
    channel: str = "web"
    device: str = "unknown"
    app_version: str | None = None
    platform: str | None = None


class ConfiguratorDraftCreateRequest(BaseModel):
    brand_code: str = ""
    locale: str | None = None
    currency: str | None = None
    client: ConfiguratorClientSchema = Field(default_factory=ConfiguratorClientSchema)
    state: dict[str, Any] = Field(default_factory=dict)


class ConfiguratorDraftPatchRequest(BaseModel):
    product_template_code: str | None = None
    material_code: str | None = None
    quantity: int | None = None
    selected_operation_codes: list[str] | None = None
    state: dict[str, Any] | None = None


class ConfiguratorDraftData(BaseModel):
    draft_id: str
    status: str
    step: str
    brand_code: str
    product_template_code: str | None
    material_code: str | None
    quantity: int | None
    selected_operation_codes: list[str]
    locale: str
    currency: str
    client: dict[str, Any]
    state: dict[str, Any]
    created_at: str
    updated_at: str


class ConfiguratorDraftEnvelope(BaseModel):
    status: Literal["ok"]
    data: ConfiguratorDraftData
    meta: ApiMeta

class MaterialConsumptionEstimateEnvelope(BaseModel):
    status: Literal["ok"]
    data: MaterialConsumptionEstimateSchema
    meta: ApiMeta


def _to_envelope(result: Any) -> ConfiguratorDraftEnvelope:
    return ConfiguratorDraftEnvelope(
        status="ok",
        data=ConfiguratorDraftData(
            draft_id=result.draft_id,
            status=result.status,
            step=result.step,
            brand_code=result.brand_code,
            product_template_code=result.product_template_code,
            material_code=result.material_code,
            quantity=result.quantity,
            selected_operation_codes=result.selected_operation_codes,
            locale=result.locale,
            currency=result.currency,
            client=result.client,
            state=result.state,
            created_at=result.created_at,
            updated_at=result.updated_at,
        ),
        meta=build_api_meta(),
    )


@router.post("", response_model=ConfiguratorDraftEnvelope, summary="Create configurator draft")
def create_draft(
    payload: ConfiguratorDraftCreateRequest = Body(...),
    context: ResolvedRequestContext = Depends(get_request_context),
):
    try:
        result = create_configurator_draft(
            brand_code=payload.brand_code,
            locale=payload.locale,
            currency=payload.currency,
            request_context_locale=context.locale,
            request_context_currency=context.currency,
            client_meta=payload.client.model_dump(mode="python"),
            state=payload.state,
        )
    except ConfiguratorDraftBrandError as exc:
        return build_api_error_response(
            status_code=400,
            code="brand_not_found",
            message="Brand not found.",
            detail=str(exc),
            retryable=False,
        )
    except ConfiguratorDraftValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="invalid_draft_payload",
            message="Draft payload is invalid.",
            detail=str(exc),
            retryable=False,
        )

    return _to_envelope(result)

@router.get(
    "/{draft_id}",
    response_model=ConfiguratorDraftEnvelope,
    summary="Get configurator draft",
)
def get_draft(draft_id: str):
    try:
        result = get_configurator_draft(draft_id=draft_id)
    except ConfiguratorDraftValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="invalid_draft_id",
            message="Draft id is invalid.",
            detail=str(exc),
            retryable=False,
        )
    except ConfiguratorDraftNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="draft_not_found",
            message="Draft not found.",
            detail=str(exc),
            retryable=False,
        )

    return _to_envelope(result)


@router.get(
    "/{draft_id}/context",
    response_model=ConfiguratorDraftContextEnvelope,
    summary="Get configurator draft context",
)
def get_draft_context(draft_id: str):
    try:
        result = build_configurator_draft_context(draft_id=draft_id)
    except ConfiguratorContextValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="invalid_draft_context",
            message="Draft context is invalid.",
            detail=str(exc),
            retryable=False,
        )
    except ConfiguratorContextNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="draft_not_found",
            message="Draft not found.",
            detail=str(exc),
            retryable=False,
        )

    return ConfiguratorDraftContextEnvelope(
        status="ok",
        data=ConfiguratorDraftContextData(
            draft_id=result.draft_id,
            step=result.step,
            brand_code=result.brand_code,
            locale=result.locale,
            currency=result.currency,
            product_template_code=result.product_template_code,
            material_code=result.material_code,
            quantity=result.quantity,
            selected_operation_codes=result.selected_operation_codes,
            available_operation_codes=result.available_operation_codes,
            default_route_codes=result.default_route_codes,
            material_options=[
                ConfiguratorMaterialOptionSchema(
                    code=item.code,
                    name=item.name,
                    category_code=item.category_code,
                    category_name=item.category_name,
                    form_factor=item.form_factor,
                    density_gsm=item.density_gsm,
                    is_printable=item.is_printable,
                )
                for item in result.material_options
            ],
            missing_fields=result.missing_fields,
            can_select_material=result.can_select_material,
            can_quote=result.can_quote,
        ),
        meta=build_api_meta(),
    )


@router.get(
    "/{draft_id}/quote-preview",
    response_model=ConfiguratorDraftQuotePreviewEnvelope,
    summary="Get configurator draft quote preview",
)
def get_draft_quote_preview(draft_id: str):
    try:
        result = build_configurator_draft_quote_preview(draft_id=draft_id)
    except ConfiguratorContextValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="draft_not_ready_for_quote",
            message="Draft is not ready for quote preview.",
            detail=str(exc),
            retryable=False,
        )
    except ConfiguratorContextNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="draft_not_found",
            message="Draft not found.",
            detail=str(exc),
            retryable=False,
        )

    return ConfiguratorDraftQuotePreviewEnvelope(
        status="ok",
        data=ConfiguratorDraftQuotePreviewData(
            draft_id=result.draft_id,
            step=result.step,
            locale=result.locale,
            currency=result.currency,
            product_template_code=result.product_template_code,
            material_code=result.material_code,
            quantity=result.quantity,
            selected_operation_codes=result.selected_operation_codes,
            route=[
                ConfiguratorDraftQuoteRouteStepSchema(
                    operation_code=item.operation_code,
                    operation_name=item.operation_name,
                    operation_group=item.operation_group,
                    handler_code=item.handler_code,
                    sequence_order=item.sequence_order,
                    source=item.source,
                )
                for item in result.route
            ],
            lines=[
                ConfiguratorDraftQuoteLineSchema(
                    code=item.code,
                    name=item.name,
                    category=item.category,
                    quantity=item.quantity,
                    unit=item.unit,
                    unit_price=item.unit_price,
                    total=item.total,
                    meta=item.meta,
                )
                for item in result.lines
            ],
            subtotal=result.subtotal,
            total=result.total,
        ),
        meta=build_api_meta(),
    )

@router.get(
    "/{draft_id}/material-consumption-estimate",
    response_model=MaterialConsumptionEstimateEnvelope,
    summary="Get configurator draft material consumption estimate",
)
def get_draft_material_consumption_estimate(draft_id: str):
    try:
        result = build_draft_material_consumption_estimate(draft_id=draft_id)
    except MaterialConsumptionProjectionValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="draft_not_ready_for_material_consumption_estimate",
            message="Draft is not ready for material consumption estimate.",
            detail=str(exc),
            retryable=False,
        )
    except MaterialConsumptionProjectionNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="draft_not_found",
            message="Draft not found.",
            detail=str(exc),
            retryable=False,
        )

    return MaterialConsumptionEstimateEnvelope(
        status="ok",
        data=MaterialConsumptionEstimateSchema.model_validate(
            _material_consumption_estimate_to_dict(result)
        ),
        meta=build_api_meta(),
    )

@router.post(
    "/{draft_id}/submit",
    response_model=ConfiguratorDraftSubmitEnvelope,
    summary="Submit configurator draft",
)
def submit_draft(
    draft_id: str,
    payload: ConfiguratorDraftSubmitRequest = Body(default_factory=ConfiguratorDraftSubmitRequest),
    context: ResolvedRequestContext = Depends(get_request_context),
):
    try:
        result = submit_configurator_draft(
            draft_id=draft_id,
            source=payload.source,
            customer_ref=payload.customer_ref,
            request_context_locale=context.locale,
            request_context_currency=context.currency,
        )
    except ConfiguratorSubmitValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="draft_not_ready_for_submit",
            message="Draft is not ready for submit.",
            detail=str(exc),
            retryable=False,
        )
    except ConfiguratorSubmitNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="draft_not_found",
            message="Draft not found.",
            detail=str(exc),
            retryable=False,
        )

    return ConfiguratorDraftSubmitEnvelope(
        status="ok",
        data=ConfiguratorDraftSubmitData(
            draft_id=result.draft_id,
            job_public_id=result.job_public_id,
            status=result.status,
            source=result.source,
            reused=result.reused,
            locale=result.locale,
            currency=result.currency,
            subtotal=result.subtotal,
            total=result.total,
            context=ConfiguratorDraftSubmitContextSchema(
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

@router.patch(
    "/{draft_id}",
    response_model=ConfiguratorDraftEnvelope,
    summary="Update configurator draft",
)
def patch_draft(
    draft_id: str,
    payload: ConfiguratorDraftPatchRequest = Body(...),
):
    try:
        result = update_configurator_draft(
            draft_id=draft_id,
            product_template_code=payload.product_template_code,
            material_code=payload.material_code,
            quantity=payload.quantity,
            selected_operation_codes=payload.selected_operation_codes,
            state=payload.state,
        )
    except ConfiguratorDraftValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="invalid_draft_payload",
            message="Draft payload is invalid.",
            detail=str(exc),
            retryable=False,
        )
    except ConfiguratorDraftNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="draft_not_found",
            message="Draft not found.",
            detail=str(exc),
            retryable=False,
        )

    return _to_envelope(result)

def _material_consumption_estimate_to_dict(result) -> dict:
    payload = asdict(result)
    payload["waste_percent"] = str(result.waste_percent)
    return payload

```

## `apps/api/backend/calculator_engine/app/routers/intake.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `a0be3fdb60c347f6ec75219f9a3088f4abe2ffcccfb7bd6d0cc98ffb00e8f13c`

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

## `apps/api/backend/calculator_engine/app/schemas/material_consumption.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `b6deef1e235b697ea30516157a9746affb9430a8bc0ea287d4010119e15e3827`

```python
from __future__ import annotations

from decimal import Decimal
from typing import Literal

from pydantic import BaseModel


class MaterialConsumptionEstimateSchema(BaseModel):
    estimate_id: str
    context_type: Literal["draft", "quote", "calculation_job", "standalone"]
    source_ref: str
    quote_ref: str | None
    draft_ref: str | None
    calculation_job_ref: str | None
    material_ref: str
    material_name_snapshot: str
    requested_quantity: int
    actual_material_quantity: int
    waste_quantity: int
    waste_percent: Decimal
    unit: str
    calculation_basis: str
    confidence_level: str
    warnings: list[str]
    metadata: dict
    created_at: str
```

## `apps/api/backend/calculator_engine/app/services/configurator_submit.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `b8eb55e721efb8693ff4b3d0b44a33539271a4cd5468e13b894ab4b35ae356ea`

```python
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.services.configurator_context import (
    build_configurator_draft_quote_preview,
)
from calculator_engine.app.services.configurator_flow import (
    resolve_configurator_draft_flow_state,
)
from calculator_engine.app.services.intake_application import (
    IntakeApplicationBrandError,
    IntakeApplicationIdempotencyConflictError,
    IntakeApplicationNormalizationError,
    IntakeApplicationProcessingError,
    process_quote_intake,
)


class ConfiguratorSubmitError(ValueError):
    """Base configurator submit error."""


class ConfiguratorSubmitNotFoundError(ConfiguratorSubmitError):
    """Raised when draft does not exist."""


class ConfiguratorSubmitValidationError(ConfiguratorSubmitError):
    """Raised when draft is not ready for submit."""


@dataclass(frozen=True, slots=True)
class ConfiguratorSubmitContext:
    locale: str
    currency: str
    source_locale: str
    source_currency: str
    brand_code: str


@dataclass(frozen=True, slots=True)
class ConfiguratorDraftSubmitResult:
    draft_id: str
    job_public_id: str
    status: str
    source: str
    reused: bool
    locale: str
    currency: str
    subtotal: Decimal
    total: Decimal
    context: ConfiguratorSubmitContext
    human_report: dict
    external_report: dict


def _as_decimal(value) -> Decimal:
    return Decimal(str(value))


def _preview_route_codes(preview) -> list[str]:
    return [step.operation_code for step in preview.route]


def _human_report_route_codes(report: dict) -> list[str]:
    return [str(item.get("operation_code", "")) for item in list(report.get("route") or [])]


def _external_report_route_codes(report: dict) -> list[str]:
    return [str(item) for item in list(report.get("route_codes") or [])]


def _validate_submit_matches_preview(*, preview, result) -> None:
    human_report = dict(result.human_report or {})
    external_report = dict(result.external_report or {})

    if str(preview.currency) != str(result.currency):
        raise ConfiguratorSubmitValidationError(
            "Submit result currency does not match quote preview."
        )

    if _as_decimal(preview.subtotal) != _as_decimal(result.subtotal):
        raise ConfiguratorSubmitValidationError(
            "Submit subtotal does not match quote preview."
        )

    if _as_decimal(preview.total) != _as_decimal(result.total):
        raise ConfiguratorSubmitValidationError(
            "Submit total does not match quote preview."
        )

    if str(preview.material_code) != str(human_report.get("material_code", "")):
        raise ConfiguratorSubmitValidationError(
            "Human report material_code does not match quote preview."
        )

    if str(preview.material_code) != str(external_report.get("material_code", "")):
        raise ConfiguratorSubmitValidationError(
            "External report material_code does not match quote preview."
        )

    if int(preview.quantity) != int(human_report.get("quantity", 0)):
        raise ConfiguratorSubmitValidationError(
            "Human report quantity does not match quote preview."
        )

    if int(preview.quantity) != int(external_report.get("quantity", 0)):
        raise ConfiguratorSubmitValidationError(
            "External report quantity does not match quote preview."
        )

    preview_route_codes = _preview_route_codes(preview)
    human_route_codes = _human_report_route_codes(human_report)
    external_route_codes = _external_report_route_codes(external_report)

    if preview_route_codes != human_route_codes:
        raise ConfiguratorSubmitValidationError(
            "Human report route does not match quote preview."
        )

    if preview_route_codes != external_route_codes:
        raise ConfiguratorSubmitValidationError(
            "External report route does not match quote preview."
        )

    preview_selected_ops = list(preview.selected_operation_codes or [])
    human_selected_ops = list(human_report.get("selected_operation_codes") or [])
    external_selected_ops = list(external_report.get("selected_operation_codes") or [])

    if preview_selected_ops != human_selected_ops:
        raise ConfiguratorSubmitValidationError(
            "Human report selected operations do not match quote preview."
        )

    if preview_selected_ops != external_selected_ops:
        raise ConfiguratorSubmitValidationError(
            "External report selected operations do not match quote preview."
        )


def submit_configurator_draft(
    *,
    draft_id: str,
    source: str,
    customer_ref: str,
    request_context_locale: str,
    request_context_currency: str,
) -> ConfiguratorDraftSubmitResult:
    setup_django()

    from django.utils import timezone
    from catalog.models import ConfiguratorDraft

    try:
        draft = ConfiguratorDraft.objects.get(public_id=draft_id)
    except ConfiguratorDraft.DoesNotExist as exc:
        raise ConfiguratorSubmitNotFoundError(
            f"ConfiguratorDraft not found: {draft_id}"
        ) from exc

    template_code = draft.product_template_code or ""
    material_code = draft.material_code or ""
    quantity = draft.quantity

    flow = resolve_configurator_draft_flow_state(
        current_status=draft.status,
        product_template_code=template_code,
        material_code=material_code,
        quantity=quantity,
    )

    if not flow.can_submit:
        raise ConfiguratorSubmitValidationError(
            f"Draft is not ready for submit. Missing fields: {', '.join(flow.missing_fields)}"
        )

    preview = build_configurator_draft_quote_preview(draft_id=draft_id)

    raw_payload = {
        "source": source,
        "brand_code": draft.brand_code,
        "customer_ref": customer_ref,
        "product_template_code": template_code,
        "material_code": material_code,
        "quantity": quantity,
        "selected_operation_codes": list(draft.selected_operation_codes_json or []),
        "locale": draft.locale or request_context_locale,
        "currency": draft.currency or request_context_currency,
        "input_payload_json": {
            "_submit_origin": "configurator_draft",
            "_draft_id": str(draft.public_id),
        },
    }

    try:
        result = process_quote_intake(
            raw_payload=raw_payload,
            request_context_locale=request_context_locale,
            request_context_currency=request_context_currency,
        )
    except (
        IntakeApplicationNormalizationError,
        IntakeApplicationProcessingError,
        IntakeApplicationBrandError,
        IntakeApplicationIdempotencyConflictError,
    ) as exc:
        raise ConfiguratorSubmitValidationError(str(exc)) from exc

    _validate_submit_matches_preview(preview=preview, result=result)

    state = dict(draft.state_json or {})
    state["last_submitted_job_public_id"] = result.job_public_id
    state["last_submitted_at"] = timezone.now().isoformat()
    state["last_preview_total"] = str(preview.total)
    state["last_preview_currency"] = str(preview.currency)
    state["last_preview_route_codes"] = _preview_route_codes(preview)

    draft.status = "submitted"
    draft.state_json = state
    draft.save(update_fields=["status", "state_json", "updated_at"])

    return ConfiguratorDraftSubmitResult(
        draft_id=str(draft.public_id),
        job_public_id=result.job_public_id,
        status=result.status,
        source=result.source,
        reused=result.reused,
        locale=result.locale,
        currency=result.currency,
        subtotal=result.subtotal,
        total=result.total,
        context=ConfiguratorSubmitContext(
            locale=result.context.locale,
            currency=result.context.currency,
            source_locale=result.context.source_locale,
            source_currency=result.context.source_currency,
            brand_code=result.context.brand_code,
        ),
        human_report=result.human_report,
        external_report=result.external_report,
    )
```

## `apps/api/backend/calculator_engine/app/services/intake_application.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `2fa98208e31105e8b3deb8bcd948a906ac04063c1914a18addc814832f609a18`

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

## `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `cba65eb2eade3dba3b529f3b2a36a3ec86f712274b5306aac26628c95d835729`

```python
from __future__ import annotations

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.services.configurator_flow import (
    resolve_configurator_draft_flow_state,
)


class MaterialConsumptionProjectionError(ValueError):
    """Base material consumption projection error."""


class MaterialConsumptionProjectionNotFoundError(MaterialConsumptionProjectionError):
    """Raised when source object is not found."""


class MaterialConsumptionProjectionValidationError(MaterialConsumptionProjectionError):
    """Raised when estimate cannot be built."""


def _extract_material_line(lines: list) -> object:
    for line in lines:
        if str(line.code).startswith("material:"):
            return line
    raise MaterialConsumptionProjectionValidationError("Material line not found.")


def build_draft_material_consumption_estimate(*, draft_id: str):
    setup_django()

    from catalog.models import ConfiguratorDraft, Material, ProductTemplate
    from catalog.services import (
        assert_projection_usage,
        build_material_consumption_estimate,
        build_price_quote,
    )

    try:
        draft = ConfiguratorDraft.objects.get(public_id=draft_id)
    except ConfiguratorDraft.DoesNotExist as exc:
        raise MaterialConsumptionProjectionNotFoundError(
            f"ConfiguratorDraft not found: {draft_id}"
        ) from exc

    flow = resolve_configurator_draft_flow_state(
        current_status=draft.status,
        product_template_code=draft.product_template_code,
        material_code=draft.material_code,
        quantity=draft.quantity,
    )

    if not flow.can_estimate_material_consumption:
        raise MaterialConsumptionProjectionValidationError(
            "Draft is not ready for material consumption estimate."
        )

    template = ProductTemplate.objects.filter(
        code=draft.product_template_code,
        active=True,
    ).first()
    if template is None:
        raise MaterialConsumptionProjectionValidationError(
            f"ProductTemplate not found: {draft.product_template_code}"
        )

    material = Material.objects.filter(
        code=draft.material_code,
        active=True,
    ).first()
    if material is None:
        raise MaterialConsumptionProjectionValidationError(
            f"Material not found: {draft.material_code}"
        )

    assert_projection_usage(
        entity_type="product_template",
        code=template.code,
        source_system=template.source_system,
        intended_usage="calculation_input",
    )
    assert_projection_usage(
        entity_type="material",
        code=material.code,
        source_system=material.source_system,
        intended_usage="calculation_input",
    )

    quote = build_price_quote(
        template,
        material,
        quantity=draft.quantity,
        selected_operation_codes=list(draft.selected_operation_codes_json or []),
        locale=draft.locale,
    )
    material_line = _extract_material_line(list(quote.lines))

    requested_quantity = int(
        material_line.meta.get("requested_quantity", draft.quantity)
    )

    return build_material_consumption_estimate(
        context_type="draft",
        source_ref=str(draft.public_id),
        draft_ref=str(draft.public_id),
        material_ref=material.code,
        material_name_snapshot=material_line.name,
        requested_quantity=requested_quantity,
        actual_material_quantity=material_line.quantity,
        unit=material_line.unit,
        calculation_basis="quote_material_line",
        warnings=[],
        metadata=dict(material_line.meta or {}),
    )


def build_calculation_job_material_consumption_estimate(*, job_public_id: str):
    setup_django()

    from catalog.models import CalculationJob
    from catalog.services import (
        assert_projection_usage,
        build_material_consumption_estimate,
    )

    job = CalculationJob.objects.filter(public_id=job_public_id).first()
    if job is None:
        raise MaterialConsumptionProjectionNotFoundError(
            f"CalculationJob not found: {job_public_id}"
        )

    report = dict(job.external_report_json or {})
    lines = list(report.get("lines") or [])

    material_line = None
    for line in lines:
        if str(line.get("code", "")).startswith("material:"):
            material_line = line
            break

    if material_line is None:
        raise MaterialConsumptionProjectionValidationError(
            "Material line not found in calculation job."
        )

    requested_quantity = int(
        material_line.get("meta", {}).get("requested_quantity", job.quantity)
    )
    material_ref = str(job.material_code)

    assert_projection_usage(
        entity_type="material",
        code=material_ref,
        source_system="library",
        intended_usage="calculation_input",
    )

    return build_material_consumption_estimate(
        context_type="calculation_job",
        source_ref=str(job.public_id),
        quote_ref=str(job.public_id),
        calculation_job_ref=str(job.public_id),
        material_ref=material_ref,
        material_name_snapshot=str(material_line["name"]),
        requested_quantity=requested_quantity,
        actual_material_quantity=int(material_line["quantity"]),
        unit=str(material_line["unit"]),
        calculation_basis="calculation_job_external_report",
        warnings=[],
        metadata=dict(material_line.get("meta") or {}),
    )
```

## `docs/architecture/configurator_submit_consistency.md`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `50481c310b5c1fccc865451be8b0cd350cbe5b5d9eecdf1dea737664d293cd63`

```markdown
# Configurator Submit Consistency

## Purpose

Configurator submit must remain consistent with calculator quote preview.

## Required consistency

For a ready draft, the following calculator outputs must match between preview and submit result:

- currency
- subtotal
- total
- material_code
- quantity
- selected_operation_codes
- route codes

## Saved report consistency

Saved calculation job report must remain consistent with submit result for:

- total
- human_report material/code/route
- external_report material/code/route

## Boundary

This consistency policy belongs to Calculator Engine only as calculation flow hardening.

It does not create:

- order lifecycle ownership
- CRM workflow ownership
- Gateway authority
- accounting truth
- warehouse truth
```

## `support/tests/unit/test_calculation_scenario_matrix.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `e365a6840c91c4ba6e85cf5521093f5006ef0396877f262afe80dd0b6eacf671`

```python
from __future__ import annotations

import json
from decimal import Decimal
from pathlib import Path

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)

FIXTURE_PATH = Path("support/fixtures/calculator/scenario_matrix_phase_a.json")


def _load_scenarios() -> list[dict]:
    return json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))


def _create_ready_draft(scenario: dict) -> tuple[str, dict, dict, dict]:
    created = client.post(
        "/configurator/drafts",
        json={"brand_code": scenario["brand_code"]},
    )
    assert created.status_code == 200
    draft_id = created.json()["data"]["draft_id"]

    patched = client.patch(
        f"/configurator/drafts/{draft_id}",
        json={
            "product_template_code": scenario["product_template_code"],
            "material_code": scenario["material_code"],
            "quantity": scenario["quantity"],
            "selected_operation_codes": scenario["selected_operation_codes"],
        },
    )
    assert patched.status_code == 200
    patched_data = patched.json()["data"]
    assert patched_data["status"] == "quote_ready"
    assert patched_data["step"] == "quote"

    preview = client.get(f"/configurator/drafts/{draft_id}/quote-preview")
    assert preview.status_code == 200
    preview_data = preview.json()["data"]

    estimate = client.get(
        f"/configurator/drafts/{draft_id}/material-consumption-estimate"
    )
    assert estimate.status_code == 200
    estimate_data = estimate.json()["data"]

    submitted = client.post(
        f"/configurator/drafts/{draft_id}/submit",
        json={},
    )
    assert submitted.status_code == 200
    submit_data = submitted.json()["data"]

    return draft_id, preview_data, estimate_data, submit_data


def test_scenario_matrix_fixture_is_valid_json() -> None:
    scenarios = _load_scenarios()
    assert isinstance(scenarios, list)
    assert scenarios


def test_calculation_scenario_matrix_phase_a() -> None:
    scenarios = _load_scenarios()
    results: dict[str, dict] = {}

    for scenario in scenarios:
        _, preview, estimate, submit = _create_ready_draft(scenario)

        route_codes = [step["operation_code"] for step in preview["route"]]

        assert preview["currency"] == scenario["expected_currency"]
        assert submit["currency"] == scenario["expected_currency"]

        assert route_codes == scenario["expected_route_codes"]
        assert estimate["material_ref"] == scenario["expected_material_ref"]
        assert submit["human_report"]["material_code"] == scenario["expected_material_ref"]
        assert submit["external_report"]["material_code"] == scenario["expected_material_ref"]

        if "expected_total" in scenario:
            assert preview["total"] == scenario["expected_total"]
            assert submit["total"] == scenario["expected_total"]

        if "expected_actual_material_quantity" in scenario:
            assert (
                estimate["actual_material_quantity"]
                == scenario["expected_actual_material_quantity"]
            )

        if "min_actual_material_quantity" in scenario:
            assert (
                estimate["actual_material_quantity"]
                >= scenario["min_actual_material_quantity"]
            )

        results[scenario["code"]] = {
            "preview_total": Decimal(str(preview["total"])),
            "submit_total": Decimal(str(submit["total"])),
            "route_codes": route_codes,
        }

    for scenario in scenarios:
        compare_to = scenario.get("compare_to")
        relation = scenario.get("relation")

        if not compare_to or not relation:
            continue

        current = results[scenario["code"]]
        baseline = results[compare_to]

        if relation == "higher_total":
            assert current["preview_total"] > baseline["preview_total"]
            assert current["submit_total"] > baseline["submit_total"]
        else:
            raise AssertionError(f"Unsupported relation: {relation}")
```

## `support/tests/unit/test_configurator_flow_consistency.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `66371e602d5d8d6b57ab058e34c6e936ae3426bd067f55a6b200e3d01eeca7bb`

```python
from __future__ import annotations

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)


def test_preview_material_estimate_and_submit_are_consistent() -> None:
    created = client.post(
        "/configurator/drafts",
        json={"brand_code": "printmaster_pl"},
    ).json()
    draft_id = created["data"]["draft_id"]

    patched = client.patch(
        f"/configurator/drafts/{draft_id}",
        json={
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "selected_operation_codes": ["foil"],
        },
    )
    assert patched.status_code == 200
    assert patched.json()["data"]["status"] == "quote_ready"

    preview = client.get(f"/configurator/drafts/{draft_id}/quote-preview")
    assert preview.status_code == 200
    preview_payload = preview.json()["data"]

    estimate = client.get(
        f"/configurator/drafts/{draft_id}/material-consumption-estimate"
    )
    assert estimate.status_code == 200
    estimate_payload = estimate.json()["data"]

    submit = client.post(
        f"/configurator/drafts/{draft_id}/submit",
        json={},
    )
    assert submit.status_code == 200
    submit_payload = submit.json()["data"]

    assert preview_payload["total"] == submit_payload["total"]
    assert preview_payload["currency"] == submit_payload["currency"]
    assert preview_payload["material_code"] == submit_payload["human_report"]["material_code"]
    assert estimate_payload["material_ref"] == submit_payload["human_report"]["material_code"]
    assert estimate_payload["actual_material_quantity"] == 105
```

## `support/tests/unit/test_configurator_submit_consistency.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `5f79600fc2a39e2cb315864ad9c768436280c853cc02c84a65ab84e5fccdc6e2`

```python
from __future__ import annotations

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)


def test_submit_matches_preview_and_saved_report() -> None:
    created = client.post(
        "/configurator/drafts",
        json={"brand_code": "printmaster_pl"},
    )
    assert created.status_code == 200
    draft_id = created.json()["data"]["draft_id"]

    patched = client.patch(
        f"/configurator/drafts/{draft_id}",
        json={
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "selected_operation_codes": ["foil"],
        },
    )
    assert patched.status_code == 200
    assert patched.json()["data"]["status"] == "quote_ready"

    preview = client.get(f"/configurator/drafts/{draft_id}/quote-preview")
    assert preview.status_code == 200
    preview_data = preview.json()["data"]

    submitted = client.post(
        f"/configurator/drafts/{draft_id}/submit",
        json={},
    )
    assert submitted.status_code == 200
    submit_data = submitted.json()["data"]

    job_public_id = submit_data["job_public_id"]

    report = client.get(f"/reports/jobs/{job_public_id}")
    assert report.status_code == 200
    report_data = report.json()["data"]

    assert preview_data["currency"] == submit_data["currency"]
    assert preview_data["subtotal"] == submit_data["subtotal"]
    assert preview_data["total"] == submit_data["total"]

    assert preview_data["material_code"] == submit_data["human_report"]["material_code"]
    assert preview_data["material_code"] == submit_data["external_report"]["material_code"]

    assert preview_data["quantity"] == submit_data["human_report"]["quantity"]
    assert preview_data["quantity"] == submit_data["external_report"]["quantity"]

    preview_route_codes = [step["operation_code"] for step in preview_data["route"]]
    human_route_codes = [
        step["operation_code"] for step in submit_data["human_report"]["route"]
    ]
    external_route_codes = list(submit_data["external_report"]["route_codes"])

    assert preview_route_codes == human_route_codes
    assert preview_route_codes == external_route_codes

    assert report_data["job"]["job_public_id"] == job_public_id
    assert report_data["job"]["total"] == submit_data["total"]
    assert report_data["human_report"]["material_code"] == preview_data["material_code"]
    assert report_data["external_report"]["material_code"] == preview_data["material_code"]


def test_submitted_draft_stores_preview_snapshot_state() -> None:
    created = client.post(
        "/configurator/drafts",
        json={"brand_code": "printmaster_pl"},
    )
    assert created.status_code == 200
    draft_id = created.json()["data"]["draft_id"]

    patched = client.patch(
        f"/configurator/drafts/{draft_id}",
        json={
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "selected_operation_codes": ["foil"],
        },
    )
    assert patched.status_code == 200

    submitted = client.post(
        f"/configurator/drafts/{draft_id}/submit",
        json={},
    )
    assert submitted.status_code == 200

    draft = client.get(f"/configurator/drafts/{draft_id}")
    assert draft.status_code == 200
    state = draft.json()["data"]["state"]

    assert state["last_submitted_job_public_id"]
    assert state["last_submitted_at"]
    assert state["last_preview_total"] == "1100.00"
    assert state["last_preview_currency"] == "EUR"
    assert state["last_preview_route_codes"] == [
        "guillotine_cut",
        "digital_print",
        "foil",
    ]
```

## `support/tests/unit/test_intake_quote_api.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `748e08add516aacec55d3ad1ca7d67e20d3341fc0bcf7e2d1c05d3fa1793fdda`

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

## `support/tests/unit/test_material_consumption.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `5047478655d2ee060611dd46c50049caac7cb62e482061d1ce7476835e680004`

```python
from __future__ import annotations

from decimal import Decimal

from calculator_engine.adapters.django_bootstrap import setup_django

setup_django()

from catalog.services import build_material_consumption_estimate
from calculator_engine.app.services.material_consumption_projection import (
    build_calculation_job_material_consumption_estimate,
    build_draft_material_consumption_estimate,
)

from calculator_engine.app.services.configurator_drafts import (
    create_configurator_draft,
    update_configurator_draft,
)

def test_build_material_consumption_estimate_standalone() -> None:
    estimate = build_material_consumption_estimate(
        context_type="standalone",
        source_ref="example:standalone",
        material_ref="tintoretto_neve_300",
        material_name_snapshot="Tintoretto Neve 300",
        requested_quantity=100,
        actual_material_quantity=105,
        unit="sheet",
        calculation_basis="example_fixture",
    )

    assert estimate.context_type == "standalone"
    assert estimate.requested_quantity == 100
    assert estimate.actual_material_quantity == 105
    assert estimate.waste_quantity == 5
    assert estimate.waste_percent == Decimal("5.00")
    assert estimate.unit == "sheet"


def test_draft_material_consumption_estimate() -> None:
    
    created = create_configurator_draft(
        brand_code="printmaster_pl",
        locale=None,
        currency=None,
        request_context_locale="en",
        request_context_currency="USD",
        client_meta={},
        state={},
    )

    update_configurator_draft(
        draft_id=created.draft_id,
        product_template_code="business_card_standard",
        material_code="tintoretto_neve_300",
        quantity=100,
        selected_operation_codes=["foil"],
        state={},
    )

    estimate = build_draft_material_consumption_estimate(draft_id=created.draft_id)

    assert estimate.context_type == "draft"
    assert estimate.draft_ref == created.draft_id
    assert estimate.material_ref == "tintoretto_neve_300"
    assert estimate.requested_quantity == 100
    assert estimate.actual_material_quantity == 105
    assert estimate.waste_quantity == 5
    assert estimate.waste_percent == Decimal("5.00")


def test_calculation_job_material_consumption_estimate() -> None:
    from catalog.models import Material, ProductTemplate
    from catalog.services import process_calculation_request
    from catalog.services.calculation_contracts import CalculationRequest

    material = Material.objects.get(code="tintoretto_neve_300")
    template = ProductTemplate.objects.get(code="business_card_standard")

    request = CalculationRequest(
        source="manual",
        brand_code="printmaster_pl",
        customer_ref="",
        external_order_id=None,
        external_customer_id=None,
        idempotency_key=None,
        product_template_code=template.code,
        material_code=material.code,
        quantity=100,
        selected_operation_codes=("foil",),
        locale="pl",
        currency="EUR",
        input_payload_json={},
    )

    job, result, reused = process_calculation_request(request)
    assert reused is False

    estimate = build_calculation_job_material_consumption_estimate(
        job_public_id=str(job.public_id)
    )

    assert estimate.context_type == "calculation_job"
    assert estimate.calculation_job_ref == str(job.public_id)
    assert estimate.requested_quantity == 100
    assert estimate.actual_material_quantity == 105
    assert estimate.waste_quantity == 5
    assert estimate.waste_percent == Decimal("5.00")


def test_material_consumption_estimate_is_not_reservation() -> None:
    estimate = build_material_consumption_estimate(
        context_type="standalone",
        source_ref="example:standalone",
        material_ref="tintoretto_neve_300",
        material_name_snapshot="Tintoretto Neve 300",
        requested_quantity=100,
        actual_material_quantity=105,
        unit="sheet",
        calculation_basis="example_fixture",
    )

    assert estimate.context_type in {"draft", "quote", "calculation_job", "standalone"}
    assert "reservation" not in estimate.calculation_basis.lower()
```

## `support/tests/unit/test_projection_boundaries.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `605430f1aff76672a733960571835ecb70ba8437036eb93ddee4dca506be0153`

```python
from __future__ import annotations

from calculator_engine.adapters.django_bootstrap import setup_django

setup_django()

from catalog.services import (
    ProjectionBoundaryError,
    assert_projection_usage,
    build_projection_boundary_descriptor,
)


def test_library_material_is_projection_only() -> None:
    descriptor = build_projection_boundary_descriptor(
        entity_type="material",
        code="tintoretto_neve_300",
        source_system="library",
    )

    assert descriptor.is_projection is True
    assert descriptor.is_canonical is False
    assert descriptor.projection_kind == "library_import_projection"


def test_library_material_allows_calculation_input_usage() -> None:
    descriptor = assert_projection_usage(
        entity_type="material",
        code="tintoretto_neve_300",
        source_system="library",
        intended_usage="calculation_input",
    )

    assert descriptor.is_projection is True
    assert descriptor.is_canonical is False


def test_library_material_rejects_canonical_truth_usage() -> None:
    try:
        assert_projection_usage(
            entity_type="material",
            code="tintoretto_neve_300",
            source_system="library",
            intended_usage="canonical_truth",
        )
    except ProjectionBoundaryError as exc:
        assert "non-canonical" in str(exc)
        assert "canonical_truth" in str(exc)
    else:
        raise AssertionError("Expected ProjectionBoundaryError")


def test_ui_brand_rejects_global_registry_usage() -> None:
    try:
        assert_projection_usage(
            entity_type="ui_brand",
            code="printmaster_pl",
            source_system="library",
            intended_usage="global_registry",
        )
    except ProjectionBoundaryError as exc:
        assert "global_registry" in str(exc)
    else:
        raise AssertionError("Expected ProjectionBoundaryError")


def test_local_product_template_is_still_non_canonical_projection() -> None:
    descriptor = build_projection_boundary_descriptor(
        entity_type="product_template",
        code="business_card_standard",
        source_system="local",
    )

    assert descriptor.is_projection is True
    assert descriptor.is_canonical is False
    assert descriptor.projection_kind == "local_projection"
```
