# Calculator Engine L0 — P03 semantic review closeout

## Status

- P03: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- HEAD == upstream: `true`
- Canonical worktree clean: `true`
- Canonical mutation performed: `false`
- Focused tests: `18 passed`

## Effective lifecycle

Current runtime lifecycle proven by service code/tests:

```text
draft
  -> configuration_in_progress
  -> quote_ready
  -> submitted
```

`archived` is recognized as a terminal flow state but no current transition into it is implemented.

## Model/runtime lifecycle mismatch

- Django model choices: `['draft', 'quoted', 'submitted']`
- Runtime flow statuses: `['quote_ready', 'submitted', 'archived', 'draft', 'configuration_in_progress']`
- Runtime-only statuses: `['archived', 'configuration_in_progress', 'quote_ready']`
- Model-only stale status: `['quoted']`

This is a current structural mismatch. It is recorded for later bounded reconciliation; no migration/model repair is performed during L0.

## Preview and submit semantics

- Draft quote preview uses current P01 `build_price_quote`, not the legacy deterministic pricing stub.
- Submit delegates to P02 `process_quote_intake`.
- Before finalizing the draft, submit validates currency, subtotal, total, material, quantity, selected operations and route codes against preview/report outputs.
- Successful submit stores local snapshot evidence (`last_submitted_job_public_id`, timestamp, preview total/currency/route) and marks the draft `submitted`.
- Submit produces Calculator calculation/job/report output; it does not create canonical order lifecycle truth.

## Submit repeat/concurrency semantics

- Sequential repeat submit is rejected because `submitted` resolves to `can_submit=false`.
- This is not an idempotent replay contract: no submit idempotency key is supplied.
- No explicit `transaction.atomic` or `select_for_update` guard exists in submit.
- Therefore concurrent duplicate-submit protection is `NOT_PROVEN`.

## Terminal draft mutation gap

- `update_configurator_draft` has no explicit submitted/archived status guard.
- Mutable fields are assigned before lifecycle state is re-resolved.
- Because submitted/archived flow preserves the terminal status, field mutation after terminal state is structurally possible.
- Desired terminal immutability/edit policy is therefore `UNCERTAIN_NEEDS_RECONCILIATION`; no behavior change is made during L0.

## Legacy / duplicate residue

- `configurator_drafts.py` defines four submit schema classes twice; duplicate pairs are AST-equivalent.
- `quote_preview.py` defines `get_quote_preview` twice.
- The first definition is decorated and is the live FastAPI route.
- The second is undecorated, shadows the module symbol, lacks the `context` parameter and still references `context`.
- These are bounded cleanup candidates, not L0 cleanup actions.

## File classification

- `apps/admin/catalog/migrations/0007_configuratordraft.py` -> **HISTORICAL_CONTEXT**: Initial May-2026 schema lineage; status choices reflect the earlier draft/quoted/submitted generation.
- `apps/admin/catalog/migrations/0010_alter_configuratordraft_status.py` -> **HISTORICAL_CONTEXT**: June lifecycle migration changed field width but retained stale draft/quoted/submitted choices.
- `apps/admin/catalog/models_catalog/model_configurator_draft.py` -> **CONTRADICTS**: The persistence model is live, but its TextChoices omit configuration_in_progress, quote_ready and archived while retaining unused quoted.
- `apps/api/backend/calculator_engine/app/routers/configuration_preview.py` -> **CURRENT_USEFUL** (primary packet `P04`): Current standalone catalog/configuration preview surface; useful cross-evidence but not ConfiguratorDraft lifecycle authority.
- `apps/api/backend/calculator_engine/app/routers/configurator_drafts.py` -> **CONTRADICTS**: Current draft HTTP API is live, but four submit response/request schema classes are defined twice in the same module.
- `apps/api/backend/calculator_engine/app/routers/quote_preview.py` -> **CONTRADICTS** (primary packet `P01/P04`): The decorated route uses current pricing, but a second same-name undecorated function shadows the module symbol and contains stale/broken context handling.
- `apps/api/backend/calculator_engine/app/services/configurator_context.py` -> **CURRENT_CANONICAL**: Current draft context and quote preview behavior; preview delegates to current P01 build_price_quote.
- `apps/api/backend/calculator_engine/app/services/configurator_drafts.py` -> **CURRENT_CANONICAL**: Current draft working-state service; terminal-state patch mutability remains an explicit reconciliation gap.
- `apps/api/backend/calculator_engine/app/services/configurator_flow.py` -> **CURRENT_CANONICAL**: Authoritative current runtime derivation of draft step/capability state.
- `apps/api/backend/calculator_engine/app/services/configurator_submit.py` -> **CURRENT_CANONICAL**: Current submit path delegates into P02 intake and validates preview/result/report consistency before marking submitted.
- `docs/architecture/configurator_submit_consistency.md` -> **CURRENT_USEFUL**: Matches current preview/submit/report consistency behavior and explicitly rejects foreign order/CRM/Gateway/accounting/warehouse ownership.
- `docs/configurator_draft_lifecycle.md` -> **CURRENT_USEFUL**: Matches runtime lifecycle states; archived is documented as optional/later and has no current transition surface.
- `support/fixtures/calculator/scenario_matrix_phase_a.json` -> **CURRENT_USEFUL** (primary packet `P01/P03`): Current regression scenarios spanning pricing, preview, material estimate and submit.
- `support/tests/unit/test_calculation_scenario_matrix.py` -> **CURRENT_USEFUL** (primary packet `P01/P03`): Current scenario-level consistency evidence across draft preview, estimate and submit.
- `support/tests/unit/test_configurator_drafts_api.py` -> **CURRENT_USEFUL**: Current regression evidence for draft creation, brand defaults, reads, updates and validation.
- `support/tests/unit/test_configurator_drafts_context_api.py` -> **CURRENT_USEFUL**: Current context/preview readiness and incomplete-draft regression evidence.
- `support/tests/unit/test_configurator_flow_consistency.py` -> **CURRENT_USEFUL**: Current consistency evidence across calculator projections.
- `support/tests/unit/test_configurator_flow_lifecycle.py` -> **CURRENT_USEFUL**: Proves draft -> configuration_in_progress -> quote_ready -> submitted transitions.
- `support/tests/unit/test_configurator_submit_consistency.py` -> **CURRENT_USEFUL**: Proves preview/submit/saved-report consistency and persisted submit snapshot evidence.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE
- ConfiguratorDraft local working-state persistence.
- `resolve_configurator_draft_flow_state` runtime lifecycle semantics.
- draft context and draft quote preview.
- current P01 pricing path.
- submit preview/result consistency validation.
- P02 intake/calculation handoff.
- current regression suite.

### EXTEND
- Terminal-state regression coverage after lifecycle policy is reconciled.
- Submit replay/concurrency coverage after desired semantics are explicitly decided.

### ADAPT
- Model status choices to reconciled runtime lifecycle.
- Draft update rules for submitted/archived terminal states.
- Standalone preview surfaces to clear P01/P04 ownership.

### REPLACE
- Duplicate submit schema declarations with one declaration set.
- Shadowing legacy `get_quote_preview` definition with one supported implementation after bounded cleanup.

### NEW
- No NEW implementation authorized during L0 P03 review.

## Cross-packet boundaries

- P01: pricing semantics consumed by quote preview.
- P02: submit-to-calculation intake/job handoff.
- P04: catalog/template/material/brand projection surfaces.
- P05: material-consumption estimate.
- P06: saved reports/output semantics.

## Next

Build and review P04: Library catalog projection and sync.
