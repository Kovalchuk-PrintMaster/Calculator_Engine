# Calculator Engine L0 — P07 Semantic Review Closeout v0.1

## Status

- Packet: `P07 api_runtime_request_context_health_and_observability`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Focused tests: **13 passed**
- Canonical mutation performed: `false`

## Runtime conclusion

The current FastAPI runtime is real and coherent enough for request correlation, localization context, liveness and Calculator-owned business error envelopes, but its observability/readiness contract is not yet production-clean.

Most importantly, `setup_logging()` is implemented but not invoked by `main.py`; `/meta/doctor` checks only configuration-string shape rather than dependency reachability and returns raw DSN/Redis details; and two previously classified legacy routes remain mounted.

## Request correlation

The live request ID source is `calculator_engine.shared.request_context.REQUEST_ID_VAR`. Middleware correctly binds and resets it, and custom Calculator errors include it. The separate adapters/logging/request_id.py ContextVar is duplicate/stale.

## Health / doctor / meta

`/health` and `/meta/ping` are liveness only. `/meta/doctor` is configuration diagnostics, not readiness: it verifies settings/prefixes but performs no real PostgreSQL/Redis connection check. `/meta/info` exposes service metadata with a hard-coded `0.0.1` version.

## Key findings

- `P07-F01` — **Current FastAPI app mounts eleven routers plus RequestIdMiddleware**: The live app mounts meta, doctor, price, materials, configuration-preview, quote-preview, brands, intake, reports, configurator-drafts and catalog-sync routers, then adds RequestIdMiddleware.
- `P07-F02` — **Previously identified legacy price/materials surfaces remain mounted**: P01 classified the legacy /price path as contradictory/live legacy and P04 classified the old /materials SQLAlchemy empty-list route as superseded; main.py still includes both routers.
- `P07-F03` — **Structured logging setup is not wired at FastAPI startup**: setup_logging exists and tests call it directly, but main.py neither imports nor calls it. Therefore current focused tests do not prove production runtime logger configuration.
- `P07-F04` — **Two REQUEST_ID_VAR objects exist, but only the shared one is live**: adapters/logging/request_id.py defines its own ContextVar while middleware, api_errors and logging/setup.py use calculator_engine.shared.request_context.REQUEST_ID_VAR. The adapter copy is duplicate/stale.
- `P07-F05` — **Request ID propagation is correctly implemented for normal FastAPI responses**: Middleware accepts or generates X-Request-ID, binds it to the shared ContextVar during call_next, resets it afterwards and attaches the same ID to the response header.
- `P07-F06` — **Client-supplied X-Request-ID is trusted without validation**: Any non-empty client X-Request-ID string is propagated as correlation identity without length/format normalization.
- `P07-F07` — **Custom ApiErrorEnvelope is not a global FastAPI error contract**: Business routes explicitly call build_api_error_response, but main.py registers no global validation/HTTP/unhandled exception handlers. Existing intake tests explicitly expect a native FastAPI 422 for invalid request shape.
- `P07-F08` — **/health and /meta/ping are liveness only**: /health returns a fixed ok payload and /meta/ping returns ok/pong; neither checks database, Redis, external providers or module readiness.
- `P07-F09` — **/meta/doctor does not perform real PostgreSQL/Redis reachability checks**: run_all_checks only verifies that settings exist and that postgres_dsn/redis_url have expected string prefixes. It is configuration diagnostics, not dependency health or readiness authority.
- `P07-F10` — **Doctor response can expose raw PostgreSQL DSN and Redis URL**: CheckResult.detail is populated directly with postgres_dsn and redis_url and returned by the public doctor response. If configured URLs contain credentials or sensitive topology, the endpoint exposes them.
- `P07-F11` — **Runtime version metadata is hard-coded to 0.0.1**: FastAPI app.version and /meta/info version are literal 0.0.1 values rather than derived from one release/version authority.
- `P07-F12` — **Country headers are hints, not trusted geo truth, but fallback provenance says geoip-default**: get_request_context accepts X-Country-Code, CF-IPCountry and X-Geo-Country directly. The resolver labels country-derived locale/currency as geoip-default even when the value came from a client-controlled custom header.
- `P07-F13` — **Locale/currency/country context is minimally normalized, not strongly validated**: Locale is reduced to a primary language token, currency is only upper-cased, and unknown countries fall back to en/USD. The context should be treated as calculation/UI context rather than authoritative locale/currency/customer truth.
- `P07-F14` — **Logging architecture document no longer matches runtime paths/startup**: The document names old src/calculator_engine/infra logging paths and says main.py calls setup_logging, while current code uses adapters/shared paths and main.py does not initialize logging.
- `P07-F15` — **Failed/pending saved-job projection remains ungated at the API/application boundary**: P06 found that saved report/output-package reconstruction does not require completed CalculationJob status; P07 runtime review confirms no global middleware/error mechanism adds that missing semantic gate.
- `P07-F16` — **Mounted intake runtime contains alert-dispatch coupling that belongs to P09 reconciliation**: The mounted intake router imports/calls notify_intake_alert on error paths. The alert implementation is outside this packet, so P07 records only the live runtime coupling evidence and does not classify transport authority.
- `P07-F17` — **Focused P07 tests are green but do not cover the key runtime gaps**: The focused suite covers liveness/meta/request context/request-id and explicitly initialized logging, but not startup logging activation, global error normalization, request-id validation, real dependency readiness, doctor secret redaction, legacy-router retirement, or failed/pending job gates.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- FastAPI application as the current runtime entrypoint.
- RequestIdMiddleware and shared REQUEST_ID_VAR as the live correlation primitive.
- ApiMeta/ApiErrorEnvelope for Calculator-owned business-error responses.
- ResolvedRequestContext/get_request_context for non-authoritative locale/currency calculation context.
- /health and /meta/ping as cheap liveness surfaces.
- Logging formatters/setup implementation as a reusable observability primitive.
- Current focused P07 tests as baseline regression evidence.

