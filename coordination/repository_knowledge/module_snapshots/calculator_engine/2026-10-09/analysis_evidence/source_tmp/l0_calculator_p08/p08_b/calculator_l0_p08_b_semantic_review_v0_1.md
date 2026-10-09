# Calculator Engine L0 — P08-B Semantic Review Closeout v0.1

## Status

- Parent: `P08 django_admin_persistence_and_database_substrate`
- Packet: `P08-B django_catalog_models_and_current_persistence_contracts`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Effective concrete catalog models: **21**
- Supporting model-consumer regressions passed: **23**
- Canonical mutation performed: `false`

## Core conclusion

The model layer is a mixture of Calculator-owned local truth, noncanonical Library projections, execution/audit snapshots and Calculator-local overlays. Persisting a row does not make Calculator the canonical owner of the represented business entity.

The 22 source model subclasses versus 21 effective Django models is expected: `SyncMetadataMixin` is abstract. This is not a missing table/model defect.

## Major persistence findings

Library-origin rows have only coarse source metadata (`external_id`, `source_system`, `source_updated_at`) and no exact source/reference version. ProductTemplate and UiBrand are hybrid rows containing both imported Library projection data and Calculator-local overlay references/fields.

Pricing is current-state only: MaterialPrice/OperationPrice are one-to-one with their subjects and contain no effective-period/version/tier/segment history. CalculationJob is a good durable local snapshot shape, but it stores catalog/customer/order references as strings and therefore cannot reconstruct exact source versions by itself.

## Findings

