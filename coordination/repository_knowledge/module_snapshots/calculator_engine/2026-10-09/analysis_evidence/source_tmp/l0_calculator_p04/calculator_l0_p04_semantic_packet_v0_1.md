# Calculator Engine L0 — P04 Semantic Packet v0.1

## Packet identity

- Packet: `P04 library_catalog_projection_and_sync`
- Branch: `main`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Upstream: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Canonical mutation performed: `false`
- Primary files: **21**
- Supporting dependency files: **40**
- Focused test files: **9**

## Semantic review questions

1. What does Calculator treat as canonical Library truth versus local projection/cache/snapshot state?
2. Which local models persist Library-origin data, and what ownership boundary do they claim?
3. What exactly does catalog sync create/update, and what are its conflict/error/idempotency semantics?
4. Does any current code leak canonical product/material/brand ownership into Calculator?
5. How do fake and HTTP Library clients differ, and which path is live versus test/sandbox/inert?
6. What environment/settings gates control Library HTTP behavior and live integration safety?
7. What projection boundaries are enforced for product/material/brand data?
8. What do brands/materials/catalog-sync API routes expose: canonical truth or Calculator-local projection?
9. Do catalog sync alerts directly couple Calculator to a transport/channel such as Telegram?
10. Do direct alert/channel calls contradict Integration Gateway transport ownership?
11. What current ProductTemplate/Material/UiBrand semantics are reused by configurator/P03?
12. How does build_product_configuration_preview relate to P04 catalog semantics?
13. What legacy/duplicate/stale generations exist across sync, clients, routes, settings, and tests?
14. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW after semantic reconciliation?

## Focused test collection

```text
support/tests/unit/test_brand_catalog_api.py::test_brand_templates_global_uses_brand_defaults
support/tests/unit/test_brand_catalog_api.py::test_brand_templates_poland_returns_polish_names
support/tests/unit/test_brand_catalog_api.py::test_brand_templates_explicit_locale_overrides_brand_default
support/tests/unit/test_catalog_i18n_api.py::test_preview_returns_english_labels
support/tests/unit/test_catalog_i18n_api.py::test_quote_returns_polish_route_names
support/tests/unit/test_catalog_preview_api.py::test_configuration_preview_without_material
support/tests/unit/test_catalog_preview_api.py::test_configuration_preview_with_material
support/tests/unit/test_catalog_preview_api.py::test_quote_preview_default_route
support/tests/unit/test_catalog_preview_api.py::test_quote_preview_with_optional_operation
support/tests/unit/test_catalog_preview_api.py::test_quote_preview_rejects_invalid_operation
support/tests/unit/test_catalog_sync.py::test_run_catalog_sync_becomes_partial_on_missing_product_type_for_template
support/tests/unit/test_catalog_sync_alerts.py::test_build_catalog_sync_alert_message_contains_summary
support/tests/unit/test_catalog_sync_alerts.py::test_notify_catalog_sync_issues_skips_when_no_errors
support/tests/unit/test_catalog_sync_alerts.py::test_notify_catalog_sync_issues_sends_when_errors_exist
support/tests/unit/test_catalog_sync_api.py::test_get_latest_catalog_sync_run
support/tests/unit/test_library_http_client.py::test_library_http_client_requires_base_url
support/tests/unit/test_library_settings.py::test_get_library_settings_defaults
support/tests/unit/test_projection_boundaries.py::test_library_material_is_projection_only
support/tests/unit/test_projection_boundaries.py::test_library_material_allows_calculation_input_usage
support/tests/unit/test_projection_boundaries.py::test_library_material_rejects_canonical_truth_usage
support/tests/unit/test_projection_boundaries.py::test_ui_brand_rejects_global_registry_usage
support/tests/unit/test_projection_boundaries.py::test_local_product_template_is_still_non_canonical_projection

22 tests collected in 1.10s
```

## Supporting-symbol discovery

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

### `UiBrand`

- `apps/admin/catalog/admin/admin_ui.py`
- `apps/admin/catalog/management/commands/seed_ui_demo.py`
- `apps/admin/catalog/migrations/0005_uiskin_uibrand_uibrandproducttemplatevisibility.py`
- `apps/admin/catalog/models_catalog/model_ui_brand_product_template_visibility.py`
- `apps/admin/catalog/models_catalog/model_ui_brands.py`
- `apps/admin/catalog/services/brand_projection.py`
- `apps/admin/catalog/services/brand_runtime.py`
- `apps/admin/catalog/services/catalog_sync.py`
- `apps/admin/catalog/services/library_client.py`
- `apps/admin/catalog/services/library_client_fake.py`
- `apps/admin/catalog/services/library_client_http.py`
- `apps/api/backend/calculator_engine/app/api_errors.py`
- `apps/api/backend/calculator_engine/app/routers/brands.py`
- `support/tests/unit/test_catalog_sync.py`

### `brand_runtime`

- `apps/admin/catalog/services/__init__.py`
- `apps/admin/catalog/services/brand_runtime.py`
- `apps/api/backend/calculator_engine/app/services/configurator_drafts.py`
- `apps/api/backend/calculator_engine/app/services/intake_application.py`

### `brand_projection`

- `apps/admin/catalog/services/__init__.py`

### `build_product_configuration_preview`

- `apps/admin/catalog/services/__init__.py`
- `apps/admin/catalog/services/projection.py`
- `apps/api/backend/calculator_engine/app/routers/configuration_preview.py`
- `apps/api/backend/calculator_engine/app/services/configurator_context.py`

### `build_price_quote`

- `apps/admin/catalog/services/__init__.py`
- `apps/admin/catalog/services/calculation_processor.py`
- `apps/admin/catalog/services/pricing.py`
- `apps/api/backend/calculator_engine/app/routers/quote_preview.py`
- `apps/api/backend/calculator_engine/app/services/configurator_context.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`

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

## `apps/admin/catalog/models_catalog/model_catalog_sync.py`

- packet_role: `PRIMARY`
- sha256: `93a34825a5c2ba3a228f65ac56edf552441ba2ad07a9560cc06fccc9a5a35fc2`

```python
from __future__ import annotations

import uuid

from django.db import models


class CatalogSyncRun(models.Model):
    class Status(models.TextChoices):
        STARTED = "started", "Started"
        SUCCESS = "success", "Success"
        PARTIAL = "partial", "Partial"
        FAILED = "failed", "Failed"

    public_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False, db_index=True)
    source_system = models.CharField(max_length=32, default="library", db_index=True)
    sync_mode = models.CharField(max_length=32, default="full")
    status = models.CharField(
        max_length=16,
        choices=Status.choices,
        default=Status.STARTED,
        db_index=True,
    )

    created_count = models.PositiveIntegerField(default=0)
    updated_count = models.PositiveIntegerField(default=0)
    skipped_count = models.PositiveIntegerField(default=0)
    error_count = models.PositiveIntegerField(default=0)

    started_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    meta_json = models.JSONField(default=dict, blank=True)

    class Meta:
        db_table = "catalog_sync_runs"
        ordering = ("-started_at",)

    def __str__(self) -> str:
        return f"{self.public_id} ({self.status})"


class CatalogSyncIssue(models.Model):
    run = models.ForeignKey(
        CatalogSyncRun,
        on_delete=models.CASCADE,
        related_name="issues",
    )

    entity_type = models.CharField(max_length=64, db_index=True)
    external_id = models.CharField(max_length=128, blank=True, default="", db_index=True)
    code = models.CharField(max_length=64, db_index=True)
    message = models.TextField()
    payload_json = models.JSONField(default=dict, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "catalog_sync_issues"
        ordering = ("-created_at",)

    def __str__(self) -> str:
        return f"{self.entity_type}:{self.external_id} [{self.code}]"
```

