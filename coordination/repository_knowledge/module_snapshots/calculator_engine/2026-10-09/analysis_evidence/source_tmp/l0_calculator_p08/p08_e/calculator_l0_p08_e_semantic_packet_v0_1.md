# Calculator Engine L0 — P08-E Semantic Packet v0.1

## Packet identity

- Parent: `P08 django_admin_persistence_and_database_substrate`
- Packet: `P08-E django_service_persistence_consumers_and_local_helpers`
- Branch: `main`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Canonical mutation performed: `false`
- Service execution performed: `false`
- DB access performed: `false`
- External call performed: `false`
- Primary files: **26**
- Direct local dependencies: **3**
- Supporting tests: **12**
- Total supporting files: **15**

## Persistence surface summary

- Mutating service files: **3**
- Read-only ORM service files: **2**
- Pure/no-direct-ORM files: **21**
- Files with transaction.atomic: **1**
- Files with select_for_update: **0**
- Transport-adjacent files: **5**

```json
{
  "mutating_file_count": 3,
  "mutating_files": [
    "apps/admin/catalog/services/calculation_processor.py",
    "apps/admin/catalog/services/catalog_sync.py",
    "apps/admin/catalog/services/imposition_service.py"
  ],
  "read_only_orm_file_count": 2,
  "read_only_orm_files": [
    "apps/admin/catalog/services/brand_runtime.py",
    "apps/admin/catalog/services/pricing.py"
  ],
  "pure_or_no_direct_orm_file_count": 21,
  "pure_or_no_direct_orm_files": [
    "apps/admin/catalog/services/__init__.py",
    "apps/admin/catalog/services/availability.py",
    "apps/admin/catalog/services/brand_projection.py",
    "apps/admin/catalog/services/calculation_contracts.py",
    "apps/admin/catalog/services/catalog_sync_alerts.py",
    "apps/admin/catalog/services/imposition_contracts.py",
    "apps/admin/catalog/services/imposition_provider_mock.py",
    "apps/admin/catalog/services/library_client.py",
    "apps/admin/catalog/services/library_client_fake.py",
    "apps/admin/catalog/services/library_client_http.py",
    "apps/admin/catalog/services/library_settings.py",
    "apps/admin/catalog/services/material_consumption.py",
    "apps/admin/catalog/services/material_consumption_contracts.py",
    "apps/admin/catalog/services/projection.py",
    "apps/admin/catalog/services/projection_boundaries.py",
    "apps/admin/catalog/services/report_projection.py",
    "apps/admin/catalog/services/route_builder.py",
    "apps/admin/catalog/tests.py",
    "apps/admin/catalog/utils/__init__.py",
    "apps/admin/catalog/utils/i18n.py",
    "apps/admin/catalog/views.py"
  ],
  "transaction_file_count": 1,
  "transaction_files": [
    "apps/admin/catalog/services/calculation_processor.py"
  ],
  "row_lock_file_count": 0,
  "row_lock_files": [],
  "transport_adjacent_file_count": 5,
  "transport_adjacent_files": [
    "apps/admin/catalog/services/catalog_sync_alerts.py",
    "apps/admin/catalog/services/imposition_provider_mock.py",
    "apps/admin/catalog/services/imposition_service.py",
    "apps/admin/catalog/services/library_client_fake.py",
    "apps/admin/catalog/services/library_client_http.py"
  ],
  "aggregate_orm_signals": {
    "model_save": 9,
    "objects_create": 15,
    "objects_filter": 9,
    "objects_first": 9,
    "objects_get": 7,
    "transaction_atomic": 1
  },
  "model_consumer_map": {
    "CalculationJob": [
      "apps/admin/catalog/services/calculation_processor.py"
    ],
    "CatalogSyncIssue": [
      "apps/admin/catalog/services/catalog_sync.py"
    ],
    "CatalogSyncRun": [
      "apps/admin/catalog/services/catalog_sync.py"
    ],
    "ImpositionJob": [
      "apps/admin/catalog/services/imposition_service.py"
    ],
    "Material": [
      "apps/admin/catalog/services/availability.py",
      "apps/admin/catalog/services/calculation_processor.py",
      "apps/admin/catalog/services/catalog_sync.py",
      "apps/admin/catalog/services/pricing.py",
      "apps/admin/catalog/services/projection.py",
      "apps/admin/catalog/services/route_builder.py"
    ],
    "MaterialCategory": [
      "apps/admin/catalog/services/catalog_sync.py"
    ],
    "MaterialOperationCapability": [
      "apps/admin/catalog/services/availability.py"
    ],
    "MaterialPrice": [
      "apps/admin/catalog/services/pricing.py"
    ],
    "OperationPrice": [
      "apps/admin/catalog/services/pricing.py"
    ],
    "OperationType": [
      "apps/admin/catalog/services/availability.py",
      "apps/admin/catalog/services/catalog_sync.py"
    ],
    "ProductTemplate": [
      "apps/admin/catalog/services/availability.py",
      "apps/admin/catalog/services/calculation_processor.py",
      "apps/admin/catalog/services/catalog_sync.py",
      "apps/admin/catalog/services/imposition_service.py",
      "apps/admin/catalog/services/pricing.py",
      "apps/admin/catalog/services/projection.py",
      "apps/admin/catalog/services/route_builder.py"
    ],
    "ProductTemplateOperation": [
      "apps/admin/catalog/services/availability.py"
    ],
    "ProductType": [
      "apps/admin/catalog/services/catalog_sync.py"
    ],
    "UiBrand": [
      "apps/admin/catalog/services/brand_projection.py",
      "apps/admin/catalog/services/brand_runtime.py",
      "apps/admin/catalog/services/catalog_sync.py"
    ],
    "UiSkin": [
      "apps/admin/catalog/services/catalog_sync.py"
    ]
  }
}
```

