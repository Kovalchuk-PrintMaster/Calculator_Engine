# Calculator Engine L0 → System Blueprint Handoff v0.2

## Status

- Calculator HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- L0 semantic audit: `SEMANTIC_AUDIT_COMPLETE`
- P01–P11 complete: `true`
- Implementation authorized by this handoff: `false`
- Formal prompt intake required before implementation: `true`
- Broader cleanup requires separate governed authorization: `true`

## Already-approved bounded September scope

- filtered_bulk_policy_update
- provenance_reference_versions
- Seven already-confirmed focused test gaps from the September bounded directive.

This bounded scope must remain separate from the broader cleanup discovered by L0.

## Broader L0-discovered workstreams

### L0-W01 — formal_prompt_intake_and_coordination_state

- Repair received -> active -> archived prompt-state handling.
- Enforce exactly one active prompt.
- Keep prompts/index.yaml and current_status coherent automatically.
- Do not begin implementation until approved prompt intake is formally satisfied.

### L0-W03 — catalog_sync_and_projection_safety

- Remove catalog-sync double invocation.
- Propagate since consistently for operation/product-type sync.
- Normalize failed/partial sync behavior.
- Preserve Library canonical ownership and prevent local catalog-authority widening.

### L0-W04 — material_imposition_and_output_evidence

- Reconcile pricing waste versus imposition waste semantics.
- Keep mock imposition distinct from live Prepress/production evidence.
- Clarify regenerated projection IDs/timestamps and non-immutable output reconstruction.

### L0-W05 — runtime_observability_and_error_contract

- Reconcile setup_logging startup wiring.
- Collapse duplicate request-id generations.
- Define global API error-envelope behavior if retained.
- Separate liveness from deeper readiness/doctor semantics.

### L0-W06 — integration_gateway_migration

- Replace direct Calculator -> Telegram transport with Gateway-owned transport when authorized.
- Reconcile direct/manual Library HTTP transport with Gateway ownership.
- Move supported transport dependencies/configuration into a coherent runtime boundary.

### L0-W07 — persistence_and_legacy_substrate_cleanup

- Retire or explicitly quarantine SQLAlchemy/Alembic residual paths after proving no required current use.
- Reconcile legacy /materials and db_ping dependencies before retirement.
- Keep DB dump/restore as explicit operator capability with safety guards.

### L0-W08 — governance_operator_surface

- Repair invalid forprint_module_manifest.yaml.
- Separate mutating Blueprint pull/sync from non-mutating governance checks.
- Make supported Makefile governance commands visible and remove/replace placeholders.

### L0-W09 — documentation_reconciliation

- Separate current policy, implementation state and historical architecture docs.
- Replace stale logging/pricing/Alembic/HTMX/src-layout current claims.
- Explicitly supersede or reconcile ADR-0001.

### L0-W10 — configuration_and_dependency_reconciliation

- Reconcile httpx placement for the supported Library HTTP adapter path.
- Separate current/optional/legacy dependencies in requirements.
- Repair settings.paths root/path inconsistencies and import-time filesystem mutation.
- Clarify Redis/S3 as provisioned/configured substrate versus proven live use.

## Blueprint decisions requested

- `CALC-L0-BP-01` — How should Calculator formal prompt intake be repaired/aligned so the approved prompt is synchronized into received/active/archived state with exactly one active prompt before implementation?
- `CALC-L0-BP-02` — Should the previously approved September bounded gap completion proceed as the first Calculator implementation work front after formal intake is repaired?
- `CALC-L0-BP-03` — How should the broader L0-discovered cleanup be partitioned into separately governed follow-up work fronts without widening Calculator ownership?
- `CALC-L0-BP-04` — Which documentation/governance/runtime cleanup items should be retired, reconciled, or deferred after the bounded September gaps are complete?

## Preserved authority boundaries

- Calculator owns calculation/pricing semantics.
- Library owns canonical catalog semantics and labels.
- CRM owns customer identity and approved customer/segment context.
- Integration Gateway owns inter-module transport/routing/delivery/correlation/transport idempotency.
- Accounting, Warehouse and Prepress retain their own canonical authority.
- Calculator output projections do not transfer downstream authority.
- Django ORM + Django migrations are the current persistence/migration generation.

## Required next action

Move to the ForPrint System Blueprint workflow, refresh/pull Blueprint, inspect the canonical prompt/work-front state, and request/approve the next Calculator work front. Do not begin Calculator implementation from this handoff alone.