## `apps/admin/catalog/services/catalog_sync.py`

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

## `apps/admin/catalog/services/library_client.py`

- packet_role: `PRIMARY`
- sha256: `85b407869a6b12bb160e959e6d49a61a2f43c842de3ea4a8aae04b1ff7ab6e87`

```python
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Protocol


@dataclass(frozen=True, slots=True)
class LibraryMaterialCategoryDTO:
    external_id: str
    code: str
    name_i18n: dict
    description_i18n: dict
    form_factor: str
    active: bool
    updated_at: datetime


@dataclass(frozen=True, slots=True)
class LibraryOperationTypeDTO:
    external_id: str
    code: str
    name_i18n: dict
    description_i18n: dict
    group: str
    handler_code: str
    requires_setup: bool
    active: bool
    sort_order: int
    updated_at: datetime


@dataclass(frozen=True, slots=True)
class LibraryMaterialDTO:
    external_id: str
    code: str
    name_i18n: dict
    category_code: str
    form_factor: str
    density_gsm: int | None
    is_printable: bool
    active: bool
    updated_at: datetime


@dataclass(frozen=True, slots=True)
class LibraryUiBrandDTO:
    external_id: str
    code: str
    name: str
    region_code: str
    default_locale: str
    default_currency: str
    default_skin_code: str
    active: bool
    updated_at: datetime


@dataclass(frozen=True, slots=True)
class LibraryProductTypeDTO:
    external_id: str
    code: str
    name_i18n: dict
    description_i18n: dict
    active: bool
    sort_order: int
    updated_at: datetime


@dataclass(frozen=True, slots=True)
class LibraryProductTemplateDTO:
    external_id: str
    code: str
    name_i18n: dict
    description_i18n: dict
    product_type_code: str
    active: bool
    sort_order: int
    allowed_material_categories_json: list[str]
    parameter_schema_json: dict
    ui_schema_json: dict
    route_profile: str
    pricing_profile: str
    updated_at: datetime

@dataclass(frozen=True, slots=True)
class LibraryCatalogClient(Protocol):
    def fetch_material_categories(
        self,
        since: datetime | None = None,
    ) -> list[LibraryMaterialCategoryDTO]: ...

    def fetch_operation_types(
        self,
        since: datetime | None = None,
    ) -> list[LibraryOperationTypeDTO]: ...

    def fetch_materials(
        self,
        since: datetime | None = None,
    ) -> list[LibraryMaterialDTO]: ...

    def fetch_ui_brands(
        self,
        since: datetime | None = None,
    ) -> list[LibraryUiBrandDTO]: ...

    def fetch_product_types(
        self,
        since: datetime | None = None,
    ) -> list[LibraryProductTypeDTO]: ...

    def fetch_product_templates(
        self,
        since: datetime | None = None,
    ) -> list[LibraryProductTemplateDTO]: ...    
```

## `apps/admin/catalog/services/library_client_fake.py`

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

## `apps/admin/catalog/services/library_settings.py`

- packet_role: `PRIMARY`
- sha256: `5a4f9ebc21f5c35253f06f3404bd3b71655cc4f7c677020069a2236aab93759a`

```python
from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class LibrarySettings:
    base_url: str
    token: str
    timeout_seconds: float
    verify_ssl: bool


def _as_bool(value: str | None, *, default: bool) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def get_library_settings() -> LibrarySettings:
    return LibrarySettings(
        base_url=os.getenv("CALC_LIBRARY_BASE_URL", "").strip().rstrip("/"),
        token=os.getenv("CALC_LIBRARY_TOKEN", "").strip(),
        timeout_seconds=float(os.getenv("CALC_LIBRARY_TIMEOUT_SECONDS", "10")),
        verify_ssl=_as_bool(
            os.getenv("CALC_LIBRARY_VERIFY_SSL"),
            default=True,
        ),
    )
```

## `apps/admin/catalog/services/projection_boundaries.py`

- packet_role: `PRIMARY`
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

## `apps/api/backend/calculator_engine/app/routers/brands.py`

- packet_role: `PRIMARY`
- sha256: `d02e71ccd1bf5e6550e5a9cbae6ecbe730ba9516eecd23e1f27d69c680d4fc71`

```python
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.dependencies.context import get_request_context
from calculator_engine.shared.request_context import ResolvedRequestContext


router = APIRouter(
    prefix="/catalog/brands",
    tags=["catalog"],
    responses={404: {"description": "Not found"}},
)


class BrandTemplateOptionResponse(BaseModel):
    code: str
    name: str
    product_type_code: str
    product_type_name: str
    default_enabled: bool
    sort_order: int


class BrandResolvedContextResponse(BaseModel):
    locale: str
    currency: str
    country_code: str | None
    source_locale: str
    source_currency: str
    skin_code: str | None


class BrandCatalogResponse(BaseModel):
    brand_code: str
    brand_name: str
    region_code: str
    default_locale: str
    default_currency: str
    default_skin_code: str | None
    templates: list[BrandTemplateOptionResponse]
    context: BrandResolvedContextResponse


@router.get(
    "/{brand_code}/templates",
    summary="Get visible templates for brand",
    response_model=BrandCatalogResponse,
)
def get_brand_templates(
    brand_code: str,
    context: ResolvedRequestContext = Depends(get_request_context),
) -> BrandCatalogResponse:
    setup_django()

    from catalog.models import UiBrand
    from catalog.services import build_brand_catalog_projection

    try:
        brand = UiBrand.objects.select_related("default_skin").get(code=brand_code, active=True)
    except UiBrand.DoesNotExist as exc:
        raise HTTPException(status_code=404, detail=f"UiBrand not found: {brand_code}") from exc

    if context.source_locale == "explicit":
        effective_locale = context.locale
        locale_source = context.source_locale
    else:
        effective_locale = brand.default_locale or context.locale
        locale_source = "brand-default" if brand.default_locale else context.source_locale

    if context.source_currency == "explicit":
        effective_currency = context.currency
        currency_source = context.source_currency
    else:
        effective_currency = brand.default_currency or context.currency
        currency_source = "brand-default" if brand.default_currency else context.source_currency

    projection = build_brand_catalog_projection(
        brand=brand,
        locale=effective_locale,
    )

    return BrandCatalogResponse(
        brand_code=projection.brand_code,
        brand_name=projection.brand_name,
        region_code=projection.region_code,
        default_locale=projection.default_locale,
        default_currency=projection.default_currency,
        default_skin_code=projection.default_skin_code,
        templates=[
            BrandTemplateOptionResponse(
                code=item.code,
                name=item.name,
                product_type_code=item.product_type_code,
                product_type_name=item.product_type_name,
                default_enabled=item.default_enabled,
                sort_order=item.sort_order,
            )
            for item in projection.templates
        ],
        context=BrandResolvedContextResponse(
            locale=effective_locale,
            currency=effective_currency,
            country_code=context.country_code,
            source_locale=locale_source,
            source_currency=currency_source,
            skin_code=projection.default_skin_code,
        ),
    )
```

