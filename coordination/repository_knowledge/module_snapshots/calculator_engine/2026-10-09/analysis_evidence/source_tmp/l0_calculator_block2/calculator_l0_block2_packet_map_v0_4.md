# Calculator Engine L0 — Block 2 refined thematic segmentation

## Baseline

- Current HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Functional baseline: `cef99d0297996f5947b3aeb509412b1b7c0ff7c0`
- Post-baseline canonical change: `.gitignore` only
- HEAD == upstream: `true`
- Canonical worktree clean: `true`

## Packet map

### P01 — pricing_policy_and_rule_semantics

Pricing/rule semantics, tiers/options/modifiers, pricing admin and segment-reference behavior.

- Candidate files: **13**
- Candidate tests: **2**
- Known bounded gap: `filtered_bulk_policy_update`
- Candidate paths:
  - `apps/admin/catalog/admin/admin_pricing.py`
  - `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py`
  - `apps/admin/catalog/migrations/0002_materialprice_operationprice.py`
  - `apps/admin/catalog/models_catalog/model_pricing.py`
  - `apps/admin/catalog/services/pricing.py`
  - `apps/api/backend/calculator_engine/app/routers/price.py`
  - `apps/api/backend/calculator_engine/domain/pricing/__init__.py`
  - `apps/api/backend/calculator_engine/domain/pricing/core.py`
  - `docs/modules/pricing.md`
  - `support/fixtures/calculator/price_breakdown_example.json`
  - `support/fixtures/calculator/scenario_matrix_phase_a.json`
  - `support/tests/unit/test_calculation_scenario_matrix.py`
  - `support/tests/unit/test_price_quote.py`

### P02 — quote_intake_normalization_and_calculation_jobs

Quote intake, normalization, calculation processing, job identity/state and persisted calculation-job semantics.

- Candidate files: **12**
- Candidate tests: **2**
- Candidate paths:
  - `apps/admin/catalog/admin/admin_calculation_jobs.py`
  - `apps/admin/catalog/models_catalog/model_calculation_jobs.py`
  - `apps/admin/catalog/services/calculation_processor.py`
  - `apps/api/backend/calculator_engine/app/intake_normalization.py`
  - `apps/api/backend/calculator_engine/app/routers/intake.py`
  - `apps/api/backend/calculator_engine/app/schemas/intake_v1.py`
  - `apps/api/backend/calculator_engine/app/services/intake_alerts.py`
  - `apps/api/backend/calculator_engine/app/services/intake_application.py`
  - `apps/api/backend/calculator_engine/app/services/intake_request_mapper.py`
  - `support/fixtures/calculator/calculation_job_snapshot_example.json`
  - `support/tests/unit/test_intake_normalization.py`
  - `support/tests/unit/test_intake_quote_api.py`

### P03 — configurator_draft_context_preview_submit_lifecycle

Configurator draft create/update, context, preview, submit and lifecycle consistency.

- Candidate files: **19**
- Candidate tests: **6**
- Candidate paths:
  - `apps/admin/catalog/migrations/0007_configuratordraft.py`
  - `apps/admin/catalog/migrations/0010_alter_configuratordraft_status.py`
  - `apps/admin/catalog/models_catalog/model_configurator_draft.py`
  - `apps/api/backend/calculator_engine/app/routers/configuration_preview.py`
  - `apps/api/backend/calculator_engine/app/routers/configurator_drafts.py`
  - `apps/api/backend/calculator_engine/app/routers/quote_preview.py`
  - `apps/api/backend/calculator_engine/app/services/configurator_context.py`
  - `apps/api/backend/calculator_engine/app/services/configurator_drafts.py`
  - `apps/api/backend/calculator_engine/app/services/configurator_flow.py`
  - `apps/api/backend/calculator_engine/app/services/configurator_submit.py`
  - `docs/architecture/configurator_submit_consistency.md`
  - `docs/configurator_draft_lifecycle.md`
  - `support/fixtures/calculator/scenario_matrix_phase_a.json`
  - `support/tests/unit/test_calculation_scenario_matrix.py`
  - `support/tests/unit/test_configurator_drafts_api.py`
  - `support/tests/unit/test_configurator_drafts_context_api.py`
  - `support/tests/unit/test_configurator_flow_consistency.py`
  - `support/tests/unit/test_configurator_flow_lifecycle.py`
  - `support/tests/unit/test_configurator_submit_consistency.py`

