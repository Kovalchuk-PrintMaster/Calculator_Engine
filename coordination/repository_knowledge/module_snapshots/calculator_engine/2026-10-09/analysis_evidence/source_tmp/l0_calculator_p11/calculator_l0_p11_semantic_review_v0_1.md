# Calculator Engine L0 — P11 Semantic Review Closeout v0.1

## Status

- Packet: `P11 runtime_configuration_build_and_dependency_substrate`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Primary files: `20`
- Tests/package installs/app imports/settings imports/Make/Docker commands: `false`
- External calls / DB access: `false`
- Canonical mutation performed: `false`

## Core conclusion

P11 confirms a **current Python 3.11 / apps-api-backend / Django-admin tooling generation**, while legacy SQLAlchemy/Alembic/Redis configuration and dependency residue is still installed or described in current config files. That residue does not re-establish SQLAlchemy/Alembic as persistence authority.

The strongest configuration defect is `settings/paths.py`: it combines current and legacy path generations, mutates the filesystem at import time, points Docker Compose at a different location than the tracked P11 compose file, and overwrites exported `PROJECT_ROOT` after earlier path constants were derived.

The strongest dependency-boundary defect is the Library HTTP path: P09 established a current explicit/manual HTTP adapter, but `httpx` exists only in dev requirements. Central settings also contain no Library or Telegram transport keys, confirming that transport configuration remains decentralized.

## Findings

- `P11-F01` — **CI and Python/tooling versions are internally aligned**: CI uses Python 3.11; pyproject requires >=3.11 and configures Black/Ruff/Mypy for Python 3.11. CI runs ruff, black, mypy, Django check and support/tests pytest.
- `P11-F02` — **CI installs legacy residue even though it is not current authority**: CI installs admin.txt, app.txt and dev.txt; dev.txt itself includes app.txt. Therefore SQLAlchemy/Redis/Alembic are present in CI, but their installation does not overturn P08's Django persistence/migration authority.
- `P11-F03` — **The app runtime dependency contract is materially stale**: requirements/app.txt calls SQLAlchemy the ORM, Redis a runtime dependency for cache/later jobs and pydantic-settings planned/not yet required, despite labeling the file runtime-only.
- `P11-F04` — **Library HTTP dependency placement is not coherent with the current boundary adapter**: P09 established a current explicit/manual Library HTTP adapter path. P11 places httpx only in requirements/dev.txt, not app.txt or admin.txt, so the supported dependency boundary for that adapter requires reconciliation.
- `P11-F05` — **Alembic remains installed/configured as residue, not migration authority**: requirements/dev.txt installs Alembic and pyproject contains an Alembic lint exception. These are concrete residual dependencies/configuration, while no P11 evidence supersedes the P08/P10 conclusion that Django migrations are current.
- `P11-F06` — **Central settings do not own current Library or Telegram transport configuration**: No Library or Telegram configuration key appears in the P11 central settings/shared config surface. This matches P09's evidence that integration configuration/transport remains decentralized around direct adapters rather than a canonical Gateway path.
- `P11-F07` — **Redis is provisioned and installed but live business use is not proven by P11**: Redis appears in Docker Compose, app requirements and central settings, but P11 contains no consuming runtime code. It is therefore current substrate/configuration residue or optional infrastructure, not evidence of current pricing/runtime state.
- `P11-F08` — **S3 backup settings are configuration placeholders, not implemented backup proof**: base/dev settings expose S3 endpoint/bucket fields and dev.toml explicitly labels them placeholders. No S3 client dependency appears in the P11 requirements set, so P10-E's scheduled-S3-backup claim remains unproven.
- `P11-F09` — **Docker Compose is dependency infrastructure, not a full application deployment**: The compose file defines only PostgreSQL and Redis. It contains no Calculator API or Django application service.
- `P11-F10` — **settings.paths is internally inconsistent and mutating on import**: It creates data/log/tmp subdirectories at import time, points DOCKER_COMPOSE at a different path generation than the tracked P11 compose file, and later overwrites PROJECT_ROOT with APP_ROOT.parent after earlier constants and PATH were derived from the original repository root.
- `P11-F11` — **The active settings loader is simpler than its legacy documentation suggests**: settings.app_settings uses stdlib tomllib plus environment overrides and actually reads settings/base.toml and settings/{ENV}.toml via CONFIG_DIR. Its docstring still names config/base.toml and config/{ENV}.toml.
- `P11-F12` — **Audience constants remain declarations only**: SUPPORTED_AUDIENCES contains b2c/b2b/partner, but P01 already established no implemented audience pricing modifiers. P11 does not widen that conclusion.
- `P11-F13` — **P11 does not weaken the Django-current persistence conclusion**: P11 proves SQLAlchemy/Alembic/Redis residue is still installed or configured, but the current CI explicitly checks Django and the admin runtime requirements are Django-based. No P11 file establishes SQLAlchemy/Alembic as current canonical persistence/migration authority.

