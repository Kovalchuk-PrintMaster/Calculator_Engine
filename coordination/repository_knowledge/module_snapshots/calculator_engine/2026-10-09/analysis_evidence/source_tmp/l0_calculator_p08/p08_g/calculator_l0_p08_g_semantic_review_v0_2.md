# Calculator Engine L0 — P08-G Semantic Review Closeout v0.2

## Status

- Parent: `P08 django_admin_persistence_and_database_substrate`
- Packet: `P08-G legacy_alembic_db_operator_and_migration_tooling`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Alembic execution performed: `false`
- DB access performed: `false`
- SQL execution performed: `false`
- Operator utility execution performed: `false`
- Canonical mutation performed: `false`

## Core conclusion

Alembic is now classified as a historical/superseded migration generation, not the current managed schema authority. The operator-facing Makefile exposes Django `admin-migrate` and no Alembic target, while P08-C established the current linear Django migration lineage.

The old Alembic graph is coherent but branched: `0001 -> 0003`, then `0002 -> 0004` and `0005`, merged by `0006`. Its first revision creates the obsolete `materials(code,name,price_per_unit,...)` schema that P08-F already showed to conflict with current Django Material.

Alembic `env.py` imports only the SQLAlchemy Base and does not register mapped model modules into `Base.metadata`, so it does not establish reliable autogenerate metadata for even the legacy Material model. This removes Alembic as a meaningful current dependency blocking retirement candidacy of SQLAlchemy Base/Material/session. The engine itself is different: it remains live through `/materials` and `db_ping` and cannot yet be retired.

The PostgreSQL dump/restore tools are separate from Alembic and remain real Makefile-supported operator capabilities. Dump is DB-read-only. Restore has destructive modes but protects each with interactive default-no confirmations; it still lacks schema-generation and explicit environment identity checks.

## Findings

