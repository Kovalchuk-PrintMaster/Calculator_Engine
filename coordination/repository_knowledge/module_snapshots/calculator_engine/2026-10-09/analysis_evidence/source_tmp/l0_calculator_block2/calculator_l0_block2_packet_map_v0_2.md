# Calculator Engine L0 — Block 2 thematic segmentation

## Baseline

- Current HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Functional Block 1 baseline: `cef99d0297996f5947b3aeb509412b1b7c0ff7c0`
- Post-baseline canonical change: `.gitignore` only
- HEAD == upstream: `true`
- Canonical worktree clean: `true`

## Packet map

### P01 — pricing_policy_and_rule_semantics
Reconstruct Calculator-owned pricing/rule semantics, pricing administration, tiers/options/modifiers and segment-reference behavior.
- Candidate files: **12**
- Candidate tests: **2**
- Known bounded gap: `filtered_bulk_policy_update`
- Leading candidate paths:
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
  - `support/tests/unit/test_calculation_scenario_matrix.py`
  - `support/tests/unit/test_price_quote.py`

### P02 — quote_intake_normalization_and_calculation_jobs
Trace quote intake, normalization, calculation processing, job identity/state and persisted calculation-job semantics.
- Candidate files: **12**
- Candidate tests: **2**
- Leading candidate paths:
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
Reconstruct configurator draft creation/update, context assembly, preview, submit and lifecycle consistency semantics.
- Candidate files: **17**
- Candidate tests: **5**
- Leading candidate paths:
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
  - `support/tests/unit/test_configurator_drafts_api.py`
  - `support/tests/unit/test_configurator_drafts_context_api.py`
  - `support/tests/unit/test_configurator_flow_consistency.py`
  - `support/tests/unit/test_configurator_flow_lifecycle.py`
  - `support/tests/unit/test_configurator_submit_consistency.py`

### P04 — library_catalog_projection_and_sync
Classify Library-facing catalog projection/cache/sync behavior and prove where local catalog data is non-canonical.
- Candidate files: **21**
- Candidate tests: **8**
- Leading candidate paths:
  - `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py`
  - `apps/admin/catalog/management/commands/sync_catalog_from_library.py`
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
  - `support/tests/unit/test_library_settings.py`
  - `support/tests/unit/test_projection_boundaries.py`

### P05 — material_consumption_imposition_and_production_projection
Trace material-consumption estimation, imposition and production projection semantics without assigning warehouse/prepress truth to Calculator.
- Candidate files: **16**
- Candidate tests: **2**
- Leading candidate paths:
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
Reconstruct result/output-package contracts, reports, warnings, result projections and provenance/reference-version semantics.
- Candidate files: **13**
- Candidate tests: **6**
- Known bounded gap: `provenance_reference_versions`
- Leading candidate paths:
  - `apps/admin/catalog/services/report_projection.py`
  - `apps/api/backend/calculator_engine/app/routers/reports.py`
  - `apps/api/backend/calculator_engine/app/schemas/calculation_output_package.py`
  - `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`
  - `docs/architecture/calculation_output_package.md`
  - `support/fixtures/calculator/calculation_output_package_response_example.json`
  - `support/fixtures/calculator/calculation_output_package_with_warning_response_example.json`
  - `support/tests/unit/test_calculation_output_package.py`
  - `support/tests/unit/test_calculation_output_package_api.py`
  - `support/tests/unit/test_calculation_output_package_contracts.py`
  - `support/tests/unit/test_calculation_output_package_warnings.py`
  - `support/tests/unit/test_calculation_result_projections.py`
  - `support/tests/unit/test_reports_api.py`

### P07 — api_runtime_request_context_health_and_observability
Map FastAPI runtime composition, request context, middleware/errors, health/doctor/meta surfaces and logging/observability.
- Candidate files: **17**
- Candidate tests: **7**
- Leading candidate paths:
  - `apps/api/backend/calculator_engine/adapters/logging/request_id.py`
  - `apps/api/backend/calculator_engine/adapters/logging/setup.py`
  - `apps/api/backend/calculator_engine/app/api_errors.py`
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

### P08 — django_admin_persistence_and_database_substrate
Separate Django admin/local persistence and migration substrate from business authority; identify legacy/reuse/migration candidates.
- Candidate files: **98**
- Candidate tests: **0**
- Leading candidate paths:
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
  - ... +73 more in JSON map

