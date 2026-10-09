# Calculator Engine L0 — P08-E Semantic Review Closeout v0.1

## Status

- Parent: `P08 django_admin_persistence_and_database_substrate`
- Packet: `P08-E django_service_persistence_consumers_and_local_helpers`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Service execution performed: `false`
- DB access performed: `false`
- Focused tests executed: `false`
- Canonical mutation performed: `false`

## Core conclusion

Direct persistence mutation is concentrated in three services: CalculationJob processing, catalog sync and imposition-job creation. The rest of the packet is primarily read/projection/contract/config/transport helper logic. The packet builder's reported two read-only ORM files is only a regex lower bound; chained/reverse-manager queries make six service files semantic read consumers.

The strongest new persistence finding is in CalculationJob failure handling. `process_calculation_request` is atomic, saves a failed job inside its exception handler, then re-raises. The exception exits the atomic block and rolls that transaction back, so the normal failure path does not durably preserve the new failed job despite the explicit `fail_calculation_job` save.

Catalog sync remains the other major contradiction: every entity sync executes twice, first-pass mutations are absent from counters, bad items can create duplicate issue rows, and top-level failures can leave an autocommitted partial projection state with a STARTED run.

## Findings

- `P08E-F01` — **The packet's read-only ORM count is a syntactic lower bound, not the semantic consumer count**: The packet reports two read-only ORM files because its regex only catches simple .objects.filter/get shapes. availability.py and projection.py query through .objects.select_related(...).filter, brand_projection.py queries a reverse manager, and catalog_sync_alerts.py queries run.issues. Together with brand_runtime.py and pricing.py, six read-only service files directly trigger ORM reads.
- `P08E-F02` — **The normal CalculationJob failure path does not durably persist its failed row**: process_calculation_request is wrapped in transaction.atomic. On calculation exception it calls fail_calculation_job(job, exc), which saves status='failed', and then immediately re-raises. Leaving the atomic block with that exception rolls back the new job and failed-status save.
- `P08E-F03` — **Calculation idempotency remains sequentially correct but concurrency-safe replay is not proven**: The processor checks idempotency_key with filter().first() before creating a new job, but no select_for_update/row lock is present. The model's unique key protects duplication at DB level, but concurrent same-key requests can still race into creation rather than deterministic replay.
- `P08E-F04` — **Low-level CalculationJob mutation helpers are exported by the service facade**: catalog.services exports create_calculation_job and finalize_calculation_job in addition to process_calculation_request. The preferred atomic/idempotency orchestration is therefore not the only public service-level mutation surface.
- `P08E-F05` — **Catalog sync first-pass mutations are omitted from run counters**: run_catalog_sync calls every entity sync function twice and assigns stats twice. Only the second stats object is accumulated. Rows created/updated during pass one usually become skipped in pass two, so CatalogSyncRun counters do not describe the actual mutations performed.
- `P08E-F06` — **The double sync pass can duplicate CatalogSyncIssue evidence**: Each entity sync catches per-item exceptions and creates CatalogSyncIssue. A deterministic bad item is processed twice, so two issue rows can be created while run.error_count only accumulates the second pass.
- `P08E-F07` — **Top-level catalog client/orchestrator failure can leave a STARTED run with already committed partial projection writes**: Catalog sync has no transaction.atomic and no outer try/finally/FAILED transition. Fetch-level exceptions occur outside the per-item try block; earlier autocommitted entity writes remain while the run can remain STARTED.
- `P08E-F08` — **Material/template operation constraint JSON is carried through but not enforced**: availability.py exposes material_constraints and template_constraints from constraints_json, but neither availability nor route_builder interprets those dictionaries when deciding whether an operation is usable.
- `P08E-F09` — **is_optional is not a route-selection guard**: AvailableOperation includes is_optional, but route_builder selects operations based on required, default_enabled or explicit selected code. A template operation can therefore be explicitly selected without route_builder checking is_optional.
- `P08E-F10` — **Projection-boundary policy exists but is not enforced inside the core calculation service chain**: assert_projection_usage/build_projection_boundary_descriptor are defined/exported, but calculation_processor, pricing, availability, route_builder and projection do not call them. Enforcement therefore depends on upstream callers/other paths rather than being a service invariant.
- `P08E-F11` — **pricing.py is the current read-only pricing implementation despite a stale demo docstring**: It reads MaterialPrice/OperationPrice and builds the quote consumed by CalculationJob processing. The phrase 'simple demo price quote' is stale wording and should not be interpreted as a separate inactive generation.
- `P08E-F12` — **The current imposition writer persists terminal mock evidence without validating all declared template/material semantics**: build_imposition_job validates an active ProductTemplate but does not load/validate Material, does not enforce requires_imposition or allowed_layout_modes_json, hard-wires MockImpositionProvider, and immediately creates a terminal ImpositionJob with finished_at.
- `P08E-F13` — **Material-consumption estimates are regenerated artifacts, not stable persisted evidence**: build_material_consumption_estimate creates a new UUID and current timestamp on every call. Re-reading the same logical calculation therefore produces a different estimate identity even when the numerical estimate is unchanged.
- `P08E-F14` — **actual_material_quantity remains estimated effective quantity, not observed physical consumption**: The builder derives waste from requested_quantity versus the supplied actual_material_quantity, while P05 callers populate that value from pricing/imposition estimates. Nothing in this service observes Warehouse or production consumption.
- `P08E-F15` — **Human/external reports are pure Calculator projections and are persisted only through CalculationJob**: report_projection contains no ORM or transport. calculation_processor builds both projections and stores them in the local job snapshot; neither becomes Accounting/Order/Prepress/Warehouse truth.
- `P08E-F16` — **Direct Library HTTP and Telegram coupling remain service-layer boundary violations for P09**: library_client_http uses httpx directly and catalog_sync_alerts imports the Telegram adapter. These are transport concerns, not persistence ownership, and remain deferred to P09.
- `P08E-F17` — **The fake Library client is synthetic and time-varying, not replay-stable source evidence**: FakeLibraryCatalogClient assigns datetime.now(timezone.utc) to returned DTOs on every fetch and ignores since. Combined with the P08-D default fake sync behavior, it must remain sandbox/test evidence rather than canonical Library provenance.
- `P08E-F18` — **catalog/tests.py and catalog/views.py are empty Django scaffolds**: Both contain only the default generated comment and have no current functional behavior.
- `P08E-F19` — **Service-layer persistence does not prove cross-module authority leakage**: The three mutating services write Calculator-local job/sync/imposition evidence or local Library projections. No service in P08-E establishes CRM, Operational Registry, Accounting, Warehouse or Prepress canonical ownership.
- `P08E-F20` — **Direct ORM mutation is concentrated in three service files**: calculation_processor.py, catalog_sync.py and imposition_service.py are the only P08-E files with direct ORM mutation signals. Other business services are read/projection/contract/config/transport helpers or scaffolding.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- CalculationRequest/CalculationResult contracts and normalized payload identity semantics.
- Current MaterialPrice/OperationPrice read path and quote projection.
- Availability/route/projection services as Calculator-local calculation/configuration semantics.
- ProjectionBoundaryDescriptor policy vocabulary and noncanonical ownership assertions.
- Provider-neutral LibraryCatalogClient and ImpositionProvider contracts.
- Pure report projections and material-consumption contracts.
- CalculationJob completed-state snapshot persistence.

