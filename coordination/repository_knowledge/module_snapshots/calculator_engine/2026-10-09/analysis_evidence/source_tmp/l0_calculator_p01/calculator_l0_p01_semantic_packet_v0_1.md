# Calculator Engine L0 — P01 semantic packet

## Packet identity

- Packet: `P01 pricing_policy_and_rule_semantics`
- Current HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Functional baseline: `cef99d0297996f5947b3aeb509412b1b7c0ff7c0`
- HEAD == upstream: `true`
- Canonical worktree clean: `true`
- Canonical mutation performed: `false`

## Known bounded gap

- `filtered_bulk_policy_update`
- L0 treatment: evidence only; do not implement during semantic review

## Classification vocabulary

- `CURRENT_CANONICAL`
- `CURRENT_USEFUL`
- `HISTORICAL_CONTEXT`
- `SUPERSEDED`
- `CONTRADICTS`
- `DUPLICATE`
- `UNCERTAIN_NEEDS_RECONCILIATION`
- `CANDIDATE_RETIREMENT`

## File inventory

- `apps/admin/catalog/admin/admin_pricing.py` — 28 lines — `sha256:ac07990b055bba4a607acd63977022d374a4147b88f5d6048f97772e2912f867`
- `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py` — 81 lines — `sha256:52aeab9937d7f0483b1a6740d9121cfe5acc2a3615d74edb0601908504044901`
- `apps/admin/catalog/migrations/0002_materialprice_operationprice.py` — 104 lines — `sha256:584c82987608be09b19a0e09cb294da9d93ae82e180529db28084d9eec8a4101`
- `apps/admin/catalog/models_catalog/model_pricing.py` — 77 lines — `sha256:37551314066cacb02850d69113d6bdf479a3e02af10b4843ca11328ae9495e3f`
- `apps/admin/catalog/services/pricing.py` — 151 lines — `sha256:84f5845f33ebb58b1631eb423f24320d58d4eb33543e4cd76dc03c82265212f1`
- `apps/api/backend/calculator_engine/app/routers/price.py` — 97 lines — `sha256:fa8d60858e2a0ea32cfd02757c5f6d7a900c401b75e97f7b7303ed6205198759`
- `apps/api/backend/calculator_engine/domain/pricing/__init__.py` — 0 lines — `sha256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `apps/api/backend/calculator_engine/domain/pricing/core.py` — 77 lines — `sha256:51c81c9a5f5ff6476fbad02f721bd084690c85d76cbb40369bb0b2e1158bb29e`
- `docs/modules/pricing.md` — 17 lines — `sha256:857cd2e07504820a27f3d91879ee6cd54bd356887eafd1265fc2678bb5568534`
- `support/fixtures/calculator/price_breakdown_example.json` — 98 lines — `sha256:a1afabe75c5664ac8d4495b6328e657f27b2adc4cdec3b8c7dfc3ac38bec6490`
- `support/fixtures/calculator/scenario_matrix_phase_a.json` — 56 lines — `sha256:27db6a344cc9808e53901f9174d30bd84106385000f179f06445d6fa8329d287`
- `support/tests/unit/test_calculation_scenario_matrix.py` — 121 lines — `sha256:e365a6840c91c4ba6e85cf5521093f5006ef0396877f262afe80dd0b6eacf671`
- `support/tests/unit/test_price_quote.py` — 196 lines — `sha256:7dc30c5e79057632996a052a5d58cc118d1e656ca6f2d8c7aeec796e4248f9ce`

---

## Source 01: `apps/admin/catalog/admin/admin_pricing.py`

- SHA256: `ac07990b055bba4a607acd63977022d374a4147b88f5d6048f97772e2912f867`
- Size: `921` bytes
- Lines: `28`
- Python parse: `PASS`
- Classes: `MaterialPriceAdmin`, `OperationPriceAdmin`

### Git provenance

- `cbddf17a2cbc` — 2026-05-14T16:35:35+03:00 — feat: add multilingual catalog preview and quote api foundation

### Current content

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

---

## Source 02: `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py`

- SHA256: `52aeab9937d7f0483b1a6740d9121cfe5acc2a3615d74edb0601908504044901`
- Size: `2979` bytes
- Lines: `81`
- Python parse: `PASS`
- Classes: `Command`, `OperationPriceSeed`
- Functions: `handle`

### Git provenance

- `cbddf17a2cbc` — 2026-05-14T16:35:35+03:00 — feat: add multilingual catalog preview and quote api foundation

### Current content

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

---

## Source 03: `apps/admin/catalog/migrations/0002_materialprice_operationprice.py`

- SHA256: `584c82987608be09b19a0e09cb294da9d93ae82e180529db28084d9eec8a4101`
- Size: `3750` bytes
- Lines: `104`
- Python parse: `PASS`
- Classes: `Migration`

### Git provenance

- `cbddf17a2cbc` — 2026-05-14T16:35:35+03:00 — feat: add multilingual catalog preview and quote api foundation

### Current content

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

---

## Source 04: `apps/admin/catalog/models_catalog/model_pricing.py`

- SHA256: `37551314066cacb02850d69113d6bdf479a3e02af10b4843ca11328ae9495e3f`
- Size: `2170` bytes
- Lines: `77`
- Python parse: `PASS`
- Classes: `MaterialPrice`, `Meta`, `OperationPrice`, `PriceUnit`
- Functions: `__str__`

### Git provenance

- `cbddf17a2cbc` — 2026-05-14T16:35:35+03:00 — feat: add multilingual catalog preview and quote api foundation

### Current content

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

---

## Source 05: `apps/admin/catalog/services/pricing.py`

- SHA256: `84f5845f33ebb58b1631eb423f24320d58d4eb33543e4cd76dc03c82265212f1`
- Size: `4505` bytes
- Lines: `151`
- Python parse: `PASS`
- Classes: `PricingDataError`, `QuoteLine`, `QuoteResult`
- Functions: `_apply_waste`, `_round_money`, `build_price_quote`

### Git provenance

- `cbddf17a2cbc` — 2026-05-14T16:35:35+03:00 — feat: add multilingual catalog preview and quote api foundation

### Current content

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

---

## Source 06: `apps/api/backend/calculator_engine/app/routers/price.py`

- SHA256: `fa8d60858e2a0ea32cfd02757c5f6d7a900c401b75e97f7b7303ed6205198759`
- Size: `2937` bytes
- Lines: `97`
- Python parse: `PASS`
- Classes: `QuoteRequest`, `QuoteResponse`
- Functions: `post_quote`

### Git provenance

- `39be349d390f` — 2026-05-09T12:47:11+03:00 — chore: stabilize project structure and api backend layout
- `840534ba1c95` — 2025-12-01T09:57:46+00:00 — Rename app-level infra -> django_infra; keep root infra for ops
- `b753fddfafc8` — 2025-10-10T16:32:52+00:00 — chore: bootstrap project (src-layout, configs, tests, CI)

### Current content

```python
"""
Price router.

Purpose:
    Expose HTTP endpoints to calculate quotes for product configurations.
    This module handles request/response schemas and delegates math to domain.

Contract (MVP):
    POST /price/quote
        - Request: product_id, qty, audience, optional attributes/options.
        - Response: unit_price, subtotal, vat, total, lead_time_days, breakdown?

Notes:
    - Pydantic v2 models are used for input/output validation.
    - Domain is responsible for pure calculation; router must stay I/O-free.
"""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from calculator_engine.domain.pricing.core import QuoteInput, compute_quote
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


