# Calculator Engine L0 — P05 Semantic Packet v0.1

## Packet identity

- Packet: `P05 material_consumption_imposition_and_production_projection`
- Block 2 purpose: trace material-consumption estimation, imposition and production projection semantics without assigning warehouse/prepress truth to Calculator.
- Branch: `main`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Upstream: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Canonical mutation performed: `false`
- Primary files: **16**
- Supporting dependency files: **25**
- Focused test files: **2**

## Semantic review questions

1. What is the exact Calculator-owned meaning of material-consumption estimate versus warehouse stock truth?
2. What is the exact Calculator-owned meaning of imposition result versus prepress production truth?
3. Which inputs are projections/snapshots and which outputs are calculation-derived estimates?
4. Does any P05 path claim canonical warehouse, production, prepress, or inventory authority?
5. How does availability.py relate to material availability semantics, and is it authoritative or advisory?
6. What lifecycle/status semantics exist for ImpositionJob and are model/runtime states aligned?
7. What does the imposition provider mock prove, and is any live provider execution present?
8. How are ProductTemplate and Material projection boundaries enforced before material-consumption calculation?
9. How does P05 consume P04 catalog projections without becoming canonical catalog owner?
10. How does P05 hand evidence toward P06 output/report packaging?
11. Do fixture shapes match current schemas/services or preserve stale generations?
12. Are there duplicate/shadowed functions, stale imports, placeholder production semantics, or unreachable branches?
13. What error/failure/partial semantics are proven for imposition and consumption calculation?
14. What exactly is deterministic versus mock/demo/sandbox behavior?
15. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW after semantic reconciliation?

## Focused test collection

```text
support/tests/unit/test_imposition_service.py::test_build_imposition_job_for_business_card
support/tests/unit/test_imposition_service.py::test_build_imposition_job_rejects_unknown_template
support/tests/unit/test_material_consumption.py::test_build_material_consumption_estimate_standalone
support/tests/unit/test_material_consumption.py::test_draft_material_consumption_estimate
support/tests/unit/test_material_consumption.py::test_calculation_job_material_consumption_estimate
support/tests/unit/test_material_consumption.py::test_material_consumption_estimate_is_not_reservation

6 tests collected in 0.71s
```

## Supporting-symbol discovery

### `ImpositionJob`

- `apps/admin/catalog/migrations/0009_impositionjob_and_more.py`
- `apps/admin/catalog/models_catalog/__init__.py`
- `apps/admin/catalog/models_catalog/model_imposition_job.py`
- `apps/admin/catalog/services/imposition_service.py`
- `support/tests/unit/test_imposition_service.py`

### `ImpositionRequest`

- `apps/admin/catalog/services/imposition_contracts.py`
- `apps/admin/catalog/services/imposition_provider_mock.py`
- `apps/admin/catalog/services/imposition_service.py`

### `ImpositionResult`

- `apps/admin/catalog/services/imposition_contracts.py`
- `apps/admin/catalog/services/imposition_provider_mock.py`

### `MaterialConsumption`

- `apps/admin/catalog/services/material_consumption.py`
- `apps/admin/catalog/services/material_consumption_contracts.py`
- `apps/api/backend/calculator_engine/app/routers/configurator_drafts.py`
- `apps/api/backend/calculator_engine/app/routers/reports.py`
- `apps/api/backend/calculator_engine/app/schemas/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/schemas/material_consumption.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`

### `MaterialConsumptionEstimate`

- `apps/admin/catalog/services/material_consumption.py`
- `apps/admin/catalog/services/material_consumption_contracts.py`
- `apps/api/backend/calculator_engine/app/routers/configurator_drafts.py`
- `apps/api/backend/calculator_engine/app/routers/reports.py`
- `apps/api/backend/calculator_engine/app/schemas/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/schemas/material_consumption.py`

### `build_material_consumption`

- `apps/admin/catalog/services/__init__.py`
- `apps/admin/catalog/services/material_consumption.py`
- `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`
- `support/tests/unit/test_material_consumption.py`

### `build_material_consumption_projection`

- no tracked hit

### `build_product_configuration_preview`

- `apps/admin/catalog/services/__init__.py`
- `apps/admin/catalog/services/projection.py`
- `apps/api/backend/calculator_engine/app/routers/configuration_preview.py`
- `apps/api/backend/calculator_engine/app/services/configurator_context.py`

### `assert_projection_usage`

- `apps/admin/catalog/services/__init__.py`
- `apps/admin/catalog/services/projection_boundaries.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`
- `support/tests/unit/test_projection_boundaries.py`

### `ProductTemplate`

- `apps/admin/catalog/admin/admin_capabilities.py`
- `apps/admin/catalog/admin/admin_product_templates.py`
- `apps/admin/catalog/admin/admin_ui.py`
- `apps/admin/catalog/management/commands/seed_catalog_foundation.py`
- `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py`
- `apps/admin/catalog/management/commands/seed_ui_demo.py`
- `apps/admin/catalog/migrations/0001_initial.py`
- `apps/admin/catalog/migrations/0004_backfill_i18n_fields.py`
- `apps/admin/catalog/migrations/0005_uiskin_uibrand_uibrandproducttemplatevisibility.py`
- `apps/admin/catalog/models_catalog/model_product_template_operations.py`
- `apps/admin/catalog/models_catalog/model_product_templates.py`
- `apps/admin/catalog/models_catalog/model_ui_brand_product_template_visibility.py`
- `apps/admin/catalog/services/availability.py`
- `apps/admin/catalog/services/calculation_processor.py`
- `apps/admin/catalog/services/catalog_sync.py`
- `apps/admin/catalog/services/imposition_service.py`
- `apps/admin/catalog/services/library_client.py`
- `apps/admin/catalog/services/library_client_fake.py`
- `apps/admin/catalog/services/library_client_http.py`
- `apps/admin/catalog/services/pricing.py`
- `apps/admin/catalog/services/projection.py`
- `apps/admin/catalog/services/route_builder.py`
- `apps/api/backend/calculator_engine/app/api_errors.py`
- `apps/api/backend/calculator_engine/app/routers/configuration_preview.py`
- `apps/api/backend/calculator_engine/app/routers/quote_preview.py`
- `apps/api/backend/calculator_engine/app/services/configurator_context.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`
- `support/tests/unit/test_catalog_sync.py`
- `support/tests/unit/test_imposition_service.py`
- `support/tests/unit/test_material_consumption.py`

### `Material`

- `apps/admin/catalog/admin/admin_capabilities.py`
- `apps/admin/catalog/admin/admin_material_categories.py`
- `apps/admin/catalog/admin/admin_materials.py`
- `apps/admin/catalog/admin/admin_pricing.py`
- `apps/admin/catalog/management/commands/seed_catalog_foundation.py`
- `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py`
- `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py`
- `apps/admin/catalog/migrations/0001_initial.py`
- `apps/admin/catalog/migrations/0002_materialprice_operationprice.py`
- `apps/admin/catalog/migrations/0004_backfill_i18n_fields.py`
- `apps/admin/catalog/models_catalog/model_material_aliases.py`
- `apps/admin/catalog/models_catalog/model_material_categories.py`
- `apps/admin/catalog/models_catalog/model_material_operation_capabilities.py`
- `apps/admin/catalog/models_catalog/model_materials.py`
- `apps/admin/catalog/models_catalog/model_pricing.py`
- `apps/admin/catalog/services/__init__.py`
- `apps/admin/catalog/services/availability.py`
- `apps/admin/catalog/services/calculation_processor.py`
- `apps/admin/catalog/services/catalog_sync.py`
- `apps/admin/catalog/services/library_client.py`
- `apps/admin/catalog/services/library_client_fake.py`
- `apps/admin/catalog/services/library_client_http.py`
- `apps/admin/catalog/services/material_consumption.py`
- `apps/admin/catalog/services/material_consumption_contracts.py`
- `apps/admin/catalog/services/pricing.py`
- `apps/admin/catalog/services/projection.py`
- `apps/admin/catalog/services/route_builder.py`
- `apps/api/backend/calculator_engine/app/api_errors.py`
- `apps/api/backend/calculator_engine/app/routers/configuration_preview.py`
- `apps/api/backend/calculator_engine/app/routers/configurator_drafts.py`
- `apps/api/backend/calculator_engine/app/routers/quote_preview.py`
- `apps/api/backend/calculator_engine/app/routers/reports.py`
- `apps/api/backend/calculator_engine/app/schemas/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/schemas/material_consumption.py`
- `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/services/configurator_context.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`
- `support/tests/unit/test_catalog_sync.py`
- `support/tests/unit/test_material_consumption.py`

## Primary P05 files

