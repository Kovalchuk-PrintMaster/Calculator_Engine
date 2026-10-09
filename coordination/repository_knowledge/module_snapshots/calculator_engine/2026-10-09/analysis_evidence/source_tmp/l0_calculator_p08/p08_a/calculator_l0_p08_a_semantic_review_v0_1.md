# Calculator Engine L0 — P08-A Semantic Review Closeout v0.1

## Status

- Parent: `P08 django_admin_persistence_and_database_substrate`
- Packet: `P08-A django_project_shell_and_admin_operator_surface`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Canonical mutation performed: `false`

## Core conclusion

Django is a local operator/admin shell over Calculator persistence, not a second public business API. Its URLconf exposes only `/admin/`, and startup performs model/admin registration only.

The main semantic risk is not direct cross-module writes; it is that operator/admin edits can change Calculator-local projections and durable evidence in ways that look authoritative locally. Library-origin catalog projections are editable, and CalculationJob is only partially read-only despite being the durable calculation/result snapshot identified in P02/P06.

## Effective registry

- Catalog models registered: **21**
- Generic auto-registered models: **7**
- Effective `catalog.admin`: `/srv/software_development/forprint-project/calculator_engine/app/apps/admin/catalog/admin/__init__.py`

Generic auto-registered models include: CatalogSyncIssue, CatalogSyncRun, ConfiguratorDraft, FinishingKind, ImpositionJob, MaterialAlias, ProductKindName.

## Deployment check

- `manage.py check --deploy` return code: `0`
- Security warning codes: `W004, W008, W009, W012, W016, W018`

The current settings are deliberately development-oriented and should not be interpreted as a production-ready profile.

## Findings

- `P08A-F01` — **Django is an operator/admin shell over Calculator-local persistence**: The Django URLconf exposes only /admin/. ASGI/WSGI/manage.py select the Django settings module, and no public business API routes are defined in this shell.
- `P08A-F02` — **Django startup does not implicitly seed or sync external data**: CatalogConfig.ready imports models/admin and registers admin classes only. No seed command, Library sync, background task or external transport is invoked during startup.
- `P08A-F03` — **Library-origin local catalog projections are directly editable in Django admin**: Material, categories, operation types, product types/templates, capabilities and UI projection models are exposed as normal editable admin models. These writes affect Calculator-local rows only, but can diverge from Library canonical semantics established in P04.
- `P08A-F04` — **CalculationJob durable snapshots are only partially read-only in admin**: CalculationJobAdmin protects IDs/timestamps/request/report/error JSON but leaves source/status/refs/quantity/currency/total and other persisted fields editable. P02/P06 treat CalculationJob as durable execution/result evidence, so unrestricted operator edits can weaken audit semantics.
- `P08A-F05` — **CatalogConfig auto-registers every otherwise-unregistered catalog model**: CatalogConfig.ready iterates all app models and registers missing models dynamically. With django-import-export available, those fallback registrations receive generated import/export resources automatically.
- `P08A-F06` — **Fallback auto-admin exposes execution/sync state models without explicit per-model policy**: Current effective registry includes generic auto-admin registrations such as ConfiguratorDraft, CatalogSyncRun/CatalogSyncIssue and ImpositionJob. Their edit/import policy is inherited from the fallback rather than reviewed explicitly.
- `P08A-F07` — **Size admin can bulk upsert local catalog data through import/export**: SizeAdmin uses ImportExportModelAdmin and upserts by code. This is a valid operator tool, but it bypasses the Library sync path and therefore must remain clearly local/noncanonical.
- `P08A-F08` — **Django settings are explicitly development-oriented, not production-ready**: DEBUG is hard-coded true, secure session/CSRF cookies are disabled, password validators are empty, and local HTTP origins are trusted. manage.py check --deploy reports deployment-security warnings.
- `P08A-F09` — **Missing/broken .env silently falls back to development secrets and DB credentials**: dotenv loading catches every exception, SECRET_KEY has a fixed development fallback, and PostgreSQL name/user/password/host/port all have hard-coded defaults.
- `P08A-F10` — **MIGRATION_MODULES comment does not match its empty no-op value**: settings.py says Django should not create migrations for mirrored tables, but MIGRATION_MODULES is an empty dict and the repository contains a normal Django migration lineage. This comment/config intent is stale or incomplete.
- `P08A-F11` — **Admin package uses two autoload mechanisms**: catalog.admin.__init__ first imports every sibling module through pkgutil, then explicitly star-imports the same admin modules. Python import caching prevents duplicate execution, but the second mechanism is redundant and maintenance-prone.
- `P08A-F12` — **catalog/admin.py is shadowed by the catalog/admin package**: Effective import resolution loads catalog/admin/__init__.py as catalog.admin. The same-named admin.py entry file is not the active normal import target and is a retirement/reconciliation candidate.
- `P08A-F13` — **Import/export fallback catches any exception and silently changes admin capability**: CatalogConfig.ready wraps django-import-export imports in broad except Exception. An import/configuration defect can silently downgrade all fallback registrations from ImportExportModelAdmin to plain ModelAdmin.
- `P08A-F14` — **Admin writes do not by themselves become canonical cross-module truth**: No P08-A path posts to Accounting, mutates Warehouse, creates Prepress jobs, writes CRM identity, or updates Library directly. The risk is local divergence/metadata mutation, not direct cross-module authority acquisition.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- Django project shell, /admin/ URL surface, ASGI/WSGI and manage.py operator entrypoint.
- Custom Calculator-owned pricing admin surfaces.
- Read/search/list functionality across local persistence models.
- django-import-export as an operator capability where explicitly authorized per model.

### EXTEND

- Explicit admin mutability policy by model/field, especially durable execution/sync evidence.
- Regression checks for effective admin registry and readonly fields on audit/result models.
- Production settings profile or explicit environment gate before any non-local deployment.
- Tests proving Library-origin projections cannot silently become Calculator canonical truth through admin editing/import.

### ADAPT

- CalculationJob admin toward audit-safe read-only semantics for persisted execution/result evidence.
- Library-origin catalog admin surfaces toward read-mostly or explicitly governed local override semantics.
- CatalogConfig fallback auto-registration so mutation/import capability is explicit rather than automatic for every model.
- Size import/export so its local-projection status and allowed use are explicit.
- Settings/env loading so required deployment secrets/config fail closed instead of silently using development defaults.
- MIGRATION_MODULES comment/configuration so it matches the actual Django migration strategy.

### REPLACE

- Dual admin autoload strategy with one deterministic registration mechanism.
- Shadowed catalog/admin.py entry file after dependency-safe confirmation.
- Broad `except Exception` around import-export capability detection with narrow/explicit capability handling.

### NEW

- None authorized during L0 P08-A review.
- No new admin workflow, external sync, canonical registry, production deployment profile, or cross-module write is implemented here.

## Next

`P08-B_SEMANTIC_PACKET_BUILD_REVIEW`
