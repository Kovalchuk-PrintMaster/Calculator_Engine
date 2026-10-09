# Calculator Engine L0 — P10 Aggregate Semantic Synthesis v0.2

## Status

- Packet: `P10 governance_coordination_and_legacy_state`
- Status: `SEMANTIC_SYNTHESIS_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Subpackets complete: `5/5`
- Exact primary coverage: `62/62`
- Duplicate primary paths: `0`
- Unclassified primary paths: `0`
- Tests/Make/coordination commands executed: `false`
- Canonical mutation performed: `false`

## Aggregate classification counts

- `CANDIDATE_RETIREMENT`: **1**
- `CONTRADICTS`: **15**
- `CURRENT_CANONICAL`: **5**
- `CURRENT_USEFUL`: **12**
- `DUPLICATE`: **0**
- `HISTORICAL_CONTEXT`: **15**
- `SUPERSEDED`: **7**
- `UNCERTAIN_NEEDS_RECONCILIATION`: **7**

## Cross-cutting conclusions

- `P10-S01` **current_control_state** — The September 2026 bounded historical-gap directive is the latest applicable control instruction, but formal approved-prompt intake is not satisfied in tracked local state. P10 does not authorize implementation start. (source: P10-A)
- `P10-S02` **prompt_state_model** — Tracked coordination state still reflects the older received-only model. The required received/active/archived workflow, exactly-one-active invariant and automatic current_status coherence are not implemented by the current sync path. (source: P10-A, P10-C)
- `P10-S03` **completion_report_lineage** — June completion reports are useful point-in-time evidence, not current control truth. Report-body/index finalization and source-lineage gaps remain, while absence of a September completion report is currently expected. (source: P10-B)
- `P10-S04` **operator_governance_surface** — The operator surface is mixed-generation: useful Make targets coexist with hidden Blueprint-control targets, a mutating governance-check, a deferred coordination-fix, direct Telegram operator transport and an invalid machine-readable module manifest. (source: P10-C)
- `P10-S05` **architecture_policy** — Calculator ownership/projection boundaries and result-projection policy are the strongest current documentation surfaces. They preserve Library/CRM/Gateway/Accounting/Warehouse/Prepress authority boundaries, although enforcement is not globally complete. (source: P10-D)
- `P10-S06` **documentation_generations** — Current policy, current-useful implementation notes and multiple historical architecture generations coexist without one reconciled current architecture entry point. (source: P10-D, P10-E)
- `P10-S07` **stale_runtime_docs** — Logging and pricing docs materially contradict current implementation; early API/admin/local-dev/DB docs mostly belong to older src-layout, SQLAlchemy/Alembic and HTMX generations. (source: P10-D, P10-E)
- `P10-S08` **persistence_and_migrations** — Current persistence/migration authority is Django ORM + Django migrations. Alembic/SQLAlchemy-current documentation is legacy and must not be used as current operator truth. (source: P10-E)
- `P10-S09` **adr_governance** — ADR-0001 remains accepted while its src-layout decision no longer matches the repository. This requires explicit successor/supersession governance rather than silent reinterpretation. (source: P10-E)
- `P10-S10` **p11_handoff** — CI, dependency, runtime configuration, Docker and exact constants/settings truth remain intentionally deferred to P11. P10 findings about those surfaces are constraints/questions, not final truth. (source: P10-E)

## P11 handoff

### Must verify

- Actual CI workflow behavior versus docs/ops/ci.md claims.
- pyproject.toml and requirements/* dependency truth, including Django, SQLAlchemy/Alembic residuals, httpx/Telegram-related dependencies and test/dev tooling.
- settings package and shared config truth, including DB URLs/DSNs, Redis/S3 remnants, Telegram/Library integration settings and environment precedence.
- Docker/docker-compose runtime assumptions versus current Django/FastAPI structure.
- Whether constants/audience declarations are runtime declarations only or imply unsupported pricing behavior.
- Whether dependency/config residue keeps obsolete SQLAlchemy/Alembic paths operational or merely installed.

### Must preserve

- Library owns canonical catalog semantics; Calculator uses projections/caches only.
- CRM owns customer identity and approved customer/segment context.
- Integration Gateway owns transport/routing/delivery/correlation/idempotency transport concerns.
- Accounting/Warehouse/Prepress authority is not transferred by Calculator projections.
- Django ORM + Django migrations are the current persistence generation unless P11 proves a bounded residual runtime exception.
- Do not treat configuration/reference declarations as evidence that business behavior is implemented.

### Must not do

- Do not implement September bounded gaps during P11 semantic review.
- Do not repair prompt intake, Makefile, manifest, docs, ADRs or transport architecture during P11 review.
- Do not activate Blueprint prompts or mutate coordination state.
- Do not convert deferred P11 questions into assumptions before inspecting the exact files.

## Execution boundary

This synthesis does not repair prompt intake, coordination state, Makefile, manifest, docs, ADRs, transport, DB tooling or runtime configuration. It closes semantic review of P10 and hands exact unresolved runtime/build/config questions to P11.

## Next

`P11_RUNTIME_CONFIGURATION_BUILD_DEPENDENCY_SEMANTIC_PACKET`