## Safety boundary

All evidence in this packet is obtained through static parsing and tracked-source search. No service function, Django ORM query, database connection, provider, alert or transport call is executed.

## Semantic review questions

1. Which service/helper files are persistence read-only, persistence-mutating, pure contracts/projections, or transport-adjacent?
2. Which current Django models does each service read and/or write?
3. Where do P01 pricing, P02 CalculationJob, P03 ConfiguratorDraft, P04 catalog sync, P05 material/imposition and P06 report/output flows touch persistence?
4. Which persistence invariants are enforced by model constraints versus service code only?
5. Which mutating service paths use transaction.atomic, row locks, idempotency keys, get_or_create/update_or_create or explicit terminal-state guards?
6. Are there service paths that mutate durable audit/result evidence after completion?
7. Are local Library projections consistently treated as projections rather than canonical catalog truth?
8. Where can services overwrite Library-origin projection fields or provenance?
9. Does service-layer write ordering allow partial local state when an exception occurs?
10. Which synchronous operations create multiple related rows without one transaction boundary?
11. Which service files duplicate persistence construction already identified across P05/P06?
12. Which functions create IDs/timestamps/projection artifacts on reads instead of persisting stable artifacts?
13. Do any services directly instantiate transport clients or alert adapters that belong to P09?
14. Are fake/mock providers reachable from current service paths and, if so, how is their evidence persisted?
15. Which service/helper files have no bounded current test consumer or runtime consumer and may be historical residue?
16. Are there duplicate helpers, compatibility wrappers or shadowed service generations?
17. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW after service-layer persistence reconciliation?

## Service summaries

### `apps/admin/catalog/services/__init__.py`

- functions: `[]`
- classes: `[]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `[]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/services/availability.py`

- functions: `["get_available_operations", "is_material_allowed_for_template"]`
- classes: `["AvailableOperation"]`
- imported_current_models: `["Material", "MaterialOperationCapability", "OperationType", "ProductTemplate", "ProductTemplateOperation"]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `["apps/admin/catalog/models.py"]`
- bounded_test_hits: `[]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/services/brand_projection.py`

- functions: `["build_brand_catalog_projection"]`
- classes: `["BrandCatalogProjection", "BrandTemplateOption"]`
- imported_current_models: `["UiBrand"]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `["apps/admin/catalog/models.py"]`
- bounded_test_hits: `[]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/services/brand_runtime.py`

- functions: `["resolve_brand_runtime_defaults"]`
- classes: `["BrandRuntimeDefaults"]`
- imported_current_models: `["UiBrand"]`
- orm_read_signal_count: **2**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `["apps/admin/catalog/models.py"]`
- bounded_test_hits: `[]`

ORM signals:

```json
{
  "objects_filter": 1,
  "objects_first": 1
}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/services/calculation_contracts.py`

- functions: `[]`
- classes: `["CalculationRequest", "CalculationResult"]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `["support/tests/unit/test_material_consumption.py"]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{
  "idempotency_key": 3
}
```

