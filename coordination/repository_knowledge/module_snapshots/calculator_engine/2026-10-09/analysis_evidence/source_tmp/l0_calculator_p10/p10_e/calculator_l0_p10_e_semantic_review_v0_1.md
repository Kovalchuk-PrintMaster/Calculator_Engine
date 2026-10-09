# Calculator Engine L0 — P10-E Semantic Review Closeout v0.1

## Status

- Packet: `P10-E legacy_structural_db_ops_reference_and_architecture_era_docs`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Primary documents: `26`
- Tests/Make/scripts executed: `false`
- External calls / DB access: `false`
- Canonical mutation performed: `false`

## Core conclusion

P10-E is predominantly **legacy/historical documentation**, centered on the old `src/` + FastAPI + SQLAlchemy/Alembic + HTMX/Redis/S3 architecture generation. It contains useful provenance and two current-useful structural/style documents, but no current canonical policy surface.

The highest-risk drift is not cosmetic: the accepted ADR still mandates `src-layout`, DB migration docs still teach Alembic, schema/admin docs still place catalog/pricing control inside Calculator, and the local-dev runbook still boots the old package path. These are recorded for governed cleanup, not repaired during L0.

CI, settings and constants are intentionally left `UNCERTAIN_NEEDS_RECONCILIATION` because P11 owns direct runtime/build/dependency/config verification.

## Findings

- `P10E-F01` — **P10-E is predominantly legacy/historical documentation, not current policy**: The dominant generation is src-layout + FastAPI + SQLAlchemy/Alembic + HTMX/Redis/S3. Current ownership/persistence/operator truth is newer and is documented more reliably in P08 and P10-D.
- `P10E-F02` — **The accepted structure ADR no longer matches the repository**: ADR-0001 remains status=accepted while mandating src-layout and PYTHONPATH=src. Current repository documentation shows app/apps/admin+api instead. This needs explicit ADR reconciliation, not an implicit rewrite.
- `P10E-F03` — **Database migration documentation is internally stale against current Django persistence**: docs/db/README.md says Alembic is planned; docs/db/migrations.md defines Alembic as the migration policy; 04-db.md centers SQLAlchemy engine/session. P08 established Django ORM + Django migrations as current.
- `P10E-F04` — **Legacy DB/schema docs assign catalog/order authority to Calculator**: data-model.md, schema.md and 04-db.md model products/variants/materials/tiers and even order/payment concepts locally. That ownership model is superseded by Library-canonical catalog and external operational authorities.
- `P10E-F05` — **Backup policy claims exceed proven operator capability**: backups.md states daily pg_dump to S3 with rotation, but P08 only established bounded db_dump_select/db_restore operator capability. The scheduled remote backup policy is unverified in this packet.
- `P10E-F06` — **Admin and rules documents describe an older product/pricing control plane**: admin.md describes HTMX/Jinja2 management of products/variants/tiers/options; rules.md describes mass tier policies. Current admin is Django, and filtered bulk policy update remains an explicit bounded gap.
- `P10E-F07` — **API module documentation is only an early snapshot**: modules/api.md documents /health, /meta and /price/quote only. P07 proved an 11-router FastAPI app; /price/quote survives as a legacy contradiction rather than the full current API.
- `P10E-F08` — **Local development runbook still assumes the retired src-layout**: It sets PYTHONPATH=src and launches calculator_engine.app.main:app. This conflicts with the current apps/api/backend package structure.
- `P10E-F09` — **project_tree.md is the strongest structural document in P10-E**: It reflects the newer app/apps/admin+api, support, settings and requirements structure. It remains CURRENT_USEFUL rather than canonical because residual infra/alembic/source references still need cleanup verification.
- `P10E-F10` — **API backend conventions are useful but not fully implementation-neutral**: The style document matches the current API package and layering conventions, but example DB adapters and the materials skeleton still carry residual legacy assumptions.
- `P10E-F11` — **CI/settings/constants truth is deliberately deferred to P11**: P10-E does not infer whether CI steps, config precedence, SQLAlchemy DSN, Redis/S3 settings or audience constants are current. Those claims require direct workflow/build/dependency/config evidence from P11.
- `P10E-F12` — **The large missing-path count is not itself a defect count**: The packet's path-token heuristic captures architecture labels, route-like strings, examples and historical target paths. Individual semantic review—not the aggregate 180 count—determines real drift.
- `P10E-F13` — **style/test.txt has no durable semantic role**: The file contains only 'ok' and is a bounded candidate for retirement during a governed cleanup, not during L0 review.

## Classification

