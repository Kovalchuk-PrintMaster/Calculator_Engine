# Calculator Engine L0 — P08-D Semantic Packet v0.1

## Packet identity

- Parent: `P08 django_admin_persistence_and_database_substrate`
- Packet: `P08-D django_management_commands_seed_and_sync_surfaces`
- Branch: `main`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Canonical mutation performed: `false`
- Primary command files: **6**
- Direct local supporting dependencies: **8**

## Safety boundary

No management command is executed by this packet builder. Mutation, transport and confirmation signals are inspected statically from tracked source only.

## Semantic review questions

1. Which commands are diagnostics, demo/bootstrap seeders, and live-sync/operator surfaces?
2. Which commands mutate Calculator-local persistence and which are read-only?
3. Are seed commands clearly demo/bootstrap-only, or could an operator reasonably mistake them for production-authoritative data loading?
4. Do seed commands use create/get_or_create/update_or_create, destructive replacement, delete, or broad update semantics?
5. Are seed commands idempotent under repeated invocation, and if so by which identity key?
6. Do seed commands create Library-origin-looking rows without Library provenance, thereby risking local/canonical ambiguity?
7. Does any seed command create Calculator-owned pricing policy that could be mistaken for current production pricing?
8. Does sync_catalog_from_library instantiate a direct Library HTTP client or other transport path that belongs to P09 reconciliation?
9. Does the sync command require explicit environment/configuration before external access?
10. Does the sync command expose dry-run, confirmation, since/incremental, or failure-reporting controls?
11. Does the sync command call the P04 run_catalog_sync orchestrator once, and therefore inherit its known double-execution/failure-state gaps?
12. Does diag_admin inspect state only, or can it mutate/create/delete anything?
13. Are any commands invoked automatically from startup, migrations, tests, Makefile, cron/systemd, CI, or other runtime surfaces?
14. Do command names/help text make their operator intent and safety boundary clear?
15. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW after semantic reconciliation?

## Command summaries

### `diag_admin`

- path: `apps/admin/catalog/management/commands/diag_admin.py`
- help: `Діагностика адмінки: які додатки/моделі підхоплені`
- methods: `["handle"]`
- parser_arguments: `[]`
- mutation_signal_count: **0**
- transport_signal_count: **0**
- safety_signal_count: **0**
- demo_marker: `false`
- seed_marker: `false`
- sync_marker: `false`
- direct_local_dependencies: `["apps/admin/catalog/__init__.py", "apps/admin/catalog/admin.py", "apps/admin/catalog/models.py"]`
- external_invocation_hits: `[]`

Mutation signals:

```json
{}
```

Transport signals:

```json
{}
```

Safety/guard signals:

```json
{}
```

### `seed_catalog_foundation`

- path: `apps/admin/catalog/management/commands/seed_catalog_foundation.py`
- help: `Seed base catalog foundation: categories, operation types, product types, templates.`
- methods: `["_seed_categories", "_seed_operations", "_seed_product_templates", "_seed_product_types", "handle"]`
- parser_arguments: `[]`
- mutation_signal_count: **7**
- transport_signal_count: **0**
- safety_signal_count: **0**
- demo_marker: `false`
- seed_marker: `true`
- sync_marker: `false`
- direct_local_dependencies: `["apps/admin/catalog/models.py", "apps/admin/catalog/utils/__init__.py"]`
- external_invocation_hits: `[]`

Mutation signals:

```json
{
  "\\.objects\\.update_or_create\\s*\\(": 5,
  "\\.update\\s*\\(": 1,
  "\\btransaction\\.atomic\\b": 1
}
```

Transport signals:

```json
{}
```

Safety/guard signals:

```json
{}
```

### `seed_catalog_i18n_demo`

- path: `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py`
- help: `Seed demo i18n translations for catalog foundation entities.`
- methods: `["_apply", "handle"]`
- parser_arguments: `[]`
- mutation_signal_count: **2**
- transport_signal_count: **0**
- safety_signal_count: **0**
- demo_marker: `true`
- seed_marker: `true`
- sync_marker: `false`
- direct_local_dependencies: `["apps/admin/catalog/models.py"]`
- external_invocation_hits: `[]`

Mutation signals:

```json
{
  "\\.save\\s*\\(": 1,
  "\\btransaction\\.atomic\\b": 1
}
```

Transport signals:

```json
{}
```

Safety/guard signals:

```json
{}
```

### `seed_catalog_pricing_demo`

- path: `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py`
- help: `Seed demo pricing for operations and sample material.`
- methods: `["handle"]`
- parser_arguments: `[]`
- mutation_signal_count: **3**
- transport_signal_count: **0**
- safety_signal_count: **0**
- demo_marker: `true`
- seed_marker: `true`
- sync_marker: `false`
- direct_local_dependencies: `["apps/admin/catalog/models.py"]`
- external_invocation_hits: `[]`

Mutation signals:

```json
{
  "\\.objects\\.update_or_create\\s*\\(": 2,
  "\\btransaction\\.atomic\\b": 1
}
```

Transport signals:

```json
{}
```

Safety/guard signals:

```json
{}
```

### `seed_ui_demo`

- path: `apps/admin/catalog/management/commands/seed_ui_demo.py`
- help: `Seed demo UI skins, brands, and brand template visibility.`
- methods: `["_seed_brands", "_seed_skins", "_seed_visibilities", "handle"]`
- parser_arguments: `[]`
- mutation_signal_count: **4**
- transport_signal_count: **0**
- safety_signal_count: **0**
- demo_marker: `true`
- seed_marker: `true`
- sync_marker: `false`
- direct_local_dependencies: `["apps/admin/catalog/models.py"]`
- external_invocation_hits: `[]`

Mutation signals:

```json
{
  "\\.objects\\.update_or_create\\s*\\(": 3,
  "\\btransaction\\.atomic\\b": 1
}
```

Transport signals:

```json
{}
```

Safety/guard signals:

```json
{}
```

### `sync_catalog_from_library`

- path: `apps/admin/catalog/management/commands/sync_catalog_from_library.py`
- help: `Sync catalog reference data from Library service`
- methods: `["add_arguments", "handle"]`
- parser_arguments: `[{"args": ["--source"], "kwargs": {"default": "fake", "choices": ["fake", "http"], "help": "Library source adapter"}}, {"args": ["--mode"], "kwargs": {"default": "full", "choices": ["full", "incremental"], "help": "Sync mode"}}, {"args": ["--since"], "kwargs": {"default": "", "help": "ISO datetime for incremental sync, e.g. 2026-05-19T10:00:00+00:00"}}]`
- mutation_signal_count: **1**
- transport_signal_count: **2**
- safety_signal_count: **1**
- demo_marker: `false`
- seed_marker: `false`
- sync_marker: `true`
- direct_local_dependencies: `["apps/admin/catalog/services/catalog_sync.py", "apps/admin/catalog/services/catalog_sync_alerts.py", "apps/admin/catalog/services/library_client_fake.py", "apps/admin/catalog/services/library_client_http.py"]`
- external_invocation_hits: `[]`

Mutation signals:

```json
{
  "\\brun_catalog_sync\\s*\\(": 1
}
```

Transport signals:

```json
{
  "notify_": 2
}
```

Safety/guard signals:

```json
{
  "--since": 1
}
```

# Primary command sources

## `apps/admin/catalog/management/commands/diag_admin.py`

- packet_role: `PRIMARY`
- sha256: `32c45b664e4bc998e4ad73ce8db9b7758c4565abf61c74c50b0485b68832b372`

```python
from django.apps import apps
from django.contrib import admin as dj
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Діагностика адмінки: які додатки/моделі підхоплені"

    def handle(self, *args, **opts):
        self.stdout.write("📦 INSTALLED APPS:")
        for a in apps.get_app_configs():
            self.stdout.write(f"  - {a.label} ({a.name})")

        dj.autodiscover()
        regs = sorted([m.__name__ for m in dj.site._registry])
        self.stdout.write("\n🧾 Зареєстровано в admin.site:")
        for r in regs:
            self.stdout.write(f"  - {r}")

        try:
            import catalog

            self.stdout.write(f"\n✅ catalog loaded from: {catalog.__file__}")
            import catalog.admin as cadmin

            self.stdout.write(f"✅ catalog.admin loaded from: {cadmin.__file__}")
            import catalog.models as cmodels

            upper = [x for x in dir(cmodels) if x[:1].isupper()]
            self.stdout.write(f"✅ catalog.models exported symbols: {upper}")
        except Exception as e:
            self.stderr.write(f"❌ Import error: {e}")

```