@router.post("/quote", summary="Compute a price quote", response_model=QuoteResponse)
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
```

---

## Source 07: `apps/api/backend/calculator_engine/domain/pricing/__init__.py`

- SHA256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- Size: `0` bytes
- Lines: `0`
- Python parse: `PASS`

### Git provenance

- `840534ba1c95` — 2025-12-01T09:57:46+00:00 — Rename app-level infra -> django_infra; keep root infra for ops
- `b753fddfafc8` — 2025-10-10T16:32:52+00:00 — chore: bootstrap project (src-layout, configs, tests, CI)

### Current content

```python

```

---

## Source 08: `apps/api/backend/calculator_engine/domain/pricing/core.py`

- SHA256: `51c81c9a5f5ff6476fbad02f721bd084690c85d76cbb40369bb0b2e1158bb29e`
- Size: `2044` bytes
- Lines: `77`
- Python parse: `PASS`
- Classes: `QuoteInput`, `QuoteOutput`
- Functions: `compute_quote`

### Git provenance

- `840534ba1c95` — 2025-12-01T09:57:46+00:00 — Rename app-level infra -> django_infra; keep root infra for ops
- `b753fddfafc8` — 2025-10-10T16:32:52+00:00 — chore: bootstrap project (src-layout, configs, tests, CI)

### Current content

```python
"""
Pricing domain core (stub).

Purpose:
    Provide a pure function to compute a quote for a given product configuration.
    This is a TEMPORARY stub: no DB access, no Redis, only deterministic math,
    so unit tests can rely on a stable contract while we develop the engine.

Why pure:
    Pure functions are easier to test and reason about. I/O (DB/cache) will be
    introduced via infra layer later, while keeping this callable as thin as possible.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class QuoteInput:
    """Normalized quote input used by the domain layer."""

    product_id: str
    qty: int
    audience: str  # "b2c" | "b2b" | "partner"
    attributes: Mapping[str, Any] | None = None
    options: Mapping[str, Any] | None = None


@dataclass(frozen=True)
class QuoteOutput:
    """Quote output produced by the domain layer (money in base currency)."""

    unit_price: float
    subtotal: float
    vat: float
    total: float
    lead_time_days: int


def compute_quote(inp: QuoteInput) -> QuoteOutput:
    """Compute a quote (temporary stub with deterministic numbers).

    Design (stub):
        - unit_price is fixed 10.0 for any product.
        - subtotal = unit_price * qty
        - vat = 0.0 (no tax yet; VAT rules will be added later)
        - total = subtotal + vat
        - lead_time_days = 2 (placeholder)

    Args:
        inp: Normalized input (product/qty/audience/...).

    Returns:
        QuoteOutput: monetary breakdown with a placeholder lead time.

    Raises:
        ValueError: if qty < 1 (contract enforcement).
    """
    if inp.qty < 1:
        raise ValueError("qty must be >= 1")

    unit_price = 10.0
    subtotal = unit_price * inp.qty
    vat = 0.0
    total = subtotal + vat
    lead_time_days = 2

    return QuoteOutput(
        unit_price=unit_price,
        subtotal=subtotal,
        vat=vat,
        total=total,
        lead_time_days=lead_time_days,
    )
```

---

## Source 09: `docs/modules/pricing.md`

- SHA256: `857cd2e07504820a27f3d91879ee6cd54bd356887eafd1265fc2678bb5568534`
- Size: `683` bytes
- Lines: `17`
- Python parse: `NOT_PYTHON`

### Git provenance

- `b69cd94f4604` — 2025-10-11T11:24:18+00:00 — docs(ua): створено розділ з документацію на укр, для всього проекту

### Current content

```markdown
# Движок ціноутворення

## Конвеєр
1) Pick tier по `(variant_id, qty)`
2) Модифікатор аудиторії (b2c/b2b/partner)
3) Опції (fixed/percent/per_unit)
4) ПДВ та округлення
5) Повертаємо стабільний `breakdown`

## Поточний MVP
- Валідація `qty >= 1`.
- Аудиторії: `b2c`, `b2b`, `partner` (інші → 400 у роутері).
- Повертаємо детерміновані значення-заглушки, щоб фронт рухався.

## Тести
- Unit для «чистої» математики.
- Golden-тести для критичних кейсів.
```

---

## Source 10: `support/fixtures/calculator/price_breakdown_example.json`

- SHA256: `a1afabe75c5664ac8d4495b6328e657f27b2adc4cdec3b8c7dfc3ac38bec6490`
- Size: `2403` bytes
- Lines: `98`
- Python parse: `NOT_PYTHON`

### Git provenance

- `a6c97df410d2` — 2026-05-29T17:36:30+03:00 — Harden Calculator material consumption and projection boundaries

### Current content

```json
{
  "draft_id": "example-draft-001",
  "step": "quote",
  "locale": "pl",
  "currency": "EUR",
  "product_template_code": "business_card_standard",
  "material_code": "tintoretto_neve_300",
  "quantity": 100,
  "selected_operation_codes": ["foil"],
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
    },
    {
      "code": "operation:guillotine_cut",
      "name": "Cięcie gilotynowe",
      "category": "operation",
      "quantity": 100,
      "unit": "item",
      "unit_price": "0.20",
      "total": "20.00",
      "meta": {
        "setup_price": "0.00",
        "group": "cutting",
        "handler_code": "guillotine_cut",
        "source": "required"
      }
    },
    {
      "code": "operation:digital_print",
      "name": "Druk cyfrowy",
      "category": "operation",
      "quantity": 100,
      "unit": "item",
      "unit_price": "1.50",
      "total": "150.00",
      "meta": {
        "setup_price": "0.00",
        "group": "print",
        "handler_code": "digital_print",
        "source": "default"
      }
    },
    {
      "code": "operation:foil",
      "name": "Złocenie folią",
      "category": "operation",
      "quantity": 100,
      "unit": "item",
      "unit_price": "1.50",
      "total": "300.00",
      "meta": {
        "setup_price": "150.00",
        "group": "finishing",
        "handler_code": "foil",
        "source": "selected"
      }
    }
  ],
  "subtotal": "1100.00",
  "total": "1100.00"
}
```

---

## Source 11: `support/fixtures/calculator/scenario_matrix_phase_a.json`

- SHA256: `27db6a344cc9808e53901f9174d30bd84106385000f179f06445d6fa8329d287`
- Size: `1927` bytes
- Lines: `56`
- Python parse: `NOT_PYTHON`

### Git provenance

- `2bec354ea00a` — 2026-06-02T15:52:03+03:00 — Expand local catalog calculation scenario coverage

### Current content

```json
[
  {
    "code": "bc_std_base_100",
    "brand_code": "printmaster_pl",
    "product_template_code": "business_card_standard",
    "material_code": "tintoretto_neve_300",
    "quantity": 100,
    "selected_operation_codes": [],
    "expected_currency": "EUR",
    "expected_total": "800.00",
    "expected_route_codes": ["guillotine_cut", "digital_print"],
    "expected_material_ref": "tintoretto_neve_300",
    "expected_actual_material_quantity": 105
  },
  {
    "code": "bc_std_foil_100",
    "brand_code": "printmaster_pl",
    "product_template_code": "business_card_standard",
    "material_code": "tintoretto_neve_300",
    "quantity": 100,
    "selected_operation_codes": ["foil"],
    "expected_currency": "EUR",
    "expected_total": "1100.00",
    "expected_route_codes": ["guillotine_cut", "digital_print", "foil"],
    "expected_material_ref": "tintoretto_neve_300",
    "expected_actual_material_quantity": 105
  },
  {
    "code": "bc_std_base_250",
    "brand_code": "printmaster_pl",
    "product_template_code": "business_card_standard",
    "material_code": "tintoretto_neve_300",
    "quantity": 250,
    "selected_operation_codes": [],
    "expected_currency": "EUR",
    "expected_route_codes": ["guillotine_cut", "digital_print"],
    "expected_material_ref": "tintoretto_neve_300",
    "min_actual_material_quantity": 250,
    "compare_to": "bc_std_base_100",
    "relation": "higher_total"
  },
  {
    "code": "bc_std_foil_250",
    "brand_code": "printmaster_pl",
    "product_template_code": "business_card_standard",
    "material_code": "tintoretto_neve_300",
    "quantity": 250,
    "selected_operation_codes": ["foil"],
    "expected_currency": "EUR",
    "expected_route_codes": ["guillotine_cut", "digital_print", "foil"],
    "expected_material_ref": "tintoretto_neve_300",
    "min_actual_material_quantity": 250,
    "compare_to": "bc_std_base_250",
    "relation": "higher_total"
  }
]
```

---

## Source 12: `support/tests/unit/test_calculation_scenario_matrix.py`

- SHA256: `e365a6840c91c4ba6e85cf5521093f5006ef0396877f262afe80dd0b6eacf671`
- Size: `4066` bytes
- Lines: `121`
- Python parse: `PASS`
- Functions: `_create_ready_draft`, `_load_scenarios`, `test_calculation_scenario_matrix_phase_a`, `test_scenario_matrix_fixture_is_valid_json`

### Git provenance

- `2bec354ea00a` — 2026-06-02T15:52:03+03:00 — Expand local catalog calculation scenario coverage

### Current content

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

---

## Source 13: `support/tests/unit/test_price_quote.py`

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

1. Which pricing/rule capabilities are actually live and evidenced by tests?
2. Which surfaces are Calculator-owned versus local projection/admin substrate?
3. Are Django pricing services and domain/pricing/core.py complementary, duplicated, or generation-separated?
4. Which docs/fixtures reflect current behavior versus historical intent?
5. What is the exact current B2B/B2C/segment-reference behavior?
6. Does any file assume canonical catalog/customer ownership that conflicts with current ecosystem boundaries?
7. Where exactly does the known `filtered_bulk_policy_update` gap begin and end?
8. Which items become REUSE / EXTEND / ADAPT / REPLACE / NEW candidates?

## Next

Return this packet for manual semantic classification. Do not mutate Calculator canonical files during P01 review.
