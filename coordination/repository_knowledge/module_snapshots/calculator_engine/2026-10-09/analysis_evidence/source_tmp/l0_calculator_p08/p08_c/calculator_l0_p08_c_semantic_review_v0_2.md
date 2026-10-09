# Calculator Engine L0 — P08-C Semantic Review Closeout v0.2

## Status

- Parent: `P08 django_admin_persistence_and_database_substrate`
- Packet: `P08-C django_migration_lineage_and_schema_history`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Migration modules: **10**
- Chain: `0001_initial -> ... -> 0010_alter_configuratordraft_status`
- Branches / merges: **0 / 0**
- Data migrations: **1**
- Destructive/rename migrations: **0**
- Database state inspected: `false`
- Migrations executed: `false`
- Canonical mutation performed: `false`

## Core conclusion

The tracked Django schema history is a clean linear additive lineage. It explains how the current Calculator persistence model accumulated pricing, i18n, UI overlays, calculation snapshots, configurator drafts, Library projection metadata and imposition support without any model retirement/rename generation.

That additive history is important for the P08-B retirement candidates: FinishingKind, ProductKindName, MaterialAlias and Size were created in the initial schema and never removed, but migration history contains no evidence that they were deliberately superseded. Lack of current runtime consumers is therefore not enough to delete them during L0.

## Findings

- `P08C-F01` — **The tracked Django migration lineage is one linear chain**: 0001_initial -> ... -> 0010_alter_configuratordraft_status has one root, one leaf, zero branches, zero merge points and no external migration dependencies.
- `P08C-F02` — **No tracked migration deletes or renames a model/field**: The chain contains CreateModel/AddField/AddIndex/AddConstraint/AlterField and one RunPython only. No DeleteModel, RemoveField, RenameModel, RenameField or RunSQL appears.
- `P08C-F03` — **FinishingKind, ProductKindName, MaterialAlias and Size all originate in 0001 and were never schema-retired**: These P08-B candidate-retirement/uncertain models are not proven obsolete by migration history. They survived unchanged structurally from the initial schema and still have current model definitions.
- `P08C-F04` — **Migration lineage alone does not authorize retirement of the old dictionary models**: P08-B found no bounded runtime consumers for FinishingKind/ProductKindName/MaterialAlias and no bounded runtime consumer for Size beyond operator/admin usage, but P08-C finds no migration-level deprecation marker or replacement transition. Retirement therefore remains a P10/current-dependency decision, not a P08-C conclusion.
- `P08C-F05` — **The current-state-only pricing model has existed unchanged since 0002**: 0002 introduced MaterialPrice/OperationPrice with OneToOne subjects. No later migration adds effective dates, policy versions, tiers or segments, confirming that pricing history was never added to this lineage.
- `P08C-F06` — **Internationalization was added alongside, not instead of, legacy Ukrainian fields**: 0003 adds JSON i18n fields; 0004 backfills only empty i18n values from name_uk/description into the 'uk' key. The original fields remain present and current models still use them as fallback values.
- `P08C-F07` — **0004 is the only data migration and its reverse is a no-op**: RunPython(backfill_i18n_fields, RunPython.noop) makes the backfill intentionally non-reversing. It does not destroy the legacy fields; it duplicates their values into i18n JSON where those dictionaries are empty.
- `P08C-F08` — **UI skin/brand/visibility predates Library sync provenance**: 0005 creates UiSkin, UiBrand and UiBrandProductTemplateVisibility. Only in 0008 does UiBrand receive Library/local sync metadata; UiSkin and visibility remain local, explaining the hybrid UiBrand ownership found in P08-B.
- `P08C-F09` — **CalculationJob entered the schema in durable snapshot form in 0006**: 0006 already contains public_id, lifecycle status, idempotency key, external/customer refs, normalized/raw request snapshots, reports, totals and timestamps. There is no subsequent CalculationJob schema migration in this chain.
- `P08C-F10` — **ConfiguratorDraft status mismatch is historically baked into persistence**: 0007 introduced draft/quoted/submitted. 0010 only expands max_length 16->32 and retains exactly the same choices. It never added configuration_in_progress, quote_ready or archived.
- `P08C-F11` — **0008 begins projection provenance without reconstructing prior origin**: external_id defaults blank, source_system defaults local and source_updated_at is nullable on six existing models. There is no RunPython to classify pre-existing rows, so the migration itself cannot establish historical Library origin.
- `P08C-F12` — **No migration ever adds exact Library source/reference versions**: The migration chain adds external_id/source_system/source_updated_at only. No source revision, source hash, source version or reference-version field appears, matching the confirmed P06/P08-B gap.
- `P08C-F13` — **ProductTemplate becomes explicitly hybrid in 0009**: 0009 adds allowed_layout_modes_json, layout_profile and requires_imposition to the pre-existing catalog projection. Existing rows receive local defaults, and no Library-source provenance is attached to those fields.
- `P08C-F14` — **ImpositionJob and template imposition fields were introduced together**: 0009 creates ImpositionJob and adds the three ProductTemplate layout/imposition fields in one schema generation, supporting the P05 interpretation that these are Calculator-local imposition semantics.
- `P08C-F15` — **Migration history contains no mirrored/unmanaged-table transition**: P08-B found all 21 concrete current models managed=True, and P08-C contains no SeparateDatabaseAndState/RunSQL/unmanaged transition that would support the stale P08-A 'mirrored tables' settings comment.
- `P08C-F16` — **Size code uniqueness is redundantly represented from the initial schema**: 0001 creates Size.code with unique=True and also adds uq_sizes_code over the same field. The current Size model retains both the field uniqueness and explicit UniqueConstraint semantics.
- `P08C-F17` — **Tracked migration lineage does not prove which migrations are applied in any live database**: P08-C intentionally does not inspect django_migrations or connect to a database. This closeout establishes source/schema lineage only, not deployment DB state.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- The single linear Django migration chain as the current schema-lineage record.
- 0003/0004 additive i18n approach and legacy-field fallback semantics as historical compatibility evidence.
- 0006 CalculationJob lineage for the current durable snapshot model.
- 0008 sync-run/issue and projection-origin metadata lineage as the origin of current Library projection persistence.
- 0009 imposition/layout lineage as evidence for Calculator-local ProductTemplate overlays.

### EXTEND

- Migration-level source/reference-version fields only after the P06 provenance contract is formally designed.
- Future pricing policy migrations only after version/effective-period/tier/segment semantics are approved.
- Migration regression checks when lifecycle/schema repairs are authorized.
- Explicit retirement migrations only after current dependency/governance review proves candidate models are safe to remove.

### ADAPT

- ConfiguratorDraft persistence through a future migration that matches the approved runtime lifecycle.
- Projection provenance through a future migration if field-level/historical source ownership must become reconstructable.
- The stale MIGRATION_MODULES/mirrored-table narrative to match the actual managed Django lineage.
- Redundant Size uniqueness only during an explicitly scoped schema-cleanup migration, if worthwhile.

### REPLACE

- No historical migration file should be rewritten in place.
- Legacy dictionary models may be removed only through new forward migrations after dependency-safe retirement approval.

### NEW

- None authorized during L0 P08-C review.
- No migration execution, schema mutation, data rewrite, retirement migration or production DB action is authorized here.

## Next

`P08-D_SEMANTIC_PACKET_BUILD_REVIEW`
