# Calculator Engine Current Status

## 0. 2026-11-29 - the narrow scope before the gate (Blueprint K211)
- The pause is lifted for the narrow scope only: N1 the data in the library, N2 the price engine
  `calculator_engine.pricing_v1` (the sheet geometry, the price assembly, the policies, the compatibility rules,
  the answer of `calculator.engine_quote.v0_1`), tests on the 57 reference calculations (`support/fixtures/pricing_v1`).
- Every number is synthetic (sborka rates, K73). The old pricing service and the configurator are kept (K213).
- N3 (29.11): the group and promotion layers (POL-0001) and the client fixed price (POL-0002) are in the quote, each a
  component and a check; the layer before the rounding is an assumption shown in the answer.
- N4 (29.11): offset (the 5-day grid) and wide format (the 3-day rate) in the answer - twice sborka, the default
  corridor, the rounding with ranges, the standard term only; the assumptions are named in the answer (`pricing_v1.subcontract`).
- The local command for the bot (29.11, the first game slice, before N5 and the gateway):
  `PYTHONPATH=apps/api/backend python -m calculator_engine.pricing_v1.cli variants|quote` - JSON in, JSON out by
  `calculator.engine_quote.v0_1`; it answers only from a committed checkout and names the engine commit.
- One chain, step 1 (29.11): `POST /price/engine-quote` - the one price from `pricing_v1` by the contract, the same
  answer as the local command; the old `/price/quote` stub is marked deprecated and still works (nothing deleted).
- N5 without the console login (29.11, TD-009): the phone page model (`pricing_v1/page_model.py`; the local command
  `page sections|variants|card`) and `GET /price/page/{screen}` - client mode only, the manager mode waits for the
  login (403); hidden variants never reach the client.
- Feature states (29.11): the functions of the page come from the module's own rows
  (`coordination/module/feature_registry_v0_1.yaml`) by the library standard `feature_states_v0_1` (a byte copy in
  `support/fixtures/library_standards/`): inside grey with the hint, outside only active ones, an inactive function
  refuses its action (K268, K269).
- Stickers v0, N2.A2 (30.11, K123; only on `pricing_v1`, the one-chain condition 4): `pricing_v1/sticker.py` - the
  film and the print per house sheet with the sheet steps, the plotter cut per piece, twice the cost, the rounding with
  ranges, the default corridor against sborka; the ready variants SKV-0001..0004 of the library, the figured and the
  sheet ones (SKV-0005/6) and the hidden ones answer without a price; the local command takes `ready_variant: SKV-...`
  or `parameters.product: sticker`; every assumption is named in the answer.
- Leaflets and flyers v0, N2.A3 (30.11): the common digital sheet product `pricing_v1/sheet_product.py` (stickers
  now on it too) - `pricing_v1/leaflet.py`: LFV-0001..0006 on the house sheet without operations (the sborka
  comparison reproduces REF-020..022), the large A6 run LFV-0007 by the offset grid OFS-0002 (N4), the folded booklet
  LFV-0008 hidden; the local command takes `ready_variant: LFV-...` or `parameters.product: leaflet`.
- Small-run corridors (30.11, the owner 00:44, section 45): stickers COR-0002 and leaflets COR-0003 - 3-4 x sborka up
  to 300 pcs like business cards, a lower price raised to the floor and rounded up only; the library data r6 (main
  `14c4e06`) copied byte for byte.
- BCV-0004 (30.11, K346): the matt board 350 with the gloss lamination; the same sheet price, the same prices.
- Synthetic operations (30.11, the analyst 01:40): the figured stickers SKV-0005 (OPS-0012), the sticker sheet SKV-0006
  (OPS-0013) and the folded booklet LFV-0008 (OPS-0014) are priced from the library's notes (СИНТЕТИКА) with
  `working_price: false` and a check that needs confirmation - the bot never shows them as working prices.
- Tests: ok (`280 passed, 1 skipped` - the brochure case waits for its prices).

## 1. Module current status
Calculator Engine is in a controlled temporary pause.

## 2. Current phase
Final coordination checkpoint and controlled pause.

## 3. Last completed step
Blueprint active directive sync/import was completed, and the final coordination checkpoint is now prepared.

## 4. Latest checks
- Django check: ok
- Tests: ok (`108 passed`)
- Blueprint pull: ok
- Blueprint self-check: ok
- Blueprint directive sync: ok
- Check-report: deferred / pending local runner definition

## 5. Current capabilities
- external quote intake
- calculator job reports
- configurator draft create/get/update
- configurator context
- quote preview
- draft submit with preview/submit/report consistency validation
- material consumption estimate for draft and calculation job
- local scenario matrix for calculation hardening
- calculation output package foundation
- output package access for saved jobs
- output package response fixtures/contracts
- validation warnings and manual custom operation draft preservation
- blueprint pull and self-check readiness
- active blueprint directive sync/import

### Blueprint coordination readiness

Calculator Engine can currently:

- run blueprint pull
- check Blueprint global policy availability
- check Blueprint standards availability
- sync calculator-specific directives into the local coordination prompt archive

## 6. Current boundaries
Calculator Engine remains calculation-focused.

Current local catalog-like data is still treated only as:
- projection
- cache
- fixture
- sandbox data
- development helper

It is not canonical truth.

No real integrations were added.
No external ownership boundaries were changed.

## 7. What the module must not own
Calculator Engine must not own:
- canonical product/material catalog
- canonical client registry
- canonical order registry
- accounting truth
- warehouse truth
- CRM workflow ownership
- prepress lifecycle ownership
- Gateway runtime routing

## 8. Open questions
- When will Blueprint finalize sync command standards after this checkpoint?
- When will cleaner Library seed direction be ready for Calculator?
- Which parts of CalculationOutputPackage should later be standardized system-wide versus kept module-specific?

## 9. Recommended next step
Do not add new functionality during this pause.
Hold the current aligned checkpoint.
Wait for Blueprint confirmation of the next active direction.

## 10. Whether the module should continue, pause, or wait
Pause in controlled mode.

The repository is healthy and aligned, but functional expansion is intentionally paused until Blueprint confirms the next direction.