## `apps/api/backend/calculator_engine/app/routers/catalog_sync.py`

- packet_role: `PRIMARY`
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

## `apps/api/backend/calculator_engine/app/routers/materials.py`

- packet_role: `PRIMARY`
- sha256: `a9bb17fa2ecbbc0074a3eab0242a2b896916af354b60ffa4d3f66d6ac94758d9`

```python
"""Роутер для роботи з каталогом матеріалів (/materials).

Поточна мета (мінімальний крок):
    - Повернути порожній список з БД (якщо таблиця порожня).
    - Переконатися, що таблиця існує (після міграцій).
    - Дати людинозрозумілу помилку, якщо міграції не виконані.

Нотатка:
    Тут свідомо не визначаємо ORM-модель і не серіалізуємо рядки з таблиці —
    ми лише "пінгуємо" наявність таблиці й повертаємо []. Наступним кроком
    додамо Pydantic-схеми й ORM-модель під реальні колонки.
"""

from __future__ import annotations

from fastapi import APIRouter, HTTPException
from sqlalchemy.exc import SQLAlchemyError

from calculator_engine.adapters.db.engine import get_engine

router = APIRouter(prefix="/materials", tags=["materials"])


@router.get("", summary="Список матеріалів (мінімальний скелет)")
def list_materials() -> list[dict]:
    """Повертає список матеріалів.

    Поточна реалізація:
        - Перевіряє, що таблиця `materials` існує і до неї можна звернутися.
        - НЕ читає реальні рядки, а повертає порожній список.
        - Якщо міграцію ще не прогнали — віддає 503 з підказкою.
    """
    eng = get_engine()
    try:
        with eng.connect() as conn:
            # Легка перевірка: якщо таблиця є — SELECT 1 LIMIT 1 відпрацює.
            conn.exec_driver_sql("SELECT 1 FROM materials LIMIT 1")
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=503,
            detail=(
                "Таблиця 'materials' недоступна. Переконайтесь, що виконано міграції "
                f"(make alembic-up). Помилка: {exc}"
            ),
        ) from exc
    # На цьому кроці навмисно повертаємо порожній список — API вже стабільне.
    return []

```

## `support/tests/unit/test_brand_catalog_api.py`

- packet_role: `PRIMARY`
- sha256: `d448bbe12516dc541910cd7b76382b1bdcf04cc302f78d94bda25b823cbb322e`

```python
from __future__ import annotations

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)


def test_brand_templates_global_uses_brand_defaults() -> None:
    response = client.get("/catalog/brands/printmaster_global/templates")
    assert response.status_code == 200

    payload = response.json()
    assert payload["brand_code"] == "printmaster_global"
    assert payload["context"]["locale"] == "en"
    assert payload["context"]["currency"] == "USD"
    assert payload["context"]["source_locale"] == "brand-default"
    assert payload["context"]["source_currency"] == "brand-default"
    assert [item["code"] for item in payload["templates"]] == [
        "business_card_standard",
        "flyer_standard",
        "poster_standard",
    ]


def test_brand_templates_poland_returns_polish_names() -> None:
    response = client.get("/catalog/brands/printmaster_pl/templates")
    assert response.status_code == 200

    payload = response.json()
    assert payload["brand_code"] == "printmaster_pl"
    assert payload["context"]["locale"] == "pl"
    assert payload["context"]["currency"] == "EUR"
    assert payload["templates"][0]["name"] == "Wizytówka standard"


def test_brand_templates_explicit_locale_overrides_brand_default() -> None:
    response = client.get(
        "/catalog/brands/printmaster_pl/templates",
        params={"locale": "en"},
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["context"]["locale"] == "en"
    assert payload["context"]["source_locale"] == "explicit"
    assert payload["templates"][0]["name"] == "Business Card Standard"
```

## `support/tests/unit/test_catalog_i18n_api.py`

- packet_role: `PRIMARY`
- sha256: `1e4cf7ff05cfaa3e414eedf9ca97f5d30bd7f764424673f41fda898ac3711ce8`

```python
from __future__ import annotations

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)


def test_preview_returns_english_labels() -> None:
    response = client.get(
        "/catalog/templates/business_card_standard/preview",
        params={
            "material_code": "tintoretto_neve_300",
            "locale": "en",
        },
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["product_template_name"] == "Business Card Standard"
    assert payload["material_options"][0]["category_name"] == "Designer Cardstock"
    assert payload["context"]["locale"] == "en"


def test_quote_returns_polish_route_names() -> None:
    response = client.get(
        "/catalog/templates/business_card_standard/quote-preview",
        params=[
            ("material_code", "tintoretto_neve_300"),
            ("quantity", 100),
            ("selected_operation_codes", "foil"),
            ("locale", "pl"),
        ],
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["currency"] == "USD"
    assert [step["operation_name"] for step in payload["route"]] == [
        "Cięcie gilotynowe",
        "Druk cyfrowy",
        "Złocenie folią",
    ]
    assert payload["context"]["locale"] == "pl"
```

## `support/tests/unit/test_catalog_preview_api.py`

- packet_role: `PRIMARY`
- sha256: `7a70da37c98678827992257fd1f3dff1f9bbe98953094ac801c4604a54810e80`

```python
from __future__ import annotations

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)


def test_configuration_preview_without_material() -> None:
    response = client.get("/catalog/templates/business_card_standard/preview")
    assert response.status_code == 200

    payload = response.json()
    assert payload["product_template_code"] == "business_card_standard"
    assert isinstance(payload["material_options"], list)
    assert payload["selected_material_code"] is None
    assert payload["available_operation_codes"] == []
    assert payload["default_route_codes"] == []


def test_configuration_preview_with_material() -> None:
    response = client.get(
        "/catalog/templates/business_card_standard/preview",
        params={"material_code": "tintoretto_neve_300"},
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["product_template_code"] == "business_card_standard"
    assert payload["selected_material_code"] == "tintoretto_neve_300"
    assert payload["available_operation_codes"] == [
        "guillotine_cut",
        "digital_print",
        "uv_print",
        "foil",
        "emboss",
    ]
    assert payload["default_route_codes"] == [
        "guillotine_cut",
        "digital_print",
    ]


def test_quote_preview_default_route() -> None:
    response = client.get(
        "/catalog/templates/business_card_standard/quote-preview",
        params={
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
        },
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["template_code"] == "business_card_standard"
    assert payload["material_code"] == "tintoretto_neve_300"
    assert payload["quantity"] == 100
    assert [step["operation_code"] for step in payload["route"]] == [
        "guillotine_cut",
        "digital_print",
    ]
    assert payload["total"] == "800.00"


def test_quote_preview_with_optional_operation() -> None:
    response = client.get(
        "/catalog/templates/business_card_standard/quote-preview",
        params=[
            ("material_code", "tintoretto_neve_300"),
            ("quantity", 100),
            ("selected_operation_codes", "foil"),
        ],
    )
    assert response.status_code == 200

    payload = response.json()
    assert [step["operation_code"] for step in payload["route"]] == [
        "guillotine_cut",
        "digital_print",
        "foil",
    ]
    assert payload["total"] == "1100.00"


def test_quote_preview_rejects_invalid_operation() -> None:
    response = client.get(
        "/catalog/templates/business_card_standard/quote-preview",
        params=[
            ("material_code", "tintoretto_neve_300"),
            ("quantity", 100),
            ("selected_operation_codes", "eco_solvent_print"),
        ],
    )
    assert response.status_code == 400

    payload = response.json()
    assert "Invalid selected operations" in payload["detail"]
```