## `apps/admin/catalog/management/commands/seed_catalog_foundation.py`

- packet_role: `PRIMARY`
- sha256: `ca9587e025657d288da589036af5ce8a3a7e1276e31c8331fbf8cba4717ae6ff`

```python
from __future__ import annotations

from dataclasses import dataclass

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import (
    MaterialCategory,
    OperationType,
    ProductTemplate,
    ProductTemplateOperation,
    ProductType,
)
from catalog.utils import make_i18n_value


@dataclass(frozen=True, slots=True)
class CategorySeed:
    code: str
    name_uk: str
    description: str
    form_factor: str
    sort_order: int


@dataclass(frozen=True, slots=True)
class OperationSeed:
    code: str
    name_uk: str
    group: str
    handler_code: str
    description: str
    requires_setup: bool
    sort_order: int


@dataclass(frozen=True, slots=True)
class ProductTypeSeed:
    code: str
    name_uk: str
    description: str
    sort_order: int


@dataclass(frozen=True, slots=True)
class TemplateOperationSeed:
    operation_code: str
    is_required: bool
    is_optional: bool
    default_enabled: bool
    sequence_order: int


@dataclass(frozen=True, slots=True)
class ProductTemplateSeed:
    code: str
    name_uk: str
    product_type_code: str
    description: str
    sort_order: int
    allowed_material_categories_json: list[str]
    parameter_schema_json: dict
    ui_schema_json: dict
    route_profile: str
    pricing_profile: str
    operations: tuple[TemplateOperationSeed, ...]


CATEGORIES: tuple[CategorySeed, ...] = (
    CategorySeed(
        code="sheet_paper",
        name_uk="Листовий папір",
        description="Базові листові папери для друку.",
        form_factor="sheet",
        sort_order=10,
    ),
    CategorySeed(
        code="designer_cardstock",
        name_uk="Дизайнерський картон",
        description="Преміальні дизайнерські картони.",
        form_factor="sheet",
        sort_order=20,
    ),
    CategorySeed(
        code="self_adhesive_paper",
        name_uk="Самоклейний папір",
        description="Самоклейні паперові матеріали.",
        form_factor="sheet",
        sort_order=30,
    ),
    CategorySeed(
        code="self_adhesive_film",
        name_uk="Самоклейна плівка",
        description="Самоклейні плівки для друку та порізки.",
        form_factor="roll",
        sort_order=40,
    ),
    CategorySeed(
        code="banner",
        name_uk="Банер",
        description="Рулонні банерні матеріали.",
        form_factor="roll",
        sort_order=50,
    ),
)

OPERATIONS: tuple[OperationSeed, ...] = (
    OperationSeed(
        code="digital_print",
        name_uk="Цифровий друк",
        group="print",
        handler_code="digital_print",
        description="Базовий цифровий друк на листових матеріалах.",
        requires_setup=False,
        sort_order=10,
    ),
    OperationSeed(
        code="uv_print",
        name_uk="UV-друк",
        group="print",
        handler_code="uv_print",
        description="УФ-друк на твердих та спеціальних матеріалах.",
        requires_setup=True,
        sort_order=20,
    ),
    OperationSeed(
        code="eco_solvent_print",
        name_uk="Екосольвентний друк",
        group="print",
        handler_code="eco_solvent_print",
        description="Широкоформатний друк по рулонних матеріалах.",
        requires_setup=True,
        sort_order=30,
    ),
    OperationSeed(
        code="guillotine_cut",
        name_uk="Гільйотинна порізка",
        group="cutting",
        handler_code="guillotine_cut",
        description="Пряма листова порізка.",
        requires_setup=False,
        sort_order=40,
    ),
    OperationSeed(
        code="contour_cut",
        name_uk="Фігурна порізка",
        group="cutting",
        handler_code="contour_cut",
        description="Контурна/фігурна порізка.",
        requires_setup=True,
        sort_order=50,
    ),
    OperationSeed(
        code="lamination",
        name_uk="Ламінація",
        group="finishing",
        handler_code="lamination",
        description="Глянцева або матова ламінація.",
        requires_setup=False,
        sort_order=60,
    ),
    OperationSeed(
        code="foil",
        name_uk="Фольгування",
        group="finishing",
        handler_code="foil",
        description="Нанесення фольги на матеріал.",
        requires_setup=True,
        sort_order=70,
    ),
    OperationSeed(
        code="emboss",
        name_uk="Тиснення",
        group="finishing",
        handler_code="emboss",
        description="Конгревне або блинтове тиснення.",
        requires_setup=True,
        sort_order=80,
    ),
    OperationSeed(
        code="crease",
        name_uk="Біговка",
        group="finishing",
        handler_code="crease",
        description="Підготовка до згину.",
        requires_setup=False,
        sort_order=90,
    ),
)

PRODUCT_TYPES: tuple[ProductTypeSeed, ...] = (
    ProductTypeSeed(
        code="business_card",
        name_uk="Візитка",
        description="Базовий тип для візиток.",
        sort_order=10,
    ),
    ProductTypeSeed(
        code="flyer",
        name_uk="Флаєр",
        description="Листовий рекламний виріб.",
        sort_order=20,
    ),
    ProductTypeSeed(
        code="poster",
        name_uk="Постер",
        description="Плакат або афіша.",
        sort_order=30,
    ),
    ProductTypeSeed(
        code="sticker",
        name_uk="Наклейка",
        description="Самоклейний виріб.",
        sort_order=40,
    ),
)

PRODUCT_TEMPLATES: tuple[ProductTemplateSeed, ...] = (
    ProductTemplateSeed(
        code="business_card_standard",
        name_uk="Візитка стандарт",
        product_type_code="business_card",
        description="Базова конфігурація візитки.",
        sort_order=10,
        allowed_material_categories_json=["sheet_paper", "designer_cardstock"],
        parameter_schema_json={
            "quantity": {"type": "integer", "min": 1},
            "print_mode": {"type": "string"},
        },
        ui_schema_json={"group": "cards"},
        route_profile="flat_sheet_print",
        pricing_profile="flat_sheet_simple",
        operations=(
            TemplateOperationSeed("guillotine_cut", True, False, True, 10),
            TemplateOperationSeed("digital_print", False, True, True, 20),
            TemplateOperationSeed("uv_print", False, True, False, 30),
            TemplateOperationSeed("lamination", False, True, False, 40),
            TemplateOperationSeed("foil", False, True, False, 50),
            TemplateOperationSeed("emboss", False, True, False, 60),
        ),
    ),
    ProductTemplateSeed(
        code="flyer_standard",
        name_uk="Флаєр стандарт",
        product_type_code="flyer",
        description="Базова конфігурація флаєра.",
        sort_order=20,
        allowed_material_categories_json=["sheet_paper"],
        parameter_schema_json={
            "quantity": {"type": "integer", "min": 1},
            "print_mode": {"type": "string"},
        },
        ui_schema_json={"group": "leaflets"},
        route_profile="flat_sheet_print",
        pricing_profile="flat_sheet_simple",
        operations=(
            TemplateOperationSeed("guillotine_cut", True, False, True, 10),
            TemplateOperationSeed("digital_print", False, True, True, 20),
            TemplateOperationSeed("uv_print", False, True, False, 30),
            TemplateOperationSeed("lamination", False, True, False, 40),
        ),
    ),
    ProductTemplateSeed(
        code="poster_standard",
        name_uk="Постер стандарт",
        product_type_code="poster",
        description="Базова конфігурація постера.",
        sort_order=30,
        allowed_material_categories_json=["sheet_paper", "banner", "self_adhesive_film"],
        parameter_schema_json={
            "quantity": {"type": "integer", "min": 1},
            "print_mode": {"type": "string"},
        },
        ui_schema_json={"group": "wide_format"},
        route_profile="poster_print",
        pricing_profile="poster_simple",
        operations=(
            TemplateOperationSeed("guillotine_cut", True, False, True, 10),
            TemplateOperationSeed("digital_print", False, True, False, 20),
            TemplateOperationSeed("uv_print", False, True, False, 30),
            TemplateOperationSeed("eco_solvent_print", False, True, True, 40),
            TemplateOperationSeed("lamination", False, True, False, 50),
        ),
    ),
    ProductTemplateSeed(
        code="sticker_sheet_standard",
        name_uk="Наклейка листова стандарт",
        product_type_code="sticker",
        description="Базова конфігурація наклейки.",
        sort_order=40,
        allowed_material_categories_json=["self_adhesive_paper", "self_adhesive_film"],
        parameter_schema_json={
            "quantity": {"type": "integer", "min": 1},
            "print_mode": {"type": "string"},
        },
        ui_schema_json={"group": "stickers"},
        route_profile="sticker_sheet",
        pricing_profile="sticker_simple",
        operations=(
            TemplateOperationSeed("contour_cut", True, False, True, 10),
            TemplateOperationSeed("digital_print", False, True, True, 20),
            TemplateOperationSeed("uv_print", False, True, False, 30),
            TemplateOperationSeed("lamination", False, True, False, 40),
        ),
    ),
)


class Command(BaseCommand):
    help = "Seed base catalog foundation: categories, operation types, product types, templates."

    @transaction.atomic
    def handle(self, *args, **options):
        created_categories = self._seed_categories()
        created_operations = self._seed_operations()
        created_product_types = self._seed_product_types()
        created_templates, created_template_operations = self._seed_product_templates()

        self.stdout.write(self.style.SUCCESS("✅ Catalog foundation seeded"))
        self.stdout.write(
            f"   Categories: {created_categories} created/updated\n"
            f"   Operations: {created_operations} created/updated\n"
            f"   Product types: {created_product_types} created/updated\n"
            f"   Templates: {created_templates} created/updated\n"
            f"   Template operations: {created_template_operations} created/updated"
        )

    def _seed_categories(self) -> int:
        counter = 0
        for item in CATEGORIES:
            MaterialCategory.objects.update_or_create(
                code=item.code,
                defaults={
                    "name_uk": item.name_uk,
                    "name_i18n": make_i18n_value("uk", item.name_uk),
                    "description": item.description,
                    "description_i18n": make_i18n_value("uk", item.description),
                    "form_factor": item.form_factor,
                    "active": True,
                    "sort_order": item.sort_order,
                },
            )
            counter += 1
        return counter

    def _seed_operations(self) -> int:
        counter = 0
        for item in OPERATIONS:
            OperationType.objects.update_or_create(
                code=item.code,
                defaults={
                    "name_uk": item.name_uk,
                    "name_i18n": make_i18n_value("uk", item.name_uk),
                    "group": item.group,
                    "handler_code": item.handler_code,
                    "description": item.description,
                    "description_i18n": make_i18n_value("uk", item.description),
                    "requires_setup": item.requires_setup,
                    "active": True,
                    "sort_order": item.sort_order,
                },
            )
            counter += 1
        return counter

    def _seed_product_types(self) -> int:
        counter = 0
        for item in PRODUCT_TYPES:
            ProductType.objects.update_or_create(
                code=item.code,
                defaults={
                    "name_uk": item.name_uk,
                    "name_i18n": make_i18n_value("uk", item.name_uk),
                    "description": item.description,
                    "description_i18n": make_i18n_value("uk", item.description),
                    "active": True,
                    "sort_order": item.sort_order,
                },
            )
            counter += 1
        return counter

    def _seed_product_templates(self) -> tuple[int, int]:
        template_counter = 0
        template_operation_counter = 0

        operations_by_code = {
            item.code: item
            for item in OperationType.objects.filter(active=True)
        }
        product_types_by_code = {
            item.code: item
            for item in ProductType.objects.filter(active=True)
        }

        for item in PRODUCT_TEMPLATES:
            product_type = product_types_by_code[item.product_type_code]

            template, _ = ProductTemplate.objects.update_or_create(
                code=item.code,
                defaults={
                    "name_uk": item.name_uk,
                    "name_i18n": make_i18n_value("uk", item.name_uk),
                    "product_type": product_type,
                    "description": item.description,
                    "description_i18n": make_i18n_value("uk", item.description),
                    "active": True,
                    "sort_order": item.sort_order,
                    "allowed_material_categories_json": item.allowed_material_categories_json,
                    "parameter_schema_json": item.parameter_schema_json,
                    "ui_schema_json": item.ui_schema_json,
                    "route_profile": item.route_profile,
                    "pricing_profile": item.pricing_profile,
                },
            )
            template_counter += 1

            operation_codes: list[str] = []
            for op_item in item.operations:
                operation = operations_by_code[op_item.operation_code]
                operation_codes.append(op_item.operation_code)

                ProductTemplateOperation.objects.update_or_create(
                    product_template=template,
                    operation_type=operation,
                    defaults={
                        "is_required": op_item.is_required,
                        "is_optional": op_item.is_optional,
                        "default_enabled": op_item.default_enabled,
                        "sequence_order": op_item.sequence_order,
                        "constraints_json": {},
                        "active": True,
                    },
                )
                template_operation_counter += 1

            ProductTemplateOperation.objects.filter(
                product_template=template
            ).exclude(
                operation_type__code__in=operation_codes
            ).update(active=False)

        return template_counter, template_operation_counter
```

