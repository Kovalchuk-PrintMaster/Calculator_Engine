# Calculator Engine L0 — P09 Semantic Packet v0.2

## Packet identity

- Packet: `P09 external_integration_adapters_and_boundary_evidence`
- Branch: `main`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Primary files: **10**
- Primary source files: **6**
- Primary test files: **4**
- Supporting call-site files: **4**
- Tests executed: `false`
- Application import performed: `false`
- External call performed: `false`
- DB access performed: `false`
- Canonical mutation performed: `false`

## Boundary rule

Calculator owns calculation/pricing semantics; Library owns canonical catalog semantics; Integration Gateway owns inter-module transport/routing/delivery/correlation; CRM/Accounting/Warehouse/Prepress/Operational Registry retain their own canonical authority.

## Integration inventory

```json
{
  "integration_gateway": {
    "hit_count": 0,
    "file_count": 0,
    "files": {},
    "hits": []
  },
  "library_http": {
    "hit_count": 4,
    "file_count": 2,
    "files": {
      "apps/admin/catalog/management/commands/sync_catalog_from_library.py": 2,
      "apps/admin/catalog/services/library_client_http.py": 2
    },
    "hits": [
      "apps/admin/catalog/management/commands/sync_catalog_from_library.py:10:from catalog.services.library_client_http import LibraryHttpClient",
      "apps/admin/catalog/management/commands/sync_catalog_from_library.py:45:            client = LibraryHttpClient()",
      "apps/admin/catalog/services/library_client_http.py:27:class LibraryHttpClient:",
      "apps/admin/catalog/services/library_client_http.py:47:            with httpx.Client("
    ]
  },
  "library_fake": {
    "hit_count": 3,
    "file_count": 2,
    "files": {
      "apps/admin/catalog/management/commands/sync_catalog_from_library.py": 2,
      "apps/admin/catalog/services/library_client_fake.py": 1
    },
    "hits": [
      "apps/admin/catalog/management/commands/sync_catalog_from_library.py:9:from catalog.services.library_client_fake import FakeLibraryCatalogClient",
      "apps/admin/catalog/management/commands/sync_catalog_from_library.py:43:            client = FakeLibraryCatalogClient()",
      "apps/admin/catalog/services/library_client_fake.py:16:class FakeLibraryCatalogClient(LibraryCatalogClient):"
    ]
  },
  "telegram": {
    "hit_count": 7,
    "file_count": 3,
    "files": {
      "apps/admin/catalog/services/catalog_sync_alerts.py": 2,
      "apps/api/backend/calculator_engine/adapters/alerts/telegram.py": 3,
      "apps/api/backend/calculator_engine/app/services/intake_alerts.py": 2
    },
    "hits": [
      "apps/admin/catalog/services/catalog_sync_alerts.py:7:    \"\"\"Build short Telegram alert for failed/partial catalog sync.\"\"\"",
      "apps/admin/catalog/services/catalog_sync_alerts.py:35:    from calculator_engine.adapters.alerts.telegram import send_telegram_alert",
      "apps/api/backend/calculator_engine/adapters/alerts/telegram.py:44:    \"\"\"Send best-effort Telegram alert. Returns False if disabled or failed.\"\"\"",
      "apps/api/backend/calculator_engine/adapters/alerts/telegram.py:51:    url = f\"https://api.telegram.org/bot{bot_token}/sendMessage\"",
      "apps/api/backend/calculator_engine/adapters/alerts/telegram.py:73:        logger.exception(\"Failed to send Telegram alert.\")",
      "apps/api/backend/calculator_engine/app/services/intake_alerts.py:6:from calculator_engine.adapters.alerts.telegram import (",
      "apps/api/backend/calculator_engine/app/services/intake_alerts.py:18:    \"\"\"Send best-effort intake alert to Telegram.\"\"\""
    ]
  },
  "accounting": {
    "hit_count": 0,
    "file_count": 0,
    "files": {},
    "hits": []
  },
  "warehouse": {
    "hit_count": 0,
    "file_count": 0,
    "files": {},
    "hits": []
  },
  "prepress": {
    "hit_count": 0,
    "file_count": 0,
    "files": {},
    "hits": []
  },
  "crm": {
    "hit_count": 0,
    "file_count": 0,
    "files": {},
    "hits": []
  },
  "external_request": {
    "hit_count": 1,
    "file_count": 1,
    "files": {
      "apps/admin/catalog/services/library_client_http.py": 1
    },
    "hits": [
      "apps/admin/catalog/services/library_client_http.py:47:            with httpx.Client("
    ]
  }
}
```

## Symbol call-sites

