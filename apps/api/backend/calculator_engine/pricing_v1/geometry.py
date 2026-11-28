"""The sheet geometry (CALC-ENGINE-V1-GEOMETRY): pieces per sheet and sheets of a run.

The rule of calculator_sheet_geometry_v0_1.yaml: a cell is the piece plus a bleed on every side, the
gap between cells is 0 by default, both orientations are counted and the larger count wins (equal
counts keep the piece as is). The grid of the rule is also the layout cubes of K215.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Layout:
    per_sheet: int
    orientation: str
    cols: int
    rows: int

    @property
    def grid(self) -> str:
        return f"{self.cols} x {self.rows}"


def fit(
    area_mm: tuple[float, float],
    piece_mm: tuple[float, float],
    bleed_mm: float,
    gap_mm: float = 0.0,
) -> Layout:
    """Pieces per sheet on a print area; 0 means out of bounds of this engine."""
    width, height = area_mm
    piece_w, piece_h = piece_mm
    best: Layout | None = None
    for orientation, (cell_w, cell_h) in (
        ("as_is", (piece_w + 2 * bleed_mm, piece_h + 2 * bleed_mm)),
        ("rotated", (piece_h + 2 * bleed_mm, piece_w + 2 * bleed_mm)),
    ):
        cols = int((width + gap_mm) // (cell_w + gap_mm))
        rows = int((height + gap_mm) // (cell_h + gap_mm))
        layout = Layout(cols * rows, orientation, cols, rows)
        if best is None or layout.per_sheet > best.per_sheet:
            best = layout
    assert best is not None
    return best


def house_sheets(run: int, per_sheet: int, min_spare: int) -> int:
    """The sheets of the house layout: the run plus a reserve for defects (K251)."""
    return math.ceil((run + min_spare) / per_sheet)


def reference_sheets(run: int, per_sheet: int) -> int:
    """The sheets of a reference calculator: no reserve (sborka prints exactly the run)."""
    return math.ceil(run / per_sheet)