## `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py`

- packet_role: `PRIMARY`
- sha256: `5c9822af6a859eb1687efcacbe2ac0a90dc8d1b3f98a98fca7f97446d7c46a62`

```python
from __future__ import annotations

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import Material, MaterialCategory, OperationType, ProductTemplate, ProductType


PRODUCT_TYPE_I18N = {
    "business_card": {
        "name_i18n": {
            "uk": "Візитка",
            "en": "Business Card",
            "pl": "Wizytówka",
            "de": "Visitenkarte",
        },
        "description_i18n": {
            "uk": "Базовий тип для візиток.",
            "en": "Base type for business cards.",
            "pl": "Bazowy typ dla wizytówek.",
            "de": "Basistyp für Visitenkarten.",
        },
    },
    "flyer": {
        "name_i18n": {
            "uk": "Флаєр",
            "en": "Flyer",
            "pl": "Ulotka",
            "de": "Flyer",
        },
        "description_i18n": {
            "uk": "Листовий рекламний виріб.",
            "en": "Leaf advertising product.",
            "pl": "Arkuszowy produkt reklamowy.",
            "de": "Werbeprodukt im Bogenformat.",
        },
    },
    "poster": {
        "name_i18n": {
            "uk": "Постер",
            "en": "Poster",
            "pl": "Plakat",
            "de": "Poster",
        },
        "description_i18n": {
            "uk": "Плакат або афіша.",
            "en": "Poster or billboard print.",
            "pl": "Plakat lub afisz.",
            "de": "Poster oder Aushang.",
        },
    },
    "sticker": {
        "name_i18n": {
            "uk": "Наклейка",
            "en": "Sticker",
            "pl": "Naklejka",
            "de": "Aufkleber",
        },
        "description_i18n": {
            "uk": "Самоклейний виріб.",
            "en": "Self-adhesive product.",
            "pl": "Produkt samoprzylepny.",
            "de": "Selbstklebendes Produkt.",
        },
    },
}

MATERIAL_CATEGORY_I18N = {
    "sheet_paper": {
        "name_i18n": {
            "uk": "Листовий папір",
            "en": "Sheet Paper",
            "pl": "Papier arkuszowy",
            "de": "Bogenpapier",
        },
        "description_i18n": {
            "uk": "Базові листові папери для друку.",
            "en": "Basic sheet papers for printing.",
            "pl": "Podstawowe papiery arkuszowe do druku.",
            "de": "Grundlegende Bogenpapiere zum Drucken.",
        },
    },
    "designer_cardstock": {
        "name_i18n": {
            "uk": "Дизайнерський картон",
            "en": "Designer Cardstock",
            "pl": "Karton ozdobny",
            "de": "Designer-Karton",
        },
        "description_i18n": {
            "uk": "Преміальні дизайнерські картони.",
            "en": "Premium designer cardstocks.",
            "pl": "Premium kartony ozdobne.",
            "de": "Premium-Designer-Kartons.",
        },
    },
    "self_adhesive_paper": {
        "name_i18n": {
            "uk": "Самоклейний папір",
            "en": "Self-Adhesive Paper",
            "pl": "Papier samoprzylepny",
            "de": "Selbstklebendes Papier",
        },
        "description_i18n": {
            "uk": "Самоклейні паперові матеріали.",
            "en": "Self-adhesive paper materials.",
            "pl": "Samoprzylepne materiały papierowe.",
            "de": "Selbstklebende Papiermaterialien.",
        },
    },
    "self_adhesive_film": {
        "name_i18n": {
            "uk": "Самоклейна плівка",
            "en": "Self-Adhesive Film",
            "pl": "Folia samoprzylepna",
            "de": "Selbstklebefolie",
        },
        "description_i18n": {
            "uk": "Самоклейні плівки для друку та порізки.",
            "en": "Self-adhesive films for printing and cutting.",
            "pl": "Folie samoprzylepne do druku i cięcia.",
            "de": "Selbstklebefolien für Druck und Zuschnitt.",
        },
    },
    "banner": {
        "name_i18n": {
            "uk": "Банер",
            "en": "Banner",
            "pl": "Baner",
            "de": "Banner",
        },
        "description_i18n": {
            "uk": "Рулонні банерні матеріали.",
            "en": "Roll banner materials.",
            "pl": "Materiały banerowe w rolkach.",
            "de": "Banner-Materialien auf Rollen.",
        },
    },
}

OPERATION_TYPE_I18N = {
    "digital_print": {
        "name_i18n": {
            "uk": "Цифровий друк",
            "en": "Digital Print",
            "pl": "Druk cyfrowy",
            "de": "Digitaldruck",
        },
        "description_i18n": {
            "uk": "Базовий цифровий друк на листових матеріалах.",
            "en": "Basic digital printing on sheet materials.",
            "pl": "Podstawowy druk cyfrowy na materiałach arkuszowych.",
            "de": "Grundlegender Digitaldruck auf Bogenmaterialien.",
        },
    },
    "uv_print": {
        "name_i18n": {
            "uk": "UV-друк",
            "en": "UV Print",
            "pl": "Druk UV",
            "de": "UV-Druck",
        },
        "description_i18n": {
            "uk": "УФ-друк на твердих та спеціальних матеріалах.",
            "en": "UV printing on rigid and specialty materials.",
            "pl": "Druk UV na materiałach sztywnych i specjalnych.",
            "de": "UV-Druck auf starren und Spezialmaterialien.",
        },
    },
    "eco_solvent_print": {
        "name_i18n": {
            "uk": "Екосольвентний друк",
            "en": "Eco-Solvent Print",
            "pl": "Druk ekosolwentowy",
            "de": "Eco-Solvent-Druck",
        },
        "description_i18n": {
            "uk": "Широкоформатний друк по рулонних матеріалах.",
            "en": "Wide-format printing on roll materials.",
            "pl": "Druk wielkoformatowy na materiałach rolowych.",
            "de": "Großformatdruck auf Rollenmaterialien.",
        },
    },
    "guillotine_cut": {
        "name_i18n": {
            "uk": "Гільйотинна порізка",
            "en": "Guillotine Cut",
            "pl": "Cięcie gilotynowe",
            "de": "Guillotineschnitt",
        },
        "description_i18n": {
            "uk": "Пряма листова порізка.",
            "en": "Straight sheet cutting.",
            "pl": "Proste cięcie arkuszy.",
            "de": "Gerader Bogenschnitt.",
        },
    },
    "contour_cut": {
        "name_i18n": {
            "uk": "Фігурна порізка",
            "en": "Contour Cut",
            "pl": "Cięcie konturowe",
            "de": "Konturschnitt",
        },
        "description_i18n": {
            "uk": "Контурна/фігурна порізка.",
            "en": "Contour or shape cutting.",
            "pl": "Cięcie konturowe lub kształtowe.",
            "de": "Kontur- oder Formschnitt.",
        },
    },
    "lamination": {
        "name_i18n": {
            "uk": "Ламінація",
            "en": "Lamination",
            "pl": "Laminacja",
            "de": "Laminierung",
        },
        "description_i18n": {
            "uk": "Глянцева або матова ламінація.",
            "en": "Gloss or matte lamination.",
            "pl": "Laminacja błyszcząca lub matowa.",
            "de": "Glanz- oder Mattlaminierung.",
        },
    },
    "foil": {
        "name_i18n": {
            "uk": "Фольгування",
            "en": "Foil Stamping",
            "pl": "Złocenie folią",
            "de": "Folienprägung",
        },
        "description_i18n": {
            "uk": "Нанесення фольги на матеріал.",
            "en": "Applying foil to material.",
            "pl": "Nakładanie folii na materiał.",
            "de": "Aufbringen von Folie auf das Material.",
        },
    },
    "emboss": {
        "name_i18n": {
            "uk": "Тиснення",
            "en": "Embossing",
            "pl": "Tłoczenie",
            "de": "Prägung",
        },
        "description_i18n": {
            "uk": "Конгревне або блинтове тиснення.",
            "en": "Raised or blind embossing.",
            "pl": "Tłoczenie wypukłe lub ślepe.",
            "de": "Relief- oder Blindprägung.",
        },
    },
    "crease": {
        "name_i18n": {
            "uk": "Біговка",
            "en": "Creasing",
            "pl": "Bigowanie",
            "de": "Rillen",
        },
        "description_i18n": {
            "uk": "Підготовка до згину.",
            "en": "Preparation for folding.",
            "pl": "Przygotowanie do składania.",
            "de": "Vorbereitung zum Falzen.",
        },
    },
}

PRODUCT_TEMPLATE_I18N = {
    "business_card_standard": {
        "name_i18n": {
            "uk": "Візитка стандарт",
            "en": "Business Card Standard",
            "pl": "Wizytówka standard",
            "de": "Visitenkarte Standard",
        },
        "description_i18n": {
            "uk": "Базова конфігурація візитки.",
            "en": "Basic business card configuration.",
            "pl": "Podstawowa konfiguracja wizytówki.",
            "de": "Grundkonfiguration der Visitenkarte.",
        },
    },
    "flyer_standard": {
        "name_i18n": {
            "uk": "Флаєр стандарт",
            "en": "Flyer Standard",
            "pl": "Ulotka standard",
            "de": "Flyer Standard",
        },
        "description_i18n": {
            "uk": "Базова конфігурація флаєра.",
            "en": "Basic flyer configuration.",
            "pl": "Podstawowa konfiguracja ulotki.",
            "de": "Grundkonfiguration des Flyers.",
        },
    },
    "poster_standard": {
        "name_i18n": {
            "uk": "Постер стандарт",
            "en": "Poster Standard",
            "pl": "Plakat standard",
            "de": "Poster Standard",
        },
        "description_i18n": {
            "uk": "Базова конфігурація постера.",
            "en": "Basic poster configuration.",
            "pl": "Podstawowa konfiguracja plakatu.",
            "de": "Grundkonfiguration des Posters.",
        },
    },
    "sticker_sheet_standard": {
        "name_i18n": {
            "uk": "Наклейка листова стандарт",
            "en": "Sheet Sticker Standard",
            "pl": "Naklejka arkuszowa standard",
            "de": "Bogenaufkleber Standard",
        },
        "description_i18n": {
            "uk": "Базова конфігурація наклейки.",
            "en": "Basic sticker configuration.",
            "pl": "Podstawowa konfiguracja naklejki.",
            "de": "Grundkonfiguration des Aufklebers.",
        },
    },
}

MATERIAL_I18N = {
    "tintoretto_neve_300": {
        "name_i18n": {
            "uk": "Tintoretto Neve 300",
            "en": "Tintoretto Neve 300",
            "pl": "Tintoretto Neve 300",
            "de": "Tintoretto Neve 300",
        },
    },
}


class Command(BaseCommand):
    help = "Seed demo i18n translations for catalog foundation entities."

    @transaction.atomic
    def handle(self, *args, **options):
        updated = 0

        updated += self._apply(ProductType, PRODUCT_TYPE_I18N)
        updated += self._apply(MaterialCategory, MATERIAL_CATEGORY_I18N)
        updated += self._apply(OperationType, OPERATION_TYPE_I18N)
        updated += self._apply(ProductTemplate, PRODUCT_TEMPLATE_I18N)
        updated += self._apply(Material, MATERIAL_I18N)

        self.stdout.write(self.style.SUCCESS(f"✅ Catalog i18n demo seeded: {updated} updated"))

    def _apply(self, model, data: dict[str, dict]) -> int:
        counter = 0
        for code, payload in data.items():
            obj = model.objects.filter(code=code).first()
            if obj is None:
                continue

            for field_name, field_value in payload.items():
                setattr(obj, field_name, field_value)

            obj.save(update_fields=list(payload.keys()))
            counter += 1
        return counter
```