## `apps/admin/catalog/migrations/0009_impositionjob_and_more.py`

- packet_role: `PRIMARY`
- sha256: `a88f552c740bb7b95f3aed33e14492b6d955645f2de0d43ece4248d812cca4c9`

```python
# Generated by Django 5.2.13 on 2026-05-19 15:33

import uuid
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0008_catalogsyncrun_material_external_id_and_more"),
    ]

    operations = [
        migrations.CreateModel(
            name="ImpositionJob",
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
                    "status",
                    models.CharField(
                        choices=[
                            ("pending", "Pending"),
                            ("completed", "Completed"),
                            ("failed", "Failed"),
                            ("manual_required", "Manual Required"),
                        ],
                        db_index=True,
                        default="pending",
                        max_length=32,
                    ),
                ),
                ("engine_code", models.CharField(blank=True, default="mock", max_length=64)),
                ("layout_mode", models.CharField(blank=True, default="none", max_length=32)),
                ("product_template_code", models.CharField(blank=True, default="", max_length=128)),
                ("material_code", models.CharField(blank=True, default="", max_length=128)),
                ("quantity", models.PositiveIntegerField(default=0)),
                ("request_json", models.JSONField(blank=True, default=dict)),
                ("result_json", models.JSONField(blank=True, default=dict)),
                ("input_file_path", models.TextField(blank=True, default="")),
                ("output_file_path", models.TextField(blank=True, default="")),
                ("message", models.TextField(blank=True, default="")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("finished_at", models.DateTimeField(blank=True, null=True)),
            ],
            options={
                "db_table": "imposition_jobs",
                "ordering": ("-created_at",),
            },
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="allowed_layout_modes_json",
            field=models.JSONField(blank=True, default=list),
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="layout_profile",
            field=models.CharField(
                choices=[
                    ("none", "None"),
                    ("n_up", "N-up"),
                    ("step_repeat", "Step & Repeat"),
                    ("manual", "Manual"),
                ],
                default="none",
                max_length=32,
            ),
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="requires_imposition",
            field=models.BooleanField(default=False),
        ),
    ]

```

## `apps/admin/catalog/models_catalog/model_imposition_job.py`

- packet_role: `PRIMARY`
- sha256: `467f4535d1245638218c65cc56436b8d0ece3ddad588cd1d2d8280a3ba3634cb`

```python
from __future__ import annotations

import uuid

from django.db import models


class ImpositionJob(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        COMPLETED = "completed", "Completed"
        FAILED = "failed", "Failed"
        MANUAL_REQUIRED = "manual_required", "Manual Required"

    public_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False, db_index=True)

    status = models.CharField(
        max_length=32,
        choices=Status.choices,
        default=Status.PENDING,
        db_index=True,
    )

    engine_code = models.CharField(max_length=64, blank=True, default="mock")
    layout_mode = models.CharField(max_length=32, blank=True, default="none")

    product_template_code = models.CharField(max_length=128, blank=True, default="")
    material_code = models.CharField(max_length=128, blank=True, default="")
    quantity = models.PositiveIntegerField(default=0)

    request_json = models.JSONField(default=dict, blank=True)
    result_json = models.JSONField(default=dict, blank=True)

    input_file_path = models.TextField(blank=True, default="")
    output_file_path = models.TextField(blank=True, default="")
    message = models.TextField(blank=True, default="")

    created_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "imposition_jobs"
        ordering = ("-created_at",)

    def __str__(self) -> str:
        return f"{self.public_id} ({self.status})"
```

## `apps/admin/catalog/services/availability.py`

- packet_role: `PRIMARY`
- sha256: `c156306fe511dacde1bfb9e9c44ea4ab062a688bc218ee1e128a4f19d5d2b1b6`

```python
from __future__ import annotations

from dataclasses import dataclass

from catalog.models import (
    Material,
    MaterialOperationCapability,
    OperationType,
    ProductTemplate,
    ProductTemplateOperation,
)


@dataclass(frozen=True, slots=True)
class AvailableOperation:
    operation_type: OperationType
    is_required: bool
    is_optional: bool
    default_enabled: bool
    sequence_order: int
    material_priority: int
    material_constraints: dict
    template_constraints: dict


def is_material_allowed_for_template(
    product_template: ProductTemplate,
    material: Material,
) -> bool:
    """Check whether material category is allowed by template."""

    allowed_categories = product_template.allowed_material_categories_json or []
    if not allowed_categories:
        return True

    if material.category_id is None:
        return False

    return material.category.code in allowed_categories


def get_available_operations(
    product_template: ProductTemplate,
    material: Material,
) -> list[AvailableOperation]:
    """Return operations allowed both by template and by material."""

    if not product_template.active or not material.active:
        return []

    if not is_material_allowed_for_template(product_template, material):
        return []

    material_capabilities = (
        MaterialOperationCapability.objects.select_related("operation_type")
        .filter(
            material=material,
            active=True,
            is_allowed=True,
            operation_type__active=True,
        )
        .order_by("priority", "operation_type__sort_order", "operation_type__name_uk")
    )

    template_operations = (
        ProductTemplateOperation.objects.select_related("operation_type")
        .filter(
            product_template=product_template,
            active=True,
            operation_type__active=True,
        )
        .order_by("sequence_order", "operation_type__sort_order", "operation_type__name_uk")
    )

    material_by_operation_id = {
        cap.operation_type_id: cap
        for cap in material_capabilities
    }

    result: list[AvailableOperation] = []
    for template_op in template_operations:
        material_cap = material_by_operation_id.get(template_op.operation_type_id)
        if material_cap is None:
            continue

        result.append(
            AvailableOperation(
                operation_type=template_op.operation_type,
                is_required=template_op.is_required,
                is_optional=template_op.is_optional,
                default_enabled=template_op.default_enabled,
                sequence_order=template_op.sequence_order,
                material_priority=material_cap.priority,
                material_constraints=material_cap.constraints_json or {},
                template_constraints=template_op.constraints_json or {},
            )
        )

    return result
```

## `apps/admin/catalog/services/imposition_contracts.py`

- packet_role: `PRIMARY`
- sha256: `4f9277057943c6182302801f0c950b544359467b1a34bc82d27ddb17d1ab51ab`

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Protocol


@dataclass(frozen=True, slots=True)
class ImpositionRequest:
    product_template_code: str
    material_code: str
    quantity: int
    layout_mode: str
    finished_width_mm: float | None = None
    finished_height_mm: float | None = None
    bleed_mm: float | None = None
    input_file_path: str | None = None


@dataclass(frozen=True, slots=True)
class ImpositionResult:
    status: Literal["completed", "failed", "manual_required"]
    engine_code: str
    layout_mode: str
    imposed_sheet_count: int | None
    items_per_sheet: int | None
    waste_percent: float | None
    output_file_path: str | None
    message: str = ""


class ImpositionProvider(Protocol):
    def build_layout(self, request: ImpositionRequest) -> ImpositionResult:
        ...
```

## `apps/admin/catalog/services/imposition_provider_mock.py`

- packet_role: `PRIMARY`
- sha256: `b99d00f9a544add4c79cc44fbf7ca53a6eea979e0b577870ebdfb45875ca4865`

```python
from __future__ import annotations

from .imposition_contracts import ImpositionRequest, ImpositionResult


