# ForPrint Calculator Engine — Final L0 Aggregate Semantic Synthesis v0.3

## Status

- Audit status: `SEMANTIC_AUDIT_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Packets complete: `P01..P11`
- P01-P03: legacy direct COMPLETE marker + downstream P06/P09 attestation
- P04-P11: direct packet status + exact HEAD
- Implementation authorized by L0 audit: `false`
- Formal prompt intake required before implementation: `true`
- Canonical mutation performed: `false`

## Exact artifact evidence

- `P01` — `tmp/l0_calculator_p01/calculator_l0_p01_semantic_review_v0_1.json` — sha256 `7659fd161f1b87d35c9da2f836012e7f53fba014512529258d421487c6a9497d` — `legacy_direct_complete_marker_plus_downstream_attestation`
- `P02` — `tmp/l0_calculator_p02/calculator_l0_p02_semantic_review_v0_1.json` — sha256 `7f032d0c4eb05dc68172bcfb72299f57c339cfc4eaf0505e1b4910ce2774b7a0` — `legacy_direct_complete_marker_plus_downstream_attestation`
- `P03` — `tmp/l0_calculator_p03/calculator_l0_p03_semantic_review_v0_3.json` — sha256 `7cfee488a52b9d9dbe51a07f7e2c5963b034213cad1a403d51c0922e2a26304e` — `legacy_direct_complete_marker_plus_downstream_attestation`
- `P04` — `tmp/l0_calculator_p04/calculator_l0_p04_semantic_review_v0_3.json` — sha256 `3a4402a469ab8a7a3ef489aca5829f0e74c9fc2760f5a5d4136576857f6505c8` — `direct_packet_status_and_exact_head`
- `P05` — `tmp/l0_calculator_p05/calculator_l0_p05_semantic_review_v0_1.json` — sha256 `e64f5544449eaab62224090aa0bc0fa59f34d9155b3dc777b015e6b457903b74` — `direct_packet_status_and_exact_head`
- `P06` — `tmp/l0_calculator_p06/calculator_l0_p06_semantic_review_v0_1.json` — sha256 `add3ae0062788eb91f957ebc2b316a3e532db7fb8eac319c3bcfac1696972df5` — `direct_packet_status_and_exact_head`
- `P07` — `tmp/l0_calculator_p07/calculator_l0_p07_semantic_review_v0_1.json` — sha256 `a7d67d34a5b0b4114d5ac11716473bf251a200db77fcd51c52e45f346f903eb4` — `direct_packet_status_and_exact_head`
- `P08` — `tmp/l0_calculator_p08/calculator_l0_p08_synthesis_v0_1.json` — sha256 `25b5d7494fd026532a71defcedaae1aa77bbc1fef65dac92637a07218fbe0fa0` — `direct_packet_status_and_exact_head`
- `P09` — `tmp/l0_calculator_p09/calculator_l0_p09_semantic_review_v0_4.json` — sha256 `5caa274ee1451f3928ec6f48c08a63f381a0d266c034603c8f7d4da33505a261` — `direct_packet_status_and_exact_head`
- `P10` — `tmp/l0_calculator_p10/calculator_l0_p10_aggregate_semantic_synthesis_v0_2.json` — sha256 `34e087efdf7ad252a78bb50d7d1fe01087fdd73d2b4615025aabdf01aa18960b` — `direct_packet_status_and_exact_head`
- `P11` — `tmp/l0_calculator_p11/calculator_l0_p11_semantic_review_v0_1.json` — sha256 `90ac34ba2bc8f6478c797241fa324721d0b2684ac8430a63812e3e80bb8c42d9` — `direct_packet_status_and_exact_head`

## Aggregate semantic classifications

- Packets exposing per-file classifications: `7`
- Classification entries aggregated: `170`
- Counts are classification entries, not unique repository paths.
- `CANDIDATE_RETIREMENT`: **2**
- `CONTRADICTS`: **22**
- `CURRENT_CANONICAL`: **26**
- `CURRENT_USEFUL`: **82**
- `DUPLICATE`: **0**
- `HISTORICAL_CONTEXT`: **17**
- `SUPERSEDED`: **8**
- `UNCERTAIN_NEEDS_RECONCILIATION`: **13**

## Current truth

- `L0-T01` **pricing** — Current primary pricing is Django MaterialPrice/OperationPrice plus build_price_quote; mounted deterministic /price/quote is legacy and contradictory. (source: P01)
- `L0-T02` **quote_execution** — Current calculation flow is normalize -> context -> request -> idempotency/CalculationJob -> pricing -> reports/output -> saved result. (source: P02)
- `L0-T03` **configurator_lifecycle** — Runtime configurator progression is draft -> configuration_in_progress -> quote_ready -> submitted; archived is recognized but has no implemented transition. (source: P03)
- `L0-T04` **catalog_authority** — Library owns canonical catalog semantics; Calculator catalog rows are noncanonical projections/caches. (source: P04, P10)
- `L0-T05` **material_and_imposition** — Material consumption is an estimate and current imposition is mock-only; neither is Warehouse, Prepress or production truth. (source: P05)
- `L0-T06` **output_contract** — Calculation output packages and downstream accounting/prepress/order structures are Calculator drafts/projections, not transferred downstream authority. (source: P06, P10)
- `L0-T07` **runtime** — Current FastAPI is the larger multi-router generation; legacy price/material routes remain mounted and observability wiring is partial. (source: P07)
- `L0-T08` **persistence** — Django ORM plus Django migrations are the current persistence/migration generation; SQLAlchemy/Alembic are residual substrate. (source: P08, P10, P11)
- `L0-T09` **integration** — No Integration Gateway adapter is present; direct Telegram transport and explicit/manual Library HTTP transport remain. (source: P09, P11)
- `L0-T10` **governance** — The September bounded directive is latest applicable control, but formal local prompt intake is incomplete, so L0 does not authorize implementation. (source: P10)
- `L0-T11` **build_and_config** — Current tooling is Python 3.11 with apps/api/backend packaging and Django admin checks; config/dependency files still contain mixed-generation residue. (source: P11)

## Confirmed next-phase workstreams

### L0-W01 — formal_prompt_intake_and_coordination_state (source: P10)

- Repair received -> active -> archived prompt-state handling.
- Enforce exactly one active prompt.
- Keep prompts/index.yaml and current_status coherent automatically.
- Do not begin implementation until approved prompt intake is formally satisfied.

### L0-W02 — historical_bounded_gap_completion (source: P01, P06, P10)

- filtered_bulk_policy_update
- provenance_reference_versions
- Seven already-confirmed focused test gaps from the September bounded directive.

### L0-W03 — catalog_sync_and_projection_safety (source: P04, P05)

- Remove catalog-sync double invocation.
- Propagate since consistently for operation/product-type sync.
- Normalize failed/partial sync behavior.
- Preserve Library canonical ownership and prevent local catalog-authority widening.

### L0-W04 — material_imposition_and_output_evidence (source: P05, P06)

- Reconcile pricing waste versus imposition waste semantics.
- Keep mock imposition distinct from live Prepress/production evidence.
- Clarify regenerated projection IDs/timestamps and non-immutable output reconstruction.

### L0-W05 — runtime_observability_and_error_contract (source: P07)

- Reconcile setup_logging startup wiring.
- Collapse duplicate request-id generations.
- Define global API error-envelope behavior if retained.
- Separate liveness from deeper readiness/doctor semantics.

### L0-W06 — integration_gateway_migration (source: P09, P10, P11)

- Replace direct Calculator -> Telegram transport with Gateway-owned transport when authorized.
- Reconcile direct/manual Library HTTP transport with Gateway ownership.
- Move supported transport dependencies/configuration into a coherent runtime boundary.

### L0-W07 — persistence_and_legacy_substrate_cleanup (source: P08, P10, P11)

- Retire or explicitly quarantine SQLAlchemy/Alembic residual paths after proving no required current use.
- Reconcile legacy /materials and db_ping dependencies before retirement.
- Keep DB dump/restore as explicit operator capability with safety guards.

### L0-W08 — governance_operator_surface (source: P10)

- Repair invalid forprint_module_manifest.yaml.
- Separate mutating Blueprint pull/sync from non-mutating governance checks.
- Make supported Makefile governance commands visible and remove/replace placeholders.

### L0-W09 — documentation_reconciliation (source: P10)

- Separate current policy, implementation state and historical architecture docs.
- Replace stale logging/pricing/Alembic/HTMX/src-layout current claims.
- Explicitly supersede or reconcile ADR-0001.

### L0-W10 — configuration_and_dependency_reconciliation (source: P11)

- Reconcile httpx placement for the supported Library HTTP adapter path.
- Separate current/optional/legacy dependencies in requirements.
- Repair settings.paths root/path inconsistencies and import-time filesystem mutation.
- Clarify Redis/S3 as provisioned/configured substrate versus proven live use.

## Governed next-phase gates

- L0 semantic audit completion does not grant implementation authority.
- Before changing Calculator behavior, formally synchronize and activate the approved Blueprint prompt through the established received/active/archived workflow.
- Keep the September bounded directive scope separate from broader L0-discovered cleanup unless Blueprint explicitly authorizes a new work front.
- Use exact-path staging, tests/governance checks and commit/push per completed working step.
- Do not widen Calculator authority into Library, CRM, Gateway, Accounting, Warehouse or Prepress ownership.
- Treat broader cleanup as separately governed workstreams, not an implicit extension of the two historical implementation gaps.

## Final handoff

The Calculator L0 semantic audit is complete. The next step is not direct implementation. The next step is Blueprint-governed next-phase planning and formal prompt intake. The September bounded historical-gap work remains distinct from the broader cleanup discovered by L0.

## Next

`BLUEPRINT_GOVERNED_CALCULATOR_NEXT_PHASE_PLANNING_AND_FORMAL_PROMPT_INTAKE`