## `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py`

- packet_role: `PRIMARY`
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

## `apps/admin/catalog/management/commands/seed_ui_demo.py`

- packet_role: `PRIMARY`
- sha256: `f07ac600b5c1326c969ea768fdceef40be12e97de75dade3e4a53d91669d6693`

```python
from __future__ import annotations

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import ProductTemplate, UiBrand, UiBrandProductTemplateVisibility, UiSkin


SKINS = (
    {
        "code": "light_default",
        "name": "Light Default",
        "theme_json": {"mode": "light", "accent": "blue"},
        "sort_order": 10,
    },
    {
        "code": "light_poland",
        "name": "Light Poland",
        "theme_json": {"mode": "light", "accent": "red"},
        "sort_order": 20,
    },
)

BRANDS = (
    {
        "code": "printmaster_global",
        "name": "PrintMaster Global",
        "region_code": "GLOBAL",
        "default_locale": "en",
        "default_currency": "USD",
        "default_skin_code": "light_default",
        "sort_order": 10,
    },
    {
        "code": "printmaster_ua",
        "name": "PrintMaster Ukraine",
        "region_code": "UA",
        "default_locale": "uk",
        "default_currency": "EUR",
        "default_skin_code": "light_default",
        "sort_order": 20,
    },
    {
        "code": "printmaster_pl",
        "name": "PrintMaster Poland",
        "region_code": "PL",
        "default_locale": "pl",
        "default_currency": "EUR",
        "default_skin_code": "light_poland",
        "sort_order": 30,
    },
)

VISIBILITIES = (
    ("printmaster_global", "business_card_standard", True, True, 10),
    ("printmaster_global", "flyer_standard", True, True, 20),
    ("printmaster_global", "poster_standard", True, True, 30),
    ("printmaster_ua", "business_card_standard", True, True, 10),
    ("printmaster_ua", "flyer_standard", True, True, 20),
    ("printmaster_ua", "sticker_sheet_standard", True, True, 30),
    ("printmaster_pl", "business_card_standard", True, True, 10),
    ("printmaster_pl", "flyer_standard", True, True, 20),
)


class Command(BaseCommand):
    help = "Seed demo UI skins, brands, and brand template visibility."

    @transaction.atomic
    def handle(self, *args, **options):
        self._seed_skins()
        self._seed_brands()
        self._seed_visibilities()
        self.stdout.write(self.style.SUCCESS("✅ UI demo seeded"))

    def _seed_skins(self) -> None:
        for item in SKINS:
            UiSkin.objects.update_or_create(
                code=item["code"],
                defaults={
                    "name": item["name"],
                    "theme_json": item["theme_json"],
                    "active": True,
                    "sort_order": item["sort_order"],
                },
            )

    def _seed_brands(self) -> None:
        for item in BRANDS:
            skin = UiSkin.objects.get(code=item["default_skin_code"])
            UiBrand.objects.update_or_create(
                code=item["code"],
                defaults={
                    "name": item["name"],
                    "region_code": item["region_code"],
                    "default_locale": item["default_locale"],
                    "default_currency": item["default_currency"],
                    "default_skin": skin,
                    "settings_json": {},
                    "active": True,
                    "sort_order": item["sort_order"],
                },
            )

    def _seed_visibilities(self) -> None:
        for brand_code, template_code, is_visible, default_enabled, sort_order in VISIBILITIES:
            brand = UiBrand.objects.get(code=brand_code)
            template = ProductTemplate.objects.get(code=template_code)

            UiBrandProductTemplateVisibility.objects.update_or_create(
                brand=brand,
                product_template=template,
                defaults={
                    "is_visible": is_visible,
                    "default_enabled": default_enabled,
                    "active": True,
                    "sort_order": sort_order,
                },
            )
```