### P04 — library_catalog_projection_and_sync

Library-facing catalog projection/cache/sync behavior and non-canonical local catalog boundary.

- Candidate files: **21**
- Candidate tests: **9**
- Candidate paths:
  - `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py`
  - `apps/admin/catalog/models_catalog/model_catalog_sync.py`
  - `apps/admin/catalog/services/catalog_sync.py`
  - `apps/admin/catalog/services/catalog_sync_alerts.py`
  - `apps/admin/catalog/services/library_client.py`
  - `apps/admin/catalog/services/library_client_fake.py`
  - `apps/admin/catalog/services/library_client_http.py`
  - `apps/admin/catalog/services/library_settings.py`
  - `apps/admin/catalog/services/projection_boundaries.py`
  - `apps/api/backend/calculator_engine/app/routers/brands.py`
  - `apps/api/backend/calculator_engine/app/routers/catalog_sync.py`
  - `apps/api/backend/calculator_engine/app/routers/materials.py`
  - `support/tests/unit/test_brand_catalog_api.py`
  - `support/tests/unit/test_catalog_i18n_api.py`
  - `support/tests/unit/test_catalog_preview_api.py`
  - `support/tests/unit/test_catalog_sync.py`
  - `support/tests/unit/test_catalog_sync_alerts.py`
  - `support/tests/unit/test_catalog_sync_api.py`
  - `support/tests/unit/test_library_http_client.py`
  - `support/tests/unit/test_library_settings.py`
  - `support/tests/unit/test_projection_boundaries.py`

### P05 — material_consumption_imposition_and_production_projection

Material consumption, imposition and production projection semantics.

- Candidate files: **16**
- Candidate tests: **2**
- Candidate paths:
  - `apps/admin/catalog/migrations/0009_impositionjob_and_more.py`
  - `apps/admin/catalog/models_catalog/model_imposition_job.py`
  - `apps/admin/catalog/services/availability.py`
  - `apps/admin/catalog/services/imposition_contracts.py`
  - `apps/admin/catalog/services/imposition_provider_mock.py`
  - `apps/admin/catalog/services/imposition_service.py`
  - `apps/admin/catalog/services/material_consumption.py`
  - `apps/admin/catalog/services/material_consumption_contracts.py`
  - `apps/admin/catalog/services/projection.py`
  - `apps/api/backend/calculator_engine/app/schemas/material_consumption.py`
  - `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`
  - `support/fixtures/calculator/material_consumption_estimate_draft_example.json`
  - `support/fixtures/calculator/material_consumption_estimate_job_example.json`
  - `support/fixtures/calculator/material_consumption_estimate_standalone_example.json`
  - `support/tests/unit/test_imposition_service.py`
  - `support/tests/unit/test_material_consumption.py`

### P06 — calculation_output_package_reporting_and_provenance

Output package, reports, warnings, result projections and provenance/reference versions.

- Candidate files: **22**
- Candidate tests: **6**
- Known bounded gap: `provenance_reference_versions`
- Candidate paths:
  - `apps/admin/catalog/services/report_projection.py`
  - `apps/api/backend/calculator_engine/app/routers/reports.py`
  - `apps/api/backend/calculator_engine/app/schemas/calculation_output_package.py`
  - `apps/api/backend/calculator_engine/app/schemas/reports.py`
  - `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`
  - `docs/architecture/calculation_output_package.md`
  - `support/fixtures/calculator/business_card_quote_package_example.json`
  - `support/fixtures/calculator/calculation_output_package_response_example.json`
  - `support/fixtures/calculator/calculation_output_package_with_warning_response_example.json`
  - `support/fixtures/calculator/calculation_with_warning_example.json`
  - `support/fixtures/calculator/external_report_example.json`
  - `support/fixtures/calculator/flyer_quote_package_example.json`
  - `support/fixtures/calculator/human_report_example.json`
  - `support/fixtures/calculator/manual_custom_operation_example.json`
  - `support/fixtures/calculator/order_draft_package_example.json`
  - `support/fixtures/calculator/quote_draft_example.json`
  - `support/tests/unit/test_calculation_output_package.py`
  - `support/tests/unit/test_calculation_output_package_api.py`
  - `support/tests/unit/test_calculation_output_package_contracts.py`
  - `support/tests/unit/test_calculation_output_package_warnings.py`
  - `support/tests/unit/test_calculation_result_projections.py`
  - `support/tests/unit/test_reports_api.py`

