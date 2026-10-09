# Calculator Engine L0 — P08 Internal Segmentation v0.1

## Status

- Parent packet: `P08 django_admin_persistence_and_database_substrate`
- Status: `INTERNAL_SEGMENTATION_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Parent candidate files: **106**
- Block 2 direct candidate test files: **0**
- Canonical mutation performed: `false`

## Segmentation rule

Every refined P08 candidate is assigned to exactly one bounded P08 subpacket. Cross-packet references remain evidence only and do not transfer business authority to P08.

## P08-A — django_project_shell_and_admin_operator_surface

Django project bootstrap, settings/URLs/ASGI/WSGI, admin registration and operator-facing admin shell.

- File count: **21**

- `apps/admin/__init__.py`
- `apps/admin/calc_admin/__init__.py`
- `apps/admin/calc_admin/asgi.py`
- `apps/admin/calc_admin/settings.py`
- `apps/admin/calc_admin/urls.py`
- `apps/admin/calc_admin/wsgi.py`
- `apps/admin/catalog/__init__.py`
- `apps/admin/catalog/admin.py`
- `apps/admin/catalog/admin/__init__.py`
- `apps/admin/catalog/admin/admin_calculation_jobs.py`
- `apps/admin/catalog/admin/admin_capabilities.py`
- `apps/admin/catalog/admin/admin_material_categories.py`
- `apps/admin/catalog/admin/admin_materials.py`
- `apps/admin/catalog/admin/admin_operation_types.py`
- `apps/admin/catalog/admin/admin_pricing.py`
- `apps/admin/catalog/admin/admin_product_templates.py`
- `apps/admin/catalog/admin/admin_product_types.py`
- `apps/admin/catalog/admin/admin_sizes.py`
- `apps/admin/catalog/admin/admin_ui.py`
- `apps/admin/catalog/apps.py`
- `apps/admin/manage.py`

## P08-B — django_catalog_models_and_current_persistence_contracts

Current Django model definitions and local persistence contracts, separated from canonical business authority.

- File count: **22**

- `apps/admin/catalog/models.py`
- `apps/admin/catalog/models_catalog/__init__.py`
- `apps/admin/catalog/models_catalog/model_calculation_jobs.py`
- `apps/admin/catalog/models_catalog/model_catalog_sync.py`
- `apps/admin/catalog/models_catalog/model_configurator_draft.py`
- `apps/admin/catalog/models_catalog/model_finishing_kind.py`
- `apps/admin/catalog/models_catalog/model_imposition_job.py`
- `apps/admin/catalog/models_catalog/model_material_aliases.py`
- `apps/admin/catalog/models_catalog/model_material_categories.py`
- `apps/admin/catalog/models_catalog/model_material_operation_capabilities.py`
- `apps/admin/catalog/models_catalog/model_materials.py`
- `apps/admin/catalog/models_catalog/model_operation_types.py`
- `apps/admin/catalog/models_catalog/model_pricing.py`
- `apps/admin/catalog/models_catalog/model_product_kind_name.py`
- `apps/admin/catalog/models_catalog/model_product_template_operations.py`
- `apps/admin/catalog/models_catalog/model_product_templates.py`
- `apps/admin/catalog/models_catalog/model_product_types.py`
- `apps/admin/catalog/models_catalog/model_sizes.py`
- `apps/admin/catalog/models_catalog/model_sync_metadata.py`
- `apps/admin/catalog/models_catalog/model_ui_brand_product_template_visibility.py`
- `apps/admin/catalog/models_catalog/model_ui_brands.py`
- `apps/admin/catalog/models_catalog/model_ui_skins.py`

## P08-C — django_migration_lineage_and_schema_history

Django migration history and schema-evolution evidence; historical lineage is not treated as current semantic authority.

- File count: **11**

- `apps/admin/catalog/migrations/0001_initial.py`
- `apps/admin/catalog/migrations/0002_materialprice_operationprice.py`
- `apps/admin/catalog/migrations/0003_material_name_i18n_materialcategory_description_i18n_and_more.py`
- `apps/admin/catalog/migrations/0004_backfill_i18n_fields.py`
- `apps/admin/catalog/migrations/0005_uiskin_uibrand_uibrandproducttemplatevisibility.py`
- `apps/admin/catalog/migrations/0006_calculationjob.py`
- `apps/admin/catalog/migrations/0007_configuratordraft.py`
- `apps/admin/catalog/migrations/0008_catalogsyncrun_material_external_id_and_more.py`
- `apps/admin/catalog/migrations/0009_impositionjob_and_more.py`
- `apps/admin/catalog/migrations/0010_alter_configuratordraft_status.py`
- `apps/admin/catalog/migrations/__init__.py`

## P08-D — django_management_commands_seed_and_sync_surfaces

Operator commands for diagnostics, seeds and catalog synchronization; classify demo/bootstrap/operator behavior versus live authority.

- File count: **6**

- `apps/admin/catalog/management/commands/diag_admin.py`
- `apps/admin/catalog/management/commands/seed_catalog_foundation.py`
- `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py`
- `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py`
- `apps/admin/catalog/management/commands/seed_ui_demo.py`
- `apps/admin/catalog/management/commands/sync_catalog_from_library.py`

## P08-E — django_service_persistence_consumers_and_local_helpers

Django-side services/views/tests/utils that consume local persistence. Many are cross-packet business evidence and must not gain P08 ownership.

- File count: **26**

- `apps/admin/catalog/services/__init__.py`
- `apps/admin/catalog/services/availability.py`
- `apps/admin/catalog/services/brand_projection.py`
- `apps/admin/catalog/services/brand_runtime.py`
- `apps/admin/catalog/services/calculation_contracts.py`
- `apps/admin/catalog/services/calculation_processor.py`
- `apps/admin/catalog/services/catalog_sync.py`
- `apps/admin/catalog/services/catalog_sync_alerts.py`
- `apps/admin/catalog/services/imposition_contracts.py`
- `apps/admin/catalog/services/imposition_provider_mock.py`
- `apps/admin/catalog/services/imposition_service.py`
- `apps/admin/catalog/services/library_client.py`
- `apps/admin/catalog/services/library_client_fake.py`
- `apps/admin/catalog/services/library_client_http.py`
- `apps/admin/catalog/services/library_settings.py`
- `apps/admin/catalog/services/material_consumption.py`
- `apps/admin/catalog/services/material_consumption_contracts.py`
- `apps/admin/catalog/services/pricing.py`
- `apps/admin/catalog/services/projection.py`
- `apps/admin/catalog/services/projection_boundaries.py`
- `apps/admin/catalog/services/report_projection.py`
- `apps/admin/catalog/services/route_builder.py`
- `apps/admin/catalog/tests.py`
- `apps/admin/catalog/utils/__init__.py`
- `apps/admin/catalog/utils/i18n.py`
- `apps/admin/catalog/views.py`

## P08-F — fastapi_persistence_adapters_and_django_bridge

FastAPI-side DB/cache/storage adapters, Django bootstrap bridge and DB ping tooling; identify current versus legacy/inert persistence generations.

- File count: **9**

- `apps/api/backend/calculator_engine/adapters/cache/__init__.py`
- `apps/api/backend/calculator_engine/adapters/db/__init__.py`
- `apps/api/backend/calculator_engine/adapters/db/base.py`
- `apps/api/backend/calculator_engine/adapters/db/engine.py`
- `apps/api/backend/calculator_engine/adapters/db/models/material.py`
- `apps/api/backend/calculator_engine/adapters/db/session.py`
- `apps/api/backend/calculator_engine/adapters/django_bootstrap.py`
- `apps/api/backend/calculator_engine/adapters/storage/__init__.py`
- `apps/api/backend/calculator_engine/scripts/db_ping.py`

## P08-G — legacy_alembic_db_operator_and_migration_tooling

Alembic/infra DB lineage, DB dump/restore tooling and non-Django migration documentation; reconcile with the current Django persistence generation.

- File count: **11**

- `docs/db/migrations.md`
- `infra/db/alembic.ini`
- `infra/db/alembic/env.py`
- `infra/db/alembic/versions/20251109_0001_init_materials.py`
- `infra/db/alembic/versions/20251111_0002_print_colors.py`
- `infra/db/alembic/versions/20251111_0003_catalog_core.py`
- `infra/db/alembic/versions/20251111_0004_pk_fix_print_colors.py`
- `infra/db/alembic/versions/20251111_0005_seed_basics.py`
- `infra/db/alembic/versions/20251111_0006_merge_heads.py`
- `support/db/db_dump_select.py`
- `support/db/db_restore.py`

## Cross-packet hint counts

- `P01`: 5
- `P02`: 3
- `P03`: 3
- `P04`: 11
- `P05`: 11
- `P06`: 1
- `P07`: 1
- `P09`: 4

## Next

`P08-A_SEMANTIC_PACKET_BUILD_REVIEW`