## `apps/admin/catalog/management/commands/sync_catalog_from_library.py`

- packet_role: `PRIMARY`
- sha256: `e9b2586af2ec16a9121d2b2d323eb1fd2b5078e7c99a3fb97cbb4b53a5b70598`

```python
from __future__ import annotations

from datetime import datetime

from django.core.management.base import BaseCommand

from catalog.services.catalog_sync import run_catalog_sync
from catalog.services.catalog_sync_alerts import notify_catalog_sync_issues
from catalog.services.library_client_fake import FakeLibraryCatalogClient
from catalog.services.library_client_http import LibraryHttpClient


class Command(BaseCommand):
    help = "Sync catalog reference data from Library service"

    def add_arguments(self, parser):
        parser.add_argument(
            "--source",
            default="fake",
            choices=["fake", "http"],
            help="Library source adapter",
        )
        parser.add_argument(
            "--mode",
            default="full",
            choices=["full", "incremental"],
            help="Sync mode",
        )
        parser.add_argument(
            "--since",
            default="",
            help="ISO datetime for incremental sync, e.g. 2026-05-19T10:00:00+00:00",
        )

    def handle(self, *args, **options):
        source = options["source"]
        mode = options["mode"]
        since_raw = options["since"].strip()

        since = datetime.fromisoformat(since_raw) if since_raw else None

        if source == "fake":
            client = FakeLibraryCatalogClient()
        elif source == "http":
            client = LibraryHttpClient()
        else:
            raise ValueError(f"Unsupported source: {source}")

        run = run_catalog_sync(client=client, sync_mode=mode, since=since)
        notify_catalog_sync_issues(run)

        self.stdout.write(self.style.SUCCESS("✅ Catalog sync completed"))
        self.stdout.write(
            f"Run: {run.public_id} | status={run.status} | "
            f"created={run.created_count} updated={run.updated_count} "
            f"skipped={run.skipped_count} errors={run.error_count}"
        )
```

# Direct local supporting dependencies

Only one direct import hop is included. These files remain primary evidence for their own packets.

## `apps/admin/catalog/__init__.py`

- packet_role: `SUPPORTING_DIRECT_IMPORT`
- sha256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

```python

```

## `apps/admin/catalog/admin.py`

- packet_role: `SUPPORTING_DIRECT_IMPORT`
- sha256: `8500afe9a10a6107ceb0dd7961c75ec4157fa742853d99bbfdfa585df37fe652`

```python
"""Catalog admin entrypoint."""

from .admin import *  # noqa: F401,F403
```

## `apps/admin/catalog/models.py`

- packet_role: `SUPPORTING_DIRECT_IMPORT`
- sha256: `166e5fb1c595ea98834dc2dcbc19eadffb22aa07f31125f1e712e6280a13991a`

```python
"""
Єдина точка входу для моделей каталогу.

Автоматично імпортує всі модулі з `models_catalog`
і експортує всі Django-моделі в namespace `catalog.models`.

Після цього в admin-модулях можна робити:
    from ..models import Size, ProductKind
"""

from __future__ import annotations

import importlib
import inspect
import pkgutil

from django.db import models as django_models

from . import models_catalog as _models_catalog

__all__: list[str] = []


def _is_django_model(obj: object) -> bool:
    """Перевіряє, чи об'єкт є класом Django-моделі."""
    return (
        inspect.isclass(obj)
        and issubclass(obj, django_models.Model)
        and obj is not django_models.Model
    )


for _info in pkgutil.iter_modules(
    _models_catalog.__path__,
    _models_catalog.__name__ + ".",
):
    _module = importlib.import_module(_info.name)

    for _name, _value in vars(_module).items():
        if not _is_django_model(_value):
            continue

        if _name in globals() and globals()[_name] is not _value:
            raise RuntimeError(f"Duplicate model export detected in catalog.models: {_name}")

        globals()[_name] = _value
        __all__.append(_name)

```