## `support/tests/unit/test_catalog_sync.py`

- packet_role: `PRIMARY`
- sha256: `b5d51b1e35ed36a03eef073819ea855371da0fe4081d36fdee80ef36a8ac707c`

```python
from __future__ import annotations

from datetime import datetime, timezone

from calculator_engine.adapters.django_bootstrap import setup_django

setup_django()

from catalog.models import (
    CatalogSyncIssue,
    Material,
    MaterialCategory,
    OperationType,
    ProductTemplate,
    ProductType,
    UiBrand,
)

from catalog.services.catalog_sync import run_catalog_sync
from catalog.services.library_client import (
    LibraryMaterialCategoryDTO,
    LibraryMaterialDTO,
    LibraryOperationTypeDTO,
)
from catalog.services.library_client_fake import FakeLibraryCatalogClient
from catalog.services.library_client import LibraryProductTemplateDTO


class FixedFakeLibraryCatalogClient(FakeLibraryCatalogClient):
    def _now(self) -> datetime:
        return datetime(2026, 1, 1, tzinfo=timezone.utc)


class BrokenLibraryCatalogClient(FixedFakeLibraryCatalogClient):
    def fetch_materials(self):
        return [
            LibraryMaterialDTO(
                external_id="broken-mat-1",
                code="broken_material_sync",
                name_i18n={"uk": "Broken Material"},
                category_code="missing_category_code",
                form_factor="sheet",
                density_gsm=100,
                is_printable=True,
                active=True,
                updated_at=datetime(2026, 1, 1, tzinfo=timezone.utc),
            )
        ]

class BrokenTemplateLibraryCatalogClient(FixedFakeLibraryCatalogClient):
    def fetch_product_templates(self, since=None):
        now = self._now()
        return [
            LibraryProductTemplateDTO(
                external_id="broken-template-1",
                code="broken_template_sync",
                name_i18n={"uk": "Broken Template"},
                description_i18n={},
                product_type_code="missing_product_type",
                active=True,
                sort_order=999,
                allowed_material_categories_json=[],
                parameter_schema_json={},
                ui_schema_json={},
                route_profile="default",
                pricing_profile="default",
                updated_at=now,
            )
        ]


def test_run_catalog_sync_becomes_partial_on_missing_product_type_for_template() -> None:
    run = run_catalog_sync(client=BrokenTemplateLibraryCatalogClient(), sync_mode="full")

    assert run.status == "partial"
    assert run.error_count >= 1

    issue = CatalogSyncIssue.objects.filter(run=run, entity_type="product_template").first()
    assert issue is not None
    assert issue.code == "sync_error" 
```

## `support/tests/unit/test_catalog_sync_alerts.py`

- packet_role: `PRIMARY`
- sha256: `8637745ce43ece20d5fd1ae456abd77bdeb429b12c51e13c06b5f05ec694899e`

```python
from __future__ import annotations

from calculator_engine.adapters.django_bootstrap import setup_django

setup_django()

from catalog.models import CatalogSyncIssue, CatalogSyncRun
from catalog.services.catalog_sync_alerts import (
    build_catalog_sync_alert_message,
    notify_catalog_sync_issues,
)


def test_build_catalog_sync_alert_message_contains_summary() -> None:
    run = CatalogSyncRun.objects.create(
        source_system="library",
        sync_mode="full",
        status="partial",
        created_count=1,
        updated_count=2,
        skipped_count=3,
        error_count=1,
    )
    CatalogSyncIssue.objects.create(
        run=run,
        entity_type="material",
        external_id="ext-1",
        code="sync_error",
        message="Missing category",
        payload_json={"code": "broken_material"},
    )

    message = build_catalog_sync_alert_message(run)

    assert "Catalog sync issues detected" in message
    assert "status=partial" in message
    assert "errors=1" in message
    assert "material (ext-1): sync_error" in message


def test_notify_catalog_sync_issues_skips_when_no_errors(monkeypatch) -> None:
    run = CatalogSyncRun.objects.create(
        source_system="library",
        sync_mode="full",
        status="success",
        error_count=0,
    )

    called = {"sent": False}

    def fake_send(_message: str) -> bool:
        called["sent"] = True
        return True

    monkeypatch.setattr(
        "calculator_engine.adapters.alerts.telegram.send_telegram_alert",
        fake_send,
    )

    sent = notify_catalog_sync_issues(run)

    assert sent is False
    assert called["sent"] is False


def test_notify_catalog_sync_issues_sends_when_errors_exist(monkeypatch) -> None:
    run = CatalogSyncRun.objects.create(
        source_system="library",
        sync_mode="full",
        status="partial",
        error_count=1,
    )
    CatalogSyncIssue.objects.create(
        run=run,
        entity_type="material",
        external_id="ext-2",
        code="sync_error",
        message="Broken payload",
        payload_json={},
    )

    captured = {"message": None}

    def fake_send(message: str) -> bool:
        captured["message"] = message
        return True

    monkeypatch.setattr(
        "calculator_engine.adapters.alerts.telegram.send_telegram_alert",
        fake_send,
    )

    sent = notify_catalog_sync_issues(run)

    assert sent is True
    assert captured["message"] is not None
    assert "errors=1" in captured["message"]
```

## `support/tests/unit/test_catalog_sync_api.py`

- packet_role: `PRIMARY`
- sha256: `40e1b6105e7d1ccc9540f20bfd921417757053a36e714992a92903aeedc74c72`

```python
from __future__ import annotations

from fastapi.testclient import TestClient

from calculator_engine.app.main import app
from calculator_engine.adapters.django_bootstrap import setup_django

setup_django()

from catalog.services.catalog_sync import run_catalog_sync
from catalog.services.library_client_fake import FakeLibraryCatalogClient

client = TestClient(app)


def test_get_latest_catalog_sync_run() -> None:
    run = run_catalog_sync(client=FakeLibraryCatalogClient(), sync_mode="full")

    response = client.get("/catalog-sync/runs/latest")
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    assert data["run_public_id"] == str(run.public_id)
    assert data["source_system"] == "library"
    assert data["sync_mode"] == "full"
    assert data["status"] in {"success", "partial"}
```

## `support/tests/unit/test_library_http_client.py`

- packet_role: `PRIMARY`
- sha256: `32a4a8525a92ba3867308685bd3318762779e7a7c0fac62c5025caa13a124ef4`

```python
from __future__ import annotations

import pytest

from catalog.services.library_client_http import LibraryHttpClient, LibraryHttpClientError


def test_library_http_client_requires_base_url(monkeypatch) -> None:
    monkeypatch.delenv("CALC_LIBRARY_BASE_URL", raising=False)

    with pytest.raises(LibraryHttpClientError):
        LibraryHttpClient()
```