### `apps/admin/catalog/services/calculation_processor.py`

- functions: `["build_calculation_result_from_job", "create_calculation_job", "fail_calculation_job", "finalize_calculation_job", "get_reused_calculation_job", "process_calculation_request", "run_calculation_request"]`
- classes: `["CalculationIdempotencyConflictError", "CalculationProcessingError"]`
- imported_current_models: `["CalculationJob", "Material", "ProductTemplate"]`
- orm_read_signal_count: **4**
- orm_mutation_signal_count: **3**
- transaction.atomic: `true`
- select_for_update: `false`
- direct_local_imports: `["apps/admin/catalog/models.py", "apps/admin/catalog/services/calculation_contracts.py", "apps/admin/catalog/services/pricing.py", "apps/admin/catalog/services/report_projection.py", "apps/admin/catalog/services/route_builder.py"]`
- bounded_test_hits: `["support/tests/unit/test_material_consumption.py"]`

ORM signals:

```json
{
  "objects_get": 2,
  "objects_filter": 1,
  "objects_first": 1,
  "objects_create": 1,
  "model_save": 2,
  "transaction_atomic": 1
}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{
  "idempotency_key": 5,
  "transaction.atomic": 1,
  "status =": 4,
  "status=": 1
}
```

### `apps/admin/catalog/services/catalog_sync.py`

- functions: `["_merge_name_uk", "run_catalog_sync", "sync_material_categories", "sync_materials", "sync_operation_types", "sync_product_templates", "sync_product_types", "sync_ui_brands"]`
- classes: `["CatalogSyncStats"]`
- imported_current_models: `["CatalogSyncIssue", "CatalogSyncRun", "Material", "MaterialCategory", "OperationType", "ProductTemplate", "ProductType", "UiBrand", "UiSkin"]`
- orm_read_signal_count: **15**
- orm_mutation_signal_count: **20**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `["apps/admin/catalog/models.py", "apps/admin/catalog/models_catalog/model_sync_metadata.py"]`
- bounded_test_hits: `["support/tests/unit/test_catalog_sync.py", "support/tests/unit/test_catalog_sync_api.py"]`

ORM signals:

```json
{
  "objects_get": 3,
  "objects_filter": 6,
  "objects_first": 6,
  "objects_create": 13,
  "model_save": 7
}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{
  "status =": 1,
  "status=": 1,
  "source_system": 7,
  "external_id": 24,
  "source_updated_at": 6
}
```

### `apps/admin/catalog/services/catalog_sync_alerts.py`

- functions: `["build_catalog_sync_alert_message", "notify_catalog_sync_issues"]`
- classes: `[]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `["apps/api/backend/calculator_engine/adapters/alerts/telegram.py"]`
- bounded_test_hits: `["support/tests/unit/test_catalog_sync_alerts.py"]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{
  "send_telegram_alert": 2,
  "notify_catalog_sync_issues": 1,
  "telegram": 3
}
```

Guard/provenance signals:

```json
{
  "status=": 1,
  "source_system": 1,
  "external_id": 2
}
```

### `apps/admin/catalog/services/imposition_contracts.py`

- functions: `[]`
- classes: `["ImpositionProvider", "ImpositionRequest", "ImpositionResult"]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `[]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/services/imposition_provider_mock.py`

- functions: `[]`
- classes: `["MockImpositionProvider"]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `[]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{
  "MockImpositionProvider": 1
}
```

Guard/provenance signals:

```json
{
  "status=": 4
}
```

### `apps/admin/catalog/services/imposition_service.py`

- functions: `["build_imposition_job"]`
- classes: `["ImpositionServiceError"]`
- imported_current_models: `["ImpositionJob", "ProductTemplate"]`
- orm_read_signal_count: **2**
- orm_mutation_signal_count: **1**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `["apps/admin/catalog/models.py"]`
- bounded_test_hits: `["support/tests/unit/test_imposition_service.py"]`

ORM signals:

```json
{
  "objects_filter": 1,
  "objects_first": 1,
  "objects_create": 1
}
```

Boundary signals:

```json
{
  "MockImpositionProvider": 2
}
```

Guard/provenance signals:

```json
{
  "status=": 1
}
```

### `apps/admin/catalog/services/library_client.py`

- functions: `[]`
- classes: `["LibraryCatalogClient", "LibraryMaterialCategoryDTO", "LibraryMaterialDTO", "LibraryOperationTypeDTO", "LibraryProductTemplateDTO", "LibraryProductTypeDTO", "LibraryUiBrandDTO"]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `["support/tests/unit/test_catalog_sync.py"]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{
  "external_id": 6
}
```

