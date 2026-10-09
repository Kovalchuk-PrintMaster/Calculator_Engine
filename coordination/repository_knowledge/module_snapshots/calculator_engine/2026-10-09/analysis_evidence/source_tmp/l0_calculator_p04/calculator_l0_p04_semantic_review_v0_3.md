# Calculator Engine L0 — P04 Semantic Review v0.1

## Status

- Packet: `P04 library_catalog_projection_and_sync`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Focused tests: **22 passed**
- Canonical mutation performed: `false`

## Ownership conclusion

Library remains canonical catalog authority. Calculator stores and consumes non-canonical local/import projections for calculation, preview, cache and snapshot purposes. Projection-boundary code explicitly forbids using those rows as canonical truth, global registry, or Library replacement.

## Key findings

- `run_catalog_sync()` currently invokes each entity sync function twice; the recorded run counters are accumulated only from the second invocation.
- `CatalogSyncRun.Status.FAILED` exists, but `run_catalog_sync()` does not transition to it on top-level/client failure.
- incremental `since` is not propagated by operation-type and product-type sync.
- Library HTTP transport exists and has exactly one explicit operator-facing Django management-command instantiation (`sync_catalog_from_library.py`); it remains unavailable without `CALC_LIBRARY_BASE_URL` and no background or automatic activation is proven by this review.
- direct catalog-sync Telegram alerting contradicts Integration Gateway transport ownership.
- UiBrand import depends on a local UiSkin by code; UiSkin and template visibility are not part of the current Library client import contract.
- the old `/materials` router is a superseded SQLAlchemy skeleton that returns `[]`.

## Primary classifications

- `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py` — **CURRENT_USEFUL** — development/demo localization seed for Calculator-local catalog projections; not canonical Library authority
- `apps/admin/catalog/models_catalog/model_catalog_sync.py` — **CURRENT_CANONICAL** — Calculator-local synchronization audit/evidence model; does not own canonical catalog truth
- `apps/admin/catalog/services/catalog_sync.py` — **CONTRADICTS** — intended projection sync is current, but orchestration invokes every sync function twice, does not realize FAILED state, and inconsistently propagates since
- `apps/admin/catalog/services/catalog_sync_alerts.py` — **CONTRADICTS** — direct Calculator-to-Telegram transport bypasses the Integration Gateway transport boundary
- `apps/admin/catalog/services/library_client.py` — **CURRENT_CANONICAL** — provider-neutral Library projection DTO/port contract; canonical truth remains external to Calculator
- `apps/admin/catalog/services/library_client_fake.py` — **CURRENT_USEFUL** — deterministic test/sandbox Library source
- `apps/admin/catalog/services/library_client_http.py` — **UNCERTAIN_NEEDS_RECONCILIATION** — implemented direct HTTP adapter is useful evidence but transport ownership must be reconciled in P09 with Integration Gateway
- `apps/admin/catalog/services/library_settings.py` — **CURRENT_USEFUL** — configuration for optional Library HTTP adapter; empty base URL keeps it unavailable by default
- `apps/admin/catalog/services/projection_boundaries.py` — **CURRENT_CANONICAL** — explicitly encodes non-canonical projection ownership and allowed/forbidden use
- `apps/api/backend/calculator_engine/app/routers/brands.py` — **CURRENT_USEFUL** — read API over Calculator-local brand/catalog projection with request-context defaults
- `apps/api/backend/calculator_engine/app/routers/catalog_sync.py` — **CURRENT_USEFUL** — read-only diagnostic projection of latest Calculator-local sync run
- `apps/api/backend/calculator_engine/app/routers/materials.py` — **SUPERSEDED** — legacy SQLAlchemy table-ping skeleton always returns an empty list despite current Django Material projection model
- `support/tests/unit/test_brand_catalog_api.py` — **CURRENT_USEFUL** — regression evidence for brand projection and locale/currency defaults
- `support/tests/unit/test_catalog_i18n_api.py` — **CURRENT_USEFUL** — regression evidence for localized projection labels
- `support/tests/unit/test_catalog_preview_api.py` — **CURRENT_USEFUL** — cross-P01/P04 regression evidence for configuration and quote preview
- `support/tests/unit/test_catalog_sync.py` — **CURRENT_USEFUL** — partial-error regression evidence, but insufficient to detect current exactly-once/statistics defect
- `support/tests/unit/test_catalog_sync_alerts.py` — **CURRENT_USEFUL** — documents current alert behavior, including the transport-boundary contradiction
- `support/tests/unit/test_catalog_sync_api.py` — **CURRENT_USEFUL** — regression evidence for sync-run diagnostic API
- `support/tests/unit/test_library_http_client.py` — **CURRENT_USEFUL** — minimal guard evidence for HTTP adapter configuration
- `support/tests/unit/test_library_settings.py` — **CURRENT_USEFUL** — configuration-default regression evidence
- `support/tests/unit/test_projection_boundaries.py` — **CURRENT_USEFUL** — explicit regression evidence that Library/local catalog rows remain non-canonical projections

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- LibraryCatalogClient DTO/Protocol boundary
- CatalogSyncRun/CatalogSyncIssue as Calculator-local sync evidence
- projection_boundaries ownership guard
- Material/ProductTemplate/UiBrand local projection models
- brand_projection and brand_runtime local projection semantics
- build_product_configuration_preview and current P04 regression tests

### EXTEND

- exactly-once catalog-sync regression coverage
- FAILED-run transition and top-level client failure coverage
- incremental since propagation coverage for every sync entity
- HTTP adapter contract tests if retained after P09 reconciliation
- projection-boundary assertions at additional calculation entry points where useful
- explicit deletion/tombstone policy only after Library contract reconciliation

### ADAPT

- run_catalog_sync to execute each entity sync exactly once and report truthful counts
- run_catalog_sync failure semantics so STARTED runs do not remain stranded on top-level failures
- operation-type/product-type incremental fetch to propagate since consistently
- Library HTTP transport to the approved Integration Gateway transport boundary if live integration is retained
- catalog sync alert dispatch to the approved transport boundary

### REPLACE

- legacy /materials SQLAlchemy empty-list skeleton with current projection API semantics or retire the route
- direct Telegram alert dispatch after P09 transport reconciliation
- direct Library HTTP transport if P09 confirms Integration Gateway must own cross-module transport

### NEW

- none during L0 semantic review

## Cross-packet reconciliation

- P01: configuration/quote preview consumes P04 projections and P01 pricing.
- P02: brand runtime defaults feed intake normalization/job semantics.
- P03: configurator drafts resolve ProductTemplate/Material/UiBrand projections.
- P05: material-consumption projection already uses projection-boundary guards.
- P09: Library HTTP and direct Telegram transport need integration-boundary reconciliation.

## Next

`P05_SEMANTIC_PACKET_BUILD`