```json
{
  "LibraryHttpClient": [
    "apps/admin/catalog/management/commands/sync_catalog_from_library.py:10:from catalog.services.library_client_http import LibraryHttpClient",
    "apps/admin/catalog/management/commands/sync_catalog_from_library.py:45:            client = LibraryHttpClient()",
    "apps/admin/catalog/services/library_client_http.py:19:class LibraryHttpClientError(RuntimeError):",
    "apps/admin/catalog/services/library_client_http.py:27:class LibraryHttpClient:",
    "apps/admin/catalog/services/library_client_http.py:31:            raise LibraryHttpClientError(\"CALC_LIBRARY_BASE_URL is not configured.\")",
    "apps/admin/catalog/services/library_client_http.py:56:            raise LibraryHttpClientError(f\"Library request failed: {path} | {exc}\") from exc",
    "apps/admin/catalog/services/library_client_http.py:59:            raise LibraryHttpClientError(",
    "support/tests/unit/test_library_http_client.py:5:from catalog.services.library_client_http import LibraryHttpClient, LibraryHttpClientError",
    "support/tests/unit/test_library_http_client.py:11:    with pytest.raises(LibraryHttpClientError):",
    "support/tests/unit/test_library_http_client.py:12:        LibraryHttpClient()"
  ],
  "FakeLibraryCatalogClient": [
    "apps/admin/catalog/management/commands/sync_catalog_from_library.py:9:from catalog.services.library_client_fake import FakeLibraryCatalogClient",
    "apps/admin/catalog/management/commands/sync_catalog_from_library.py:43:            client = FakeLibraryCatalogClient()",
    "apps/admin/catalog/services/library_client_fake.py:16:class FakeLibraryCatalogClient(LibraryCatalogClient):",
    "support/tests/unit/test_catalog_sync.py:25:from catalog.services.library_client_fake import FakeLibraryCatalogClient",
    "support/tests/unit/test_catalog_sync.py:29:class FixedFakeLibraryCatalogClient(FakeLibraryCatalogClient):",
    "support/tests/unit/test_catalog_sync.py:34:class BrokenLibraryCatalogClient(FixedFakeLibraryCatalogClient):",
    "support/tests/unit/test_catalog_sync.py:50:class BrokenTemplateLibraryCatalogClient(FixedFakeLibraryCatalogClient):",
    "support/tests/unit/test_catalog_sync_api.py:11:from catalog.services.library_client_fake import FakeLibraryCatalogClient",
    "support/tests/unit/test_catalog_sync_api.py:17:    run = run_catalog_sync(client=FakeLibraryCatalogClient(), sync_mode=\"full\")"
  ],
  "send_telegram_alert": [
    "apps/admin/catalog/services/catalog_sync_alerts.py:35:    from calculator_engine.adapters.alerts.telegram import send_telegram_alert",
    "apps/admin/catalog/services/catalog_sync_alerts.py:38:    return send_telegram_alert(message)",
    "apps/api/backend/calculator_engine/adapters/alerts/telegram.py:43:def send_telegram_alert(message: str) -> bool:",
    "apps/api/backend/calculator_engine/app/services/intake_alerts.py:8:    send_telegram_alert,",
    "apps/api/backend/calculator_engine/app/services/intake_alerts.py:24:    return send_telegram_alert(message)",
    "support/tests/unit/test_catalog_sync_alerts.py:56:        \"calculator_engine.adapters.alerts.telegram.send_telegram_alert\",",
    "support/tests/unit/test_catalog_sync_alerts.py:89:        \"calculator_engine.adapters.alerts.telegram.send_telegram_alert\","
  ],
  "notify_catalog_sync_issues": [
    "apps/admin/catalog/management/commands/sync_catalog_from_library.py:8:from catalog.services.catalog_sync_alerts import notify_catalog_sync_issues",
    "apps/admin/catalog/management/commands/sync_catalog_from_library.py:50:        notify_catalog_sync_issues(run)",
    "apps/admin/catalog/services/catalog_sync_alerts.py:29:def notify_catalog_sync_issues(run: Any) -> bool:",
    "support/tests/unit/test_catalog_sync_alerts.py:10:    notify_catalog_sync_issues,",
    "support/tests/unit/test_catalog_sync_alerts.py:41:def test_notify_catalog_sync_issues_skips_when_no_errors(monkeypatch) -> None:",
    "support/tests/unit/test_catalog_sync_alerts.py:60:    sent = notify_catalog_sync_issues(run)",
    "support/tests/unit/test_catalog_sync_alerts.py:66:def test_notify_catalog_sync_issues_sends_when_errors_exist(monkeypatch) -> None:",
    "support/tests/unit/test_catalog_sync_alerts.py:93:    sent = notify_catalog_sync_issues(run)"
  ],
  "assert_projection_usage": [
    "apps/admin/catalog/services/__init__.py:37:    assert_projection_usage,",
    "apps/admin/catalog/services/projection_boundaries.py:109:def assert_projection_usage(",
    "apps/api/backend/calculator_engine/app/services/material_consumption_projection.py:33:        assert_projection_usage,",
    "apps/api/backend/calculator_engine/app/services/material_consumption_projection.py:75:    assert_projection_usage(",
    "apps/api/backend/calculator_engine/app/services/material_consumption_projection.py:81:    assert_projection_usage(",
    "apps/api/backend/calculator_engine/app/services/material_consumption_projection.py:121:        assert_projection_usage,",
    "apps/api/backend/calculator_engine/app/services/material_consumption_projection.py:150:    assert_projection_usage(",
    "support/tests/unit/test_projection_boundaries.py:9:    assert_projection_usage,",
    "support/tests/unit/test_projection_boundaries.py:27:    descriptor = assert_projection_usage(",
    "support/tests/unit/test_projection_boundaries.py:40:        assert_projection_usage(",
    "support/tests/unit/test_projection_boundaries.py:55:        assert_projection_usage("
  ]
}
```