### `apps/admin/catalog/services/library_client_fake.py`

- functions: `[]`
- classes: `["FakeLibraryCatalogClient"]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `["support/tests/unit/test_catalog_sync.py", "support/tests/unit/test_catalog_sync_api.py"]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{
  "FakeLibraryCatalogClient": 1
}
```

Guard/provenance signals:

```json
{
  "external_id": 9
}
```

### `apps/admin/catalog/services/library_client_http.py`

- functions: `["_iso_or_none"]`
- classes: `["LibraryHttpClient", "LibraryHttpClientError"]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `["support/tests/unit/test_library_http_client.py"]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{
  "LibraryHttpClient": 5,
  "httpx.": 1
}
```

Guard/provenance signals:

```json
{
  "external_id": 12
}
```

### `apps/admin/catalog/services/library_settings.py`

- functions: `["_as_bool", "get_library_settings"]`
- classes: `["LibrarySettings"]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `["support/tests/unit/test_library_settings.py"]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/services/material_consumption.py`

- functions: `["_utc_now_iso", "build_material_consumption_estimate", "material_consumption_estimate_to_dict"]`
- classes: `[]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `["support/tests/unit/test_material_consumption.py"]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/services/material_consumption_contracts.py`

- functions: `[]`
- classes: `["MaterialConsumptionEstimate"]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `[]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/services/pricing.py`

- functions: `["_apply_waste", "_round_money", "build_price_quote"]`
- classes: `["PricingDataError", "QuoteLine", "QuoteResult"]`
- imported_current_models: `["Material", "MaterialPrice", "OperationPrice", "ProductTemplate"]`
- orm_read_signal_count: **2**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `["apps/admin/catalog/models.py"]`
- bounded_test_hits: `[]`

ORM signals:

```json
{
  "objects_get": 2
}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/services/projection.py`

- functions: `["build_product_configuration_preview", "get_material_options_for_template"]`
- classes: `["MaterialOption", "ProductConfigurationPreview"]`
- imported_current_models: `["Material", "ProductTemplate"]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `["apps/admin/catalog/models.py"]`
- bounded_test_hits: `["support/tests/unit/test_boundary_docs.py"]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/services/projection_boundaries.py`

- functions: `["_normalize", "assert_projection_usage", "build_projection_boundary_descriptor"]`
- classes: `["ProjectionBoundaryDescriptor", "ProjectionBoundaryError"]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `["support/tests/unit/test_projection_boundaries.py"]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{
  "source_system": 11
}
```

### `apps/admin/catalog/services/report_projection.py`

- functions: `["_serialize_quote_line", "_serialize_route_step", "build_external_quote_response", "build_human_quote_report"]`
- classes: `[]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `["apps/admin/catalog/services/calculation_contracts.py", "apps/admin/catalog/services/pricing.py"]`
- bounded_test_hits: `[]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/services/route_builder.py`

- functions: `["build_route", "validate_selected_operation_codes"]`
- classes: `["RouteStep", "RouteValidationError"]`
- imported_current_models: `["Material", "ProductTemplate"]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `["apps/admin/catalog/models.py"]`
- bounded_test_hits: `[]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/tests.py`

- functions: `[]`
- classes: `[]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `["support/tests/unit/test_logging_basic.py", "support/tests/unit/test_meta_router.py", "support/tests/unit/test_request_id_middleware.py"]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/utils/__init__.py`

