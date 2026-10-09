# Calculator Engine L0 — P01 semantic review closeout

## Status

- P01: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- HEAD == upstream: `true`
- Canonical worktree clean: `true`
- Canonical mutation performed: `false`
- Focused tests: `9 passed`

## Primary finding

Calculator currently contains two pricing generations in parallel:

1. **Current pricing line** — Django-backed `MaterialPrice` / `OperationPrice` + `build_price_quote`, used by calculation processor, quote preview, configurator context and material-consumption projection.
2. **Live legacy pricing line** — mounted `/price/quote` FastAPI route -> `domain/pricing/core.py`, which still performs deterministic placeholder pricing.

The legacy line is therefore not dead code and is not yet safe to retire. It is classified as a live contradictory legacy surface requiring bounded reconciliation.

## Policy-layer finding

- Implemented pricing tiers: `false`
- Implemented audience/segment pricing modifiers: `false`
- Implemented `filtered_bulk_policy_update`: `false`
- Existing `b2c/b2b/partner` references are declarations/validation only, not pricing behavior.

## File classification

- `apps/admin/catalog/admin/admin_pricing.py` → **CURRENT_USEFUL**: Admin UI over Calculator pricing persistence; useful but not pricing authority by itself.
- `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py` → **CURRENT_USEFUL**: Seeds demonstrational local pricing values; not production pricing truth.
- `apps/admin/catalog/migrations/0002_materialprice_operationprice.py` → **HISTORICAL_CONTEXT**: Required migration history for current persistence, not current pricing semantics.
- `apps/admin/catalog/models_catalog/model_pricing.py` → **CURRENT_CANONICAL**: Current Calculator-owned persistence for material/operation pricing parameters.
- `apps/admin/catalog/services/pricing.py` → **CURRENT_CANONICAL**: Current route/material/operation based pricing implementation used by active flows.
- `apps/api/backend/calculator_engine/app/routers/price.py` → **CONTRADICTS**: Still mounted but delegates to deterministic stub and claims audience/options behavior not implemented in current calculation.
- `apps/api/backend/calculator_engine/domain/pricing/__init__.py` → **UNCERTAIN_NEEDS_RECONCILIATION**: Structural package for still-live legacy pricing route; cannot retire independently yet.
- `apps/api/backend/calculator_engine/domain/pricing/core.py` → **CONTRADICTS**: Still invoked by mounted /price/quote route but uses fixed placeholder pricing and ignores audience modifiers.
- `docs/modules/pricing.md` → **HISTORICAL_CONTEXT**: Documents intended tier/audience/options/VAT pipeline but also identifies deterministic MVP stub; not current implementation truth.
- `support/fixtures/calculator/price_breakdown_example.json` → **CURRENT_USEFUL**: Represents current material + waste + operations + setup/unit price breakdown semantics.
- `support/fixtures/calculator/scenario_matrix_phase_a.json` → **CURRENT_USEFUL**: Current scenario evidence for quantity, route, finishing and total relationships.
- `support/tests/unit/test_calculation_scenario_matrix.py` → **CURRENT_USEFUL**: Exercises configurator preview/material estimate/submit consistency using current pricing path.
- `support/tests/unit/test_price_quote.py` → **CURRENT_USEFUL** (primary packet `P02`): Current test evidence, but semantically centered on intake/idempotency/context/report behavior rather than P01 pricing policy.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE
- `MaterialPrice`, `OperationPrice` persistence.
- `build_price_quote` current calculation service.
- Current price-breakdown/scenario fixtures and regression coverage.

### EXTEND
- Governed pricing-policy layer above current pricing primitives.
- Focused regression coverage for future pricing-policy behavior.

### ADAPT
- Django pricing admin for governed policy management.
- Customer/segment values as external references/context, never Calculator-owned customer truth.

### REPLACE
- Legacy `/price/quote` deterministic-stub path, but only after dependency-safe reconciliation.

### NEW
- No NEW implementation authorized during L0.
- `filtered_bulk_policy_update` remains a September bounded gap, not current implementation.

## Cross-packet notes

- `test_price_quote.py` is retained as evidence here but primary semantic ownership moves to P02.
- Scenario matrix remains intentional cross-evidence between P01 and P03.
- Legacy `/price/quote` remains wired through `main.py`; retirement requires explicit later reconciliation.

## Next

Build and review P02: quote intake, normalization and calculation-job semantics.
