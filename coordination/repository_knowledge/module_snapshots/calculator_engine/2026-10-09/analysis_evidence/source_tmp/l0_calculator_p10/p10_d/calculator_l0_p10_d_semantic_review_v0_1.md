# Calculator Engine L0 — P10-D Semantic Review Closeout v0.1

## Status

- Packet: `P10-D current_architecture_boundaries_lifecycle_and_result_contract_docs`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Primary documents: `11`
- Tests/Make/scripts executed: `false`
- External calls / DB access: `false`
- Canonical mutation performed: `false`

## Core conclusion

P10-D is a **mixed documentation generation**, not one coherent current architecture set. `Calculator_Engine_Boundaries.md`, `Calculator_Result_Projections.md` and configurator consistency policy remain strong current policy. The output-package, scenario, lifecycle and application-flow docs remain useful but need reconciliation with later implementation evidence.

Two documents materially contradict the current implementation: `03-logging.md` and `docs/modules/pricing.md`. The early `check_list.md` is historical context, while `work_flow.md` is a superseded Calculator-local catalog/admin target architecture whose ownership model predates the current Library-canonical boundary.

## Findings

- `P10D-F01` — **Logging documentation is stale against the current runtime**: 03-logging.md still uses obsolete src/... paths and explicitly claims setup_logging() runs at app startup. P07 proved it is not startup-wired and found duplicate request-id generations.
- `P10D-F02` — **Pricing documentation describes the legacy placeholder generation**: docs/modules/pricing.md presents tier selection, audience modifiers and deterministic placeholder values as the current MVP. P01 found none of the tier/segment behavior in the current pricing engine and retained the placeholder /price/quote path only as a live legacy contradiction.
- `P10D-F03` — **Calculation Output Package boundary is broadly correct but incomplete**: The document correctly denies canonical order/catalog/accounting/warehouse/CRM/Prepress/Gateway ownership and keeps accounting/prepress structures as drafts. It does not document regenerated projection IDs/timestamps, non-immutable package regeneration or the exact provenance-reference-version gap from P06.
- `P10D-F04` — **Library temporal framing is stale in the output-package document**: It says canonical product/service/material/operation definitions are expected to belong to Library 'in the future'. P04 already established Library as the canonical owner and Calculator as projection/cache consumer.
- `P10D-F05` — **Application-flow documentation is directionally current but simplified**: Configurator creation/update, preview, estimate, submit and saved result access remain valid, but the doc omits normalization, request context, idempotency, durable CalculationJob processing and downstream output-package construction.
- `P10D-F06` — **Configurator lifecycle documentation handles archived carefully**: The doc calls archived an optional later state rather than claiming an implemented transition. This is consistent with P03: runtime recognizes archived as terminal but exposes no archived transition.
- `P10D-F07` — **Boundary documentation is the strongest current policy surface**: Calculator_Engine_Boundaries.md correctly defines local catalog rows as projections and excludes canonical catalog, CRM identity/order, warehouse, accounting, Prepress and Gateway ownership.
- `P10D-F08` — **Boundary policy is stronger than current enforcement**: The boundary doc says runtime/test safeguards must enforce projection-only usage. P09 proved projection-boundary enforcement is not globally wired, so this must be read as canonical policy rather than evidence that enforcement is complete.
- `P10D-F09` — **Result-projection ownership documentation remains current**: Calculator_Result_Projections.md correctly separates calculation snapshots/reports from operational order, warehouse, accounting, CRM and payment truth and keeps downstream consumption from transferring ownership.
- `P10D-F10` — **The checklist is an early project snapshot, not a current inventory**: It records the small /health, /meta, /price/quote skeleton and logging/package foundations. P07 and later packets show a materially larger runtime and governance/persistence/integration surface.
- `P10D-F11` — **work_flow.md target architecture is superseded by ecosystem ownership**: Its reusable principles—stable engine, declarative rules, no eval, operation handlers—remain valuable, but the document assigns materials/products/compatibility/prices to Calculator-local DB/admin. Current architecture places canonical catalog semantics in Library and local Calculator structures in projection/cache roles.
- `P10D-F12` — **Documentation has no single reconciled current architecture entry point**: Canonical boundary/result-policy docs coexist with legacy pricing/logging docs, an early checklist and a superseded local-catalog target architecture. A future governed documentation reconciliation should separate current policy, current implementation state and historical design material.

## Classification

| Path | Classification | Role |
|---|---|---|
| `docs/architecture/03-logging.md` | `CONTRADICTS` | `stale_logging_runtime_documentation` |
| `docs/architecture/calculation_output_package.md` | `CURRENT_USEFUL` | `current_downstream_safe_output_boundary_document_with_gaps` |
| `docs/architecture/calculation_scenario_coverage.md` | `CURRENT_USEFUL` | `scenario_hardening_policy` |
| `docs/architecture/calculator_application_flow.md` | `CURRENT_USEFUL` | `simplified_current_calculator_application_flow` |
| `docs/architecture/configurator_submit_consistency.md` | `CURRENT_CANONICAL` | `preview_submit_report_consistency_policy` |
| `docs/configurator_draft_lifecycle.md` | `CURRENT_USEFUL` | `runtime_lifecycle_policy_with_optional_unimplemented_archive_state` |
| `docs/modules/pricing.md` | `CONTRADICTS` | `legacy_placeholder_pricing_generation` |
| `docs/project_config/Calculator_Engine_Boundaries.md` | `CURRENT_CANONICAL` | `calculator_ownership_and_projection_boundary_policy` |
| `docs/project_config/Calculator_Result_Projections.md` | `CURRENT_CANONICAL` | `calculator_result_projection_ownership_policy` |
| `docs/project_config/check_list.md` | `HISTORICAL_CONTEXT` | `early_runtime_snapshot_checklist` |
| `docs/project_config/work_flow.md` | `SUPERSEDED` | `pre_blueprint_local_catalog_admin_target_architecture` |

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- Calculator_Engine_Boundaries.md as the canonical ownership/projection policy baseline.
- Calculator_Result_Projections.md as the canonical result-ownership policy.
- Configurator preview/submit/report consistency policy.
- Scenario-coverage noncanonical-input boundary.
- Reusable declarative-engine principles from work_flow.md: stable operation handlers, declarative rules, no arbitrary Python/eval in admin data.

### EXTEND

- Calculation Output Package docs with regenerated-ID/timestamp behavior, non-immutable package reconstruction and exact provenance-reference-version limitations.
- Application-flow docs with normalization, context, idempotency, CalculationJob and output-package stages.
- Lifecycle docs with explicit model/runtime mismatch and absence of an archived transition until repaired.
- Boundary docs with a clear distinction between normative policy and currently enforced safeguards.

### ADAPT

- 03-logging.md to actual repository paths, startup wiring and the current request-id implementation.
- Calculation Output Package Library wording from future ownership to current canonical Library ownership.
- The early check_list.md into either dated historical evidence or a current generated/runtime inventory, but not both.

### REPLACE

- docs/modules/pricing.md current-MVP narrative with the real Django pricing path and an explicit legacy /price/quote note.
- work_flow.md local-catalog/admin ownership target with an ecosystem-aligned architecture where Library is canonical and Calculator consumes projections.

### NEW

- None authorized during P10-D semantic review.
- A future governed docs reconciliation may create one current architecture index separating policy, implemented state, known gaps and historical design docs.

## Execution boundary

P10-D records documentation truth/drift only. It does **not** rewrite pricing/logging docs, change lifecycle behavior, alter ownership, or implement missing enforcement.

## Next

`P10-E_SEMANTIC_PACKET_BUILD_REVIEW`
