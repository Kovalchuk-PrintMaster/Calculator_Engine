# Calculator Engine L0 — P08-D Semantic Review Closeout v0.1

## Status

- Parent: `P08 django_admin_persistence_and_database_substrate`
- Packet: `P08-D django_management_commands_seed_and_sync_surfaces`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Management commands executed: `false`
- Canonical DB mutation performed: `false`
- External call performed: `false`
- Canonical mutation performed: `false`

## Core conclusion

The six management commands are manual operator surfaces, not startup/runtime authority. The main risk is not that commands create new domain ownership; it is that several mutating commands can rewrite Calculator-local projections or current pricing in ways that obscure provenance or look production-valid.

`seed_catalog_foundation` is especially ambiguous because it is not labeled demo and can overwrite Library-derived projection fields by code while leaving their Library provenance metadata untouched. The i18n and UI demo commands have similar provenance risks on existing projection rows. The pricing demo directly replaces current pricing policy rows and there is no persisted price history to recover the prior values.

`sync_catalog_from_library` is also not production-safe as currently framed: its default source is the fake Library client, but the resulting sync run and entity rows are marked as Library-sourced. It additionally inherits the P04 double-execution, partial incremental and FAILED-state gaps, while direct HTTP and Telegram transport remain P09 boundary contradictions.

## Findings

- `P08D-F01` — **All six P08-D files are explicit Django management-command surfaces**: None is startup code. P08-A already proved startup does not invoke seed/sync, and the P08-D bounded invocation scan found no tracked invocation references in Makefile/.github/scripts/support/docs/coordination/infra/apps outside the command files.
- `P08D-F02` — **diag_admin is read-only with respect to persistence and external systems**: It lists installed apps, calls admin autodiscovery and reports registered/admin/model import paths. No ORM create/update/delete/save or transport call is present.
- `P08D-F03` — **diag_admin can report an import failure without failing the command**: The catalog import block catches Exception and writes to stderr without re-raising CommandError. An operator/automation can therefore receive a successful process exit despite a diagnostic import failure.
- `P08D-F04` — **seed_catalog_foundation is transactionally repeatable by local code identity, not non-mutating**: It uses update_or_create keyed by code or template+operation and runs inside transaction.atomic. Repeated execution converges to its hard-coded state rather than creating duplicates.
- `P08D-F05` — **seed_catalog_foundation can overwrite Library-projected fields while leaving Library provenance unchanged**: MaterialCategory, OperationType, ProductType and ProductTemplate carry SyncMetadataMixin provenance. The seed updates semantic fields by code but does not update external_id/source_system/source_updated_at. If an existing row is Library-sourced, local seed content can therefore still appear Library-provenanced.
- `P08D-F06` — **seed_catalog_foundation deactivates template-operation rows not present in its hard-coded operation list**: For each seeded ProductTemplate it excludes the configured operation codes and calls update(active=False). There is no deletion, but operator-added/current local overlay rows can be disabled.
- `P08D-F07` — **seed_catalog_foundation is not explicitly marked demo and has no dry-run/confirmation/environment gate**: Its command/help call it a base catalog foundation seed. It accepts no CLI options and can directly rewrite current local projections.
- `P08D-F08` — **seed_catalog_i18n_demo is explicit demo but replaces whole i18n dictionaries**: For each matching code it setattr()s the supplied name_i18n/description_i18n payload then save(update_fields=...). It does not merge per-locale keys, so languages not present in the hard-coded demo dictionary can be removed.
- `P08D-F09` — **i18n demo writes can leave stale Library provenance**: The demo updates Library-projection model fields without touching SyncMetadataMixin. A row can retain source_system=library/source_updated_at from an earlier sync after local demo translations replace its i18n JSON.
- `P08D-F10` — **seed_catalog_pricing_demo overwrites the live current-state pricing policy generation**: OperationPrice and MaterialPrice are update_or_create'd on their OneToOne subjects with hard-coded demo values. P08-B/P08-C proved there is no persisted pricing version history/effective period to recover the replaced prior state.
- `P08D-F11` — **The pricing demo has no environment/confirmation/dry-run gate**: The name/help explicitly say demo, but the command can still mutate current pricing wherever invoked. A missing required OperationType raises inside the atomic transaction; the optional sample material is simply skipped.
- `P08D-F12` — **seed_ui_demo can overwrite Library-projected UiBrand fields while preserving source metadata**: UiSkin and visibility are Calculator-local overlays, but UiBrand is a hybrid Library projection. update_or_create(code=...) changes brand/default-skin/runtime fields and omits external_id/source_system/source_updated_at.
- `P08D-F13` — **sync_catalog_from_library defaults to fake data but persists it as Library-sourced**: --source defaults to fake. FakeLibraryCatalogClient supplies synthetic DTOs, while run_catalog_sync records source_system='library' and entity sync functions set SyncSourceSystem.LIBRARY. A default manual sync can therefore create/update rows that look Library-origin.
- `P08D-F14` — **The command calls run_catalog_sync once but inherits the P04 double-execution defect inside that orchestrator**: sync_catalog_from_library invokes run_catalog_sync exactly once. Inside run_catalog_sync each entity sync function is called twice, and only the second call contributes to run counters.
- `P08D-F15` — **The command exposes incremental/since but underlying sync does not apply since uniformly**: The command parses --mode and --since and forwards since. P04 established that operation-type and product-type fetches ignore since, so operator-facing incremental mode is only partially incremental.
- `P08D-F16` — **The sync command inherits the CatalogSyncRun FAILED-state gap**: The command provides no wrapper that converts top-level client/orchestrator failure into CatalogSyncRun.Status.FAILED. P04/P08-B established FAILED is declared but not reached by the current orchestrator.
- `P08D-F17` — **Explicit --source http uses direct Calculator→Library HTTP transport**: LibraryHttpClient is instantiated directly by the command. It requires CALC_LIBRARY_BASE_URL before access, which is a useful explicit gate, but direct cross-module HTTP transport remains a P09 contradiction against Integration Gateway ownership.
- `P08D-F18` — **The sync command can directly send Telegram alerts**: notify_catalog_sync_issues(run) imports Calculator's Telegram adapter and sends when error_count > 0. This can occur even for fake-source runs and remains a P09 transport-boundary issue.
- `P08D-F19` — **The sync command has no dry-run or confirmation guard**: It exposes source/mode/since only. There is no --dry-run/--confirm/--yes gate before DB mutation or optional external HTTP/Telegram behavior.
- `P08D-F20` — **Management commands do not acquire canonical business authority merely by writing rows**: Seed/sync writes are Calculator-local persistence actions. Library remains canonical catalog owner; pricing is Calculator-owned; CRM, Operational Registry, Accounting, Warehouse and Prepress authority is not created by these commands.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- diag_admin as a bounded operator diagnostic surface after failure-exit semantics are clarified.
- transaction.atomic and stable identity keys used by the seed commands.
- update_or_create/get-by-code patterns as idempotent bootstrap mechanics in explicitly non-production/demo contexts.
- sync command's explicit source/mode/since CLI shape as an operator concept.
- LibraryHttpClient missing-base-url refusal as a useful explicit external-access gate.