- functions: `[]`
- classes: `[]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `[]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/utils/i18n.py`

- functions: `["get_i18n_value", "make_i18n_value"]`
- classes: `[]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `[]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

### `apps/admin/catalog/views.py`

- functions: `[]`
- classes: `[]`
- imported_current_models: `[]`
- orm_read_signal_count: **0**
- orm_mutation_signal_count: **0**
- transaction.atomic: `false`
- select_for_update: `false`
- direct_local_imports: `[]`
- bounded_test_hits: `[]`

ORM signals:

```json
{}
```

Boundary signals:

```json
{}
```

Guard/provenance signals:

```json
{}
```

# Primary P08-E sources

## `apps/admin/catalog/services/__init__.py`

- packet_role: `PRIMARY`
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

## `apps/admin/catalog/services/brand_projection.py`

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

## `apps/admin/catalog/services/calculation_contracts.py`

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

## `apps/admin/catalog/services/pricing.py`

- packet_role: `PRIMARY`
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

## `apps/admin/catalog/services/route_builder.py`

- packet_role: `PRIMARY`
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

## `apps/admin/catalog/tests.py`

- packet_role: `PRIMARY`
- sha256: `a960ef03d661542435acf6e4a0589fcbba3f7c38ab5cc51d60cc45d76ab75883`

```python
# Create your tests here.

```

## `apps/admin/catalog/utils/__init__.py`

- packet_role: `PRIMARY`
- sha256: `ab51e1fc2d6eb688ccc53f3cf2650992d6ead8f640f5c635a69456a2822a948e`

```python
from .i18n import get_i18n_value, make_i18n_value

__all__ = ["get_i18n_value", "make_i18n_value"]
```

## `apps/admin/catalog/utils/i18n.py`

- packet_role: `PRIMARY`
- sha256: `f44756ba125a3863554ebf22fae2bcf99f224e0fd7af8fa4db5da5dd52f3ff0f`

```python
from __future__ import annotations


def get_i18n_value(data: dict | None, locale: str, fallback: str = "uk") -> str:
    """Return localized value with safe fallback."""
    if not isinstance(data, dict):
        return ""

    value = data.get(locale) or data.get(fallback)
    if isinstance(value, str) and value.strip():
        return value

    for item in data.values():
        if isinstance(item, str) and item.strip():
            return item

    return ""


def make_i18n_value(
    primary_locale: str,
    primary_value: str,
    **extra: str,
) -> dict[str, str]:
    """Build normalized i18n dict."""
    result: dict[str, str] = {}

    if primary_value.strip():
        result[primary_locale] = primary_value.strip()

    for locale, value in extra.items():
        if isinstance(value, str) and value.strip():
            result[locale] = value.strip()

    return result
```

## `apps/admin/catalog/views.py`

- packet_role: `PRIMARY`
- sha256: `178d895e09ea16a2b47da8d77aeb72249c703accd1c682cc3642217dce19eca2`

```python
# Create your views here.

```

# Supporting dependencies and tests

Only direct local imports and bounded unit-test consumers are included. They remain primary evidence for their own semantic packets where applicable.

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

## `apps/admin/catalog/models_catalog/model_sync_metadata.py`

- packet_role: `SUPPORTING_DIRECT_IMPORT`
- sha256: `06a2b3f4020d3143316a1264b5fcd4da28e4228b96fd3fc165d845ca45e7a87e`

```python
from __future__ import annotations

from django.db import models


class SyncSourceSystem(models.TextChoices):
    LOCAL = "local", "Local"
    LIBRARY = "library", "Library"


class SyncMetadataMixin(models.Model):
    external_id = models.CharField(max_length=128, blank=True, default="", db_index=True)
    source_system = models.CharField(
        max_length=16,
        choices=SyncSourceSystem.choices,
        default=SyncSourceSystem.LOCAL,
        db_index=True,
    )
    source_updated_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        abstract = True
```

## `apps/api/backend/calculator_engine/adapters/alerts/telegram.py`

- packet_role: `SUPPORTING_DIRECT_IMPORT`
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

## `support/tests/unit/test_boundary_docs.py`

- packet_role: `SUPPORTING_TEST`
- sha256: `eaab3f823bc9f252abed7b68da60441d00047a84333c9d661ede21f4378db755`

```python
from __future__ import annotations

from pathlib import Path