class MockImpositionProvider:
    def build_layout(self, request: ImpositionRequest) -> ImpositionResult:
        if request.layout_mode == "manual":
            return ImpositionResult(
                status="manual_required",
                engine_code="mock",
                layout_mode=request.layout_mode,
                imposed_sheet_count=None,
                items_per_sheet=None,
                waste_percent=None,
                output_file_path=None,
                message="Manual imposition required.",
            )

        if request.layout_mode == "n_up":
            return ImpositionResult(
                status="completed",
                engine_code="mock",
                layout_mode="n_up",
                imposed_sheet_count=max(1, request.quantity // 8 + (1 if request.quantity % 8 else 0)),
                items_per_sheet=8,
                waste_percent=3.0,
                output_file_path="",
                message="Mock N-up layout prepared.",
            )

        if request.layout_mode == "step_repeat":
            return ImpositionResult(
                status="completed",
                engine_code="mock",
                layout_mode="step_repeat",
                imposed_sheet_count=max(1, request.quantity // 24 + (1 if request.quantity % 24 else 0)),
                items_per_sheet=24,
                waste_percent=2.5,
                output_file_path="",
                message="Mock Step&Repeat layout prepared.",
            )

        return ImpositionResult(
            status="completed",
            engine_code="mock",
            layout_mode="none",
            imposed_sheet_count=None,
            items_per_sheet=None,
            waste_percent=None,
            output_file_path="",
            message="No imposition required.",
        )
```

## `apps/admin/catalog/services/imposition_service.py`

- packet_role: `PRIMARY`
- sha256: `c0fd1e3ff16c1dc8ca8c37159efe927710903b1196a93c0516467b05dbca597a`

```python
from __future__ import annotations

from django.utils import timezone

from catalog.models import ImpositionJob, ProductTemplate
from .imposition_contracts import ImpositionRequest
from .imposition_provider_mock import MockImpositionProvider


class ImpositionServiceError(ValueError):
    """Raised when imposition request cannot be processed."""


def build_imposition_job(
    *,
    product_template_code: str,
    material_code: str,
    quantity: int,
    input_file_path: str | None = None,
) -> ImpositionJob:
    template = ProductTemplate.objects.filter(code=product_template_code, active=True).first()
    if template is None:
        raise ImpositionServiceError(f"ProductTemplate not found: {product_template_code}")

    layout_mode = template.layout_profile or "none"

    provider = MockImpositionProvider()
    request = ImpositionRequest(
        product_template_code=product_template_code,
        material_code=material_code,
        quantity=quantity,
        layout_mode=layout_mode,
        input_file_path=input_file_path,
    )
    result = provider.build_layout(request)

    job = ImpositionJob.objects.create(
        status=result.status,
        engine_code=result.engine_code,
        layout_mode=result.layout_mode,
        product_template_code=product_template_code,
        material_code=material_code,
        quantity=quantity,
        request_json={
            "product_template_code": product_template_code,
            "material_code": material_code,
            "quantity": quantity,
            "input_file_path": input_file_path or "",
        },
        result_json={
            "imposed_sheet_count": result.imposed_sheet_count,
            "items_per_sheet": result.items_per_sheet,
            "waste_percent": result.waste_percent,
            "output_file_path": result.output_file_path,
        },
        input_file_path=input_file_path or "",
        output_file_path=result.output_file_path or "",
        message=result.message,
        finished_at=timezone.now(),
    )
    return job
```

## `apps/admin/catalog/services/material_consumption.py`

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

## `apps/admin/catalog/services/projection.py`

- packet_role: `PRIMARY`
- sha256: `9d99f36aa3956abbec148d6a68fc4d3d1d01d974cb2f1f41602d6c681a5d270f`

```python
from __future__ import annotations

from dataclasses import dataclass

from catalog.models import Material, ProductTemplate

from .availability import get_available_operations
from .route_builder import build_route


@dataclass(frozen=True, slots=True)
class MaterialOption:
    code: str
    name: str
    category_code: str | None
    category_name: str | None
    form_factor: str
    density_gsm: int | None
    is_printable: bool


@dataclass(frozen=True, slots=True)
class ProductConfigurationPreview:
    product_template_code: str
    product_template_name: str
    material_options: list[MaterialOption]
    selected_material_code: str | None
    available_operation_codes: list[str]
    default_route_codes: list[str]


def get_material_options_for_template(
    product_template: ProductTemplate,
    *,
    only_printable: bool = True,
    locale: str = "uk",
) -> list[MaterialOption]:
    """Return materials allowed for the given product template."""

    qs = Material.objects.select_related("category").filter(active=True)

    if only_printable:
        qs = qs.filter(is_printable=True)

    allowed_categories = product_template.allowed_material_categories_json or []
    if allowed_categories:
        qs = qs.filter(category__code__in=allowed_categories)

    qs = qs.order_by("category__sort_order", "name_uk")

    result: list[MaterialOption] = []
    for material in qs:
        result.append(
            MaterialOption(
                code=material.code,
                name=material.get_name(locale),
                category_code=material.category.code if material.category else None,
                category_name=(
                    material.category.get_name(locale) if material.category else None
                ),
                form_factor=material.form_factor,
                density_gsm=material.density_gsm,
                is_printable=material.is_printable,
            )
        )

    return result


def build_product_configuration_preview(
    product_template: ProductTemplate,
    *,
    material: Material | None = None,
    locale: str = "uk",
) -> ProductConfigurationPreview:
    """Build a simple preview payload for UI/configuration layer."""

    material_options = get_material_options_for_template(
        product_template,
        locale=locale,
    )

    available_operation_codes: list[str] = []
    default_route_codes: list[str] = []
    selected_material_code: str | None = None

    if material is not None:
        selected_material_code = material.code

        available_operation_codes = [
            item.operation_type.code
            for item in get_available_operations(product_template, material)
        ]

        default_route_codes = [
            step.operation_code
            for step in build_route(product_template, material, locale=locale)
        ]

    return ProductConfigurationPreview(
        product_template_code=product_template.code,
        product_template_name=product_template.get_name(locale),
        material_options=material_options,
        selected_material_code=selected_material_code,
        available_operation_codes=available_operation_codes,
        default_route_codes=default_route_codes,
    )
```

## `apps/api/backend/calculator_engine/app/schemas/material_consumption.py`

- packet_role: `PRIMARY`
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

## `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`

- packet_role: `PRIMARY`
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

## `support/fixtures/calculator/material_consumption_estimate_draft_example.json`

- packet_role: `PRIMARY`
- sha256: `59205dd10c5f9193b0283ae5dbcfb1bf1252621cd5ec985ec633009d0a49fe86`

```json
{
  "estimate_id": "example-draft-estimate-001",
  "context_type": "draft",
  "source_ref": "example-draft-001",
  "quote_ref": null,
  "draft_ref": "example-draft-001",
  "calculation_job_ref": null,
  "material_ref": "tintoretto_neve_300",
  "material_name_snapshot": "Tintoretto Neve 300",
  "requested_quantity": 100,
  "actual_material_quantity": 105,
  "waste_quantity": 5,
  "waste_percent": "5.00",
  "unit": "sheet",
  "calculation_basis": "quote_material_line",
  "confidence_level": "high",
  "warnings": [],
  "metadata": {
    "requested_quantity": 100,
    "waste_percent": "5.00"
  },
  "created_at": "2026-05-29T00:00:00+00:00"
}
```

## `support/fixtures/calculator/material_consumption_estimate_job_example.json`

- packet_role: `PRIMARY`
- sha256: `2ce2ad7959b1187acb93afe4f4f883bbe2760fe4e9b6f2d1ae5ebdd5eb0768c8`

```json
{
  "estimate_id": "example-job-estimate-001",
  "context_type": "calculation_job",
  "source_ref": "example-job-001",
  "quote_ref": "example-job-001",
  "draft_ref": null,
  "calculation_job_ref": "example-job-001",
  "material_ref": "tintoretto_neve_300",
  "material_name_snapshot": "Tintoretto Neve 300",
  "requested_quantity": 100,
  "actual_material_quantity": 105,
  "waste_quantity": 5,
  "waste_percent": "5.00",
  "unit": "sheet",
  "calculation_basis": "calculation_job_external_report",
  "confidence_level": "high",
  "warnings": [],
  "metadata": {
    "requested_quantity": 100,
    "waste_percent": "5.00"
  },
  "created_at": "2026-05-29T00:00:00+00:00"
}
```

## `support/fixtures/calculator/material_consumption_estimate_standalone_example.json`

- packet_role: `PRIMARY`
- sha256: `03730ad9426414a198ed8336bfaafdccb35fd0926fb99cb9e8db033b26b7b7ab`

```json
{
  "estimate_id": "example-standalone-estimate-001",
  "context_type": "standalone",
  "source_ref": "example:standalone",
  "quote_ref": null,
  "draft_ref": null,
  "calculation_job_ref": null,
  "material_ref": "tintoretto_neve_300",
  "material_name_snapshot": "Tintoretto Neve 300",
  "requested_quantity": 100,
  "actual_material_quantity": 105,
  "waste_quantity": 5,
  "waste_percent": "5.00",
  "unit": "sheet",
  "calculation_basis": "example_fixture",
  "confidence_level": "high",
  "warnings": [],
  "metadata": {
    "note": "Standalone reusable calculator output example"
  },
  "created_at": "2026-05-29T00:00:00+00:00"
}
```

## `support/tests/unit/test_imposition_service.py`

- packet_role: `PRIMARY`
- sha256: `12a140473bde5e8d8b6a29c5ce6d7c5cde06f2c381394396e978e55b909a45b8`

```python
from __future__ import annotations

from calculator_engine.adapters.django_bootstrap import setup_django

setup_django()

from catalog.models import ImpositionJob
from catalog.services import build_imposition_job


def test_build_imposition_job_for_business_card() -> None:
    job = build_imposition_job(
        product_template_code="business_card_standard",
        material_code="tintoretto_neve_300",
        quantity=100,
    )

    assert job.status == "completed"
    assert job.layout_mode in {"step_repeat", "n_up", "none", "manual"}
    assert job.product_template_code == "business_card_standard"


def test_build_imposition_job_rejects_unknown_template() -> None:
    try:
        build_imposition_job(
            product_template_code="missing_template",
            material_code="tintoretto_neve_300",
            quantity=100,
        )
    except Exception as exc:
        assert "ProductTemplate not found" in str(exc)
    else:
        raise AssertionError("Expected ProductTemplate not found error")
```

## `support/tests/unit/test_material_consumption.py`

- packet_role: `PRIMARY`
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

# Supporting dependencies

Included only to resolve current P05 semantics and cross-packet boundaries. They are not automatically classified as primary P05 files.

## `apps/admin/catalog/admin/admin_material_categories.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `b3583cb5be5f872fe04e2bed2c88061b1a881257f192d2846c60894fe497d95d`

```python
from django.contrib import admin

from ..models import MaterialCategory


@admin.register(MaterialCategory)
class MaterialCategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "code", "name_uk", "form_factor", "active", "sort_order")
    list_filter = ("form_factor", "active")
    search_fields = ("code", "name_uk")
    ordering = ("sort_order", "name_uk")
```

## `apps/admin/catalog/admin/admin_materials.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `32e7a66dc2bc9d773f2f7aae4126fc025a91d837a24a11b339462e8938483508`

```python
from django.contrib import admin

from ..models import Material, MaterialOperationCapability


class MaterialOperationCapabilityInline(admin.TabularInline):
    model = MaterialOperationCapability
    extra = 1
    autocomplete_fields = ("operation_type",)
    fields = (
        "operation_type",
        "is_allowed",
        "priority",
        "active",
        "constraints_json",
        "notes",
    )


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "code",
        "name_uk",
        "category",
        "form_factor",
        "density_gsm",
        "is_printable",
        "active",
    )
    list_filter = ("category", "form_factor", "is_printable", "active")
    search_fields = ("code", "name_uk", "vendor_name")
    ordering = ("name_uk",)
    autocomplete_fields = ("category",)
    inlines = [MaterialOperationCapabilityInline]
```

## `apps/admin/catalog/admin/admin_pricing.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `ac07990b055bba4a607acd63977022d374a4147b88f5d6048f97772e2912f867`

```python
from django.contrib import admin

from ..models import MaterialPrice, OperationPrice


@admin.register(MaterialPrice)
class MaterialPriceAdmin(admin.ModelAdmin):
    list_display = ("id", "material", "price", "unit", "waste_percent", "active")
    list_filter = ("unit", "active")
    search_fields = ("material__code", "material__name_uk")
    autocomplete_fields = ("material",)
    ordering = ("material__name_uk",)


@admin.register(OperationPrice)
class OperationPriceAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "operation_type",
        "setup_price",
        "unit_price",
        "unit",
        "active",
    )
    list_filter = ("unit", "active", "operation_type__group")
    search_fields = ("operation_type__code", "operation_type__name_uk")
    autocomplete_fields = ("operation_type",)
    ordering = ("operation_type__group", "operation_type__sort_order", "operation_type__name_uk")
```

## `apps/admin/catalog/admin/admin_product_templates.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `b1c5440a5bdb9c8977c3f8a265aea808252e750dd5e1da602ff27f032ed12d4d`

```python
from django.contrib import admin

from ..models import ProductTemplate, ProductTemplateOperation


class ProductTemplateOperationInline(admin.TabularInline):
    model = ProductTemplateOperation
    extra = 1
    autocomplete_fields = ("operation_type",)
    fields = (
        "operation_type",
        "is_required",
        "is_optional",
        "default_enabled",
        "sequence_order",
        "active",
        "constraints_json",
    )


@admin.register(ProductTemplate)
class ProductTemplateAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "code",
        "name_uk",
        "product_type",
        "active",
        "sort_order",
        "route_profile",
        "pricing_profile",
    )
    list_filter = ("product_type", "active")
    search_fields = ("code", "name_uk")
    ordering = ("sort_order", "name_uk")
    autocomplete_fields = ("product_type",)
    inlines = [ProductTemplateOperationInline]
```

## `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `52aeab9937d7f0483b1a6740d9121cfe5acc2a3615d74edb0601908504044901`

```python
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import Material, MaterialPrice, OperationPrice, OperationType


@dataclass(frozen=True, slots=True)
class OperationPriceSeed:
    code: str
    setup_price: Decimal
    unit_price: Decimal
    unit: str
    notes: str = ""


OPERATION_PRICES: tuple[OperationPriceSeed, ...] = (
    OperationPriceSeed("digital_print", Decimal("0.00"), Decimal("1.50"), "item"),
    OperationPriceSeed("uv_print", Decimal("80.00"), Decimal("2.20"), "item"),
    OperationPriceSeed("eco_solvent_print", Decimal("120.00"), Decimal("3.00"), "item"),
    OperationPriceSeed("guillotine_cut", Decimal("0.00"), Decimal("0.20"), "item"),
    OperationPriceSeed("contour_cut", Decimal("50.00"), Decimal("0.80"), "item"),
    OperationPriceSeed("lamination", Decimal("0.00"), Decimal("0.70"), "item"),
    OperationPriceSeed("foil", Decimal("150.00"), Decimal("1.50"), "item"),
    OperationPriceSeed("emboss", Decimal("120.00"), Decimal("1.20"), "item"),
    OperationPriceSeed("crease", Decimal("0.00"), Decimal("0.15"), "item"),
)


class Command(BaseCommand):
    help = "Seed demo pricing for operations and sample material."

    @transaction.atomic
    def handle(self, *args, **options):
        operation_counter = 0

        for item in OPERATION_PRICES:
            operation = OperationType.objects.get(code=item.code)
            OperationPrice.objects.update_or_create(
                operation_type=operation,
                defaults={
                    "setup_price": item.setup_price,
                    "unit_price": item.unit_price,
                    "unit": item.unit,
                    "active": True,
                    "notes": item.notes,
                },
            )
            operation_counter += 1

        material_counter = 0
        material = Material.objects.filter(code="tintoretto_neve_300").first()
        if material is not None:
            MaterialPrice.objects.update_or_create(
                material=material,
                defaults={
                    "price": Decimal("6.00"),
                    "unit": "sheet",
                    "waste_percent": Decimal("5.00"),
                    "active": True,
                    "notes": "Demo price for pricing foundation v1.",
                },
            )
            material_counter += 1
            self.stdout.write(
                self.style.SUCCESS("✅ Demo material price seeded for tintoretto_neve_300")
            )
        else:
            self.stdout.write(
                self.style.WARNING("⚠️ Material tintoretto_neve_300 not found, material price skipped")
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"✅ Pricing demo seeded: operations={operation_counter}, materials={material_counter}"
            )
        )
```

## `apps/admin/catalog/migrations/0002_materialprice_operationprice.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `584c82987608be09b19a0e09cb294da9d93ae82e180529db28084d9eec8a4101`

```python
# Generated by Django 5.2.13 on 2026-05-13 11:28

import django.db.models.deletion
from decimal import Decimal
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="MaterialPrice",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("price", models.DecimalField(decimal_places=2, max_digits=12)),
                (
                    "unit",
                    models.CharField(
                        choices=[("item", "Item"), ("sheet", "Sheet"), ("order", "Order")],
                        db_index=True,
                        default="sheet",
                        max_length=16,
                    ),
                ),
                (
                    "waste_percent",
                    models.DecimalField(decimal_places=2, default=Decimal("0.00"), max_digits=5),
                ),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("notes", models.TextField(blank=True, default="")),
                (
                    "material",
                    models.OneToOneField(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="price",
                        to="catalog.material",
                    ),
                ),
            ],
            options={
                "verbose_name": "Material price",
                "verbose_name_plural": "Material prices",
                "db_table": "material_prices",
                "ordering": ["material__name_uk"],
            },
        ),
        migrations.CreateModel(
            name="OperationPrice",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                (
                    "setup_price",
                    models.DecimalField(decimal_places=2, default=Decimal("0.00"), max_digits=12),
                ),
                (
                    "unit_price",
                    models.DecimalField(decimal_places=2, default=Decimal("0.00"), max_digits=12),
                ),
                (
                    "unit",
                    models.CharField(
                        choices=[("item", "Item"), ("sheet", "Sheet"), ("order", "Order")],
                        db_index=True,
                        default="item",
                        max_length=16,
                    ),
                ),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("notes", models.TextField(blank=True, default="")),
                (
                    "operation_type",
                    models.OneToOneField(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="price",
                        to="catalog.operationtype",
                    ),
                ),
            ],
            options={
                "verbose_name": "Operation price",
                "verbose_name_plural": "Operation prices",
                "db_table": "operation_prices",
                "ordering": [
                    "operation_type__group",
                    "operation_type__sort_order",
                    "operation_type__name_uk",
                ],
            },
        ),
    ]

```

## `apps/admin/catalog/models_catalog/model_material_aliases.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `3ee8ee8291448dbd42c4c6db01ab93f2140d8a34e1e4b782edd559cd9f927cc7`

```python
# apps/admin/catalog/models/model_material_aliases.py
from django.db import models


class MaterialAlias(models.Model):
    material = models.ForeignKey(
        "catalog.Material", on_delete=models.CASCADE, related_name="aliases"
    )
    alias = models.CharField(max_length=255, db_index=True)

    class Meta:
        db_table = "material_aliases"
        verbose_name = "Material alias"
        verbose_name_plural = "Material aliases"
        unique_together = [("material", "alias")]

    def __str__(self):
        return f"{self.material} → {self.alias}"

```

## `apps/admin/catalog/models_catalog/model_material_categories.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `64085adebc8870a1a6b103b39f46d27fdfd43df4a8bb4a9601d94aa028cfa906`

```python
from django.db import models

from catalog.utils import get_i18n_value
from .model_sync_metadata import SyncMetadataMixin

class FormFactor(models.TextChoices):
    SHEET = "sheet", "Sheet"
    ROLL = "roll", "Roll"
    OTHER = "other", "Other"


class MaterialCategory(SyncMetadataMixin, models.Model):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    name_uk = models.CharField(max_length=255)
    name_i18n = models.JSONField(default=dict, blank=True)

    description = models.TextField(blank=True, default="")
    description_i18n = models.JSONField(default=dict, blank=True)

    form_factor = models.CharField(
        max_length=16,
        choices=FormFactor.choices,
        default=FormFactor.SHEET,
        db_index=True,
    )
    active = models.BooleanField(default=True, db_index=True)
    sort_order = models.PositiveIntegerField(default=100, db_index=True)

    class Meta:
        db_table = "material_categories"
        verbose_name = "Material category"
        verbose_name_plural = "Material categories"
        ordering = ["sort_order", "name_uk"]

    def get_name(self, locale: str = "uk") -> str:
        return get_i18n_value(self.name_i18n, locale) or self.name_uk

    def get_description(self, locale: str = "uk") -> str:
        return get_i18n_value(self.description_i18n, locale) or self.description

    def __str__(self) -> str:
        return self.get_name("uk")
```

## `apps/admin/catalog/models_catalog/model_material_operation_capabilities.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `2e0c6bd1a51a7a0d13c9a6632aab95b1fe9a5eb291bf85becb547730f7211eb4`

```python
from django.db import models


class MaterialOperationCapability(models.Model):
    material = models.ForeignKey(
        "catalog.Material",
        on_delete=models.CASCADE,
        related_name="operation_capabilities",
    )
    operation_type = models.ForeignKey(
        "catalog.OperationType",
        on_delete=models.CASCADE,
        related_name="material_capabilities",
    )

    is_allowed = models.BooleanField(default=True, db_index=True)
    priority = models.PositiveIntegerField(default=100, db_index=True)
    constraints_json = models.JSONField(default=dict, blank=True)
    notes = models.TextField(blank=True, default="")
    active = models.BooleanField(default=True, db_index=True)

    class Meta:
        db_table = "material_operation_capabilities"
        verbose_name = "Material operation capability"
        verbose_name_plural = "Material operation capabilities"
        ordering = ["material_id", "priority", "operation_type_id"]
        constraints = [
            models.UniqueConstraint(
                fields=["material", "operation_type"],
                name="uq_material_operation_capability",
            )
        ]
        indexes = [
            models.Index(fields=["material", "active"]),
            models.Index(fields=["operation_type", "active"]),
        ]

    def __str__(self) -> str:
        return f"{self.material} -> {self.operation_type}"
```

## `apps/admin/catalog/models_catalog/model_materials.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `199fbb02603992efcd11d4259d95328c2ec1bb616ea960f19c0c158598a2875b`

```python
from django.db import models

from catalog.utils import get_i18n_value

from .model_material_categories import FormFactor
from .model_sync_metadata import SyncMetadataMixin


class Material(SyncMetadataMixin, models.Model):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    name_uk = models.CharField(max_length=255)
    name_i18n = models.JSONField(default=dict, blank=True)

    category = models.ForeignKey(
        "catalog.MaterialCategory",
        on_delete=models.PROTECT,
        related_name="materials",
        null=True,
        blank=True,
    )

    form_factor = models.CharField(
        max_length=16,
        choices=FormFactor.choices,
        default=FormFactor.SHEET,
        db_index=True,
    )

    density_gsm = models.PositiveIntegerField(null=True, blank=True)
    thickness_um = models.PositiveIntegerField(null=True, blank=True)
    width_mm = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    height_mm = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    vendor_name = models.CharField(max_length=255, blank=True, default="")
    is_printable = models.BooleanField(default=True, db_index=True)
    active = models.BooleanField(default=True, db_index=True)

    metadata_json = models.JSONField(default=dict, blank=True)

    class Meta:
        db_table = "materials"
        verbose_name = "Material"
        verbose_name_plural = "Materials"
        ordering = ["name_uk"]
        indexes = [
            models.Index(fields=["category", "active"]),
            models.Index(fields=["form_factor", "active"]),
        ]

    def get_name(self, locale: str = "uk") -> str:
        return get_i18n_value(self.name_i18n, locale) or self.name_uk

    def __str__(self) -> str:
        return self.get_name("uk")
```

## `apps/admin/catalog/models_catalog/model_pricing.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `37551314066cacb02850d69113d6bdf479a3e02af10b4843ca11328ae9495e3f`

```python
from __future__ import annotations

from decimal import Decimal

from django.db import models


class PriceUnit(models.TextChoices):
    ITEM = "item", "Item"
    SHEET = "sheet", "Sheet"
    ORDER = "order", "Order"


class MaterialPrice(models.Model):
    material = models.OneToOneField(
        "catalog.Material",
        on_delete=models.CASCADE,
        related_name="price",
    )
    price = models.DecimalField(max_digits=12, decimal_places=2)
    unit = models.CharField(
        max_length=16,
        choices=PriceUnit.choices,
        default=PriceUnit.SHEET,
        db_index=True,
    )
    waste_percent = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    active = models.BooleanField(default=True, db_index=True)
    notes = models.TextField(blank=True, default="")

    class Meta:
        db_table = "material_prices"
        verbose_name = "Material price"
        verbose_name_plural = "Material prices"
        ordering = ["material__name_uk"]

    def __str__(self) -> str:
        return f"{self.material} / {self.price} {self.unit}"


class OperationPrice(models.Model):
    operation_type = models.OneToOneField(
        "catalog.OperationType",
        on_delete=models.CASCADE,
        related_name="price",
    )
    setup_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    unit_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    unit = models.CharField(
        max_length=16,
        choices=PriceUnit.choices,
        default=PriceUnit.ITEM,
        db_index=True,
    )
    active = models.BooleanField(default=True, db_index=True)
    notes = models.TextField(blank=True, default="")

    class Meta:
        db_table = "operation_prices"
        verbose_name = "Operation price"
        verbose_name_plural = "Operation prices"
        ordering = ["operation_type__group", "operation_type__sort_order", "operation_type__name_uk"]

    def __str__(self) -> str:
        return f"{self.operation_type} / {self.unit_price} {self.unit}"
```

## `apps/admin/catalog/models_catalog/model_product_template_operations.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `8aa4448df880084093dd8c61419b91d0876c92354ee9487196a28118369e6958`

```python
from django.db import models


class ProductTemplateOperation(models.Model):
    product_template = models.ForeignKey(
        "catalog.ProductTemplate",
        on_delete=models.CASCADE,
        related_name="template_operations",
    )
    operation_type = models.ForeignKey(
        "catalog.OperationType",
        on_delete=models.CASCADE,
        related_name="template_operations",
    )

    is_required = models.BooleanField(default=False, db_index=True)
    is_optional = models.BooleanField(default=True, db_index=True)
    default_enabled = models.BooleanField(default=False)
    sequence_order = models.PositiveIntegerField(default=100, db_index=True)

    constraints_json = models.JSONField(default=dict, blank=True)
    active = models.BooleanField(default=True, db_index=True)

    class Meta:
        db_table = "product_template_operations"
        verbose_name = "Product template operation"
        verbose_name_plural = "Product template operations"
        ordering = ["product_template_id", "sequence_order", "operation_type_id"]
        constraints = [
            models.UniqueConstraint(
                fields=["product_template", "operation_type"],
                name="uq_product_template_operation",
            )
        ]
        indexes = [
            models.Index(fields=["product_template", "active"]),
            models.Index(fields=["operation_type", "active"]),
        ]

    def __str__(self) -> str:
        return f"{self.product_template} -> {self.operation_type}"
```

## `apps/admin/catalog/models_catalog/model_product_templates.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `58c2b00a837cf062caf75a30d692b9a0a2a3c2ed021b65f8520d88fc4693c0ff`

```python
from django.db import models

from catalog.utils import get_i18n_value
from .model_sync_metadata import SyncMetadataMixin

LAYOUT_PROFILE_CHOICES = (
    ("none", "None"),
    ("n_up", "N-up"),
    ("step_repeat", "Step & Repeat"),
    ("manual", "Manual"),
)


class ProductTemplate(SyncMetadataMixin, models.Model):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    name_uk = models.CharField(max_length=255)
    name_i18n = models.JSONField(default=dict, blank=True)

    product_type = models.ForeignKey(
        "catalog.ProductType",
        on_delete=models.PROTECT,
        related_name="templates",
    )

    description = models.TextField(blank=True, default="")
    description_i18n = models.JSONField(default=dict, blank=True)

    active = models.BooleanField(default=True, db_index=True)
    sort_order = models.PositiveIntegerField(default=100, db_index=True)

    allowed_material_categories_json = models.JSONField(default=list, blank=True)
    parameter_schema_json = models.JSONField(default=dict, blank=True)
    ui_schema_json = models.JSONField(default=dict, blank=True)

    route_profile = models.CharField(max_length=64, blank=True, default="")
    pricing_profile = models.CharField(max_length=64, blank=True, default="")
        
    layout_profile = models.CharField(
        max_length=32,
        choices=LAYOUT_PROFILE_CHOICES,
        default="none",
    )
    allowed_layout_modes_json = models.JSONField(default=list, blank=True)
    requires_imposition = models.BooleanField(default=False)


    class Meta:
        db_table = "product_templates"
        verbose_name = "Product template"
        verbose_name_plural = "Product templates"
        ordering = ["sort_order", "name_uk"]
        indexes = [
            models.Index(fields=["product_type", "active"]),
        ]

    def get_name(self, locale: str = "uk") -> str:
        return get_i18n_value(self.name_i18n, locale) or self.name_uk

    def get_description(self, locale: str = "uk") -> str:
        return get_i18n_value(self.description_i18n, locale) or self.description

    def __str__(self) -> str:
        return self.get_name("uk")
```

## `apps/admin/catalog/models_catalog/model_ui_brand_product_template_visibility.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `c51da35d56357666c095fa2fe75fb239799b350107bcd55393861b8411c75e8d`

```python
from django.db import models


class UiBrandProductTemplateVisibility(models.Model):
    brand = models.ForeignKey(
        "catalog.UiBrand",
        on_delete=models.CASCADE,
        related_name="template_visibilities",
    )
    product_template = models.ForeignKey(
        "catalog.ProductTemplate",
        on_delete=models.CASCADE,
        related_name="brand_visibilities",
    )

    is_visible = models.BooleanField(default=True, db_index=True)
    default_enabled = models.BooleanField(default=True, db_index=True)
    active = models.BooleanField(default=True, db_index=True)
    sort_order = models.PositiveIntegerField(default=100, db_index=True)

    class Meta:
        db_table = "ui_brand_product_template_visibilities"
        verbose_name = "UI brand product template visibility"
        verbose_name_plural = "UI brand product template visibilities"
        ordering = ["brand_id", "sort_order", "product_template_id"]
        constraints = [
            models.UniqueConstraint(
                fields=["brand", "product_template"],
                name="uq_ui_brand_product_template_visibility",
            )
        ]
        indexes = [
            models.Index(fields=["brand", "active"]),
            models.Index(fields=["product_template", "active"]),
        ]

    def __str__(self) -> str:
        return f"{self.brand} -> {self.product_template}"
```

## `apps/admin/catalog/services/pricing.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `84f5845f33ebb58b1631eb423f24320d58d4eb33543e4cd76dc03c82265212f1`

```python
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_UP

from catalog.models import Material, MaterialPrice, OperationPrice, ProductTemplate

from .route_builder import RouteStep, build_route


class PricingDataError(ValueError):
    """Raised when pricing data is missing or unsupported."""


@dataclass(frozen=True, slots=True)
class QuoteLine:
    code: str
    name: str
    category: str
    quantity: int
    unit: str
    unit_price: Decimal
    total: Decimal
    meta: dict


@dataclass(frozen=True, slots=True)
class QuoteResult:
    quantity: int
    route: list[RouteStep]
    lines: list[QuoteLine]
    subtotal: Decimal
    total: Decimal


def _round_money(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"))


def _apply_waste(quantity: int, waste_percent: Decimal) -> int:
    multiplier = Decimal("1.00") + (waste_percent / Decimal("100.00"))
    return int((Decimal(quantity) * multiplier).quantize(Decimal("1"), rounding=ROUND_UP))


def build_price_quote(
    product_template: ProductTemplate,
    material: Material,
    *,
    quantity: int,
    selected_operation_codes: list[str] | None = None,
    strict: bool = True,
    locale: str = "uk",
) -> QuoteResult:
    """Build a simple demo price quote based on route and base prices."""
    if quantity <= 0:
        raise PricingDataError("Quantity must be greater than zero.")

    route = build_route(
        product_template=product_template,
        material=material,
        selected_operation_codes=selected_operation_codes,
        strict=strict,
        locale=locale,
    )

    try:
        material_price = MaterialPrice.objects.get(material=material, active=True)
    except MaterialPrice.DoesNotExist as exc:
        raise PricingDataError(
            f"Missing active material price for material: {material.code}"
        ) from exc

    if material_price.unit not in {"sheet", "item"}:
        raise PricingDataError(
            f"Unsupported material price unit for v1: {material_price.unit}"
        )

    effective_material_quantity = _apply_waste(quantity, material_price.waste_percent)
    material_total = _round_money(material_price.price * Decimal(effective_material_quantity))

    lines: list[QuoteLine] = [
        QuoteLine(
            code=f"material:{material.code}",
            name=material.get_name(locale),
            category="material",
            quantity=effective_material_quantity,
            unit=material_price.unit,
            unit_price=material_price.price,
            total=material_total,
            meta={
                "requested_quantity": quantity,
                "waste_percent": str(material_price.waste_percent),
            },
        )
    ]

    subtotal = material_total

    for step in route:
        try:
            operation_price = OperationPrice.objects.get(
                operation_type__code=step.operation_code,
                active=True,
            )
        except OperationPrice.DoesNotExist as exc:
            raise PricingDataError(
                f"Missing active operation price for operation: {step.operation_code}"
            ) from exc

        if operation_price.unit == "order":
            billed_quantity = 1
        elif operation_price.unit in {"item", "sheet"}:
            billed_quantity = quantity
        else:
            raise PricingDataError(
                f"Unsupported operation price unit for v1: {operation_price.unit}"
            )

        total = _round_money(
            operation_price.setup_price
            + (operation_price.unit_price * Decimal(billed_quantity))
        )

        lines.append(
            QuoteLine(
                code=f"operation:{step.operation_code}",
                name=step.operation_name,
                category="operation",
                quantity=billed_quantity,
                unit=operation_price.unit,
                unit_price=operation_price.unit_price,
                total=total,
                meta={
                    "setup_price": str(operation_price.setup_price),
                    "group": step.operation_group,
                    "handler_code": step.handler_code,
                    "source": step.source,
                },
            )
        )
        subtotal += total

    subtotal = _round_money(subtotal)

    return QuoteResult(
        quantity=quantity,
        route=route,
        lines=lines,
        subtotal=subtotal,
        total=subtotal,
    )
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

## `apps/admin/catalog/services/route_builder.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `e117075401626f8c4b68ffd98fc5c114ef25ae489a58ea4468aeafcb022eabf6`

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from catalog.models import Material, ProductTemplate

from .availability import get_available_operations


class RouteValidationError(ValueError):
    """Raised when selected operations are invalid for current route context."""


@dataclass(frozen=True, slots=True)
class RouteStep:
    operation_code: str
    operation_name: str
    operation_group: str
    handler_code: str
    sequence_order: int
    source: str  # required | default | selected


def validate_selected_operation_codes(
    product_template: ProductTemplate,
    material: Material,
    *,
    selected_operation_codes: Iterable[str] | None = None,
) -> tuple[set[str], list[str]]:
    """Validate selected operation codes against available operations."""
    selected_codes = set(selected_operation_codes or [])
    available_operations = get_available_operations(
        product_template=product_template,
        material=material,
    )
    available_codes = {item.operation_type.code for item in available_operations}

    invalid_codes = sorted(selected_codes - available_codes)
    return selected_codes, invalid_codes


def build_route(
    product_template: ProductTemplate,
    material: Material,
    *,
    selected_operation_codes: Iterable[str] | None = None,
    strict: bool = False,
    locale: str = "uk",
) -> list[RouteStep]:
    """Build a simple production route for given template and material."""
    selected_codes, invalid_codes = validate_selected_operation_codes(
        product_template=product_template,
        material=material,
        selected_operation_codes=selected_operation_codes,
    )

    if strict and invalid_codes:
        raise RouteValidationError(
            "Invalid selected operations for current template/material: "
            + ", ".join(invalid_codes)
        )

    available_operations = get_available_operations(
        product_template=product_template,
        material=material,
    )

    route: list[RouteStep] = []

    for item in available_operations:
        source: str | None = None

        if item.is_required:
            source = "required"
        elif item.default_enabled:
            source = "default"
        elif item.operation_type.code in selected_codes:
            source = "selected"

        if source is None:
            continue

        route.append(
            RouteStep(
                operation_code=item.operation_type.code,
                operation_name=item.operation_type.get_name(locale),
                operation_group=item.operation_type.group,
                handler_code=item.operation_type.handler_code,
                sequence_order=item.sequence_order,
                source=source,
            )
        )

    route.sort(key=lambda step: (step.sequence_order, step.operation_code))
    return route
```

## `apps/api/backend/calculator_engine/app/routers/configuration_preview.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `634dfb47b462692afd79edf715fdcbf4d46ed73141e3415081364a913692efbf`

```python
"""Configuration preview router."""

from __future__ import annotations

from pydantic import BaseModel

from calculator_engine.adapters.django_bootstrap import setup_django
from fastapi import APIRouter, Depends, HTTPException, Query
from calculator_engine.app.dependencies.context import get_request_context
from calculator_engine.shared.request_context import ResolvedRequestContext


router = APIRouter(
    prefix="/catalog/templates",
    tags=["catalog"],
    responses={404: {"description": "Not found"}},
)


class MaterialOptionResponse(BaseModel):
    code: str
    name: str
    category_code: str | None
    category_name: str | None
    form_factor: str
    density_gsm: int | None
    is_printable: bool


class ProductConfigurationPreviewResponse(BaseModel):
    product_template_code: str
    product_template_name: str
    material_options: list[MaterialOptionResponse]
    selected_material_code: str | None
    available_operation_codes: list[str]
    default_route_codes: list[str]
    context: ResolvedContextResponse
    
class ResolvedContextResponse(BaseModel):
    locale: str
    currency: str
    country_code: str | None
    source_locale: str
    source_currency: str

@router.get(
    "/{template_code}/preview",
    summary="Get product configuration preview",
    response_model=ProductConfigurationPreviewResponse,
)
def get_configuration_preview(
    template_code: str,
    material_code: str | None = Query(default=None),
    context: ResolvedRequestContext = Depends(get_request_context),
) -> ProductConfigurationPreviewResponse:
    """Return allowed materials and operation preview for a template."""
    setup_django()

    from catalog.models import Material, ProductTemplate
    from catalog.services import build_product_configuration_preview

    try:
        template = ProductTemplate.objects.get(code=template_code, active=True)
    except ProductTemplate.DoesNotExist as exc:
        raise HTTPException(
            status_code=404,
            detail=f"ProductTemplate not found: {template_code}",
        ) from exc

    material = None
    if material_code:
        try:
            material = Material.objects.select_related("category").get(
                code=material_code,
                active=True,
            )
        except Material.DoesNotExist as exc:
            raise HTTPException(
                status_code=404,
                detail=f"Material not found: {material_code}",
            ) from exc

    preview = build_product_configuration_preview(
        product_template=template,
        material=material,
        locale=context.locale,
    )

    return ProductConfigurationPreviewResponse(
        product_template_code=preview.product_template_code,
        product_template_name=preview.product_template_name,
        material_options=[
            MaterialOptionResponse(
                code=item.code,
                name=item.name,
                category_code=item.category_code,
                category_name=item.category_name,
                form_factor=item.form_factor,
                density_gsm=item.density_gsm,
                is_printable=item.is_printable,
            )
            for item in preview.material_options
        ],
        selected_material_code=preview.selected_material_code,
        available_operation_codes=preview.available_operation_codes,
        default_route_codes=preview.default_route_codes,
        context=ResolvedContextResponse(
            locale=context.locale,
            currency=context.currency,
            country_code=context.country_code,
            source_locale=context.source_locale,
            source_currency=context.source_currency,
        ),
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

## `apps/api/backend/calculator_engine/app/routers/quote_preview.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `b5822702197288082b6b89e3bc462b91b81f5c8a440e8a85e4a8cfd4d81cd3fc`

```python
"""Quote preview router."""

from __future__ import annotations

from decimal import Decimal

from pydantic import BaseModel
from fastapi import APIRouter, Depends, HTTPException, Query
from calculator_engine.app.dependencies.context import get_request_context
from calculator_engine.shared.request_context import ResolvedRequestContext

from calculator_engine.adapters.django_bootstrap import setup_django


router = APIRouter(
    prefix="/catalog/templates",
    tags=["catalog"],
    responses={404: {"description": "Not found"}},
)


class QuoteRouteStepResponse(BaseModel):
    operation_code: str
    operation_name: str
    operation_group: str
    handler_code: str
    sequence_order: int
    source: str


class QuoteLineResponse(BaseModel):
    code: str
    name: str
    category: str
    quantity: int
    unit: str
    unit_price: Decimal
    total: Decimal
    meta: dict


class QuotePreviewResponse(BaseModel):
    template_code: str
    material_code: str
    quantity: int
    selected_operation_codes: list[str]
    route: list[QuoteRouteStepResponse]
    lines: list[QuoteLineResponse]
    subtotal: Decimal
    total: Decimal
    currency: str
    context: ResolvedContextResponse
    
class ResolvedContextResponse(BaseModel):
    locale: str
    currency: str
    country_code: str | None
    source_locale: str
    source_currency: str


@router.get(
    "/{template_code}/quote-preview",
    summary="Get quote preview for selected configuration",
    response_model=QuotePreviewResponse,
)
def get_quote_preview(
    template_code: str,
    material_code: str = Query(...),
    quantity: int = Query(..., ge=1),
    selected_operation_codes: list[str] = Query(default_factory=list),
    context: ResolvedRequestContext = Depends(get_request_context),
) -> QuotePreviewResponse:
    """Return route and price breakdown for selected configuration."""
    setup_django()

    from catalog.models import Material, ProductTemplate
    from catalog.services import PricingDataError, RouteValidationError, build_price_quote

    try:
        template = ProductTemplate.objects.get(code=template_code, active=True)
    except ProductTemplate.DoesNotExist as exc:
        raise HTTPException(
            status_code=404,
            detail=f"ProductTemplate not found: {template_code}",
        ) from exc

    try:
        material = Material.objects.get(code=material_code, active=True)
    except Material.DoesNotExist as exc:
        raise HTTPException(
            status_code=404,
            detail=f"Material not found: {material_code}",
        ) from exc

    try:
        quote = build_price_quote(
            product_template=template,
            material=material,
            quantity=quantity,
            selected_operation_codes=selected_operation_codes,
            strict=True,
            locale=context.locale,
        )
    except RouteValidationError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except PricingDataError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return QuotePreviewResponse(
        template_code=template.code,
        material_code=material.code,
        quantity=quantity,
        selected_operation_codes=selected_operation_codes,
        route=[
            QuoteRouteStepResponse(
                operation_code=step.operation_code,
                operation_name=step.operation_name,
                operation_group=step.operation_group,
                handler_code=step.handler_code,
                sequence_order=step.sequence_order,
                source=step.source,
            )
            for step in quote.route
        ],
        lines=[
            QuoteLineResponse(
                code=line.code,
                name=line.name,
                category=line.category,
                quantity=line.quantity,
                unit=line.unit,
                unit_price=line.unit_price,
                total=line.total,
                meta=line.meta,
            )
            for line in quote.lines
        ],
        subtotal=quote.subtotal,
        total=quote.total,
        currency=context.currency,
        context=ResolvedContextResponse(
            locale=context.locale,
            currency=context.currency,
            country_code=context.country_code,
            source_locale=context.source_locale,
            source_currency=context.source_currency,
        ),
    )
    
def get_quote_preview(
    template_code: str,
    material_code: str = Query(...),
    quantity: int = Query(..., ge=1),
    selected_operation_codes: list[str] = Query(default_factory=list),
) -> QuotePreviewResponse:
    """Return route and price breakdown for selected configuration."""
    setup_django()

    from catalog.models import Material, ProductTemplate
    from catalog.services import PricingDataError, RouteValidationError, build_price_quote

    try:
        template = ProductTemplate.objects.get(code=template_code, active=True)
    except ProductTemplate.DoesNotExist as exc:
        raise HTTPException(
            status_code=404,
            detail=f"ProductTemplate not found: {template_code}",
        ) from exc

    try:
        material = Material.objects.get(code=material_code, active=True)
    except Material.DoesNotExist as exc:
        raise HTTPException(
            status_code=404,
            detail=f"Material not found: {material_code}",
        ) from exc

    try:
        quote = build_price_quote(
            product_template=template,
            material=material,
            quantity=quantity,
            selected_operation_codes=selected_operation_codes,
            strict=True,
        )
    except RouteValidationError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except PricingDataError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return QuotePreviewResponse(
        template_code=template.code,
        material_code=material.code,
        quantity=quantity,
        selected_operation_codes=selected_operation_codes,
        route=[
            QuoteRouteStepResponse(
                operation_code=step.operation_code,
                operation_name=step.operation_name,
                operation_group=step.operation_group,
                handler_code=step.handler_code,
                sequence_order=step.sequence_order,
                source=step.source,
            )
            for step in quote.route
        ],
        lines=[
            QuoteLineResponse(
                code=line.code,
                name=line.name,
                category=line.category,
                quantity=line.quantity,
                unit=line.unit,
                unit_price=line.unit_price,
                total=line.total,
                meta=line.meta,
            )
            for line in quote.lines
        ],
        subtotal=quote.subtotal,
        total=quote.total,
        currency=context.currency,
        context=ResolvedContextResponse(
            locale=context.locale,
            currency=context.currency,
            country_code=context.country_code,
            source_locale=context.source_locale,
            source_currency=context.source_currency,
        ),
    )
```

## `apps/api/backend/calculator_engine/app/routers/reports.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `apps/api/backend/calculator_engine/app/services/configurator_context.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `a523241294f81eff65be713a10a02c02a935c111945a955ea58bbd8c1a88fbd4`

```python
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.services.configurator_flow import (
    resolve_configurator_draft_flow_state,
)


class ConfiguratorContextError(ValueError):
    """Base configurator context error."""


class ConfiguratorContextNotFoundError(ConfiguratorContextError):
    """Raised when draft does not exist."""


class ConfiguratorContextValidationError(ConfiguratorContextError):
    """Raised when draft state is invalid."""


@dataclass(frozen=True, slots=True)
class DraftMaterialOption:
    code: str
    name: str
    category_code: str
    category_name: str
    form_factor: str
    density_gsm: int | None
    is_printable: bool


@dataclass(frozen=True, slots=True)
class DraftContextResult:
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
    material_options: list[DraftMaterialOption]
    missing_fields: list[str]
    can_select_material: bool
    can_quote: bool


@dataclass(frozen=True, slots=True)
class DraftQuoteRouteStep:
    operation_code: str
    operation_name: str
    operation_group: str
    handler_code: str
    sequence_order: int
    source: str


@dataclass(frozen=True, slots=True)
class DraftQuoteLine:
    code: str
    name: str
    category: str
    quantity: int
    unit: str
    unit_price: str
    total: str
    meta: dict[str, Any]


@dataclass(frozen=True, slots=True)
class DraftQuotePreviewResult:
    draft_id: str
    step: str
    locale: str
    currency: str
    product_template_code: str
    material_code: str
    quantity: int
    selected_operation_codes: list[str]
    route: list[DraftQuoteRouteStep]
    lines: list[DraftQuoteLine]
    subtotal: Decimal
    total: Decimal


def _serialize_material_options(items: list[Any]) -> list[DraftMaterialOption]:
    result: list[DraftMaterialOption] = []
    for item in items:
        result.append(
            DraftMaterialOption(
                code=item.code,
                name=item.name,
                category_code=item.category_code,
                category_name=item.category_name,
                form_factor=item.form_factor,
                density_gsm=item.density_gsm,
                is_printable=item.is_printable,
            )
        )
    return result


def build_configurator_draft_context(*, draft_id: str) -> DraftContextResult:
    setup_django()

    from catalog.models import ConfiguratorDraft, Material, ProductTemplate
    from catalog.services import build_product_configuration_preview

    try:
        draft = ConfiguratorDraft.objects.get(public_id=draft_id)
    except ConfiguratorDraft.DoesNotExist as exc:
        raise ConfiguratorContextNotFoundError(
            f"ConfiguratorDraft not found: {draft_id}"
        ) from exc

    template_code = draft.product_template_code or ""
    material_code = draft.material_code or ""
    quantity = draft.quantity
    selected_operation_codes = list(draft.selected_operation_codes_json or [])

    flow = resolve_configurator_draft_flow_state(
        current_status=draft.status,
        product_template_code=template_code,
        material_code=material_code,
        quantity=quantity,
    )

    if not template_code:
        return DraftContextResult(
            draft_id=str(draft.public_id),
            step=flow.step,
            brand_code=draft.brand_code,
            locale=draft.locale,
            currency=draft.currency,
            product_template_code=None,
            material_code=None,
            quantity=quantity,
            selected_operation_codes=selected_operation_codes,
            available_operation_codes=[],
            default_route_codes=[],
            material_options=[],
            missing_fields=flow.missing_fields,
            can_select_material=flow.can_select_material,
            can_quote=flow.can_submit,
        )

    template = ProductTemplate.objects.filter(code=template_code, active=True).first()
    if template is None:
        raise ConfiguratorContextValidationError(
            f"ProductTemplate not found: {template_code}"
        )

    material = None
    if material_code:
        material = Material.objects.filter(code=material_code, active=True).first()
        if material is None:
            raise ConfiguratorContextValidationError(
                f"Material not found: {material_code}"
            )

    preview = build_product_configuration_preview(
        template,
        material=material,
        locale=draft.locale,
    )

    return DraftContextResult(
        draft_id=str(draft.public_id),
        step=flow.step,
        brand_code=draft.brand_code,
        locale=draft.locale,
        currency=draft.currency,
        product_template_code=template_code,
        material_code=material_code or None,
        quantity=quantity,
        selected_operation_codes=selected_operation_codes,
        available_operation_codes=list(preview.available_operation_codes),
        default_route_codes=list(preview.default_route_codes),
        material_options=_serialize_material_options(list(preview.material_options)),
        missing_fields=flow.missing_fields,
        can_select_material=flow.can_select_material,
        can_quote=flow.can_submit,
    )


def build_configurator_draft_quote_preview(*, draft_id: str) -> DraftQuotePreviewResult:
    setup_django()

    from catalog.models import ConfiguratorDraft, Material, ProductTemplate
    from catalog.services import build_price_quote

    try:
        draft = ConfiguratorDraft.objects.get(public_id=draft_id)
    except ConfiguratorDraft.DoesNotExist as exc:
        raise ConfiguratorContextNotFoundError(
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

    if not flow.can_preview_quote:
        raise ConfiguratorContextValidationError(
            f"Draft is not ready for quote preview. Missing fields: {', '.join(flow.missing_fields)}"
        )

    template = ProductTemplate.objects.filter(code=template_code, active=True).first()
    if template is None:
        raise ConfiguratorContextValidationError(
            f"ProductTemplate not found: {template_code}"
        )

    material = Material.objects.filter(code=material_code, active=True).first()
    if material is None:
        raise ConfiguratorContextValidationError(
            f"Material not found: {material_code}"
        )

    quote = build_price_quote(
        template,
        material,
        quantity=quantity,
        selected_operation_codes=list(draft.selected_operation_codes_json or []),
        locale=draft.locale,
    )

    return DraftQuotePreviewResult(
        draft_id=str(draft.public_id),
        step=flow.step,
        locale=draft.locale,
        currency=draft.currency,
        product_template_code=template_code,
        material_code=material_code,
        quantity=quantity,
        selected_operation_codes=list(draft.selected_operation_codes_json or []),
        route=[
            DraftQuoteRouteStep(
                operation_code=step.operation_code,
                operation_name=step.operation_name,
                operation_group=step.operation_group,
                handler_code=step.handler_code,
                sequence_order=step.sequence_order,
                source=step.source,
            )
            for step in quote.route
        ],
        lines=[
            DraftQuoteLine(
                code=line.code,
                name=line.name,
                category=line.category,
                quantity=line.quantity,
                unit=line.unit,
                unit_price=str(line.unit_price),
                total=str(line.total),
                meta=dict(line.meta or {}),
            )
            for line in quote.lines
        ],
        subtotal=quote.subtotal,
        total=quote.total,
    )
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
