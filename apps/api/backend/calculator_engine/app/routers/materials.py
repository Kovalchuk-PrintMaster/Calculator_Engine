"""The materials list (/materials) from the library data of the engine pricing_v1.

One chain, step 2 (coordination/roadmaps/direction/calculator_one_chain_note_v0_1.md in Blueprint): the route no longer
touches the old SQLAlchemy layer. That layer's table ``materials`` (``name``, ``price_per_unit``, Alembic 2025-11-09)
is not the table the calculator's database holds - the Django admin owns ``materials`` there (``name_uk``,
``category_id``, ...) - so the old route could only ping the table and return []. The real materials live in the
library (K97); pricing_v1 reads its copy (support/fixtures/pricing_v1/library_calculator_v0). The list shows what a
material is, not what it costs: the sborka base price stays inside the engine.
"""

from __future__ import annotations

from fastapi import APIRouter

from calculator_engine.pricing_v1 import cli as engine_cli, load as load_engine_data

router = APIRouter(prefix="/materials", tags=["materials"])

PUBLIC_FIELDS = ("id", "name", "family", "density_gsm", "unit")


@router.get("", summary="The library materials the engine prices with (no prices)")
def list_materials() -> list[dict]:
    data = load_engine_data(engine_cli.DEFAULT_DATA)
    revision = data.revision("prices")
    return [
        {**{field: item.get(field) for field in PUBLIC_FIELDS}, "source_revision": revision}
        for item in data.prices["materials"]["items"]
    ]
