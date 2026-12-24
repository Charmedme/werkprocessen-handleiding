"""Heading and legend, shared by the diagram types."""
from . import text as T
from .canvas import LH

MARGIN = 32


def heading_height(spec, width):
    h = 0
    if spec.get("heading"):
        h += len(T.wrap(spec["heading"], width - 2 * MARGIN, 22, 600)) * 22 * LH
        if spec.get("subheading"):
            h += 4 + len(T.wrap(spec["subheading"], width - 2 * MARGIN, 15)) * 15 * LH
        h += 20
    return h


def heading(cv, spec, width, y=MARGIN):
    if not spec.get("heading"):
        return y
    lines = T.wrap(spec["heading"], width - 2 * MARGIN, 22, 600)
    _, h = cv.text(lines, MARGIN, y, 22, 600, "tx")
    y += h
    if spec.get("subheading"):
        lines = T.wrap(spec["subheading"], width - 2 * MARGIN, 15)
        _, h = cv.text(lines, MARGIN, y + 4, 15, 400, "mu")
        y += h + 4
    return y + 20


LEGEND = {
    "step": "Stap: de genoemde rol doet iets",
    "gate": "Mens beslist: zonder ja gaat het niet verder",
    "back": "Terug naar een eerdere stap",
    "agent": "Agent: bereidt voor en voert uit",
    "opt": "Alleen als het nodig is",
}


def legend_width(kinds):
    return sum(44 + T.width(LEGEND[k], 14) + 28 for k in kinds)


def legend_col_width(kinds):
    return max(44 + T.width(LEGEND[k], 14) for k in kinds) if kinds else 0


def legend_stack_height(kinds):
    return len(kinds) * 28 + max(0, len(kinds) - 1) * 6


def legend_stack(cv, kinds, x, y):
    """One legend item per row, for narrow diagrams. Returns the height."""
    for k in kinds:
        legend(cv, [k], x, y)
        y += 34
    return legend_stack_height(kinds)


def legend(cv, kinds, x, y):
    """One row of legend items. Returns the height."""
    h = 28
    for k in kinds:
        if k == "step":
            cv.open("s-slate")
            cv.rect(x, y + 4, 36, 20, "step", rx=5, info="legend step")
            cv.close()
        elif k == "gate":
            cv.hexagon(x, y + 2, 36, 24, "gate", 8, info="legend gate")
        elif k == "opt":
            cv.hexagon(x, y + 2, 36, 24, "gate opt", 8, info="legend optional")
        elif k == "back":
            cv.raw(f'<path d="M{x + 36} {y + 14} L{x + 4} {y + 14}" class="conn back" marker-end="url(#ah)"/>')
            cv.reg("icon", x, y + 8, 36, 12, info="legend back")
        elif k == "agent":
            cv.icon("bot", x + 8, y + 4, 20, "ic-tx")
        _, _ = cv.text([LEGEND[k]], x + 44, y + (h - 14 * LH) / 2, 14, 400, "tx")
        x += 44 + T.width(LEGEND[k], 14) + 28
    return h