## `apps/admin/catalog/services/catalog_sync.py`

- packet_role: `SUPPORTING_DIRECT_IMPORT`
- sha256: `f56d252f28ce2dea90c48289402d10500adf016e92632353e9752fd4bc3988a4`

```python
from __future__ import annotations

from dataclasses import dataclass
from pdb import run
from django.utils import timezone
from datetime import datetime

from catalog.models import (
    CatalogSyncIssue,
    CatalogSyncRun,
    Material,
    MaterialCategory,
    OperationType,
    ProductTemplate,
    ProductType,
    UiBrand,
    UiSkin,
)
from catalog.models_catalog.model_sync_metadata import SyncSourceSystem


@dataclass(frozen=True, slots=True)
class CatalogSyncStats:
    created: int = 0
    updated: int = 0
    skipped: int = 0
    errors: int = 0


def _merge_name_uk(name_i18n: dict, fallback: str) -> str:
    return name_i18n.get("uk") or name_i18n.get("en") or fallback


def sync_material_categories(*, run: CatalogSyncRun, client, since: datetime | None = None) -> CatalogSyncStats:
    created = updated = skipped = errors = 0

    for item in client.fetch_material_categories(since=since):
        try:
            obj = MaterialCategory.objects.filter(code=item.code).first()
            defaults = {
                "name_uk": _merge_name_uk(item.name_i18n, item.code),
                "name_i18n": item.name_i18n,
                "description_i18n": item.description_i18n,
                "form_factor": item.form_factor,
                "active": item.active,
                "external_id": item.external_id,
                "source_system": SyncSourceSystem.LIBRARY,
                "source_updated_at": item.updated_at,
            }

            if obj is None:
                MaterialCategory.objects.create(code=item.code, **defaults)
                created += 1
            else:
                changed = False
                for field, value in defaults.items():
                    if getattr(obj, field) != value:
                        setattr(obj, field, value)
                        changed = True
                if changed:
                    obj.save()
                    updated += 1
                else:
                    skipped += 1
        except Exception as exc:
            CatalogSyncIssue.objects.create(
                run=run,
                entity_type="material_category",
                external_id=item.external_id,
                code="sync_error",
                message=str(exc),
                payload_json={"code": item.code},
            )
            errors += 1

    return CatalogSyncStats(created, updated, skipped, errors)


def sync_operation_types(*, run: CatalogSyncRun, client, since: datetime | None = None) -> CatalogSyncStats:
    created = updated = skipped = errors = 0

    for item in client.fetch_operation_types():
        try:
            obj = OperationType.objects.filter(code=item.code).first()
            defaults = {
                "name_uk": _merge_name_uk(item.name_i18n, item.code),
                "name_i18n": item.name_i18n,
                "description_i18n": item.description_i18n,
                "group": item.group,
                "handler_code": item.handler_code,
                "requires_setup": item.requires_setup,
                "active": item.active,
                "sort_order": item.sort_order,
                "external_id": item.external_id,
                "source_system": SyncSourceSystem.LIBRARY,
                "source_updated_at": item.updated_at,
            }

            if obj is None:
                OperationType.objects.create(code=item.code, **defaults)
                created += 1
            else:
                changed = False
                for field, value in defaults.items():
                    if getattr(obj, field) != value:
                        setattr(obj, field, value)
                        changed = True
                if changed:
                    obj.save()
                    updated += 1
                else:
                    skipped += 1
        except Exception as exc:
            CatalogSyncIssue.objects.create(
                run=run,
                entity_type="operation_type",
                external_id=item.external_id,
                code="sync_error",
                message=str(exc),
                payload_json={"code": item.code},
            )
            errors += 1

    return CatalogSyncStats(created, updated, skipped, errors)


def sync_materials(*, run: CatalogSyncRun, client, since: datetime | None = None) -> CatalogSyncStats:
    created = updated = skipped = errors = 0

    for item in client.fetch_materials(since=since):
        try:
            category = MaterialCategory.objects.get(code=item.category_code)

            obj = Material.objects.filter(code=item.code).first()
            defaults = {
                "name_uk": _merge_name_uk(item.name_i18n, item.code),
                "name_i18n": item.name_i18n,
                "category": category,
                "form_factor": item.form_factor,
                "density_gsm": item.density_gsm,
                "is_printable": item.is_printable,
                "active": item.active,
                "external_id": item.external_id,
                "source_system": SyncSourceSystem.LIBRARY,
                "source_updated_at": item.updated_at,
            }

            if obj is None:
                Material.objects.create(code=item.code, **defaults)
                created += 1
            else:
                changed = False
                for field, value in defaults.items():
                    if getattr(obj, field) != value:
                        setattr(obj, field, value)
                        changed = True
                if changed:
                    obj.save()
                    updated += 1
                else:
                    skipped += 1
        except Exception as exc:
            CatalogSyncIssue.objects.create(
                run=run,
                entity_type="material",
                external_id=item.external_id,
                code="sync_error",
                message=str(exc),
                payload_json={"code": item.code, "category_code": item.category_code},
            )
            errors += 1

    return CatalogSyncStats(created, updated, skipped, errors)


def run_catalog_sync(
    *,
    client,
    sync_mode: str = "full",
    since: datetime | None = None,
    ) -> CatalogSyncRun:

    run = CatalogSyncRun.objects.create(
        source_system="library",
        sync_mode=sync_mode,
        status=CatalogSyncRun.Status.STARTED,
        meta_json={
            "since": since.isoformat() if since else None,
        },
    )

    total_created = total_updated = total_skipped = total_errors = 0

    for func in (
        sync_material_categories,
        sync_operation_types,
        sync_materials,
        sync_ui_brands,
        sync_product_types,
        sync_product_templates,
        ):
        stats = func(run=run, client=client, since=since)
        
    
        
        stats = func(run=run, client=client, since=since)
        total_created += stats.created
        total_updated += stats.updated
        total_skipped += stats.skipped
        total_errors += stats.errors

    

    run.created_count = total_created
    run.updated_count = total_updated
    run.skipped_count = total_skipped
    run.error_count = total_errors
    run.finished_at = timezone.now()
    run.status = (
        CatalogSyncRun.Status.PARTIAL if total_errors else CatalogSyncRun.Status.SUCCESS
    )
    run.save(
    update_fields=[
        "created_count",
        "updated_count",
        "skipped_count",
        "error_count",
        "finished_at",
        "status",
        ]
    )

    
    return run

def sync_ui_brands(*, run: CatalogSyncRun, client, since: datetime | None = None) -> CatalogSyncStats:
    created = updated = skipped = errors = 0

    for item in client.fetch_ui_brands(since=since):
        try:
            default_skin = UiSkin.objects.get(code=item.default_skin_code)

            obj = UiBrand.objects.filter(code=item.code).first()
            defaults = {
                "name": item.name,
                "region_code": item.region_code,
                "default_locale": item.default_locale,
                "default_currency": item.default_currency,
                "default_skin": default_skin,
                "active": item.active,
                "external_id": item.external_id,
                "source_system": SyncSourceSystem.LIBRARY,
                "source_updated_at": item.updated_at,
            }

            if obj is None:
                UiBrand.objects.create(code=item.code, **defaults)
                created += 1
            else:
                changed = False
                for field, value in defaults.items():
                    if getattr(obj, field) != value:
                        setattr(obj, field, value)
                        changed = True
                if changed:
                    obj.save()
                    updated += 1
                else:
                    skipped += 1
        except Exception as exc:
            CatalogSyncIssue.objects.create(
                run=run,
                entity_type="ui_brand",
                external_id=item.external_id,
                code="sync_error",
                message=str(exc),
                payload_json={"code": item.code},
            )
            errors += 1

    return CatalogSyncStats(created, updated, skipped, errors)


def sync_product_types(*, run: CatalogSyncRun, client, since: datetime | None = None) -> CatalogSyncStats:
    created = updated = skipped = errors = 0

    for item in client.fetch_product_types():
        try:
            obj = ProductType.objects.filter(code=item.code).first()
            defaults = {
                "name_uk": _merge_name_uk(item.name_i18n, item.code),
                "name_i18n": item.name_i18n,
                "description_i18n": item.description_i18n,
                "active": item.active,
                "sort_order": item.sort_order,
                "external_id": item.external_id,
                "source_system": SyncSourceSystem.LIBRARY,
                "source_updated_at": item.updated_at,
            }

            if obj is None:
                ProductType.objects.create(code=item.code, **defaults)
                created += 1
            else:
                changed = False
                for field, value in defaults.items():
                    if getattr(obj, field) != value:
                        setattr(obj, field, value)
                        changed = True
                if changed:
                    obj.save()
                    updated += 1
                else:
                    skipped += 1
        except Exception as exc:
            CatalogSyncIssue.objects.create(
                run=run,
                entity_type="product_type",
                external_id=item.external_id,
                code="sync_error",
                message=str(exc),
                payload_json={"code": item.code},
            )
            errors += 1

    return CatalogSyncStats(created, updated, skipped, errors)


def sync_product_templates(*, run: CatalogSyncRun, client, since: datetime | None = None) -> CatalogSyncStats:
    created = updated = skipped = errors = 0

    for item in client.fetch_product_templates(since=since):
        try:
            product_type = ProductType.objects.get(code=item.product_type_code)

            obj = ProductTemplate.objects.filter(code=item.code).first()
            defaults = {
                "name_uk": _merge_name_uk(item.name_i18n, item.code),
                "name_i18n": item.name_i18n,
                "description_i18n": item.description_i18n,
                "product_type": product_type,
                "active": item.active,
                "sort_order": item.sort_order,
                "allowed_material_categories_json": item.allowed_material_categories_json,
                "parameter_schema_json": item.parameter_schema_json,
                "ui_schema_json": item.ui_schema_json,
                "route_profile": item.route_profile,
                "pricing_profile": item.pricing_profile,
                "external_id": item.external_id,
                "source_system": SyncSourceSystem.LIBRARY,
                "source_updated_at": item.updated_at,
            }

            if obj is None:
                ProductTemplate.objects.create(code=item.code, **defaults)
                created += 1
            else:
                changed = False
                for field, value in defaults.items():
                    if getattr(obj, field) != value:
                        setattr(obj, field, value)
                        changed = True
                if changed:
                    obj.save()
                    updated += 1
                else:
                    skipped += 1
        except Exception as exc:
            CatalogSyncIssue.objects.create(
                run=run,
                entity_type="product_template",
                external_id=item.external_id,
                code="sync_error",
                message=str(exc),
                payload_json={
                    "code": item.code,
                    "product_type_code": item.product_type_code,
                },
            )
            errors += 1

    return CatalogSyncStats(created, updated, skipped, errors)    
```

