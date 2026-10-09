# Calculator Engine Module Snapshot — 2026-10-09

- Repository HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- L0 status: `SEMANTIC_AUDIT_COMPLETE`
- P01–P11 complete: `true`
- Implementation authorized by this snapshot: `false`
- Formal prompt intake required: `true`
- Durable evidence files copied: `102`
- Durable evidence bytes: `4195025`

## Classification summary

- `CURRENT_CANONICAL`: **26**
- `CURRENT_USEFUL`: **82**
- `HISTORICAL_CONTEXT`: **17**
- `SUPERSEDED`: **8**
- `CONTRADICTS`: **22**
- `DUPLICATE`: **0**
- `UNCERTAIN_NEEDS_RECONCILIATION`: **13**
- `CANDIDATE_RETIREMENT`: **2**

## Current truth

- `L0-T01` **pricing** — Current primary pricing is Django MaterialPrice/OperationPrice plus build_price_quote; mounted deterministic /price/quote is legacy and contradictory.
- `L0-T02` **quote_execution** — Current calculation flow is normalize -> context -> request -> idempotency/CalculationJob -> pricing -> reports/output -> saved result.
- `L0-T03` **configurator_lifecycle** — Runtime configurator progression is draft -> configuration_in_progress -> quote_ready -> submitted; archived is recognized but has no implemented transition.
- `L0-T04` **catalog_authority** — Library owns canonical catalog semantics; Calculator catalog rows are noncanonical projections/caches.
- `L0-T05` **material_and_imposition** — Material consumption is an estimate and current imposition is mock-only; neither is Warehouse, Prepress or production truth.
- `L0-T06` **output_contract** — Calculation output packages and downstream accounting/prepress/order structures are Calculator drafts/projections, not transferred downstream authority.
- `L0-T07` **runtime** — Current FastAPI is the larger multi-router generation; legacy price/material routes remain mounted and observability wiring is partial.
- `L0-T08` **persistence** — Django ORM plus Django migrations are the current persistence/migration generation; SQLAlchemy/Alembic are residual substrate.
- `L0-T09` **integration** — No Integration Gateway adapter is present; direct Telegram transport and explicit/manual Library HTTP transport remain.
- `L0-T10` **governance** — The September bounded directive is latest applicable control, but formal local prompt intake is incomplete, so L0 does not authorize implementation.
- `L0-T11` **build_and_config** — Current tooling is Python 3.11 with apps/api/backend packaging and Django admin checks; config/dependency files still contain mixed-generation residue.

## Preserved authority boundaries

- Calculator owns calculation/pricing semantics.
- Library owns canonical catalog semantics and labels.
- CRM owns customer identity and approved customer/segment context.
- Integration Gateway owns inter-module transport/routing/delivery/correlation/transport idempotency.
- Accounting, Warehouse and Prepress retain their own canonical authority.
- Calculator output projections do not transfer downstream authority.
- Django ORM + Django migrations are the current persistence/migration generation.

## Next governed action

Move to the ForPrint System Blueprint workflow, refresh/pull Blueprint, inspect the canonical prompt/work-front state, and request/approve the next Calculator work front. Do not begin Calculator implementation from this handoff alone.
