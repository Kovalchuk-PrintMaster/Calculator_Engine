# Calculator Engine L0 — P08-F Semantic Review Closeout v0.1

## Status

- Parent: `P08 django_admin_persistence_and_database_substrate`
- Packet: `P08-F fastapi_persistence_adapters_and_django_bridge`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Application import performed: `false`
- django.setup() performed: `false`
- DB access performed: `false`
- SQL execution performed: `false`
- Focused tests executed: `false`
- Canonical mutation performed: `false`

## Core conclusion

The current business persistence path is clearly Django ORM through `setup_django()`: the bridge has 11 application consumers and 6 focused test consumers. The older SQLAlchemy generation is therefore not a parallel current business persistence system.

It is not completely dead, however. `engine.py` is still imported by the mounted legacy `/materials` route, which performs a raw `SELECT 1 FROM materials LIMIT 1` and always returns `[]`. The SQLAlchemy `Material` model and Session stack themselves have no bounded current consumers.

The most important schema contradiction is that both SQLAlchemy Material and current Django Material claim the `materials` table while describing incompatible schemas. That makes the old model a retirement candidate, not a safe alternate representation. P08-G must now determine how Alembic created/evolved this old schema and whether any migration/operator dependency still blocks removal.

## Findings

- `P08F-F01` — **Django bootstrap is the dominant current FastAPI persistence bridge**: The packet found 17 explicit imports of django_bootstrap: 11 application router/service consumers and 6 focused unit-test consumers. This aligns with P08-E, where current business reads/writes use Django ORM.
- `P08F-F02` — **Django initialization is centralized and idempotently guarded**: setup_django returns when either its local _BOOTSTRAPPED flag or django.apps.ready is true. It inserts apps/admin into sys.path once, setdefaults DJANGO_SETTINGS_MODULE=calc_admin.settings, then calls django.setup().
- `P08F-F03` — **A pre-existing DJANGO_SETTINGS_MODULE wins over the bridge default**: The bridge uses os.environ.setdefault rather than assigning calc_admin.settings unconditionally. This is useful for embedding/tests, but the bridge itself does not prove that a preconfigured process points at the intended Django project.
- `P08F-F04` — **The SQLAlchemy engine generation is not fully dead**: engine.py has a direct current consumer in app/routers/materials.py. The route opens the engine and executes SELECT 1 FROM materials LIMIT 1 before always returning an empty list. P04 already established that this legacy materials router remains mounted.
- `P08F-F05` — **The mounted /materials skeleton bypasses the current Django catalog persistence path**: Unlike current catalog/quote/configurator routes that call setup_django and use catalog models/services, /materials uses the SQLAlchemy engine directly, performs only a table-existence probe, and returns no catalog rows.
- `P08F-F06` — **SQLAlchemy Material and Django Material claim the same table with incompatible schemas**: The SQLAlchemy model declares __tablename__='materials' with code/name/price_per_unit plus timestamps. Current Django Material also uses db_table='materials' but defines name_uk/i18n, category/form-factor/physical attributes, active/metadata and SyncMetadataMixin provenance. These are not two harmless models of the same current contract.
- `P08F-F07` — **The SQLAlchemy Material model itself has no bounded current consumer**: The current /materials route intentionally does not import or serialize the SQLAlchemy model. Its only bounded relationship in P08-F is to the SQLAlchemy Base it inherits from.
- `P08F-F08` — **SQLAlchemy session helpers define a second transaction model but are not currently wired**: session.py provides SessionLocal, db_session commit/rollback/close and FastAPI get_db, but the bounded reference scan found no consumer. Current business transactions therefore remain on Django ORM despite this dormant parallel stack.
- `P08F-F09` — **Importing session.py eagerly constructs the SQLAlchemy Engine object**: SessionLocal is created at module scope with bind=get_engine(). Engine creation is lazy relative to the broader application only while session.py is not imported; importing session.py creates the Engine/pool object, although it does not connect to the DB yet.
- `P08F-F10` — **Django and SQLAlchemy persistence are configured through separate settings paths**: SQLAlchemy reads app_config.postgres_dsn via settings.app_settings, while the Django bridge activates calc_admin.settings. P08-F does not prove these two configuration systems resolve to the same database in every environment.
- `P08F-F11` — **db_ping is read-only but tied to the legacy SQLAlchemy stack**: db_ping calls ping_db(dsn=postgres_dsn), whose only SQL is SELECT 1. No bounded invocation reference was found, so supported operator status must be reconciled with Makefile/docs in P10.
- `P08F-F12` — **db_ping prints the full configured DSN on success**: The success path uses print(f'DB OK -> {dsn}'). A PostgreSQL DSN can contain username/password/host/database, so this diagnostic can expose connection credentials in terminal or captured logs.
- `P08F-F13` — **cache and storage adapters are empty package scaffolds**: Both __init__.py files are zero bytes and have no bounded reference hits. Their structural future belongs to P11; P08-F does not treat their mere existence as implemented cache/storage capability.
- `P08F-F14` — **Retirement of SQLAlchemy Base/Material/session must wait for P08-G**: Runtime evidence makes them legacy or dormant candidates, but P08-G still has to reconstruct the Alembic/operator lineage and determine whether migration tooling imports or semantically depends on that SQLAlchemy generation.
- `P08F-F15` — **No new business authority is established by either persistence generation**: Django and SQLAlchemy are implementation substrates. Library catalog authority, Calculator pricing/calculation ownership, and other module authorities remain unchanged.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- django_bootstrap.setup_django as the current FastAPI-to-Django ORM bridge.
- The bootstrap ready/_BOOTSTRAPPED guard and repository-relative admin path resolution.
- SQLAlchemy engine ping mechanics only while the legacy /materials or approved DB diagnostic still depends on them.

### EXTEND

- Focused regression coverage for the Django bootstrap environment/settings assumptions.
- Explicit safety/redaction tests for any retained DB connectivity diagnostic.
- Runtime dependency tests proving the legacy SQLAlchemy path has been removed before retiring its engine/Base/model/session files.

### ADAPT

- The /materials endpoint onto the current Django Material projection/service path or retire the endpoint after dependency review.
- db_ping output so credentials/DSN are never printed unredacted.
- DB configuration so one intended persistence configuration contract is explicit rather than implicitly split between app_settings and calc_admin.settings.
- Django bootstrap placement if later architecture chooses centralized application startup instead of repeated guarded call-sites.

### REPLACE

- The obsolete SQLAlchemy Material schema contract with the current Django Material persistence contract after P08-G proves migration safety.
- The dormant SQLAlchemy SessionLocal/get_db transaction stack if no P08-G/P10 supported dependency remains.

### NEW

- None authorized during L0 P08-F review.
- No migration, DB rewrite, router repair, settings consolidation or persistence-stack removal is implemented here.

## Next

`P08-G_SEMANTIC_PACKET_BUILD_REVIEW`
