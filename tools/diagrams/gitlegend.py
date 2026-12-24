"""Legend of the git graph: one item for each sign that the graph uses, in rows."""
from . import text as T
from .canvas import LH

R = 9    # radius of a commit dot (the same as in gitgraph)
FS = 14  # text size

LEG = {
    "commit": "Commit",
    "mergec": "Ring: merge commit, voegt twee lijnen samen",
    "revert": "Vierkant: revert, draait een commit terug",
    "old": "Open ring: oude commit, valt weg",
    "tag": "Tag: naam van een versie",
    "solid": "Lijn: alle commits van de branch gaan mee",
    "dash": "Stippellijn: alleen de inhoud gaat mee, als nieuwe commit",
    "arrow": "Pijl: hier komt de wijziging binnen",
}
LEG_ROW = 36


def _legend_kinds(commits):
    k = ["commit"]
    if any(c.get("merge", {}).get("method") == "merge" for c in commits):
        k += ["mergec", "solid"]
    if any(c.get("revert") for c in commits):
        k.append("revert")
    if any(c.get("old") for c in commits):
        k.append("old")
    if any(c.get("tag") for c in commits):
        k.append("tag")
    if any(c.get("pick") or (c.get("merge") and c["merge"].get("method") != "merge") for c in commits):
        k.append("dash")
    if any(c.get("pick") or c.get("merge") for c in commits):
        k.append("arrow")
    return k


def _item_width(k):
    return 40 + T.width(LEG[k], FS) + 24


def _legend_width(kinds):
    return sum(_item_width(k) for k in kinds)


def _legend_rows(kinds, avail):
    """Split the legend items into rows that fit in avail px."""
    rows, row, w = [], [], 0.0
    for k in kinds:
        iw = _item_width(k)
        if row and w + iw - 24 > avail:
            rows.append(row)
            row, w = [], 0.0
        row.append(k)
        w += iw
    if row:
        rows.append(row)
    return rows


def _legend(cv, rows, x0, y):
    for row in rows:
        x = x0
        for k in row:
            _legend_item(cv, k, x, y)
            x += _item_width(k)
        y += LEG_ROW
    return y


def _legend_item(cv, k, x, y):
    cv.open("s-slate")
    lid = cv.reg("icon", x, y + 1, 32, 26, info=f"legend {k}")
    if k == "commit":
        cv.raw(f'<circle cx="{x + 16}" cy="{y + 14}" r="{R}" class="mark"/>')
    elif k == "mergec":
        cv.raw(f'<circle cx="{x + 16}" cy="{y + 14}" r="{R + 4}" class="gring"/><circle cx="{x + 16}" cy="{y + 14}" r="{R - 2}" class="mark"/>')
    elif k == "old":
        cv.raw(f'<circle cx="{x + 16}" cy="{y + 14}" r="{R}" class="gold"/>')
    elif k == "revert":
        cv.raw(f'<rect x="{x + 6}" y="{y + 4}" width="20" height="20" rx="2" class="gnode-rv"/>')
    elif k == "tag":
        cv.raw(f'<rect x="{x}" y="{y + 1}" width="32" height="26" rx="6" class="badge"/>')
        cv.icon("tag", x + 7, y + 5, 18, "ic-oi", parent=lid)
    elif k in ("solid", "dash"):
        cls = "gl" + (" dash" if k == "dash" else "")
        cv.raw(f'<path d="M{x} {y + 14} L{x + 32} {y + 14}" class="{cls}"/>')
    elif k == "arrow":
        cv.raw(f'<path d="M{x} {y + 14} L{x + 31} {y + 14}" class="gl" marker-end="url(#ah)"/>')
    cv.close()
    cv.text([LEG[k]], x + 40, y + (28 - FS * LH) / 2, FS, 400, "tx")
