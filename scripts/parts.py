"""Build the parts that have no model in the KiCad libraries.

Every part is centered on its footprint, with Z = 0 on the board surface.
"""

from geometry import (
    MODELS,
    at_height,
    block,
    box,
    cut,
    disc,
    fillet,
    join,
    vertical,
    write_assembly,
)

STEEL = (0.78, 0.78, 0.77)
TIN = (0.80, 0.81, 0.82)
LABEL = (0.95, 0.95, 0.94)
CERAMIC = (0.61, 0.62, 0.52)
MARK = (0.42, 0.40, 0.42)
SWITCH = (0.10, 0.11, 0.15)
DOME = (0.80, 0.82, 0.85)
CHIP = (0.09, 0.09, 0.10)

# Shield can. Its walls stand on the outline drawn on the board; the size over
# the walls comes from Seeed's product photo, the height from a caliper reading.
SHIELD = (10.50, 12.65, 2.10)
SHEET = 0.15
CORNER = 0.60
LABEL_INSET = 0.40
LABEL_THICKNESS = 0.05
# Position along X of the board slots that take the two tabs, and the tab width.
SLOT_X, TAB = -3.75, 1.00
TAB_DEPTH = 0.80

# Sizes from the footprint names.
ANTENNA = (5.20, 2.00, 1.10)
BUTTON = (2.60, 1.60, 0.53)
CHIPS = {
    "BGA-6-0.745x1.095": (0.745, 1.095, 0.40),
    "WLCSP-6-0.92x1.16": (0.92, 1.16, 0.40),
    "DFN-6-1.1x0.7": (1.10, 0.70, 0.45),
    "PMOS-1.0x0.6": (0.60, 1.00, 0.35),
}


def shield(path):
    w, d, h = SHIELD
    top = h - LABEL_THICKNESS
    can = fillet(block(w, d, 0, top), CORNER, vertical)
    can = fillet(can, 0.30, at_height(top))
    inside = block(w - 2 * SHEET, d - 2 * SHEET, -1, top - SHEET)
    can = cut(can, fillet(inside, CORNER - SHEET, vertical))
    # Only the two short sides are soldered. The long sides clear the board, and
    # one short side has a window where the board carries silkscreen.
    for side in (-1, 1):
        x = side * w / 2
        can = cut(can, box(min(x, x - side), max(x, x - side), -5.4, 5.4, -1, 0.12))
    can = cut(can, box(-1.7, 2.7, -d / 2 - 1, -d / 2 + 1, -1, 0.30))
    for side in (-1, 1):
        wall = side * (d / 2 - SHEET / 2)
        can = join(can, block(TAB, SHEET, -TAB_DEPTH, 0.3, SLOT_X, wall))
    label = fillet(
        block(w - 2 * LABEL_INSET, d - 2 * LABEL_INSET, top, h), CORNER, vertical
    )
    write_assembly(path, [("Can", can, STEEL), ("Label", label, LABEL)])


def antenna(path):
    w, d, h = ANTENNA
    end = 0.55
    body = block(w - 2 * end, d, 0, h)
    caps = [block(end, d, 0, h, side * (w - end) / 2) for side in (-1, 1)]
    mark = block(0.35, 0.35, h, h + 0.01, -1.35)
    write_assembly(
        path,
        [
            ("Body", body, CERAMIC),
            ("Terminal_1", caps[0], TIN),
            ("Terminal_2", caps[1], TIN),
            ("Mark", mark, MARK),
        ],
    )


def button(path):
    w, d, h = BUTTON
    body = fillet(block(w - 0.2, d, 0.02, h - 0.12), 0.12, vertical)
    dome = fillet(block(1.65, 1.25, h - 0.12, h - 0.05), 0.45, vertical)
    legs = [
        (f"Terminal_{i}", block(0.30, 0.35, 0, 0.12, x, y), TIN)
        for i, (x, y) in enumerate(
            [(x, y) for x in (-1.25, 1.25) for y in (-0.375, 0.375)], 1
        )
    ]
    write_assembly(
        path,
        [
            ("Body", body, SWITCH),
            ("Dome", dome, DOME),
            ("Actuator", disc(0.27, h - 0.05, h), SWITCH),
            *((name, cut(leg, body), color) for name, leg, color in legs),
        ],
    )


def chip(path, size):
    w, d, h = size
    write_assembly(path, [("Body", block(w, d, 0.02, h), CHIP)])


if __name__ == "__main__":
    shield(MODELS / "Shield-10.5x12.65x2.1.step")
    antenna(MODELS / "Antenna-5.2x2x1.1.step")
    button(MODELS / "Button-2.6x1.6x0.53.step")
    for name, size in CHIPS.items():
        chip(MODELS / f"{name}.step", size)