## `support/tests/unit/test_library_settings.py`

- packet_role: `PRIMARY`
- sha256: `f1ed746e54988d4ec68f8ea34511c485c144cbd960d46e0a4fd8f4ab03b61e18`

```python
from __future__ import annotations

from catalog.services.library_settings import get_library_settings


def test_get_library_settings_defaults(monkeypatch) -> None:
    monkeypatch.delenv("CALC_LIBRARY_BASE_URL", raising=False)
    monkeypatch.delenv("CALC_LIBRARY_TOKEN", raising=False)
    monkeypatch.delenv("CALC_LIBRARY_TIMEOUT_SECONDS", raising=False)
    monkeypatch.delenv("CALC_LIBRARY_VERIFY_SSL", raising=False)

    settings = get_library_settings()

    assert settings.base_url == ""
    assert settings.token == ""
    assert settings.timeout_seconds == 10.0
    assert settings.verify_ssl is True
```

## `support/tests/unit/test_projection_boundaries.py`

- packet_role: `PRIMARY`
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

## `apps/admin/catalog/admin/admin_capabilities.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `01cbfa6d05704cbe99bf99fe6bfa3ecb9665c679e673fb83fe950cc58a240788`

```python
from django.contrib import admin

from ..models import MaterialOperationCapability, ProductTemplateOperation


@admin.register(MaterialOperationCapability)
class MaterialOperationCapabilityAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "material",
        "operation_type",
        "is_allowed",
        "priority",
        "active",
    )
    list_filter = ("is_allowed", "active", "operation_type")
    search_fields = ("material__code", "material__name_uk", "operation_type__code", "operation_type__name_uk")
    autocomplete_fields = ("material", "operation_type")
    ordering = ("material", "priority", "operation_type")


@admin.register(ProductTemplateOperation)
class ProductTemplateOperationAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "product_template",
        "operation_type",
        "is_required",
        "is_optional",
        "default_enabled",
        "sequence_order",
        "active",
    )
    list_filter = ("is_required", "is_optional", "default_enabled", "active")
    search_fields = (
        "product_template__code",
        "product_template__name_uk",
        "operation_type__code",
        "operation_type__name_uk",
    )
    autocomplete_fields = ("product_template", "operation_type")
    ordering = ("product_template", "sequence_order", "operation_type")
```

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

## `apps/admin/catalog/admin/admin_ui.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `6883995a3b92da5ff9cc691d60bbb0fb03fedebc2eeda6e095ddad55f92056cf`

```python
from django.contrib import admin

from ..models import UiBrand, UiBrandProductTemplateVisibility, UiSkin


class UiBrandProductTemplateVisibilityInline(admin.TabularInline):
    model = UiBrandProductTemplateVisibility
    extra = 1
    autocomplete_fields = ("product_template",)
    fields = (
        "product_template",
        "is_visible",
        "default_enabled",
        "active",
        "sort_order",
    )


@admin.register(UiSkin)
class UiSkinAdmin(admin.ModelAdmin):
    list_display = ("id", "code", "name", "active", "sort_order")
    list_filter = ("active",)
    search_fields = ("code", "name")
    ordering = ("sort_order", "name")


@admin.register(UiBrand)
class UiBrandAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "code",
        "name",
        "region_code",
        "default_locale",
        "default_currency",
        "default_skin",
        "active",
        "sort_order",
    )
    list_filter = ("active", "region_code", "default_locale", "default_currency")
    search_fields = ("code", "name", "region_code")
    autocomplete_fields = ("default_skin",)
    ordering = ("sort_order", "name")
    inlines = [UiBrandProductTemplateVisibilityInline]


@admin.register(UiBrandProductTemplateVisibility)
class UiBrandProductTemplateVisibilityAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "brand",
        "product_template",
        "is_visible",
        "default_enabled",
        "active",
        "sort_order",
    )
    list_filter = ("brand", "is_visible", "default_enabled", "active")
    search_fields = (
        "brand__code",
        "brand__name",
        "product_template__code",
        "product_template__name_uk",
    )
    autocomplete_fields = ("brand", "product_template")
    ordering = ("brand", "sort_order", "product_template")
```

## `apps/admin/catalog/management/commands/seed_catalog_foundation.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `apps/admin/catalog/management/commands/seed_ui_demo.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `apps/admin/catalog/migrations/0001_initial.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `1e482ab1cd4ea8453799be7c6caca0b53c002bb7dc948767836710924be3d7d9`

