# Calculator Engine L0 — P08 Synthesis v0.1

## Status

- Packet: `P08 django_admin_persistence_and_database_substrate`
- Status: `SEMANTIC_SYNTHESIS_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Exact segmented files: **106**
- Completed subpackets: **7 / 7**
- Tests executed in synthesis: `false`
- Application/DB/SQL execution: `false`
- Canonical mutation performed: `false`

## Architectural result

P08 establishes one current persistence generation: **Django ORM + Django migrations**. FastAPI business flows enter it through the guarded Django bootstrap bridge. Calculator persists its own calculation/pricing/job evidence and noncanonical projections of external semantics; persistence does not transfer Library/CRM/Operational Registry/Accounting/Warehouse/Prepress authority.

The older SQLAlchemy/Alembic generation is residual rather than a second current business persistence system. SQLAlchemy Base/Material/Session are retirement candidates, while the Engine still has a live dependency through the mounted legacy `/materials` skeleton and `db_ping`. Alembic is historical/superseded; current migration authority is Django.

## Core conclusions

- `P08-S01` — **Django ORM is the current primary persistence generation**: Current business reads/writes, admin operations and FastAPI business flows converge on Django ORM. The FastAPI bridge uses setup_django(), while the current managed schema lineage is the ten-step Django migration chain.
- `P08-S02` — **Local persistence does not widen canonical domain authority**: Calculator owns calculation/pricing/job evidence. Library-origin catalog rows remain noncanonical projections; CRM, Operational Registry, Accounting, Warehouse and Prepress authority is not transferred merely because Calculator persists local rows.
- `P08-S03` — **The Django model layer mixes local truth, Library projections and hybrid overlays**: CalculationJob/CatalogSyncRun/ImpositionJob are local evidence; Material/Product/Operation/UiBrand families include Library projections; ProductTemplate and UiBrand also carry Calculator-local overlay fields. Provenance is coarse and field-level origin is not represented.
- `P08-S04` — **Current Django schema lineage is coherent but preserves historical semantic debt**: Django migrations are linear, non-destructive and current. They also preserve stale ConfiguratorDraft status choices, lack exact source/reference-version provenance, lack pricing history/effective-period structures, and retain old dictionary models.
- `P08-S05` — **Operator seed/sync commands can mutate production-looking local state without adequate safety boundaries**: Foundation/i18n/UI seeds can overwrite Library-derived projections while leaving Library provenance stale; the pricing demo overwrites current pricing policy; the catalog sync command defaults to fake data that is persisted as Library-sourced.
- `P08-S06` — **Service-layer mutation is concentrated but contains durability/correctness gaps**: Direct ORM mutation is concentrated in CalculationJob processing, catalog sync and imposition job creation. Failed CalculationJob state is rolled back on the normal exception path; catalog sync executes each entity twice and can leave STARTED partial state; imposition persists terminal mock evidence without full material/layout policy validation.
- `P08-S07` — **Legacy SQLAlchemy is residual rather than a second current business persistence stack**: SQLAlchemy Material and Session have no bounded current consumers. The engine remains live only through the mounted legacy /materials skeleton and db_ping. The old SQLAlchemy Material and current Django Material both claim table 'materials' with incompatible contracts.
- `P08-S08` — **Alembic is historical/superseded migration lineage, not current migration authority**: The six-revision Alembic graph is complete but branched/merged and represents an older schema generation. Current Makefile migration entrypoint is Django admin-migrate; Alembic docs are stale.
- `P08-S09` — **SQLAlchemy Base/Material/Session are retirement candidates; Engine is not yet**: P08-G resolved Alembic as no longer blocking Base/Material/Session retirement candidacy. Engine removal remains blocked by the mounted legacy /materials route and db_ping dependency.
- `P08-S10` — **PostgreSQL dump/restore tooling remains a distinct supported operator capability**: Selective dump is DB-read-only; restore has destructive modes guarded by interactive default-no confirmations. Restore still lacks schema-generation compatibility and explicit environment/database identity checks.

## Persistence risks carried forward

- CalculationJob failed-state save is rolled back by atomic exception propagation.
- Calculation idempotency is not row-lock/concurrency proven.
- Catalog sync executes entity functions twice and can produce misleading counters/duplicate issue evidence.
- Catalog sync can leave partial committed projections with a STARTED run on top-level failure.
- Seed/demo commands can overwrite Library-projected fields under stale Library provenance.
- Pricing demo overwrites current pricing policy without history/safety guard.
- Default fake catalog sync persists synthetic rows as Library-sourced.
- Imposition persists terminal mock results without full material/layout-policy validation.
- Material-consumption projection identity/timestamps regenerate on each build.
- Legacy /materials uses SQLAlchemy raw table probing and always returns an empty list.
- db_ping can print the full DSN.
- DB restore lacks schema-generation and explicit target-environment identity guards.

## Retirement status

| Surface | Status |
|---|---|
| `sqlalchemy_base` | `CANDIDATE_RETIREMENT` |
| `sqlalchemy_material` | `CANDIDATE_RETIREMENT` |
| `sqlalchemy_session` | `CANDIDATE_RETIREMENT` |
| `sqlalchemy_engine` | `NOT_YET_RETIREMENT_CANDIDATE` |
| `alembic_config_env` | `SUPERSEDED` |
| `alembic_revisions` | `HISTORICAL_CONTEXT` |
| `empty_django_tests_py` | `CANDIDATE_RETIREMENT` |
| `empty_django_views_py` | `CANDIDATE_RETIREMENT` |
| `retirement_execution_authorized` | `False` |

## Cross-packet handoffs

### P09 — external integration adapters and boundary evidence

- **direct_library_http_transport** — Calculator contains a direct Library HTTP adapter and management-command path; Integration Gateway owns transport/routing and the direct path must be reconciled there.
- **direct_telegram_alert_transport** — Catalog sync alerts directly import/send through Calculator Telegram adapter; transport ownership belongs in P09.
- **fake_library_source_provenance** — Default fake sync data is persisted with Library provenance. P09 must distinguish test/sandbox sources from approved integration evidence.

### P10 — governance / operator / legacy state

- **operator_surface_and_makefile_reconciliation** — Decide which seed/demo/sync/db_ping/legacy DB functions are supported operator capabilities and keep Makefile/docs aligned.
- **legacy_retirement_and_documentation** — Finalize retirement of SQLAlchemy Base/Material/Session, empty Django scaffolds and stale Alembic documentation after operator/governance review.
- **admin_mutability_policy** — Library projections remain editable in Django admin and generic auto-registration creates implicit operator policy.

### P11 — runtime configuration / dependency substrate

- **split_persistence_configuration** — Django settings and SQLAlchemy app_settings paths are separate; P08 did not prove identical DB targets across all environments.
- **legacy_dependencies** — Alembic/SQLAlchemy packages may remain installed despite superseded runtime/schema roles; dependency substrate belongs in P11.
- **empty_cache_storage_scaffolds** — cache/storage adapter packages are empty structural markers, not implemented capabilities.

## Implementation backlog — not authorized by P08

- Preserve durable CalculationJob failure evidence without weakening successful transaction atomicity.
- Make calculation idempotency concurrency semantics explicit/row-safe.
- Repair catalog sync double execution, truthful counters, duplicate issue behavior, partial incremental handling and FAILED transition.
- Prevent seed/demo commands from overwriting Library projections/current pricing without explicit safe-context guards.
- Separate fake/sandbox sync provenance from real Library-origin evidence.
- Enforce approved material/template constraint semantics and optional-operation behavior.
- Replace hard-wired mock imposition before treating results as live Prepress execution evidence.
- Stabilize exact provenance/reference versions (existing P06 bounded gap).
- Add pricing history/version/effective/tier/segment structures only when authorized by the pricing roadmap.
- Move /materials off the legacy SQLAlchemy probe path or retire the route after dependency review.
- Redact db_ping DSN output if retained.
- Add restore schema-generation and environment/database identity preflight.
- Reconcile stale ConfiguratorDraft model choices with runtime lifecycle.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- Current Django ORM model/migration substrate as the primary persistence generation.
- CalculationJob/CatalogSyncRun/ImpositionJob as Calculator-local durable evidence models, subject to identified service fixes.
- Django FastAPI bootstrap bridge and current catalog/pricing/report service contracts.
- Selective DB dump and interactive restore as operator capabilities.

### EXTEND

- Provenance precision, persistence safety tests, transaction/idempotency tests and restore preflight.
- Operator documentation that clearly separates current Django migrations from historical Alembic lineage.
- Projection-boundary enforcement where approved as a mandatory service invariant.

### ADAPT

- Admin mutability of Library projections, seed/demo command safety, CalculationJob failure durability, catalog sync orchestration and imposition semantics.
- Legacy /materials endpoint and DB diagnostic behavior so current runtime uses one intended persistence contract.
- Configuration/documentation around Django versus SQLAlchemy persistence substrate.

### REPLACE

- Historical Alembic migration authority with current Django migration authority in docs/operator guidance.
- Direct Library HTTP and Telegram transport with approved Integration Gateway paths after P09.
- Legacy SQLAlchemy Material/Session/Base after P10 confirms retirement dependencies are clear.

### NEW

- None authorized by P08 synthesis.
- P08 is analysis/reconciliation only; implementation must start from separately approved bounded work.

## Next

`P09_SEMANTIC_PACKET_BUILD_REVIEW`