### P09 — external_integration_adapters_and_boundary_evidence
Review external adapters/alerts and direct-coupling evidence, especially Library and Telegram-facing code, against current ownership boundaries.
- Candidate files: **8**
- Candidate tests: **3**
- Leading candidate paths:
  - `apps/admin/catalog/services/library_client.py`
  - `apps/admin/catalog/services/library_client_fake.py`
  - `apps/admin/catalog/services/library_client_http.py`
  - `apps/admin/catalog/services/library_settings.py`
  - `apps/api/backend/calculator_engine/adapters/alerts/telegram.py`
  - `support/tests/unit/test_library_settings.py`
  - `support/tests/unit/test_projection_boundaries.py`
  - `support/tests/unit/test_telegram_alerts.py`

### P10 — governance_coordination_and_legacy_state
Classify coordination/governance surfaces, status drift, invalid manifest, Makefile/operator coverage and historical architecture eras.
- Candidate files: **62**
- Candidate tests: **3**
- Leading candidate paths:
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
  - ... +37 more in JSON map

## Cross-packet membership

Cross-membership is intentional evidence of coupling; it is not an error before semantic review.

- `apps/admin/catalog/admin/admin_calculation_jobs.py` → P02, P08
- `apps/admin/catalog/admin/admin_pricing.py` → P01, P08
- `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py` → P04, P08
- `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py` → P01, P08
- `apps/admin/catalog/management/commands/sync_catalog_from_library.py` → P04, P08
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
- `apps/admin/catalog/services/projection_boundaries.py` → P04, P08
- `apps/admin/catalog/services/report_projection.py` → P06, P08
- `docs/architecture/03-logging.md` → P07, P10
- `docs/architecture/calculation_output_package.md` → P06, P10
- `docs/architecture/configurator_submit_consistency.md` → P03, P10
- `docs/configurator_draft_lifecycle.md` → P03, P10
- `docs/db/migrations.md` → P08, P10
- `docs/modules/pricing.md` → P01, P10
- `support/tests/unit/test_library_settings.py` → P04, P09
- `support/tests/unit/test_projection_boundaries.py` → P04, P09

## Unassigned review-relevant paths

- `.github/workflows/ci.yml`
- `apps/api/backend/calculator_engine/__init__.py`
- `apps/api/backend/calculator_engine/adapters/__init__.py`
- `apps/api/backend/calculator_engine/adapters/cache/__init__.py`
- `apps/api/backend/calculator_engine/adapters/db/__init__.py`
- `apps/api/backend/calculator_engine/adapters/db/base.py`
- `apps/api/backend/calculator_engine/adapters/db/engine.py`
- `apps/api/backend/calculator_engine/adapters/db/models/material.py`
- `apps/api/backend/calculator_engine/adapters/db/session.py`
- `apps/api/backend/calculator_engine/adapters/storage/__init__.py`
- `apps/api/backend/calculator_engine/app/__init__.py`
- `apps/api/backend/calculator_engine/app/dependencies/context.py`
- `apps/api/backend/calculator_engine/app/routers/__init__.py`
- `apps/api/backend/calculator_engine/app/schemas/reports.py`
- `apps/api/backend/calculator_engine/domain/__init__.py`
- `apps/api/backend/calculator_engine/scripts/db_ping.py`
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
- `support/fixtures/calculator/business_card_quote_package_example.json`
- `support/fixtures/calculator/calculation_with_warning_example.json`
- `support/fixtures/calculator/external_report_example.json`
- `support/fixtures/calculator/flyer_quote_package_example.json`
- `support/fixtures/calculator/human_report_example.json`
- `support/fixtures/calculator/manual_custom_operation_example.json`
- `support/fixtures/calculator/order_draft_package_example.json`
- `support/fixtures/calculator/quote_draft_example.json`
- `support/fixtures/calculator/scenario_matrix_phase_a.json`
- `support/tests/unit/test_library_http_client.py`
- `support/tests/unit/test_sanity.py`

## Bounded September gap placement

- `filtered_bulk_policy_update` → **P01**
- `provenance_reference_versions` → **P06**

## Next action

Start semantic review with P01. Do not implement September gaps during L0 analysis.