## `apps/admin/catalog/services/catalog_sync_alerts.py`

- packet_role: `SUPPORTING_DIRECT_IMPORT`
- sha256: `8283e6692cd5357b8b81ee0847b1e7bbd1fd14b7ee1687e9c7072a9fd34e299a`

```python
from __future__ import annotations

from typing import Any


def build_catalog_sync_alert_message(run: Any, *, issues_limit: int = 3) -> str:
    """Build short Telegram alert for failed/partial catalog sync."""
    issue_lines: list[str] = []

    issues = list(run.issues.all().order_by("-created_at")[:issues_limit])
    for issue in issues:
        external = f" ({issue.external_id})" if issue.external_id else ""
        issue_lines.append(f"- {issue.entity_type}{external}: {issue.code} | {issue.message}")

    issues_block = "\n".join(issue_lines) if issue_lines else "- no issue details"

    return (
        "⚠️ Catalog sync issues detected\n"
        f"run_id={run.public_id}\n"
        f"status={run.status}\n"
        f"created={run.created_count} updated={run.updated_count} "
        f"skipped={run.skipped_count} errors={run.error_count}\n"
        f"source={run.source_system} mode={run.sync_mode}\n"
        "issues:\n"
        f"{issues_block}"
    )


def notify_catalog_sync_issues(run: Any) -> bool:
    if run is None:
        return False
    if run.error_count <= 0:
        return False

    from calculator_engine.adapters.alerts.telegram import send_telegram_alert

    message = build_catalog_sync_alert_message(run)
    return send_telegram_alert(message)
```

## `apps/admin/catalog/services/library_client_fake.py`

- packet_role: `SUPPORTING_DIRECT_IMPORT`
- sha256: `41458f50359b0d23c755f2b7656738f24f93ddea2fec56e8f9214c3da9ce0443`

```python
from __future__ import annotations

from datetime import datetime, timezone

from .library_client import (
    LibraryCatalogClient,
    LibraryMaterialCategoryDTO,
    LibraryMaterialDTO,
    LibraryOperationTypeDTO,
    LibraryProductTemplateDTO,
    LibraryProductTypeDTO,
    LibraryUiBrandDTO,
)


class FakeLibraryCatalogClient(LibraryCatalogClient):
    def _now(self) -> datetime:
        return datetime.now(timezone.utc)

    def fetch_material_categories(self, since=None) -> list[LibraryMaterialCategoryDTO]:
        now = self._now()
        return [
            LibraryMaterialCategoryDTO(
                external_id="lib-mcat-designer-cardstock",
                code="designer_cardstock",
                name_i18n={
                    "uk": "Дизайнерський картон",
                    "en": "Designer Cardstock",
                    "pl": "Karton designerski",
                },
                description_i18n={},
                form_factor="sheet",
                active=True,
                updated_at=now,
            )
        ]

    def fetch_operation_types(self, since=None) -> list[LibraryOperationTypeDTO]:
        now = self._now()
        return [
            LibraryOperationTypeDTO(
                external_id="lib-op-digital-print",
                code="digital_print",
                name_i18n={
                    "uk": "Цифровий друк",
                    "en": "Digital Print",
                    "pl": "Druk cyfrowy",
                },
                description_i18n={},
                group="print",
                handler_code="digital_print",
                requires_setup=False,
                active=True,
                sort_order=20,
                updated_at=now,
            )
        ]

    def fetch_materials(self, since=None) -> list[LibraryMaterialDTO]:
        now = self._now()
        return [
            LibraryMaterialDTO(
                external_id="lib-mat-tintoretto-neve-300",
                code="tintoretto_neve_300",
                name_i18n={
                    "uk": "Tintoretto Neve 300",
                    "en": "Tintoretto Neve 300",
                    "pl": "Tintoretto Neve 300",
                },
                category_code="designer_cardstock",
                form_factor="sheet",
                density_gsm=300,
                is_printable=True,
                active=True,
                updated_at=now,
            )
        ]
    
    def fetch_ui_brands(self, since=None) -> list[LibraryUiBrandDTO]:
        now = self._now()
        return [
            LibraryUiBrandDTO(
                external_id="lib-brand-printmaster-pl",
                code="printmaster_pl",
                name="PrintMaster Poland",
                region_code="PL",
                default_locale="pl",
                default_currency="EUR",
                default_skin_code="light_poland",
                active=True,
                updated_at=now,
            ),
            LibraryUiBrandDTO(
                external_id="lib-brand-printmaster-global",
                code="printmaster_global",
                name="PrintMaster Global",
                region_code="GLOBAL",
                default_locale="en",
                default_currency="USD",
                default_skin_code="light_default",
                active=True,
                updated_at=now,
            ),
        ]

    def fetch_product_types(self, since=None) -> list[LibraryProductTypeDTO]:
        now = self._now()
        return [
            LibraryProductTypeDTO(
                external_id="lib-ptype-business-card",
                code="business_card",
                name_i18n={
                    "uk": "Візитка",
                    "en": "Business Card",
                    "pl": "Wizytówka",
                },
                description_i18n={},
                active=True,
                sort_order=10,
                updated_at=now,
            ),
            LibraryProductTypeDTO(
                external_id="lib-ptype-flyer",
                code="flyer",
                name_i18n={
                    "uk": "Флаєр",
                    "en": "Flyer",
                    "pl": "Ulotka",
                },
                description_i18n={},
                active=True,
                sort_order=20,
                updated_at=now,
            ),
        ]

    def fetch_product_templates(self, since=None) -> list[LibraryProductTemplateDTO]:
        now = self._now()
        return [
            LibraryProductTemplateDTO(
                external_id="lib-ptmpl-business-card-standard",
                code="business_card_standard",
                name_i18n={
                    "uk": "Візитка стандарт",
                    "en": "Business Card Standard",
                    "pl": "Wizytówka standard",
                },
                description_i18n={},
                product_type_code="business_card",
                active=True,
                sort_order=10,
                allowed_material_categories_json=["designer_cardstock"],
                parameter_schema_json={},
                ui_schema_json={},
                route_profile="default",
                pricing_profile="default",
                updated_at=now,
            ),
            LibraryProductTemplateDTO(
                external_id="lib-ptmpl-flyer-standard",
                code="flyer_standard",
                name_i18n={
                    "uk": "Флаєр стандарт",
                    "en": "Flyer Standard",
                    "pl": "Ulotka standard",
                },
                description_i18n={},
                product_type_code="flyer",
                active=True,
                sort_order=20,
                allowed_material_categories_json=["designer_cardstock"],
                parameter_schema_json={},
                ui_schema_json={},
                route_profile="default",
                pricing_profile="default",
                updated_at=now,
            ),
        ]

```