```python
# Generated by Django 5.2.13 on 2026-05-09 13:28

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="FinishingKind",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name_uk", models.CharField(max_length=255)),
            ],
            options={
                "verbose_name": "Finishing Kind",
                "verbose_name_plural": "Finishing Kind",
                "db_table": "finishing_kind",
            },
        ),
        migrations.CreateModel(
            name="MaterialCategory",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name_uk", models.CharField(max_length=255)),
                ("description", models.TextField(blank=True, default="")),
                (
                    "form_factor",
                    models.CharField(
                        choices=[("sheet", "Sheet"), ("roll", "Roll"), ("other", "Other")],
                        db_index=True,
                        default="sheet",
                        max_length=16,
                    ),
                ),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=100)),
            ],
            options={
                "verbose_name": "Material category",
                "verbose_name_plural": "Material categories",
                "db_table": "material_categories",
                "ordering": ["sort_order", "name_uk"],
            },
        ),
        migrations.CreateModel(
            name="OperationType",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name_uk", models.CharField(max_length=255)),
                (
                    "group",
                    models.CharField(
                        choices=[
                            ("print", "Print"),
                            ("finishing", "Finishing"),
                            ("cutting", "Cutting"),
                            ("assembly", "Assembly"),
                            ("service", "Service"),
                        ],
                        db_index=True,
                        max_length=32,
                    ),
                ),
                ("handler_code", models.CharField(max_length=64, unique=True)),
                ("description", models.TextField(blank=True, default="")),
                ("requires_setup", models.BooleanField(default=False)),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=100)),
            ],
            options={
                "verbose_name": "Operation type",
                "verbose_name_plural": "Operation types",
                "db_table": "operation_types",
                "ordering": ["group", "sort_order", "name_uk"],
            },
        ),
        migrations.CreateModel(
            name="ProductKindName",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name_uk", models.CharField(max_length=255)),
            ],
            options={
                "verbose_name": "Product kind name",
                "verbose_name_plural": "Product kind names",
                "db_table": "product_kind_names",
            },
        ),
        migrations.CreateModel(
            name="ProductTemplate",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name_uk", models.CharField(max_length=255)),
                ("description", models.TextField(blank=True, default="")),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=100)),
                ("allowed_material_categories_json", models.JSONField(blank=True, default=list)),
                ("parameter_schema_json", models.JSONField(blank=True, default=dict)),
                ("ui_schema_json", models.JSONField(blank=True, default=dict)),
                ("route_profile", models.CharField(blank=True, default="", max_length=64)),
                ("pricing_profile", models.CharField(blank=True, default="", max_length=64)),
            ],
            options={
                "verbose_name": "Product template",
                "verbose_name_plural": "Product templates",
                "db_table": "product_templates",
                "ordering": ["sort_order", "name_uk"],
            },
        ),
        migrations.CreateModel(
            name="ProductType",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name_uk", models.CharField(max_length=255)),
                ("description", models.TextField(blank=True, default="")),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=100)),
            ],
            options={
                "verbose_name": "Product type",
                "verbose_name_plural": "Product types",
                "db_table": "product_types",
                "ordering": ["sort_order", "name_uk"],
            },
        ),
        migrations.CreateModel(
            name="Material",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name_uk", models.CharField(max_length=255)),
                (
                    "form_factor",
                    models.CharField(
                        choices=[("sheet", "Sheet"), ("roll", "Roll"), ("other", "Other")],
                        db_index=True,
                        default="sheet",
                        max_length=16,
                    ),
                ),
                ("density_gsm", models.PositiveIntegerField(blank=True, null=True)),
                ("thickness_um", models.PositiveIntegerField(blank=True, null=True)),
                (
                    "width_mm",
                    models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True),
                ),
                (
                    "height_mm",
                    models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True),
                ),
                ("vendor_name", models.CharField(blank=True, default="", max_length=255)),
                ("is_printable", models.BooleanField(db_index=True, default=True)),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("metadata_json", models.JSONField(blank=True, default=dict)),
                (
                    "category",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.PROTECT,
                        related_name="materials",
                        to="catalog.materialcategory",
                    ),
                ),
            ],
            options={
                "verbose_name": "Material",
                "verbose_name_plural": "Materials",
                "db_table": "materials",
                "ordering": ["name_uk"],
            },
        ),
        migrations.CreateModel(
            name="MaterialOperationCapability",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("is_allowed", models.BooleanField(db_index=True, default=True)),
                ("priority", models.PositiveIntegerField(db_index=True, default=100)),
                ("constraints_json", models.JSONField(blank=True, default=dict)),
                ("notes", models.TextField(blank=True, default="")),
                ("active", models.BooleanField(db_index=True, default=True)),
                (
                    "material",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="operation_capabilities",
                        to="catalog.material",
                    ),
                ),
                (
                    "operation_type",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="material_capabilities",
                        to="catalog.operationtype",
                    ),
                ),
            ],
            options={
                "verbose_name": "Material operation capability",
                "verbose_name_plural": "Material operation capabilities",
                "db_table": "material_operation_capabilities",
                "ordering": ["material_id", "priority", "operation_type_id"],
            },
        ),
        migrations.CreateModel(
            name="ProductTemplateOperation",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("is_required", models.BooleanField(db_index=True, default=False)),
                ("is_optional", models.BooleanField(db_index=True, default=True)),
                ("default_enabled", models.BooleanField(default=False)),
                ("sequence_order", models.PositiveIntegerField(db_index=True, default=100)),
                ("constraints_json", models.JSONField(blank=True, default=dict)),
                ("active", models.BooleanField(db_index=True, default=True)),
                (
                    "operation_type",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="template_operations",
                        to="catalog.operationtype",
                    ),
                ),
                (
                    "product_template",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="template_operations",
                        to="catalog.producttemplate",
                    ),
                ),
            ],
            options={
                "verbose_name": "Product template operation",
                "verbose_name_plural": "Product template operations",
                "db_table": "product_template_operations",
                "ordering": ["product_template_id", "sequence_order", "operation_type_id"],
            },
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="product_type",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.PROTECT,
                related_name="templates",
                to="catalog.producttype",
            ),
        ),
        migrations.CreateModel(
            name="Size",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("width_mm", models.PositiveIntegerField()),
                ("height_mm", models.PositiveIntegerField()),
                ("label_uk", models.CharField(max_length=255)),
                ("label_ru", models.CharField(blank=True, default="", max_length=255)),
                ("label_en", models.CharField(blank=True, default="", max_length=255)),
                ("name_uk", models.CharField(blank=True, default="", max_length=255)),
                ("name_ru", models.CharField(blank=True, default="", max_length=255)),
                ("name_en", models.CharField(blank=True, default="", max_length=255)),
                ("is_vertical", models.BooleanField(default=False)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                (
                    "kind",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name="sizes",
                        to="catalog.producttype",
                    ),
                ),
            ],
            options={
                "verbose_name": "Size",
                "verbose_name_plural": "Sizes",
                "db_table": "sizes",
            },
        ),
        migrations.CreateModel(
            name="MaterialAlias",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("alias", models.CharField(db_index=True, max_length=255)),
                (
                    "material",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="aliases",
                        to="catalog.material",
                    ),
                ),
            ],
            options={
                "verbose_name": "Material alias",
                "verbose_name_plural": "Material aliases",
                "db_table": "material_aliases",
                "unique_together": {("material", "alias")},
            },
        ),
        migrations.AddIndex(
            model_name="material",
            index=models.Index(fields=["category", "active"], name="materials_categor_b1430c_idx"),
        ),
        migrations.AddIndex(
            model_name="material",
            index=models.Index(
                fields=["form_factor", "active"], name="materials_form_fa_5fe84b_idx"
            ),
        ),
        migrations.AddIndex(
            model_name="materialoperationcapability",
            index=models.Index(
                fields=["material", "active"], name="material_op_materia_98926c_idx"
            ),
        ),
        migrations.AddIndex(
            model_name="materialoperationcapability",
            index=models.Index(
                fields=["operation_type", "active"], name="material_op_operati_db50c0_idx"
            ),
        ),
        migrations.AddConstraint(
            model_name="materialoperationcapability",
            constraint=models.UniqueConstraint(
                fields=("material", "operation_type"), name="uq_material_operation_capability"
            ),
        ),
        migrations.AddIndex(
            model_name="producttemplateoperation",
            index=models.Index(
                fields=["product_template", "active"], name="product_tem_product_f4b456_idx"
            ),
        ),
        migrations.AddIndex(
            model_name="producttemplateoperation",
            index=models.Index(
                fields=["operation_type", "active"], name="product_tem_operati_97354b_idx"
            ),
        ),
        migrations.AddConstraint(
            model_name="producttemplateoperation",
            constraint=models.UniqueConstraint(
                fields=("product_template", "operation_type"), name="uq_product_template_operation"
            ),
        ),
        migrations.AddIndex(
            model_name="producttemplate",
            index=models.Index(
                fields=["product_type", "active"], name="product_tem_product_fe1ff5_idx"
            ),
        ),
        migrations.AddConstraint(
            model_name="size",
            constraint=models.UniqueConstraint(fields=("code",), name="uq_sizes_code"),
        ),
    ]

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

## `apps/admin/catalog/migrations/0004_backfill_i18n_fields.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `14e666e8e07b29d77f23c56dfcf46fa6c128cb7e6af66979f732c8bfe40da500`

