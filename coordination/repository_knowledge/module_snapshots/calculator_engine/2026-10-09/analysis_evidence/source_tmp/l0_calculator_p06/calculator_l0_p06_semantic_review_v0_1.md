# Calculator Engine L0 — P06 Semantic Review Closeout v0.1

## Status

- Packet: `P06 calculation_output_package_reporting_and_provenance`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Focused tests: **21 passed**
- Known bounded gap: `provenance_reference_versions` = `CONFIRMED_UNIMPLEMENTED`
- Canonical mutation performed: `false`

## Ownership conclusion

P06 is a Calculator-owned report/draft projection layer over the durable CalculationJob snapshot. It does not create canonical orders, accounting truth, warehouse truth, Prepress jobs, production completion, or external transport authority.

## Report semantics

`human_report` and `external_report` are sibling Calculator projections built from the same request/quote. They differ in shape and intended presentation, but the current sources do not prove either one as canonical downstream truth.

## Output package semantics

The output package is reconstructed from persisted CalculationJob report/snapshot data. It is not currently a separately persisted immutable artifact: package/draft/estimate IDs and timestamps are regenerated during projection.

## Provenance conclusion

The old `provenance_reference_versions` gap is real and still open. Current SourceContext is coarse and partly hard-coded; there is no exact pricing/catalog/route/rule/configuration reference-version set. Saved-job reconstruction also replaces source-locale/source-currency provenance labels with resolved locale/currency values.

## Key findings

- `P06-F01` — **CalculationOutputPackage is a Calculator-owned draft/projection bundle**: Architecture docs explicitly deny canonical order/accounting/warehouse/prepress ownership. Order, accounting and prepress surfaces are named and shaped as drafts; downstream refs default to null.
- `P06-F02` — **human_report and external_report are sibling Calculator projections**: Both are built from the same CalculationRequest + QuoteResult and persisted on CalculationJob. human_quote carries locale/customer/full route detail; external_quote carries external IDs/status/route codes. No source proves that either report is canonical downstream truth.
- `P06-F03` — **provenance_reference_versions is still unimplemented**: Current package/report contracts carry no provenance/reference-version structure for pricing, catalog, route/rule/configuration versions, source hashes, or source snapshot versions.
- `P06-F04` — **SourceContext is coarse and partly hard-coded**: origin is hard-coded to configurator_submit, used_catalog_source to local_projection, and calculation_mode to sandbox regardless of the persisted job's actual intake path or exact source versions.
- `P06-F05` — **Saved-job reconstruction loses source_locale/source_currency provenance semantics**: Intake context uses provenance labels such as brand-default/explicit/request-context, while _build_submit_payload_like_from_job rewrites source_locale/source_currency as the resolved locale/currency values.
- `P06-F06` — **Output package identity is regenerated on every projection**: package_id, quote_id, order_draft_id, material estimate_id and created_at are generated at read/build time. Repeated output-package reads for the same CalculationJob are therefore not byte/logically envelope-stable.
- `P06-F07` — **Package body has no embedded schema version**: Human/external reports carry schema_version=v1 and the API envelope exposes meta.schema_version, but CalculationOutputPackageSchema itself has no schema_version/reference-version field.
- `P06-F08` — **P06 duplicates P05 material-consumption construction**: calculation_output_package.py defines build_material_consumption_estimate_from_submit_payload instead of reusing the canonical P05 material-consumption builder/contract path, creating drift risk.
- `P06-F09` — **Accounting and Prepress values are draft suggestions, not downstream truth**: Accounting lines are derived from Calculator report lines; prepress requirements are Calculator defaults/selected-operation hints. No posting, registry mutation, Prepress job creation, or downstream reference attachment occurs.
- `P06-F10` — **ProductionMethodPlan is route-derived planning evidence, not production execution truth**: The plan is generated from Calculator route codes and assumptions only; no provider/execution/production result is consulted.
- `P06-F11` — **warning severity='error' does not define package failure**: ValidationWarningSchema permits info/warning/error, but package construction does not branch on severity and the API envelope remains status=ok. Severity is currently descriptive metadata, not an execution gate.
- `P06-F12` — **Generated warnings win over explicit warnings for duplicate code+field**: merge_validation_warnings deduplicates by (code, field) in generated-then-explicit order, so an explicit warning cannot override message/severity of an already generated warning with the same key.
- `P06-F13` — **Explicit warnings and manual custom operation drafts are not persisted on CalculationJob**: CalculationJob persists request/result reports but has no fields for P06 explicit warnings/manual custom operation drafts. The saved-job HTTP endpoint calls the builder without those optional arguments, so custom additions are not recoverable from job state.
- `P06-F14` — **Saved report/package endpoints do not explicitly gate failed or pending jobs**: The report endpoint validates persisted report JSON without checking completed status, and output-package reconstruction does not reject non-completed jobs before consuming report content. Existing focused tests cover happy path and missing jobs, not failed/pending jobs.
- `P06-F15` — **CalculationJob is the durable snapshot; regenerated P06 package is a projection**: CalculationJob persists normalized request, human/external reports, totals and timestamps. The output package is reconstructed from that snapshot and should not currently be interpreted as a separately persisted immutable artifact.
- `P06-F16` — **Focused P06 suite is green but does not cover provenance/replay/failure gaps**: Current focused tests cover package creation/contracts/warnings/reports but not repeat-read identity, exact provenance/reference versions, failed/pending saved jobs, custom-warning persistence, manual-operation persistence, or warning severity gating.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- CalculationJob as Calculator-local durable calculation/result snapshot.
- HumanQuoteReportSchema and ExternalQuoteReportSchema as sibling Calculator projection contracts.
- CalculationOutputPackageSchema as the current explicit downstream-safe draft bundle shape.
- OrderDraft, AccountingLineDraft and PrepressRequirementDraft ownership boundaries.
- Saved report/output-package read endpoints.
- Current warning and manual-custom-operation draft schemas.
- Current focused P06 fixtures/tests as regression evidence.