## `apps/admin/catalog/services/library_client_http.py`

- packet_role: `SUPPORTING_DIRECT_IMPORT`
- sha256: `7d35cde8b77654c9ec68a1f991ce312f29d007ff7171de2040741b6d38c25990`

```python
from __future__ import annotations

from datetime import datetime
from typing import Any

import httpx

from .library_client import (
    LibraryMaterialCategoryDTO,
    LibraryMaterialDTO,
    LibraryOperationTypeDTO,
    LibraryProductTemplateDTO,
    LibraryProductTypeDTO,
    LibraryUiBrandDTO,
)
from .library_settings import get_library_settings


class LibraryHttpClientError(RuntimeError):
    """Raised when Library HTTP client cannot fetch data."""


def _iso_or_none(value: datetime | None) -> str | None:
    return value.isoformat() if value else None


class LibraryHttpClient:
    def __init__(self) -> None:
        self.settings = get_library_settings()
        if not self.settings.base_url:
            raise LibraryHttpClientError("CALC_LIBRARY_BASE_URL is not configured.")

    def _headers(self) -> dict[str, str]:
        headers = {"Accept": "application/json"}
        if self.settings.token:
            headers["Authorization"] = f"Bearer {self.settings.token}"
        return headers

    def _get(self, path: str, *, since: datetime | None = None) -> list[dict[str, Any]]:
        params: dict[str, Any] = {}
        if since is not None:
            params["updated_since"] = _iso_or_none(since)

        url = f"{self.settings.base_url}{path}"

        try:
            with httpx.Client(
                timeout=self.settings.timeout_seconds,
                verify=self.settings.verify_ssl,
                headers=self._headers(),
            ) as client:
                response = client.get(url, params=params)
                response.raise_for_status()
                payload = response.json()
        except Exception as exc:
            raise LibraryHttpClientError(f"Library request failed: {path} | {exc}") from exc

        if not isinstance(payload, list):
            raise LibraryHttpClientError(
                f"Library response must be a list for path {path}."
            )
        return payload

    @staticmethod
    def _parse_dt(value: str) -> datetime:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))

    def fetch_material_categories(
        self,
        since: datetime | None = None,
    ) -> list[LibraryMaterialCategoryDTO]:
        items = self._get("/catalog/material-categories", since=since)
        return [
            LibraryMaterialCategoryDTO(
                external_id=item["external_id"],
                code=item["code"],
                name_i18n=item.get("name_i18n", {}),
                description_i18n=item.get("description_i18n", {}),
                form_factor=item["form_factor"],
                active=bool(item.get("active", True)),
                updated_at=self._parse_dt(item["updated_at"]),
            )
            for item in items
        ]

    def fetch_operation_types(
        self,
        since: datetime | None = None,
    ) -> list[LibraryOperationTypeDTO]:
        items = self._get("/catalog/operation-types", since=since)
        return [
            LibraryOperationTypeDTO(
                external_id=item["external_id"],
                code=item["code"],
                name_i18n=item.get("name_i18n", {}),
                description_i18n=item.get("description_i18n", {}),
                group=item["group"],
                handler_code=item["handler_code"],
                requires_setup=bool(item.get("requires_setup", False)),
                active=bool(item.get("active", True)),
                sort_order=int(item.get("sort_order", 0)),
                updated_at=self._parse_dt(item["updated_at"]),
            )
            for item in items
        ]

    def fetch_materials(
        self,
        since: datetime | None = None,
    ) -> list[LibraryMaterialDTO]:
        items = self._get("/catalog/materials", since=since)
        return [
            LibraryMaterialDTO(
                external_id=item["external_id"],
                code=item["code"],
                name_i18n=item.get("name_i18n", {}),
                category_code=item["category_code"],
                form_factor=item["form_factor"],
                density_gsm=item.get("density_gsm"),
                is_printable=bool(item.get("is_printable", False)),
                active=bool(item.get("active", True)),
                updated_at=self._parse_dt(item["updated_at"]),
            )
            for item in items
        ]

    def fetch_ui_brands(
        self,
        since: datetime | None = None,
    ) -> list[LibraryUiBrandDTO]:
        items = self._get("/catalog/ui-brands", since=since)
        return [
            LibraryUiBrandDTO(
                external_id=item["external_id"],
                code=item["code"],
                name=item["name"],
                region_code=item["region_code"],
                default_locale=item["default_locale"],
                default_currency=item["default_currency"],
                default_skin_code=item["default_skin_code"],
                active=bool(item.get("active", True)),
                updated_at=self._parse_dt(item["updated_at"]),
            )
            for item in items
        ]

    def fetch_product_types(
        self,
        since: datetime | None = None,
    ) -> list[LibraryProductTypeDTO]:
        items = self._get("/catalog/product-types", since=since)
        return [
            LibraryProductTypeDTO(
                external_id=item["external_id"],
                code=item["code"],
                name_i18n=item.get("name_i18n", {}),
                description_i18n=item.get("description_i18n", {}),
                active=bool(item.get("active", True)),
                sort_order=int(item.get("sort_order", 0)),
                updated_at=self._parse_dt(item["updated_at"]),
            )
            for item in items
        ]

    def fetch_product_templates(
        self,
        since: datetime | None = None,
    ) -> list[LibraryProductTemplateDTO]:
        items = self._get("/catalog/product-templates", since=since)
        return [
            LibraryProductTemplateDTO(
                external_id=item["external_id"],
                code=item["code"],
                name_i18n=item.get("name_i18n", {}),
                description_i18n=item.get("description_i18n", {}),
                product_type_code=item["product_type_code"],
                active=bool(item.get("active", True)),
                sort_order=int(item.get("sort_order", 0)),
                allowed_material_categories_json=item.get(
                    "allowed_material_categories_json", []
                ),
                parameter_schema_json=item.get("parameter_schema_json", {}),
                ui_schema_json=item.get("ui_schema_json", {}),
                route_profile=item.get("route_profile", "default"),
                pricing_profile=item.get("pricing_profile", "default"),
                updated_at=self._parse_dt(item["updated_at"]),
            )
            for item in items
        ]
```

## `apps/admin/catalog/utils/__init__.py`

- packet_role: `SUPPORTING_DIRECT_IMPORT`
- sha256: `ab51e1fc2d6eb688ccc53f3cf2650992d6ead8f640f5c635a69456a2822a948e`

```python
from .i18n import get_i18n_value, make_i18n_value

__all__ = ["get_i18n_value", "make_i18n_value"]
```