### P07 — api_runtime_request_context_health_and_observability

API runtime composition, request context, middleware/errors, health/doctor/meta and observability.

- Candidate files: **19**
- Candidate tests: **8**
- Candidate paths:
  - `apps/api/backend/calculator_engine/adapters/logging/request_id.py`
  - `apps/api/backend/calculator_engine/adapters/logging/setup.py`
  - `apps/api/backend/calculator_engine/app/api_errors.py`
  - `apps/api/backend/calculator_engine/app/dependencies/context.py`
  - `apps/api/backend/calculator_engine/app/main.py`
  - `apps/api/backend/calculator_engine/app/middleware.py`
  - `apps/api/backend/calculator_engine/app/routers/doctor.py`
  - `apps/api/backend/calculator_engine/app/routers/meta.py`
  - `apps/api/backend/calculator_engine/domain/doctor/checks.py`
  - `apps/api/backend/calculator_engine/shared/request_context.py`
  - `docs/architecture/03-logging.md`
  - `support/tests/unit/test_doctor.py`
  - `support/tests/unit/test_health_endpoint.py`
  - `support/tests/unit/test_logging_basic.py`
  - `support/tests/unit/test_logging_request_id.py`
  - `support/tests/unit/test_meta_router.py`
  - `support/tests/unit/test_request_context_api.py`
  - `support/tests/unit/test_request_id_middleware.py`
  - `support/tests/unit/test_sanity.py`

### P08 — django_admin_persistence_and_database_substrate

Django admin, local persistence, migrations, DB adapters/tooling and legacy persistence substrate.

- Candidate files: **106**
- Candidate tests: **0**
- Candidate paths:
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
  - `apps/admin/catalog/management/commands/diag_admin.py`
  - `apps/admin/catalog/management/commands/seed_catalog_foundation.py`
  - `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py`
  - `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py`
  - `apps/admin/catalog/management/commands/seed_ui_demo.py`
  - `apps/admin/catalog/management/commands/sync_catalog_from_library.py`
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
  - `apps/admin/manage.py`
  - `apps/api/backend/calculator_engine/adapters/cache/__init__.py`
  - `apps/api/backend/calculator_engine/adapters/db/__init__.py`
  - `apps/api/backend/calculator_engine/adapters/db/base.py`
  - `apps/api/backend/calculator_engine/adapters/db/engine.py`
  - `apps/api/backend/calculator_engine/adapters/db/models/material.py`
  - `apps/api/backend/calculator_engine/adapters/db/session.py`
  - `apps/api/backend/calculator_engine/adapters/django_bootstrap.py`
  - `apps/api/backend/calculator_engine/adapters/storage/__init__.py`
  - `apps/api/backend/calculator_engine/scripts/db_ping.py`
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

### P09 — external_integration_adapters_and_boundary_evidence

External adapters/alerts and direct-coupling evidence against current ownership boundaries.

- Candidate files: **10**
- Candidate tests: **4**
- Candidate paths:
  - `apps/admin/catalog/services/library_client.py`
  - `apps/admin/catalog/services/library_client_fake.py`
  - `apps/admin/catalog/services/library_client_http.py`
  - `apps/admin/catalog/services/library_settings.py`
  - `apps/admin/catalog/services/projection_boundaries.py`
  - `apps/api/backend/calculator_engine/adapters/alerts/telegram.py`
  - `support/tests/unit/test_library_http_client.py`
  - `support/tests/unit/test_library_settings.py`
  - `support/tests/unit/test_projection_boundaries.py`
  - `support/tests/unit/test_telegram_alerts.py`

### P10 — governance_coordination_and_legacy_state

Coordination/governance, status drift, manifest integrity, Makefile/operator coverage and architecture eras.

