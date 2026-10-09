# Calculator Engine L0 — P05 Semantic Review Closeout v0.1

## Status

- Packet: `P05 material_consumption_imposition_and_production_projection`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Focused tests: **6 passed**
- Canonical mutation performed: `false`

## Ownership conclusion

Calculator owns calculation-derived material requirement estimates, operation compatibility projections, and Calculator-local mock imposition evidence. It does **not** own warehouse stock/reservation/depletion truth, measured physical material usage, real Prepress imposition execution, or production completion truth.

## Material-consumption meaning

`actual_material_quantity` is currently a misleading name: the value comes from the pricing material line after applying `MaterialPrice.waste_percent`. It is an estimated/effective material requirement, not actual observed material consumption.

Material-consumption calculation is not driven by `ImpositionResult`. Pricing waste and mock-imposition waste are two independent current models and are not reconciled.

## Imposition meaning

`build_imposition_job()` is hard-wired to `MockImpositionProvider`. The current provider performs deterministic arithmetic only and produces no real imposed file. A persisted `completed` status therefore means the Calculator mock step completed, not that Prepress/production completed real imposition.

The model declares `pending`, `completed`, `failed`, and `manual_required`, but the current synchronous mock path demonstrates only terminal completion/manual behavior; `failed` is not emitted by the mock provider.

## Availability meaning

`availability.py` computes template/material **operation compatibility**. It contains no warehouse stock, inventory, reservation, or depletion semantics.

## Key gaps

- `P05-F01` — **Material-consumption output is an estimate, not warehouse truth**: No P05 primary implementation reads/writes warehouse stock, inventory, reservation, or depletion state. The focused test explicitly asserts the estimate is not a reservation.
- `P05-F02` — **actual_material_quantity is estimated/effective quantity, not observed actual usage**: Draft/job estimates take material-line quantity produced by pricing, where quantity is requested quantity plus MaterialPrice.waste_percent. The name can be mistaken for measured physical consumption.
- `P05-F03` — **Pricing waste and imposition waste are separate, unreconciled models**: Material consumption uses pricing waste assumptions; MockImpositionProvider separately emits fixed 3.0/2.5 percent waste for n_up/step_repeat. No current path feeds imposition result into material-consumption estimation.
- `P05-F04` — **Imposition execution is mock-only**: build_imposition_job instantiates MockImpositionProvider directly. No live imposition provider execution is proven by P05.
- `P05-F05` — **Mock completion can be mistaken for production/prepress completion**: Mock provider returns completed/manual_required and ImpositionJob persists that status. engine_code=mock identifies the simulation, but the generic completed status is not by itself sufficient evidence of a real imposed production file.
- `P05-F06` — **ImpositionJob model lifecycle is broader than current runtime lifecycle**: Model declares pending/completed/failed/manual_required, but current service creates a terminal job after synchronous mock execution. Current mock provider never returns failed, so pending/failed transitions are not demonstrated by runtime behavior.
- `P05-F07` — **ProductTemplate imposition policy fields are not enforced by the service**: requires_imposition and allowed_layout_modes_json exist on ProductTemplate, while build_imposition_job selects only layout_profile.
- `P05-F08` — **Imposition path does not validate Material or projection usage**: build_imposition_job validates active ProductTemplate only; material_code is passed/stored without Material lookup or projection-boundary assertion.
- `P05-F09` — **availability.py means operation compatibility, not stock availability**: The service intersects ProductTemplateOperation and MaterialOperationCapability; it contains no warehouse/stock/inventory/reservation semantics.
- `P05-F10` — **Calculation-job material projection hard-codes Library source provenance**: Job projection calls assert_projection_usage(... source_system='library') without reading the original projection source/version from CalculationJob. Exact provenance belongs in P06.
- `P05-F11` — **Output package duplicates material-consumption construction**: calculation_output_package.py rebuilds a material-consumption dict instead of reusing build_material_consumption_estimate, creating contract/provenance drift risk.
- `P05-F12` — **Logical estimate values are deterministic but projection identity/time are not**: The builder generates uuid4 estimate_id and current created_at on each projection. Repeated reads can produce different envelope identity/time for the same logical inputs.
- `P05-F13` — **Low-level estimate builder accepts weakly validated semantic values**: context_type and confidence_level are not runtime-validated in the dataclass builder; negative/zero or actual<requested semantics are not explicitly rejected or warned there. Pydantic validates API shape later, not all low-level semantics.
- `P05-F14` — **Focused P05 tests are green but coverage is narrow**: Current focused suite covers six cases, but not manual_required, failed/pending lifecycle, invalid material, imposition policy fields, dual-waste reconciliation, source provenance, or repeated-projection identity semantics.

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- MaterialConsumptionEstimate contract and current estimate builder.
- Draft/job material-consumption projection endpoints.
- P04 projection-boundary guards for ProductTemplate/Material calculation input.
- Operation compatibility logic in availability.py, with clarified meaning.
- ImpositionRequest/ImpositionResult/ImpositionProvider abstraction.
- ImpositionJob as Calculator-local execution/audit evidence only.
- Current focused fixtures/tests as regression evidence.

### EXTEND

- Focused tests for material-consumption validation and estimate semantics.
- Focused tests for manual_required, failed/pending semantics and imposition policy fields.
- Provenance/reference-version evidence in P06.
- Explicit regression proof that imposition/mock outputs never claim Prepress/production truth.
- Boundary tests for Material validation and projection usage on imposition entry.

### ADAPT

- Clarify/version actual_material_quantity as estimated/effective material quantity.
- Reconcile pricing-waste versus imposition-waste semantics before claiming production material use.
- Make imposition provider selection explicit/injectable while preserving safe mock default.
- Reconcile requires_imposition, layout_profile and allowed_layout_modes_json semantics.
- Make Calculator-local/mock completion explicit enough that it cannot be read as real Prepress completion.
- Carry original material/catalog provenance into calculation-job projections rather than hard-coding Library source.

### REPLACE

- P06 duplicate material-consumption dict construction with the shared P05 contract/builder after P06 reconciliation.
- Hard-wired MockImpositionProvider wiring only when an explicitly approved provider boundary exists; do not replace it during L0.

### NEW

- None authorized during L0 P05 review.
- No live prepress/imposition provider, warehouse reservation, stock mutation, or production execution is authorized here.

## Cross-packet reconciliation

- P01: material estimate inherits pricing material-line/waste assumptions.
- P04: ProductTemplate/Material remain non-canonical local/import projections.
- P06: carry forward duplicate estimate construction plus exact provenance/reference-version gaps.
- P08/P09: future live provider/transport must not be activated from P05.

## Next

`P06_SEMANTIC_PACKET_BUILD`