## Classification

| Path | Classification | Role |
|---|---|---|
| `.github/workflows/ci.yml` | `CURRENT_CANONICAL` | `tracked_ci_execution_contract` |
| `apps/api/backend/calculator_engine/__init__.py` | `CURRENT_USEFUL` | `package_marker` |
| `apps/api/backend/calculator_engine/adapters/__init__.py` | `CURRENT_USEFUL` | `package_marker` |
| `apps/api/backend/calculator_engine/app/__init__.py` | `CURRENT_USEFUL` | `package_marker` |
| `apps/api/backend/calculator_engine/app/routers/__init__.py` | `CURRENT_USEFUL` | `package_marker` |
| `apps/api/backend/calculator_engine/domain/__init__.py` | `CURRENT_USEFUL` | `package_marker` |
| `apps/api/backend/calculator_engine/shared/__init__.py` | `CURRENT_USEFUL` | `package_marker` |
| `apps/api/backend/calculator_engine/shared/config.py` | `CURRENT_USEFUL` | `package_facing_read_only_settings_adapter` |
| `apps/api/backend/calculator_engine/shared/constants.py` | `CURRENT_USEFUL` | `declarative_currency_and_audience_names` |
| `apps/api/backend/calculator_engine/shared/paths.py` | `CURRENT_USEFUL` | `package_facing_logs_path_adapter` |
| `infra/docker/docker-compose.yml` | `CURRENT_USEFUL` | `local_postgres_redis_dependency_services` |
| `pyproject.toml` | `CURRENT_CANONICAL` | `python_packaging_and_tooling_configuration` |
| `requirements/admin.txt` | `CURRENT_CANONICAL` | `django_admin_runtime_dependency_contract` |
| `requirements/app.txt` | `CONTRADICTS` | `mixed_current_and_legacy_runtime_dependency_contract` |
| `requirements/dev.txt` | `CONTRADICTS` | `mostly_current_dev_tools_with_obsolete_alembic_migration_semantics` |
| `settings/__init__.py` | `CURRENT_USEFUL` | `settings_namespace_transition_marker` |
| `settings/app_settings.py` | `CURRENT_USEFUL` | `active_toml_and_environment_settings_loader_with_legacy_connection_fields` |
| `settings/base.toml` | `CURRENT_USEFUL` | `active_base_settings_input_with_legacy_service_fields` |
| `settings/dev.toml` | `CURRENT_USEFUL` | `active_dev_settings_input_with_local_postgres_redis_and_s3_placeholders` |
| `settings/paths.py` | `CONTRADICTS` | `mixed_generation_path_registry_with_import_side_effects_and_internal_path_drift` |

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- Python 3.11 packaging/tooling alignment in pyproject and CI.
- Current CI stages: ruff, black, mypy, Django check and support/tests pytest.
- Django admin dependency set.
- Package-facing shared config/path adapters as narrow boundaries.
- TOML + environment precedence logic in settings.app_settings.
- PostgreSQL/Redis Docker services as bounded local dependency infrastructure where still needed.

### EXTEND

- Dependency validation so supported runtime adapters have dependencies in the correct runtime/admin requirement set rather than only dev.
- Central settings or Gateway-owned configuration contract for Library/Telegram transport instead of decentralized adapter-local configuration.
- Config/path tests that assert one stable PROJECT_ROOT, exact Docker Compose location and side-effect expectations.
- Dependency provenance indicating current, optional, legacy-compatible and candidate-removal packages.

### ADAPT

- requirements/app.txt from old SQLAlchemy/Redis future-runtime narrative to actual current API runtime dependencies.
- requirements/dev.txt so Alembic is explicitly legacy/tooling-only or removed after governed proof.
- settings.app_settings documentation from config/*.toml to the actual settings/*.toml source.
- Docker/Redis documentation so provisioned infrastructure is not confused with proven live application use.

### REPLACE

- settings.paths mixed-generation path registry with one stable repository-root/path contract and no surprising import-time filesystem mutation.
- Stale SQLAlchemy-as-current and Alembic-as-current dependency commentary with Django-current persistence/migration semantics.

### NEW

- None authorized during P11 semantic review.
- Do not remove dependencies, move integration settings, rewrite paths or change CI during L0 review; carry these into governed implementation/cleanup planning.

## Execution boundary

P11 records runtime/config/build/dependency truth only. It does **not** remove dependencies, change CI, import settings, move integration configuration, repair paths, alter Docker services or implement any September bounded gap.

## Next

`CALCULATOR_L0_AGGREGATE_SEMANTIC_SYNTHESIS`