```python
# Generated by Django 5.2.13 on 2026-05-14 08:12

from __future__ import annotations

from django.db import migrations


def backfill_i18n_fields(apps, schema_editor):
    specs = [
        ("catalog", "ProductType", "name_uk", "name_i18n", "description", "description_i18n"),
        ("catalog", "MaterialCategory", "name_uk", "name_i18n", "description", "description_i18n"),
        ("catalog", "Material", "name_uk", "name_i18n", None, None),
        ("catalog", "OperationType", "name_uk", "name_i18n", "description", "description_i18n"),
        ("catalog", "ProductTemplate", "name_uk", "name_i18n", "description", "description_i18n"),
    ]

    for app_label, model_name, old_name_field, new_name_field, old_desc_field, new_desc_field in specs:
        model = apps.get_model(app_label, model_name)

        for obj in model.objects.all():
            update_fields: list[str] = []

            current_name_i18n = getattr(obj, new_name_field, None) or {}
            old_name_value = getattr(obj, old_name_field, "") or ""
            if not current_name_i18n and old_name_value:
                setattr(obj, new_name_field, {"uk": old_name_value})
                update_fields.append(new_name_field)

            if old_desc_field and new_desc_field:
                current_desc_i18n = getattr(obj, new_desc_field, None) or {}
                old_desc_value = getattr(obj, old_desc_field, "") or ""
                if not current_desc_i18n and old_desc_value:
                    setattr(obj, new_desc_field, {"uk": old_desc_value})
                    update_fields.append(new_desc_field)

            if update_fields:
                obj.save(update_fields=update_fields)


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0003_material_name_i18n_materialcategory_description_i18n_and_more"),  # <- тут постав generated migration з AddField
    ]

    operations = [
        migrations.RunPython(backfill_i18n_fields, migrations.RunPython.noop),
    ]

```

## `apps/admin/catalog/migrations/0005_uiskin_uibrand_uibrandproducttemplatevisibility.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `9a68ce9ee34b4dd23159e3f7993879306d4947989c40a12abb66f66e1a27bd31`

```python
# Generated by Django 5.2.13 on 2026-05-14 14:11

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0004_backfill_i18n_fields"),
    ]

    operations = [
        migrations.CreateModel(
            name="UiSkin",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name", models.CharField(max_length=255)),
                ("theme_json", models.JSONField(blank=True, default=dict)),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=100)),
            ],
            options={
                "verbose_name": "UI skin",
                "verbose_name_plural": "UI skins",
                "db_table": "ui_skins",
                "ordering": ["sort_order", "name"],
            },
        ),
        migrations.CreateModel(
            name="UiBrand",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name", models.CharField(max_length=255)),
                (
                    "region_code",
                    models.CharField(blank=True, db_index=True, default="", max_length=16),
                ),
                ("default_locale", models.CharField(default="en", max_length=16)),
                ("default_currency", models.CharField(default="USD", max_length=8)),
                ("settings_json", models.JSONField(blank=True, default=dict)),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=100)),
                (
                    "default_skin",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.PROTECT,
                        related_name="brands",
                        to="catalog.uiskin",
                    ),
                ),
            ],
            options={
                "verbose_name": "UI brand",
                "verbose_name_plural": "UI brands",
                "db_table": "ui_brands",
                "ordering": ["sort_order", "name"],
            },
        ),
        migrations.CreateModel(
            name="UiBrandProductTemplateVisibility",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("is_visible", models.BooleanField(db_index=True, default=True)),
                ("default_enabled", models.BooleanField(db_index=True, default=True)),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=100)),
                (
                    "brand",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="template_visibilities",
                        to="catalog.uibrand",
                    ),
                ),
                (
                    "product_template",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="brand_visibilities",
                        to="catalog.producttemplate",
                    ),
                ),
            ],
            options={
                "verbose_name": "UI brand product template visibility",
                "verbose_name_plural": "UI brand product template visibilities",
                "db_table": "ui_brand_product_template_visibilities",
                "ordering": ["brand_id", "sort_order", "product_template_id"],
                "indexes": [
                    models.Index(fields=["brand", "active"], name="ui_brand_pr_brand_i_6b1cee_idx"),
                    models.Index(
                        fields=["product_template", "active"], name="ui_brand_pr_product_5fd2fc_idx"
                    ),
                ],
                "constraints": [
                    models.UniqueConstraint(
                        fields=("brand", "product_template"),
                        name="uq_ui_brand_product_template_visibility",
                    )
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

## `apps/admin/catalog/models_catalog/model_ui_brands.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `a56ce8e23d35b78b0db4d66d4b2173993430fa7576b64f2670d49f0a7dcb3d59`

```python
from django.db import models
from .model_sync_metadata import SyncMetadataMixin


class UiBrand(SyncMetadataMixin, models.Model):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    name = models.CharField(max_length=255)

    region_code = models.CharField(max_length=16, blank=True, default="", db_index=True)

    default_locale = models.CharField(max_length=16, default="en")
    default_currency = models.CharField(max_length=8, default="USD")

    default_skin = models.ForeignKey(
        "catalog.UiSkin",
        on_delete=models.PROTECT,
        related_name="brands",
        null=True,
        blank=True,
    )

    settings_json = models.JSONField(default=dict, blank=True)
    active = models.BooleanField(default=True, db_index=True)
    sort_order = models.PositiveIntegerField(default=100, db_index=True)

    class Meta:
        db_table = "ui_brands"
        verbose_name = "UI brand"
        verbose_name_plural = "UI brands"
        ordering = ["sort_order", "name"]

    def __str__(self) -> str:
        return self.name
```

## `apps/admin/catalog/services/__init__.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `d085b2bb16a5a8242e260b879f9b2716e55d05dbd133be287a0b02b9620920dc`

```python
from .availability import AvailableOperation, get_available_operations
from .pricing import PricingDataError, QuoteLine, QuoteResult, build_price_quote
from .projection import (
    MaterialOption,
    ProductConfigurationPreview,
    build_product_configuration_preview,
    get_material_options_for_template,
)
from .route_builder import (
    RouteStep,
    RouteValidationError,
    build_route,
    validate_selected_operation_codes,
)
from .brand_projection import BrandCatalogProjection, BrandTemplateOption, build_brand_catalog_projection
from .calculation_contracts import CalculationRequest, CalculationResult
from .calculation_processor import (
    CalculationProcessingError,
    create_calculation_job,
    finalize_calculation_job,
    process_calculation_request,
    run_calculation_request,
)
from .report_projection import build_external_quote_response, build_human_quote_report
from .brand_runtime import BrandRuntimeDefaults, resolve_brand_runtime_defaults
from .calculation_processor import CalculationIdempotencyConflictError
from .catalog_sync import run_catalog_sync
from .imposition_service import build_imposition_job

from .material_consumption import (
    build_material_consumption_estimate,
    material_consumption_estimate_to_dict,
)

from .projection_boundaries import (
    ProjectionBoundaryError,
    assert_projection_usage,
    build_projection_boundary_descriptor,
)

__all__ = [
    "AvailableOperation",
    "MaterialOption",
    "PricingDataError",
    "ProductConfigurationPreview",
    "QuoteLine",
    "QuoteResult",
    "RouteStep",
    "RouteValidationError",
    "build_price_quote",
    "build_product_configuration_preview",
    "build_route",
    "get_available_operations",
    "get_material_options_for_template",
    "validate_selected_operation_codes",
    "BrandCatalogProjection",
    "BrandTemplateOption",
    "build_brand_catalog_projection",
    "CalculationProcessingError",
    "CalculationRequest",
    "CalculationResult",
    "build_external_quote_response",
    "build_human_quote_report",
    "create_calculation_job",
    "finalize_calculation_job",
    "process_calculation_request",
    "run_calculation_request",
    "BrandRuntimeDefaults",
    "resolve_brand_runtime_defaults",
    "CalculationIdempotencyConflictError",
]
```