### EXTEND

- Runtime startup tests proving structured logging is actually initialized.
- Global error-envelope/correlation coverage for validation, HTTP and unhandled-error paths if one contract is desired.
- Request-ID length/format normalization policy and tests.
- Real readiness/dependency checks only if Blueprint/runtime policy assigns that responsibility here.
- Failed/pending saved-job report/package API tests and explicit semantics.
- Tests that doctor output never exposes credentials/secrets.
- One-source version metadata checks.

### ADAPT

- main.py startup composition to initialize the approved logging configuration exactly once.
- Doctor semantics/name/output so configuration checks cannot be mistaken for live dependency readiness.
- Doctor detail fields to redact DSN/URL secrets and sensitive topology.
- Country-source provenance labels so client/header hints are not over-described as GeoIP truth.
- Locale/currency/country validation to the intended supported-value policy.
- Runtime composition after bounded retirement/replacement of legacy price/materials routes.
- P06 report/output-package endpoints to explicitly represent or reject pending/failed jobs.

### REPLACE

- Duplicate adapters/logging/request_id.py ContextVar with the existing shared REQUEST_ID_VAR source or retire the duplicate module.
- Stale logging documentation paths/startup claims with current project-native runtime truth.
- Previously classified legacy price/materials mounted routes after dependency-safe P01/P04 reconciliation.

### NEW

- None authorized during L0 P07 review.
- No new readiness service, logging subsystem, external-alert transport, or runtime authority is authorized here.

## Cross-packet reconciliation

- P01: legacy price router is still mounted.
- P04: superseded legacy materials router is still mounted.
- P06: pending/failed saved-job projection semantics remain ungated.
- P09: mounted intake error paths contain alert-dispatch coupling; transport ownership is deferred to P09.
- P11: runtime version/config/startup wiring belongs in final substrate reconciliation.

## Next

`P08_SEMANTIC_PACKET_BUILD`