| Path | Classification | Role |
|---|---|---|
| `docs/README.md` | `HISTORICAL_CONTEXT` | `legacy_documentation_map` |
| `docs/architecture/01-HandBook.md` | `CONTRADICTS` | `stale_team_handbook_presented_as_current` |
| `docs/architecture/02-architecture.md` | `SUPERSEDED` | `draft_src_layout_fastapi_sqlalchemy_architecture` |
| `docs/architecture/04-db.md` | `SUPERSEDED` | `draft_sqlalchemy_database_target_architecture` |
| `docs/architecture/data-model.md` | `SUPERSEDED` | `legacy_calculator_local_catalog_pricing_data_model` |
| `docs/architecture/decisions/ADR-0001-structure.md` | `UNCERTAIN_NEEDS_RECONCILIATION` | `accepted_adr_whose_src_layout_decision_no_longer_matches_repository` |
| `docs/architecture/overview.md` | `SUPERSEDED` | `legacy_full_stack_target_architecture` |
| `docs/architecture/project_tree.md` | `CURRENT_USEFUL` | `transitional_current_repository_tree` |
| `docs/db/README.md` | `CONTRADICTS` | `stale_db_entrypoint_with_alembic_plan` |
| `docs/db/backups.md` | `UNCERTAIN_NEEDS_RECONCILIATION` | `unverified_scheduled_backup_policy` |
| `docs/db/indexing.md` | `HISTORICAL_CONTEXT` | `generic_indexing_guidance_for_legacy_jsonb_redis_model` |
| `docs/db/migrations.md` | `CONTRADICTS` | `obsolete_alembic_migration_policy` |
| `docs/db/schema.md` | `SUPERSEDED` | `legacy_calculator_local_catalog_order_schema` |
| `docs/db/schema/tables.md` | `HISTORICAL_CONTEXT` | `early_schema_draft` |
| `docs/modules/admin.md` | `CONTRADICTS` | `obsolete_htmx_fastapi_admin_description` |
| `docs/modules/api.md` | `HISTORICAL_CONTEXT` | `early_three_surface_api_snapshot` |
| `docs/modules/rules.md` | `CONTRADICTS` | `unimplemented_bulk_pricing_policy_contract` |
| `docs/ops/ci.md` | `UNCERTAIN_NEEDS_RECONCILIATION` | `ci_intent_deferred_to_p11_verification` |
| `docs/ops/runbooks/local-dev.md` | `CONTRADICTS` | `obsolete_src_layout_local_dev_runbook` |
| `docs/project_config/project_structure.txt` | `HISTORICAL_CONTEXT` | `early_architecture_brainstorm_and_target_design` |
| `docs/project_config/project_target` | `HISTORICAL_CONTEXT` | `original_business_problem_statement` |
| `docs/project_config/script_structure.txt` | `HISTORICAL_CONTEXT` | `early_script_authoring_and_logging_expectations` |
| `docs/reference/constants.md` | `UNCERTAIN_NEEDS_RECONCILIATION` | `small_runtime_reference_pending_p11_source_validation` |
| `docs/reference/settings.md` | `UNCERTAIN_NEEDS_RECONCILIATION` | `legacy_settings_reference_pending_p11` |
| `docs/style/api_backend_conventions.md` | `CURRENT_USEFUL` | `current_api_layering_and_import_style_with_legacy_adapter_examples` |
| `docs/style/test.txt` | `CANDIDATE_RETIREMENT` | `no_semantic_value_placeholder_file` |

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- docs/architecture/project_tree.md as a transitional repository map, after verification of residual infra/alembic/source entries.
- docs/style/api_backend_conventions.md layering/import guidance for the current API package, excluding stale adapter examples.
- General zero-downtime migration and indexing principles only as technology-neutral engineering guidance, not as evidence of current Alembic/JSONB implementation.
- Original project_target and project_structure materials as provenance for product goals and historical design reasoning.

### EXTEND

- A future current docs index that clearly separates current policy, current implementation, historical architecture and operator runbooks.
- Current DB operator docs around proven dump/restore tooling, including restore safety guards and current Django migration flow.
- project_tree.md with explicit current/legacy labels after exact path verification.
- API conventions with current persistence adapter examples and explicit ownership/Gateway boundaries.

### ADAPT

- ADR-0001 by explicitly marking it superseded or issuing a successor ADR for the current repository structure.
- Backup docs from aspirational S3 schedule wording to evidence-based implemented capability plus separately labeled desired policy.
- Reference constants/settings docs after P11 establishes actual runtime configuration and dependency truth.
- CI/local-dev docs after P11 verifies canonical commands and environments.

### REPLACE

- Alembic-current migration docs with Django-current migration/operator documentation.
- SQLAlchemy/local-catalog schema docs with current Django persistence and Library-projection semantics.
- HTMX/Jinja2 admin docs with current Django admin surfaces.
- Early API module snapshot with a generated/current router-contract overview.
- Legacy src-layout local-dev runbook with current repo-native Make/venv entrypoints.

### NEW

- None authorized during P10-E semantic review.
- Do not delete historical docs, rewrite ADRs, migrate DB tooling or repair runbooks until a governed cleanup/implementation task is explicitly authorized.

## Execution boundary

P10-E records documentation generations and drift only. It does **not** delete legacy docs, supersede ADRs, change migrations, rewrite DB schemas, repair runbooks or alter operator/build configuration.

## Next

`P10_AGGREGATE_SEMANTIC_SYNTHESIS`