- Candidate files: **62**
- Candidate tests: **3**
- Candidate paths:
  - `Makefile`
  - `README.md`
  - `coordination/README.md`
  - `coordination/blueprint_source.yaml`
  - `coordination/prompts/index.yaml`
  - `coordination/prompts/received/2026-06-02__calculator_engine__apply-module-coordination-standard.md`
  - `coordination/prompts/received/2026-06-02__calculator_engine__directive__coordination-pull-and-calculator-focus-v1.md`
  - `coordination/prompts/received/2026-06-02__calculator_engine__phase-a-calculator-ux-application-flow-hardening.md`
  - `coordination/prompts/received/2026-06-03__calculator_engine__directive__final-coordination-checkpoint-and-pause-v1.md`
  - `coordination/prompts/received/2026-09-23__calculator_engine__directive__historical-candidate-gap-completion-v0-1.md`
  - `coordination/reports/completion/2026-06-02__calculator_engine__report__blueprint-pull-self-check.md`
  - `coordination/reports/completion/2026-06-02__calculator_engine__report__phase-a-progress__responds-to-2026-06-02__calculator_engine__phase-a-calculator-ux-application-flow-hardening.md`
  - `coordination/reports/completion/2026-06-02__calculator_engine__report__sync-checkpoint-before-catalog-alignment.md`
  - `coordination/reports/completion/2026-06-03__calculator_engine__report__blueprint-active-directive-sync-bootstrap.md`
  - `coordination/reports/completion/2026-06-03__calculator_engine__report__final-coordination-checkpoint-and-pause.md`
  - `coordination/reports/index.yaml`
  - `coordination/status/current_status.md`
  - `coordination/status/current_status.yaml`
  - `coordination/status/next_questions_for_blueprint.md`
  - `docs/README.md`
  - `docs/architecture/01-HandBook.md`
  - `docs/architecture/02-architecture.md`
  - `docs/architecture/03-logging.md`
  - `docs/architecture/04-db.md`
  - `docs/architecture/calculation_output_package.md`
  - `docs/architecture/calculation_scenario_coverage.md`
  - `docs/architecture/calculator_application_flow.md`
  - `docs/architecture/configurator_submit_consistency.md`
  - `docs/architecture/data-model.md`
  - `docs/architecture/decisions/ADR-0001-structure.md`
  - `docs/architecture/overview.md`
  - `docs/architecture/project_tree.md`
  - `docs/configurator_draft_lifecycle.md`
  - `docs/db/README.md`
  - `docs/db/backups.md`
  - `docs/db/indexing.md`
  - `docs/db/migrations.md`
  - `docs/db/schema.md`
  - `docs/db/schema/tables.md`
  - `docs/modules/admin.md`
  - `docs/modules/api.md`
  - `docs/modules/pricing.md`
  - `docs/modules/rules.md`
  - `docs/ops/ci.md`
  - `docs/ops/runbooks/local-dev.md`
  - `docs/project_config/Calculator_Engine_Boundaries.md`
  - `docs/project_config/Calculator_Result_Projections.md`
  - `docs/project_config/check_list.md`
  - `docs/project_config/project_structure.txt`
  - `docs/project_config/project_target`
  - `docs/project_config/script_structure.txt`
  - `docs/project_config/work_flow.md`
  - `docs/reference/constants.md`
  - `docs/reference/settings.md`
  - `docs/style/api_backend_conventions.md`
  - `docs/style/test.txt`
  - `forprint_module_manifest.yaml`
  - `scripts/check_blueprint_instructions.py`
  - `scripts/sync_blueprint_directives.py`
  - `support/tests/unit/test_blueprint_coordination.py`
  - `support/tests/unit/test_blueprint_sync_directives.py`
  - `support/tests/unit/test_boundary_docs.py`

### P11 — runtime_configuration_build_and_dependency_substrate

Project/runtime configuration, CI, dependency manifests, Docker and structural package scaffolding.