### EXTEND

- Explicit provenance/reference-version structure for pricing/catalog/route/rule/configuration sources.
- Regression tests for repeated projection/replay semantics and stable-vs-ephemeral identifiers.
- Failed/pending CalculationJob report/package behavior.
- Persistence/reconstruction semantics for explicit warnings and manual custom operation drafts if those are intended to survive saved-job reads.
- Package contract versioning independent of only API envelope meta.
- Cross-packet tests proving P05 material-consumption contract reuse.

### ADAPT

- SourceContext so origin/calculation_mode/catalog source are derived from persisted evidence rather than hard-coded.
- Persist or reconstruct source_locale/source_currency provenance labels without replacing them with resolved locale/currency values.
- Clarify package_id/quote_id/order_draft_id/estimate_id semantics as ephemeral projection IDs or make them stable if the package is intended as an immutable artifact.
- ProductionMethodPlan wording/metadata so route-derived planning cannot be mistaken for production execution truth.
- Warning semantics so severity='error' has an explicit meaning and override/merge behavior is deterministic and intentional.
- Saved-job report/package access to reject or explicitly represent failed/pending jobs.

### REPLACE

- Duplicate P06 material-consumption construction with reuse of the reconciled P05 builder/contract after bounded cross-packet implementation approval.
- Hard-coded provenance placeholders with persisted/versioned source evidence after the `provenance_reference_versions` gap is formally authorized.

### NEW

- No NEW implementation authorized during L0 P06 review.
- No canonical order creation, accounting posting, warehouse mutation, Prepress job creation, or external transport is authorized here.

## Cross-packet reconciliation

- P01: output/report values consume current Calculator pricing results.
- P02: CalculationJob is the durable local snapshot substrate.
- P03: configurator submit is one producer, but persisted origin provenance is not retained exactly.
- P04: catalog values remain non-canonical local/import projections.
- P05: duplicate material-consumption construction and provenance issues carry into P06.
- P07: failed/pending HTTP/report behavior remains for runtime/error review.
- P09: no downstream/external transport authority is created here.

## Next

`P07_SEMANTIC_PACKET_BUILD`