### EXTEND

- Explicit environment/safety gates and dry-run/confirmation semantics for every mutating seed/sync command retained as operator functionality.
- Focused command-level tests for idempotency, provenance preservation, failure exits and guard behavior.
- Clear operator documentation/Makefile classification of demo/bootstrap commands versus supported production operations.
- Provenance-safe local override semantics if a seed is intentionally allowed to modify Library-derived projections.

### ADAPT

- seed_catalog_foundation so it cannot silently rewrite Library-sourced projections under stale Library provenance.
- seed_catalog_i18n_demo toward per-locale merge or sandbox-only execution so unrelated translations are not discarded.
- seed_catalog_pricing_demo so demo values cannot overwrite production current pricing without an explicit safe context.
- seed_ui_demo so existing Library-projected UiBrand rows are not locally rewritten under unchanged Library provenance.
- sync_catalog_from_library default/source semantics so fake data is never represented as canonical Library-origin projection evidence.
- diag_admin to return a failing exit when the diagnostic target import fails if it is used by automation.
- sync failure/incremental behavior after P04 implementation authorization.

### REPLACE

- Direct Calculator→Library HTTP transport with the approved Integration Gateway boundary if live cross-module sync is retained.
- Direct Calculator→Telegram sync alert dispatch with the approved transport boundary.
- The current P04 double-execution orchestrator behavior after its bounded repair is formally authorized.

### NEW

- None authorized during L0 P08-D review.
- No command execution, seed data mutation, production pricing change, sync run, transport integration or new authority surface is implemented here.

## Next

`P08-E_SEMANTIC_PACKET_BUILD_REVIEW`
