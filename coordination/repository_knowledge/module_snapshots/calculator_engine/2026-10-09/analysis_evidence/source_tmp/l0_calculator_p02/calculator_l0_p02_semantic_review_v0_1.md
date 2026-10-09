# Calculator Engine L0 — P02 semantic review closeout

## Status

- P02: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- HEAD == upstream: `true`
- Canonical worktree clean: `true`
- Canonical mutation performed: `false`
- Focused tests: `17 passed`

## Primary finding

The current intake path is one coherent May-2026 generation: request-shape mapping -> deterministic normalization -> resolved locale/currency context -> Calculator CalculationRequest -> idempotency/job orchestration -> current pricing -> report projection -> completed/failed CalculationJob -> HTTP response.

`CalculationJob` is Calculator-local execution/audit state. `external_order_id`, `external_customer_id`, `customer_ref`, product/material codes and brand code are stored references/snapshots; they do not make Calculator the canonical owner of orders, customers, catalog or brand identity.

## Idempotency semantics

Idempotency lookup is by `idempotency_key`. Equality is checked against `CalculationRequest.to_normalized_payload()`.

Compared fields:
- `source`
- `brand_code`
- `customer_ref`
- `external_order_id`
- `external_customer_id`
- `idempotency_key`
- `product_template_code`
- `material_code`
- `quantity`
- `selected_operation_codes`
- `locale`
- `currency`

`input_payload_json`, raw request shape and external client metadata are audit evidence and are not part of the idempotency equality payload.

## Context/default resolution

- explicit locale/currency override all defaults;
- when a brand is supplied, local `UiBrand` runtime defaults are used before request-context fallback;
- without usable brand defaults, request-context locale/currency is used;
- authority of the local brand projection is deferred to P04 and must not be interpreted here as canonical brand truth.

## Alert boundary

`intake_alerts.py` / Telegram transport is best-effort: absence of credentials or send failure returns false and does not define calculation success. The direct Calculator -> Telegram coupling conflicts with the current Integration Gateway transport boundary and is deferred to P09 reconciliation.

## Duplicate regression surface

- `test_price_quote.py`: 7 test functions.
- All 7 are AST-equivalent to functions in `test_intake_quote_api.py`.
- `test_intake_quote_api.py` adds 2 current coverage points: `test_external_intake_quote_accepts_schema_v1_mobile_envelope` and `test_external_intake_quote_rejects_unknown_schema_version`.
- Classification: `test_price_quote.py` = `DUPLICATE`; no deletion during L0.

## File classification

- `apps/admin/catalog/admin/admin_calculation_jobs.py` -> **CURRENT_USEFUL**: Admin inspection surface over Calculator-local calculation jobs; not order/customer authority.
- `apps/admin/catalog/models_catalog/model_calculation_jobs.py` -> **CURRENT_CANONICAL**: Current Calculator-owned calculation execution/audit state with external references stored as snapshots.
- `apps/admin/catalog/services/calculation_processor.py` -> **CURRENT_CANONICAL**: Current job creation/idempotency/pricing/report/finalization orchestration.
- `apps/api/backend/calculator_engine/app/intake_normalization.py` -> **CURRENT_CANONICAL**: Current deterministic normalization of quote-intake processing fields.
- `apps/api/backend/calculator_engine/app/routers/intake.py` -> **CURRENT_USEFUL**: Current HTTP surface delegating to application logic and projecting errors/responses.
- `apps/api/backend/calculator_engine/app/schemas/intake_v1.py` -> **CURRENT_CANONICAL**: Current v1 external envelope/client/data contract accepted by the intake mapper.
- `apps/api/backend/calculator_engine/app/services/intake_alerts.py` -> **CONTRADICTS**: Best-effort operational alerting is current behavior but directly couples Calculator to Telegram transport instead of the current Gateway boundary.
- `apps/api/backend/calculator_engine/app/services/intake_application.py` -> **CURRENT_CANONICAL**: Current mapping -> normalization -> context resolution -> CalculationRequest -> processing flow.
- `apps/api/backend/calculator_engine/app/services/intake_request_mapper.py` -> **CURRENT_CANONICAL**: Current compatibility mapper for legacy-flat and versioned v1 intake shapes.
- `support/fixtures/calculator/calculation_job_snapshot_example.json` -> **CURRENT_USEFUL**: Current example of persisted calculation-job/result snapshot semantics.
- `support/tests/unit/test_intake_normalization.py` -> **CURRENT_USEFUL**: Focused current regression evidence for trimming, case normalization, quantity conversion and operation de-duplication.
- `support/tests/unit/test_intake_quote_api.py` -> **CURRENT_USEFUL**: Primary current intake API regression surface including v1 envelope and unknown-version behavior.
- `support/tests/unit/test_price_quote.py` -> **DUPLICATE** (primary packet `P02`): Seven test functions are an exact AST-equivalent subset of test_intake_quote_api.py; retain during L0, retirement only after bounded reconciliation.

## Direct dependency classification

- `apps/admin/catalog/services/calculation_contracts.py` -> **CURRENT_CANONICAL** (primary packet `P02`): Defines the exact request/result contract and normalized idempotency-comparison payload.
- `apps/admin/catalog/services/brand_runtime.py` -> **CURRENT_USEFUL** (primary packet `P04`): Current dependency for locale/currency defaults; authority of UiBrand projection is deferred to P04.
- `apps/admin/catalog/services/brand_projection.py` -> **CURRENT_USEFUL** (primary packet `P04`): Cross-packet evidence that brand defaults/templates are local projected/runtime semantics, not P02-owned identity.
- `apps/api/backend/calculator_engine/shared/request_context.py` -> **CURRENT_USEFUL** (primary packet `P07`): Current locale/currency fallback semantics based on explicit/header/country context.
- `apps/api/backend/calculator_engine/app/api_errors.py` -> **CURRENT_USEFUL** (primary packet `P07`): Transport/API error envelope mapping; useful current surface, not calculation-domain truth.
- `apps/api/backend/calculator_engine/adapters/alerts/telegram.py` -> **CONTRADICTS** (primary packet `P09`): Best-effort direct Telegram transport is a legacy external-channel coupling requiring P09 reconciliation.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE
- `CalculationRequest` / `CalculationResult` contracts.
- `CalculationJob` execution/audit persistence.
- request mapper + deterministic normalization.
- `process_quote_intake` and `process_calculation_request`.
- `test_intake_quote_api.py` as primary intake regression suite.

### EXTEND
- Future intake compatibility only through explicit contract versioning.
- Future job evidence without converting CalculationJob into canonical order/customer truth.

### ADAPT
- Brand/default resolution toward explicit projection/reference semantics after P04.
- Operational alert dispatch toward Integration Gateway transport semantics after P09.

### REPLACE
- Direct Calculator-to-Telegram transport after P09 reconciliation.

### NEW
- No NEW implementation authorized during L0 P02 review.

## Next

Build and review P03: configurator draft/context/preview/submit lifecycle.