- Candidate files: **20**
- Candidate tests: **0**
- Candidate paths:
  - `.github/workflows/ci.yml`
  - `apps/api/backend/calculator_engine/__init__.py`
  - `apps/api/backend/calculator_engine/adapters/__init__.py`
  - `apps/api/backend/calculator_engine/app/__init__.py`
  - `apps/api/backend/calculator_engine/app/routers/__init__.py`
  - `apps/api/backend/calculator_engine/domain/__init__.py`
  - `apps/api/backend/calculator_engine/shared/__init__.py`
  - `apps/api/backend/calculator_engine/shared/config.py`
  - `apps/api/backend/calculator_engine/shared/constants.py`
  - `apps/api/backend/calculator_engine/shared/paths.py`
  - `infra/docker/docker-compose.yml`
  - `pyproject.toml`
  - `requirements/admin.txt`
  - `requirements/app.txt`
  - `requirements/dev.txt`
  - `settings/__init__.py`
  - `settings/app_settings.py`
  - `settings/base.toml`
  - `settings/dev.toml`
  - `settings/paths.py`

## Coverage

- Review-relevant tracked paths: **274**
- Cross-packet paths: **41**
- Unassigned review-relevant paths: **0**

## Cross-packet membership

- `apps/admin/catalog/admin/admin_calculation_jobs.py` → P02, P08
- `apps/admin/catalog/admin/admin_pricing.py` → P01, P08
- `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py` → P04, P08
- `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py` → P01, P08
- `apps/admin/catalog/migrations/0002_materialprice_operationprice.py` → P01, P08
- `apps/admin/catalog/migrations/0007_configuratordraft.py` → P03, P08
- `apps/admin/catalog/migrations/0009_impositionjob_and_more.py` → P05, P08
- `apps/admin/catalog/migrations/0010_alter_configuratordraft_status.py` → P03, P08
- `apps/admin/catalog/models_catalog/model_calculation_jobs.py` → P02, P08
- `apps/admin/catalog/models_catalog/model_catalog_sync.py` → P04, P08
- `apps/admin/catalog/models_catalog/model_configurator_draft.py` → P03, P08
- `apps/admin/catalog/models_catalog/model_imposition_job.py` → P05, P08
- `apps/admin/catalog/models_catalog/model_pricing.py` → P01, P08
- `apps/admin/catalog/services/availability.py` → P05, P08
- `apps/admin/catalog/services/calculation_processor.py` → P02, P08
- `apps/admin/catalog/services/catalog_sync.py` → P04, P08
- `apps/admin/catalog/services/catalog_sync_alerts.py` → P04, P08
- `apps/admin/catalog/services/imposition_contracts.py` → P05, P08
- `apps/admin/catalog/services/imposition_provider_mock.py` → P05, P08
- `apps/admin/catalog/services/imposition_service.py` → P05, P08
- `apps/admin/catalog/services/library_client.py` → P04, P08, P09
- `apps/admin/catalog/services/library_client_fake.py` → P04, P08, P09
- `apps/admin/catalog/services/library_client_http.py` → P04, P08, P09
- `apps/admin/catalog/services/library_settings.py` → P04, P08, P09
- `apps/admin/catalog/services/material_consumption.py` → P05, P08
- `apps/admin/catalog/services/material_consumption_contracts.py` → P05, P08
- `apps/admin/catalog/services/pricing.py` → P01, P08
- `apps/admin/catalog/services/projection.py` → P05, P08
- `apps/admin/catalog/services/projection_boundaries.py` → P04, P08, P09
- `apps/admin/catalog/services/report_projection.py` → P06, P08
- `docs/architecture/03-logging.md` → P07, P10
- `docs/architecture/calculation_output_package.md` → P06, P10
- `docs/architecture/configurator_submit_consistency.md` → P03, P10
- `docs/configurator_draft_lifecycle.md` → P03, P10
- `docs/db/migrations.md` → P08, P10
- `docs/modules/pricing.md` → P01, P10
- `support/fixtures/calculator/scenario_matrix_phase_a.json` → P01, P03
- `support/tests/unit/test_calculation_scenario_matrix.py` → P01, P03
- `support/tests/unit/test_library_http_client.py` → P04, P09
- `support/tests/unit/test_library_settings.py` → P04, P09
- `support/tests/unit/test_projection_boundaries.py` → P04, P09

## Next action

Start P01 semantic packet review. Do not implement the September bounded gap during L0 analysis.