## `apps/admin/catalog/services/availability.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `apps/admin/catalog/services/brand_projection.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `2109729abba7efbae7cf9942a13ef5e3082dfeb7ee4d225b466264923829977c`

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

## `apps/admin/catalog/services/brand_runtime.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `0b3581aa9171ece3fb754b7a5c78205a2caa634c2c30d1c7486ab4490bb2993e`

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

## `apps/admin/catalog/services/imposition_service.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `apps/admin/catalog/services/projection.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `apps/api/backend/calculator_engine/app/services/configurator_drafts.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `42de2c06564296ec696010292462cc1e47b9a92aa0e9d3e87531568541a66a26`

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any
from uuid import UUID

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.services.configurator_flow import (
    resolve_configurator_draft_flow_state,
)


class ConfiguratorDraftError(ValueError):
    """Base configurator draft error."""


class ConfiguratorDraftNotFoundError(ConfiguratorDraftError):
    """Raised when draft does not exist."""


class ConfiguratorDraftValidationError(ConfiguratorDraftError):
    """Raised when draft payload is invalid."""


class ConfiguratorDraftBrandError(ConfiguratorDraftError):
    """Raised when brand defaults cannot be resolved."""


@dataclass(frozen=True, slots=True)
class ConfiguratorDraftResult:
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


def _normalize_code(value: Any) -> str:
    return str(value or "").strip().lower()


def _normalize_optional_text(value: str | None) -> str | None:
    normalized = str(value or "").strip()
    return normalized or None


def _normalize_ops(value: Any) -> list[str]:
    if value is None:
        return []
    if not isinstance(value, list):
        raise ConfiguratorDraftValidationError(
            "selected_operation_codes must be a list."
        )

    result: list[str] = []
    seen: set[str] = set()
    for item in value:
        code = str(item or "").strip().lower().replace(" ", "_")
        if not code or code in seen:
            continue
        result.append(code)
        seen.add(code)
    return result


def _to_result(draft: Any) -> ConfiguratorDraftResult:
    flow = resolve_configurator_draft_flow_state(
        current_status=draft.status,
        product_template_code=draft.product_template_code,
        material_code=draft.material_code,
        quantity=draft.quantity,
    )

    return ConfiguratorDraftResult(
        draft_id=str(draft.public_id),
        status=flow.status,
        step=flow.step,
        brand_code=draft.brand_code,
        product_template_code=draft.product_template_code or None,
        material_code=draft.material_code or None,
        quantity=draft.quantity,
        selected_operation_codes=list(draft.selected_operation_codes_json or []),
        locale=draft.locale,
        currency=draft.currency,
        client=dict(draft.client_meta_json or {}),
        state=dict(draft.state_json or {}),
        created_at=draft.created_at.isoformat(),
        updated_at=draft.updated_at.isoformat(),
    )


def create_configurator_draft(
    *,
    brand_code: str,
    locale: str | None,
    currency: str | None,
    request_context_locale: str,
    request_context_currency: str,
    client_meta: dict[str, Any] | None = None,
    state: dict[str, Any] | None = None,
) -> ConfiguratorDraftResult:
    setup_django()

    from catalog.models import ConfiguratorDraft
    from catalog.services import resolve_brand_runtime_defaults

    normalized_brand_code = _normalize_code(brand_code)
    normalized_locale = _normalize_optional_text(locale)
    normalized_currency = _normalize_optional_text(currency)

    try:
        runtime = resolve_brand_runtime_defaults(
            brand_code=normalized_brand_code,
            explicit_locale=normalized_locale,
            explicit_currency=normalized_currency,
            fallback_locale=request_context_locale,
            fallback_currency=request_context_currency,
        )
    except Exception as exc:
        raise ConfiguratorDraftBrandError(str(exc)) from exc

    draft = ConfiguratorDraft.objects.create(
        brand_code=runtime.brand_code,
        status="draft",
        product_template_code="",
        material_code="",
        quantity=None,
        selected_operation_codes_json=[],
        locale=runtime.locale,
        currency=runtime.currency,
        client_meta_json=dict(client_meta or {}),
        state_json=dict(state or {}),
    )

    flow = resolve_configurator_draft_flow_state(
        current_status=draft.status,
        product_template_code=draft.product_template_code,
        material_code=draft.material_code,
        quantity=draft.quantity,
    )
    draft.status = flow.status
    draft.save(update_fields=["status", "updated_at"])

    return _to_result(draft)


def get_configurator_draft(*, draft_id: str) -> ConfiguratorDraftResult:
    setup_django()

    from catalog.models import ConfiguratorDraft

    try:
        UUID(str(draft_id))
    except ValueError as exc:
        raise ConfiguratorDraftValidationError(
            f"Invalid draft_id: {draft_id}"
        ) from exc

    try:
        draft = ConfiguratorDraft.objects.get(public_id=draft_id)
    except ConfiguratorDraft.DoesNotExist as exc:
        raise ConfiguratorDraftNotFoundError(
            f"ConfiguratorDraft not found: {draft_id}"
        ) from exc

    return _to_result(draft)


def update_configurator_draft(
    *,
    draft_id: str,
    product_template_code: str | None = None,
    material_code: str | None = None,
    quantity: int | None = None,
    selected_operation_codes: list[str] | None = None,
    state: dict[str, Any] | None = None,
) -> ConfiguratorDraftResult:
    setup_django()

    from catalog.models import ConfiguratorDraft

    try:
        UUID(str(draft_id))
    except ValueError as exc:
        raise ConfiguratorDraftValidationError(
            f"Invalid draft_id: {draft_id}"
        ) from exc

    try:
        draft = ConfiguratorDraft.objects.get(public_id=draft_id)
    except ConfiguratorDraft.DoesNotExist as exc:
        raise ConfiguratorDraftNotFoundError(
            f"ConfiguratorDraft not found: {draft_id}"
        ) from exc

    if product_template_code is not None:
        draft.product_template_code = _normalize_code(product_template_code) or ""

    if material_code is not None:
        draft.material_code = _normalize_code(material_code) or ""

    if quantity is not None:
        if quantity <= 0:
            raise ConfiguratorDraftValidationError(
                "Quantity must be greater than zero."
            )
        draft.quantity = int(quantity)

    if selected_operation_codes is not None:
        draft.selected_operation_codes_json = _normalize_ops(selected_operation_codes)

    if state is not None:
        if not isinstance(state, dict):
            raise ConfiguratorDraftValidationError("state must be an object.")
        draft.state_json = dict(state)

    flow = resolve_configurator_draft_flow_state(
        current_status=draft.status,
        product_template_code=draft.product_template_code,
        material_code=draft.material_code,
        quantity=draft.quantity,
    )
    draft.status = flow.status

    draft.save(
        update_fields=[
            "product_template_code",
            "material_code",
            "quantity",
            "selected_operation_codes_json",
            "state_json",
            "status",
            "updated_at",
        ]
    )

    return _to_result(draft)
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