def test_calculator_engine_boundaries_doc_contains_required_markers() -> None:
	path = Path("docs/project_config/Calculator_Engine_Boundaries.md")
	assert path.exists(), "Boundary doc is missing."

	content = path.read_text(encoding="utf-8").lower()

	assert "projection" in content
	assert "cache" in content
	assert "snapshot" in content
	assert "development-only" in content
	assert "not:" in content or "does not own" in content
	assert "material_consumption_estimate" in content
	assert "warehouse reservation" in content
	assert "canonical_truth" in content
	assert "global_registry" in content
	assert "library_replacement" in content
	assert "projection safeguard policy" in content
	assert "calculation result projections" in content
	assert "human_report" in content
	assert "external_report" in content
	assert "explicit_price_breakdown" in content
	assert "gateway replacement" in content
	assert "scenario" in content or "projection safeguard policy" in content


def test_calculation_scenario_coverage_doc_exists_and_has_required_markers() -> None:
    path = Path("docs/architecture/calculation_scenario_coverage.md")
    assert path.exists(), "Scenario coverage doc is missing."

    content = path.read_text(encoding="utf-8").lower()

    assert "scenario coverage" in content
    assert "local catalog" in content
    assert "non-canonical" in content
    assert "preview/submit/report parity" in content
```

## `support/tests/unit/test_catalog_sync.py`

- packet_role: `SUPPORTING_TEST`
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

- packet_role: `SUPPORTING_TEST`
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

- packet_role: `SUPPORTING_TEST`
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

## `support/tests/unit/test_imposition_service.py`

- packet_role: `SUPPORTING_TEST`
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

## `support/tests/unit/test_library_http_client.py`

- packet_role: `SUPPORTING_TEST`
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

- packet_role: `SUPPORTING_TEST`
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

## `support/tests/unit/test_logging_basic.py`

- packet_role: `SUPPORTING_TEST`
- sha256: `817228b7a6810d7ec76f85196b2a2a59184981799d16484494a060438ebcbb5f`

```python
# support/tests/unit/test_logging_basic.py
import logging

from calculator_engine.adapters.logging.setup import setup_logging


def test_logging_writes_without_errors(caplog):
    setup_logging(debug=True)
    logger = logging.getLogger("price")
    with caplog.at_level(logging.INFO):
        logger.info("test-log", extra={"context": {"k": "v"}})
    assert any("test-log" in rec.message for rec in caplog.records)

```

## `support/tests/unit/test_material_consumption.py`

- packet_role: `SUPPORTING_TEST`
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

## `support/tests/unit/test_meta_router.py`

- packet_role: `SUPPORTING_TEST`
- sha256: `a0680d35f2be29b4814e9a4210588cb622065ba47578770f1aec7d79c2cdc105`

```python
"""Unit tests for /meta router endpoints."""

from fastapi.testclient import TestClient

from calculator_engine.app.main import app


def test_meta_ping() -> None:
    """GET /meta/ping returns a tiny, stable payload."""
    client = TestClient(app)
    r = client.get("/meta/ping")
    assert r.status_code == 200
    body = r.json()
    assert body == {"status": "ok", "pong": 1}


def test_meta_info() -> None:
    """GET /meta/info exposes service name, version, env and docs link."""
    client = TestClient(app)
    r = client.get("/meta/info")
    assert r.status_code == 200
    body = r.json()
    assert "service" in body and isinstance(body["service"], str)
    assert "version" in body and isinstance(body["version"], str)
    assert "env" in body and isinstance(body["env"], str)
    assert body["docs"] == "/docs"

```

## `support/tests/unit/test_projection_boundaries.py`

- packet_role: `SUPPORTING_TEST`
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

## `support/tests/unit/test_request_id_middleware.py`

- packet_role: `SUPPORTING_TEST`
- sha256: `29362c27add149717b984b1d1bbc21f61b96fbe68228c6001ea96352adcf89e5`

```python
"""Unit tests for Request-ID middleware."""

from fastapi.testclient import TestClient

from calculator_engine.app.main import app


def test_request_id_is_generated() -> None:
    """Server generates X-Request-ID when client does not send one."""
    client = TestClient(app)
    r = client.get("/health")
    assert r.status_code == 200
    assert "X-Request-ID" in r.headers
    assert len(r.headers["X-Request-ID"]) > 0


def test_request_id_is_propagated() -> None:
    """Server propagates client-provided X-Request-ID."""
    client = TestClient(app)
    rid = "test-fixed-id-123"
    r = client.get("/meta/ping", headers={"X-Request-ID": rid})
    assert r.status_code == 200
    assert r.headers.get("X-Request-ID") == rid

```