- `P08G-F01` — **Alembic is a complete historical six-revision graph with one branch and one merge**: The graph is 0001 -> 0003, then branches to 0002 -> 0004 and 0005, and rejoins at no-op merge 0006. There are no dangling revision dependencies.
- `P08G-F02` — **Current operator migration entrypoint is Django, not Alembic**: Makefile exposes admin-migrate -> apps/admin/manage.py migrate and has no Alembic target. P08-C already established the current linear ten-step Django migration lineage.
- `P08G-F03` — **Database migration documentation still presents Alembic as current**: docs/README links 'Міграції (Alembic)', docs/db/migrations.md defines Alembic policy, while docs/db/README simultaneously says Alembic is only planned. This disagrees with the current Django admin-migrate operator surface.
- `P08G-F04` — **The Alembic policy's idempotency claim does not match tracked revisions**: The policy says each migration should use idempotent SQL in upgrade/downgrade, but revisions use ordinary create_table/drop_table, add/drop column and constraint operations that are not generally idempotent on repeated execution.
- `P08G-F05` — **Alembic 0001 is the exact old materials schema generation identified in P08-F**: 0001 creates materials with code, name and price_per_unit plus timestamps. Current Django Material uses the same table name with name_uk/i18n, category/form-factor/physical fields, metadata and sync provenance. No bridge migration between the two generations is present.
- `P08G-F06` — **Alembic and Django lineages are independent schema histories over overlapping table names**: Alembic owns its six historical revisions while Django owns its ten current migrations. Applying both as fresh schema authorities to one empty DB would collide on overlapping tables such as materials; P08-G did not inspect any live alembic_version/django_migrations state.
- `P08G-F07` — **Alembic env does not register mapped model modules into Base.metadata**: env.py imports Base and sets target_metadata=Base.metadata, but does not import the SQLAlchemy Material model or any mapped model module. base.py itself defines only Base/TimestampMixin, so env.py does not establish complete model metadata for reliable autogenerate.
- `P08G-F08` — **The Alembic seed branch encoded an obsolete Calculator-local catalog source**: 0005 inserts product kinds, localized names, sizes, finishing choices, print-color mappings and materials directly. Those rows are historical evidence only; they cannot be treated as current Library canonical catalog authority.
- `P08G-F09` — **The merge revision comment disagrees with executable parent metadata**: 0006 comment says the observed heads were 0002 and 0005, while down_revision correctly merges 0004 and 0005. Executable graph is coherent; the comment is stale.
- `P08G-F10` — **alembic.ini contains a credential-shaped local SQLAlchemy URL that env.py overrides**: The INI embeds a local PostgreSQL URL, while both online/offline env paths take settings.postgres_dsn. It is therefore stale configuration residue rather than the effective DSN source for this env implementation.
- `P08G-F11` — **db_dump_select was a false positive in the builder's DB-mutation count**: Static lexical signals counted the dump utility among DB-mutation-capable files, but semantic review confirms it performs SELECT/count/pg_dump/pg_restore inspection only. It mutates filesystem/container dump artifacts, not database rows or schema.
- `P08G-F12` — **Selective dump and restore are real Makefile-supported operator functions**: Makefile exposes db-dump-select, db-dump-select-debug and db-restore, so these utilities are not retirement candidates merely because Alembic is superseded.
- `P08G-F13` — **Every destructive restore mode is behind an interactive default-no confirmation**: Full DROP SCHEMA, selective pre-data+TRUNCATE, schema-only and data-only paths all require explicit confirmation with default_yes=False; full restore also warns separately when current DB tables are absent from the dump.
- `P08G-F14` — **Restore tooling does not validate schema-generation compatibility**: db_restore inspects TOC/table names and row counts but has no Django migration/Alembic generation marker check before destructive restore. An operator can therefore explicitly confirm restoring a structurally old dump into the current environment.
- `P08G-F15` — **Restore safety is interactive but not environment-identity aware**: The tool uses config/.env and Docker Compose and does not require an explicit environment/database identity confirmation. A correctly configured production-like target could still be modified after the operator confirmations.
- `P08G-F16` — **Dump/restore subprocess commands reference container environment variables rather than embedding DB passwords**: The utilities pass the env-file path to Docker Compose and execute psql/pg_dump/pg_restore with shell environment variables inside the container. No plaintext password argument is constructed by these Python utilities.
- `P08G-F17` — **Alembic no longer blocks retirement candidacy of SQLAlchemy Base/Material/session**: Base is used by the superseded Alembic env; SQLAlchemy Material is not imported by Alembic env and has no bounded current runtime consumer; session is also unreferenced. They remain retirement candidates, subject to P10 operator/docs reconciliation rather than immediate deletion.
- `P08G-F18` — **SQLAlchemy engine cannot yet be retired**: P08-F proved the mounted legacy /materials route still imports engine.py, and db_ping also depends on it. Those consumers must be reconciled before engine removal.
- `P08G-F19` — **Alembic and DB operator tooling do not establish business authority**: They are schema/history/backup capabilities. Current Library catalog authority and Calculator calculation/pricing ownership remain unchanged.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- db_dump_select as a supported bounded backup operator tool.
- db_restore as a supported interactive restore tool with its current default-no destructive confirmations.
- The historical Alembic revision graph as migration-forensics evidence during cleanup/migration planning.

### EXTEND

- Restore preflight with explicit environment/database identity and current schema-generation compatibility checks.
- Backup/restore regression tests for destructive confirmation, table selection and schema compatibility.
- Operator documentation that distinguishes current Django migrations from historical Alembic lineage.

### ADAPT

- docs/db migration documentation to current Django migration authority and the real Makefile operator surface.
- DB restore reporting so schema/migration identity is visible before any destructive confirmation.
- Any retained legacy DB diagnostic/tooling so stale SQLAlchemy configuration cannot masquerade as current migration policy.

### REPLACE

- Alembic as the documented/current migration authority with the established Django migration path.
- Legacy SQLAlchemy Base/Material/session after P10 confirms no supported operator or documentation dependency requires them.

### NEW

- None authorized during L0 P08-G review.
- No schema conversion, migration rewrite, restore hardening, file retirement or DB action is implemented here.

## Next

`P08_SYNTHESIS`
