"""The library's calculator data v0, loaded once and looked up by internal id (K140)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

FILES = {
    "prices": "calculator_price_lists_v0_1.yaml",
    "offset_wide": "calculator_offset_wide_prices_v0_1.yaml",
    "policies": "calculator_price_policies_v0_1.yaml",
    "variants": "calculator_ready_variants_business_cards_v0_1.yaml",
    "geometry": "calculator_sheet_geometry_v0_1.yaml",
    "compatibility": "calculator_compatibility_rules_v0_1.yaml",
    "rollout": "calculator_rollout_order_v0_1.yaml",
}


class UnknownId(KeyError):
    """An id the data does not hold."""


@dataclass(frozen=True)
class CalculatorData:
    prices: dict[str, Any]
    offset_wide: dict[str, Any]
    policies: dict[str, Any]
    variants: dict[str, Any]
    geometry: dict[str, Any]
    compatibility: dict[str, Any]
    rollout: dict[str, Any]

    def _find(self, items: list[dict[str, Any]], key: str, value: str) -> dict[str, Any]:
        for item in items:
            if item.get(key) == value:
                return item
        raise UnknownId(value)

    def material(self, material_id: str) -> dict[str, Any]:
        return self._find(self.prices["materials"]["items"], "id", material_id)

    def material_by_name(self, name: str) -> dict[str, Any]:
        return self._find(self.prices["materials"]["items"], "name", name)

    def print_mode(self, print_id: str) -> dict[str, Any]:
        return self._find(self.prices["print"]["items"], "id", print_id)

    def coating(self, coating_id: str) -> dict[str, Any]:
        return self._find(self.prices["coatings"]["items"], "id", coating_id)

    def coating_by_name(self, name: str) -> dict[str, Any]:
        return self._find(self.prices["coatings"]["items"], "name", name)

    def operation(self, operation_id: str) -> dict[str, Any]:
        return self._find(self.prices["operations"]["items"], "id", operation_id)

    def operation_by_name(self, name: str) -> dict[str, Any]:
        return self._find(self.prices["operations"]["items"], "name", name)

    def lever(self, lever_id: str) -> dict[str, Any]:
        return self._find(self.prices["levers"], "id", lever_id)

    def variant(self, variant_id: str) -> dict[str, Any]:
        return self._find(self.variants["variants"], "id", variant_id)

    def house_layout(self, layout_id: str) -> dict[str, Any]:
        return self._find(self.geometry["house_layouts"]["items"], "id", layout_id)

    def revision(self, name: str) -> str:
        doc = getattr(self, name)
        revision = str(doc.get("revision", "r1")).split(" ")[0]
        return f"{FILES[name].removesuffix('.yaml')} {revision}"


def load(directory: Path) -> CalculatorData:
    """Read the seven data files of the library's catalog/calculator_v0 folder."""
    docs = {
        name: yaml.safe_load((Path(directory) / file).read_text(encoding="utf-8"))
        for name, file in FILES.items()
    }
    return CalculatorData(**docs)