- `P08B-F01` — **The 22→21 model-count difference is explained by the abstract SyncMetadataMixin**: P08-B contains 22 source model subclasses, but SyncMetadataMixin is abstract and therefore has no concrete Django model/table. The effective catalog registry correctly contains 21 concrete models.
- `P08B-F02` — **Persistence does not collapse Calculator/Library/other-module authority boundaries**: Calculator owns local calculation jobs, pricing policy, local route/capability/UI overlays and sync evidence. Library-origin catalog rows remain local projections; customer/order/accounting/warehouse/prepress authority is not acquired by persistence.
- `P08B-F03` — **Library projection metadata is coarse and unversioned**: Synced projection models carry external_id, source_system and source_updated_at only. external_id is not unique, there is no source revision/hash/reference version, and P04 sync identity is code rather than external_id.
- `P08B-F04` — **ProductTemplate mixes Library projection fields with Calculator-local imposition fields**: Library sync updates the template/catalog/pricing/route projection fields but does not update layout_profile, allowed_layout_modes_json or requires_imposition. One row therefore has mixed field ownership with no field-level provenance.
- `P08B-F05` — **UiBrand mixes Library projection data with a local UiSkin reference**: UiBrand is marked with Library source metadata during sync, but default_skin resolves a pre-existing local UiSkin. The source marker describes the row too coarsely to reconstruct field ownership.
- `P08B-F06` — **Capability, template-operation and brand-visibility models are Calculator-local overlays**: MaterialOperationCapability, ProductTemplateOperation and UiBrandProductTemplateVisibility use local FKs and pair uniqueness without Library sync metadata. They support calculation/configuration semantics rather than canonical catalog ownership.
- `P08B-F07` — **Pricing persistence represents only one current policy row per material/operation**: MaterialPrice.material and OperationPrice.operation_type are OneToOne fields. No effective_from/effective_to/version/tier/segment fields exist, so prior price states cannot be reconstructed from these models alone.
- `P08B-F08` — **Important numeric pricing invariants are not DB-constrained**: The pricing models contain no explicit CheckConstraint for non-negative prices or bounded waste_percent. Those invariants are not enforced by the model schema itself.
- `P08B-F09` — **CalculationJob is a durable local snapshot with string external/catalog references**: CalculationJob persists normalized/raw requests, reports, totals and lifecycle evidence. Customer/order/product/material/brand refs are strings rather than cross-domain FKs, which preserves snapshot independence but does not preserve exact source versions.
- `P08B-F10` — **CalculationJob model lifecycle aligns with current processing runtime**: pending/completed/failed and manual/external match the current calculation processor, and idempotency_key is nullable+unique.
- `P08B-F11` — **ConfiguratorDraft persisted status choices contradict the current runtime lifecycle**: The model persists draft/quoted/submitted; runtime recognizes draft/configuration_in_progress/quote_ready/submitted/archived. quoted is stale while three runtime states are absent from model choices.
- `P08B-F12` — **CatalogSyncRun declares FAILED but the current sync orchestrator does not transition to it**: The model supports started/success/partial/failed, while the current run path finalizes only success/partial and can strand STARTED on top-level failures, confirming the P04 mismatch.
- `P08B-F13` — **ImpositionJob persistence is broader than the current mock-backed runtime**: The model supports pending/completed/failed/manual_required, while current build_imposition_job synchronously persists the mock result as a terminal job; pending/failed transitions are not demonstrated by the current provider path.
- `P08B-F14` — **Several semantic relationships are encoded in JSON/string codes rather than DB relations**: Examples include allowed material category codes, selected operation codes, parameter/UI schemas, report/request snapshots and external refs. This is useful for snapshots and flexible schemas but leaves referential/shape invariants to service code.
- `P08B-F15` — **ProductTemplateOperation flag combinations are not schema-constrained**: The unique template+operation pair is enforced, but no CheckConstraint reconciles is_required, is_optional and default_enabled. Contradictory flag combinations can therefore exist at persistence level.
- `P08B-F16` — **Library sync external identity is metadata rather than a constrained identity key**: external_id is optional/non-unique and no (source_system, external_id) uniqueness constraint exists. Current sync looks rows up by unique local code, so source identity changes/collisions require explicit reconciliation.
- `P08B-F17` — **Several local dictionary models have no bounded current runtime consumer**: FinishingKind, ProductKindName and MaterialAlias have no P08-B service/API/test consumer; Size is operator-managed but likewise lacks a bounded runtime consumer. They are lineage/retirement candidates for P08-C rather than deletion targets during P08-B.
- `P08B-F18` — **ProductKind is only a compatibility alias to ProductType**: ProductKind = ProductType creates no second table/model. The separate ProductKindName model is a distinct older naming surface.
- `P08B-F19` — **All 21 concrete catalog models are Django-managed**: No current concrete P08-B model has managed=False. This reinforces that the P08-A comment about mirrored/non-migrated tables is stale or incomplete.
- `P08B-F20` — **No cross-app foreign key establishes foreign-domain authority**: All effective model relations point inside the catalog app. CRM/customer, external order, Accounting, Warehouse and Prepress references are not modeled as owned foreign-domain rows.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- CalculationJob as Calculator-local durable calculation/result snapshot.
- MaterialPrice and OperationPrice as the current Calculator-owned pricing policy substrate.
- CatalogSyncRun/CatalogSyncIssue as local sync audit evidence.
- Library-origin Material/MaterialCategory/OperationType/ProductType/ProductTemplate/UiBrand projection models.
- MaterialOperationCapability, ProductTemplateOperation and UiBrandProductTemplateVisibility as local Calculator overlays.
- UiSkin as local UI configuration and SyncMetadataMixin as projection-origin metadata.
- Existing pair-uniqueness constraints for capability/template-operation/brand-visibility relationships.

### EXTEND

- Exact source/reference-version provenance needed by the confirmed P06 gap.
- Model-level tests/constraints for lifecycle invariants where persistence itself must guarantee them.
- Pricing history/effective-period/version semantics after formal pricing-policy design approval.
- Regression coverage for hybrid Library-projection + Calculator-local overlay field provenance.
- Explicit retirement evidence for FinishingKind/ProductKindName/MaterialAlias/Size during P08-C lineage review.

### ADAPT

- ConfiguratorDraft status choices to the reconciled runtime lifecycle.
- CatalogSyncRun failure persistence so declared FAILED semantics can actually be reached.
- ProductTemplate/UiBrand provenance representation so mixed field ownership is explicit.
- SyncMetadata identity/version semantics if exact Library replay/reconciliation is required.
- CalculationJob/admin invariants so durable snapshot evidence cannot be casually mutated.
- ProductTemplateOperation semantic validation for required/optional/default-enabled combinations.

### REPLACE

- Current-only pricing rows with a versioned/effective policy form only after the pricing-policy gap is formally designed; do not replace during L0.
- Legacy local dictionary models only after P08-C/P10 proves no supported dependency remains.

### NEW

- None authorized during L0 P08-B review.
- No new canonical catalog registry, CRM/customer model, order registry, warehouse model, accounting model or Prepress persistence is authorized here.

## Next

`P08-C_SEMANTIC_PACKET_BUILD_REVIEW`