### EXTEND

- Failure-path persistence tests proving whether failed CalculationJobs should survive processing exceptions.
- Concurrent idempotency regression coverage and explicit retry/replay semantics.
- Catalog-sync truthful counter/issue/failure-state tests.
- Service-level projection-boundary enforcement at authoritative calculation entry points if that policy is intended to be mandatory.
- Constraint-JSON and optional-operation semantics after their intended rule model is explicitly approved.
- Stable material-estimate identity/provenance tests if estimates are intended to be durable artifacts.

### ADAPT

- CalculationJob transaction boundaries so desired failed-state evidence is durably preserved without weakening successful atomicity.
- The service facade so low-level job mutation helpers cannot accidentally bypass lifecycle/idempotency invariants.
- Catalog sync to one execution per entity, truthful counters, explicit top-level FAILED handling and deliberate partial-write transaction policy.
- Route/availability behavior to the approved meaning of is_optional and constraint payloads.
- Imposition service to enforce approved template/material/layout semantics and provider selection.
- pricing.py documentation so the live current implementation is not labeled as merely demo.
- Material-consumption naming/identity to distinguish estimated effective quantity from observed production usage.

### REPLACE

- Direct Library HTTP transport with the approved Integration Gateway boundary if live cross-module sync remains required.
- Direct Telegram alert transport with the approved transport boundary.
- Hard-wired MockImpositionProvider with an approved provider selection/integration path before treating imposition results as live execution evidence.
- Empty catalog/tests.py and catalog/views.py scaffolds only after P10 confirms they are not required by repository conventions.

### NEW

- None authorized during L0 P08-E review.
- No persistence repair, new authority registry, new transport, new provider or new workflow is implemented here.

## Next

`P08-F_SEMANTIC_PACKET_BUILD_REVIEW`