## Semantic review questions

1. Which P09 files are provider-neutral contracts, fake/sandbox providers, direct external transports, configuration helpers, ownership guards, or tests?
2. Is Library catalog transport routed through Integration Gateway or performed directly from Calculator?
3. Is Telegram alert transport routed through Integration Gateway or performed directly from Calculator?
4. Which direct transport paths are actually wired into current/manual execution, and which are merely available adapters?
5. Does the Library HTTP adapter require explicit configuration and fail closed when configuration is absent?
6. What timeout, retry, authentication/header, error-mapping and response-validation semantics exist for Library HTTP?
7. Does Library HTTP transport carry correlation/request/idempotency metadata across module boundaries?
8. Does the fake Library provider clearly identify itself as synthetic, or can downstream persistence mislabel it as Library-origin?
9. Does the management sync command default to fake or real transport, and what does that mean for provenance?
10. What happens when Telegram configuration is absent, malformed, rate-limited or returns non-2xx?
11. Can Telegram transport failure affect catalog-sync success/failure semantics?
12. Do alert payloads leak internal URLs, credentials, request payloads or sensitive business data?
13. Does projection_boundaries.py correctly separate allowed Calculator projection use from forbidden external-authority claims?
14. Is projection-boundary enforcement actually wired into core service paths, or only available as a helper?
15. Are there any direct current Calculator transports to Accounting, Warehouse, Prepress or CRM?
16. Are accounting/prepress/warehouse references in output packages transport calls or only downstream draft/projection contracts?
17. Does Calculator implement any Integration Gateway client/adapter today?
18. Which current direct couplings are CONTRADICTS versus CURRENT_USEFUL evidence pending migration?
19. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW after boundary reconciliation?

# Primary P09 sources

## `apps/admin/catalog/services/library_client.py`

- packet_role: `PRIMARY_SOURCE`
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

- packet_role: `PRIMARY_SOURCE`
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

- packet_role: `PRIMARY_SOURCE`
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

- packet_role: `PRIMARY_SOURCE`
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

- packet_role: `PRIMARY_SOURCE`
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

## `apps/api/backend/calculator_engine/adapters/alerts/telegram.py`

- packet_role: `PRIMARY_SOURCE`
- sha256: `a5d13dd4ce9b76f39f0fbc4b5f4ca87917eaa233d9da50db1e5dadda3124ce05`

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

## `support/tests/unit/test_library_http_client.py`

- packet_role: `PRIMARY_TEST`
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

- packet_role: `PRIMARY_TEST`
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

- packet_role: `PRIMARY_TEST`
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

## `support/tests/unit/test_telegram_alerts.py`

- packet_role: `PRIMARY_TEST`
- sha256: `b8c921316f1c701c24b0002b493478ed55ffae744e21f4eedc44b08b96e85f54`

```python
from __future__ import annotations

from calculator_engine.adapters.alerts.telegram import build_intake_alert_message


def test_build_intake_alert_message_contains_key_fields() -> None:
    message = build_intake_alert_message(
        event_type="intake_idempotency_conflict",
        detail="Idempotency key already exists for different request payload.",
        payload={
            "brand_code": "printmaster_pl",
            "external_order_id": "SITE-ORDER-5001",
            "external_customer_id": "SITE-CUSTOMER-5001",
            "idempotency_key": "idem-manual-5001",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
        },
    )

    assert "intake_idempotency_conflict" in message
    assert "printmaster_pl" in message
    assert "SITE-ORDER-5001" in message
    assert "idem-manual-5001" in message
```

# Supporting direct call-site / cross-packet evidence

These files are included only because they materially wire or consume a P09 adapter/boundary. They remain primary evidence for their own semantic packets.

## `apps/admin/catalog/services/catalog_sync.py`

- packet_role: `SUPPORTING_CROSS_PACKET_CALLSITE`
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

- packet_role: `SUPPORTING_CROSS_PACKET_CALLSITE`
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

## `apps/admin/catalog/management/commands/sync_catalog_from_library.py`

- packet_role: `SUPPORTING_CROSS_PACKET_CALLSITE`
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

## `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`

- packet_role: `SUPPORTING_CROSS_PACKET_CALLSITE`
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
