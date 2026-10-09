# Calculator Engine L0 — P09 Semantic Review Closeout v0.4

## Status

- Packet: `P09 external_integration_adapters_and_boundary_evidence`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Focused boundary tests: **8 passed**
- Real external calls performed by closeout: `false`
- Canonical mutation performed: `false`

## Core result

Calculator has a reusable provider-neutral Library DTO/protocol boundary, but current concrete external transport is not aligned with ecosystem ownership: `LibraryHttpClient` talks directly to Library and the Telegram adapter talks directly to Telegram. No Integration Gateway client/adapter is present in the bounded application scan.

The Library HTTP path is explicit/manual rather than automatic runtime: its only bounded non-test construction is the `sync_catalog_from_library` management command, and that command defaults to the fake provider. The larger provenance defect is that fake/synthetic DTOs are persisted as `source_system=library`.

Telegram alerting is current in two paths — catalog-sync issues and intake errors — but deliberately best-effort: missing configuration or send failure returns false and does not alter business outcome. That behavior is reusable; the direct Telegram transport is not.

Projection-boundary policy is semantically correct but only partially enforced. Application call-sites are currently confined to `material_consumption_projection`; core calculation/pricing/catalog services do not uniformly assert the boundary.

No direct Accounting/Warehouse/Prepress/CRM transport is evidenced. Accounting and Prepress data in the output package are drafts/projections with unresolved downstream refs.

## Findings

- `P09-F01` — **LibraryCatalogClient is a reusable provider-neutral domain port**: The protocol exposes six typed Library projection fetch families and no transport implementation. This contract can survive transport migration to Integration Gateway.
- `P09-F02` — **No Integration Gateway adapter/client is implemented in current Calculator application code**: The bounded P09 application scan found zero Integration Gateway references. Current external Library and Telegram paths therefore cannot be Gateway-backed indirectly through a Calculator adapter.
- `P09-F03` — **Library HTTP is a direct Calculator-to-Library transport**: LibraryHttpClient constructs httpx.Client and calls Library catalog endpoints directly. Its only bounded non-test instantiation is the Django management command with --source http, so it is explicit/manual rather than automatic API runtime transport.
- `P09-F04` — **Direct Library HTTP is disabled by default**: LibraryHttpClient refuses construction when CALC_LIBRARY_BASE_URL is empty. Defaults are 10-second timeout, TLS verification enabled and no bearer token.
- `P09-F05` — **Library HTTP has timeout/status handling but no retry/backoff or transport metadata**: The adapter uses timeout, TLS verification, optional Bearer authorization and raise_for_status. There is no retry/backoff and no request/correlation/idempotency header propagation.
- `P09-F06` — **Library HTTP error normalization stops at the raw HTTP/JSON-list boundary**: _get wraps request/status/JSON failures as LibraryHttpClientError and requires the top-level payload to be a list. Per-item missing keys, type conversions and datetime parsing happen later and can escape as native KeyError/ValueError/TypeError.
- `P09-F07` — **HTTP supports updated_since, but orchestration does not propagate it uniformly**: Each HTTP fetch method accepts since, but current catalog sync calls operation_types and product_types without since. Incremental transport semantics are therefore incomplete even before Gateway migration.
- `P09-F08` — **The default sync source is fake but persisted provenance says Library**: sync_catalog_from_library defaults --source=fake. Fake DTOs carry Library-shaped external IDs and current timestamps, while run_catalog_sync hardcodes run/source rows as Library. Synthetic and actual Library provenance are therefore indistinguishable in persisted sync evidence.
- `P09-F09` — **Fake Library evidence is time-varying and ignores incremental since**: FakeLibraryCatalogClient uses datetime.now(timezone.utc) for each fetch and does not filter by since. It is suitable as a basic sandbox source but is not replay-stable provenance evidence.
- `P09-F10` — **Telegram is a second direct external transport outside Integration Gateway**: send_telegram_alert posts directly to api.telegram.org using urllib. It is used by catalog-sync alerts and by the current intake error-alert service.
- `P09-F11` — **Telegram alert failures do not change calculation/intake or catalog-sync outcomes**: Missing Telegram configuration returns False; transport exceptions are logged and return False. Catalog sync and intake callers ignore the send result for business outcome, so alerting is intentionally best-effort.
- `P09-F12` — **Telegram direct transport has a 5-second timeout but no retry/backoff or delivery identity**: The adapter performs one POST with timeout=5 and catches all exceptions. No retry/backoff, correlation ID, delivery ID or idempotency contract is represented.
- `P09-F13` — **Direct Telegram messages include operational/business identifiers without a Gateway policy layer**: Intake alerts include external order/customer IDs and idempotency key; catalog alerts include sync run/issue identifiers and error messages. The packet does not prove secret leakage, but outbound-field policy is local to Calculator rather than governed at the transport boundary.
- `P09-F14` — **Projection boundary semantics are correct and explicit**: Library/local catalog entities are always described as projections, allowed for calculation input/cache/snapshot and rejected for canonical truth/global registry/Library replacement.
- `P09-F15` — **Projection-boundary enforcement is not globally wired**: The bounded call-site map shows application assertions only in material_consumption_projection. Core pricing/calculation/availability/route services do not call assert_projection_usage directly.
- `P09-F16` — **No direct Accounting/Warehouse/Prepress/CRM transport is evidenced**: The bounded application integration inventory found no such adapter/client references. Calculation output code builds Accounting and Prepress draft schemas and downstream refs only; it performs no external request.
- `P09-F17` — **P09 transport tests are materially thinner than the current transport behavior**: Library HTTP tests only the missing-base-URL gate; Telegram primary test only covers message construction. Retry/status/auth/TLS/response-shape/item-parse/send-disabled/send-failure semantics lack focused primary regression coverage.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- LibraryCatalogClient DTO/protocol contract as Calculator's provider-neutral Library projection port.
- Projection-boundary policy and its allowed/forbidden usage vocabulary.
- Best-effort operational-alert semantics as behavior, but not the direct Telegram transport implementation.
- Library adapter safe defaults: disabled without endpoint, bounded timeout and TLS verification on.

### EXTEND

- Projection-boundary enforcement into approved core calculation/catalog consumers.
- Focused adapter tests for HTTP status/shape/item parsing, TLS/auth settings and Telegram disabled/failure behavior.
- Correlation/request/idempotency and delivery evidence at the Integration Gateway boundary.
- Explicit synthetic-source provenance for fake/sandbox catalog inputs.

### ADAPT

- Catalog sync provider selection so fake/test sources cannot persist as real Library provenance.
- Incremental sync propagation so since reaches every supported entity fetch.
- Outbound alert payload policy so operational identifiers are governed centrally.

### REPLACE

- Direct LibraryHttpClient transport with an approved Integration Gateway-mediated Library transport path.
- Direct Telegram urllib transport with Integration Gateway alert/delivery routing.

### NEW

- None authorized during L0 P09 review.
- No Gateway adapter, transport migration, retry layer or provenance repair is implemented by this closeout.

## Next

`P10_SEMANTIC_PACKET_BUILD_REVIEW`
