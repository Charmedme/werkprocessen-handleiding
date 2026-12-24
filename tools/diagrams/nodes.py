"""Step, gate (human decision), start and end nodes. Shared by flow and swimlane.

Step: rounded rectangle in the role colour, role icon and role name, then the label.
Gate: hexagon with a thick ink border and an ink badge "hand + Mens beslist" on top. The
shape, the badge colour and the badge words are the same in each diagram.
Start and end: rounded pill with an ink border and a play or check icon.
"""
from . import text as T
from .canvas import LH

PAD = 14
ICON = 20
ROLE = 14
LABEL = 16
NUM = 24
INSET = 18
BADGE_H = 28
GATE_WORDS = "Mens beslist"


def _role(roles, key):
    r = roles.get(key) if key else None
    return r or {"name": "", "icon": "user", "slot": "slate"}


def min_w(node, roles, show_role=True):
    k = node.get("kind", "step")
    lab = T.min_width(node["label"], LABEL, 600 if k in ("start", "end") else 400)
    extra = 2 * PAD
    if k == "gate":
        extra = 2 * INSET + 8
        lab = max(lab, 18 + 6 + T.width(GATE_WORDS, ROLE, 600) + 16)
    if k in ("start", "end"):
        extra = 2 * 18 + ICON + 8
    if show_role and k in ("step", "gate"):
        r = _role(roles, node.get("role"))
        lab = max(lab, ICON + 8 + T.min_width(r["name"], ROLE, 600))
    return lab + extra


def _inner(node, w):
    k = node.get("kind", "step")
    if k == "gate":
        return w - 2 * INSET - 4
    if k in ("start", "end"):
        return w - 2 * 18 - ICON - 8
    return w - 2 * PAD


def _role_lines(node, roles, w, numbered):
    r = _role(roles, node.get("role"))
    avail = _inner(node, w) - ICON - 8
    return T.wrap(r["name"], avail, ROLE, 600)


def height(node, w, roles, show_role=True, numbered=True):
    k = node.get("kind", "step")
    if k in ("start", "end"):
        lines = T.wrap(node["label"], _inner(node, w), LABEL, 600)
        return max(ICON, len(lines) * LABEL * LH) + 2 * 14
    lab = T.wrap(node["label"], _inner(node, w), LABEL)
    h = PAD + len(lab) * LABEL * LH + PAD
    if show_role:
        rl = _role_lines(node, roles, w, numbered and k == "step")
        h += max(ICON, len(rl) * ROLE * LH) + 8
    if k == "gate":
        h += BADGE_H + 8 + 6
    return h


def _num(cv, n, x, y, parent):
    """Step number as a tag on the top-left corner, half outside the shape."""
    r = NUM / 2
    cv.raw(f'<circle cx="{x + r:.1f}" cy="{y + r:.1f}" r="{r}" class="numtag"/>')
    tid = cv.reg("tag", x, y, NUM, NUM, parent, info=f"nr {n}")
    cv.text([str(n)], x + r, y + (NUM - 14 * LH) / 2, 14, 600, "oi", "middle", parent=tid)


def draw(cv, node, x, y, w, h, roles, num=None, show_role=True):
    """Draw one node; returns the shape id. y is the top, h the full height."""
    k = node.get("kind", "step")
    r = _role(roles, node.get("role"))
    cv.open(f"s-{r['slot']}")
    if k in ("start", "end"):
        sid = cv.rect(x, y, w, h, "term", rx=min(h / 2, 26), info=node["label"])
        lines = T.wrap(node["label"], _inner(node, w), LABEL, 600)
        th = len(lines) * LABEL * LH
        cv.icon("circle-play" if k == "start" else "circle-check", x + 18, y + (h - ICON) / 2, ICON, "ic-tx", sid)
        cv.text(lines, x + 18 + ICON + 8, y + (h - th) / 2, LABEL, 600, "tx", parent=sid)
        cv.close()
        return sid
    if k == "gate":
        sid = cv.hexagon(x, y, w, h, "gate opt" if node.get("optional") else "gate", INSET, info=node["label"])
        area = cv.reg("area", x + INSET, y + 4, w - 2 * INSET, h - 8, sid, info="gate area")
        left = x + INSET + 2
        cy = y + 14
        bw = ICON + 6 + T.width(GATE_WORDS, ROLE, 600) + 16
        bid = cv.rect(left, cy, bw, BADGE_H, "badge", rx=BADGE_H / 2, parent=area, info="badge")
        cv.icon("hand", left + 8, cy + (BADGE_H - 18) / 2, 18, "ic-oi", bid)
        cv.text([GATE_WORDS], left + 8 + 18 + 6, cy + (BADGE_H - ROLE * LH) / 2, ROLE, 600, "oi", parent=bid)
        if num is not None:
            _num(cv, num, x + INSET - NUM / 2 - 4, y - NUM / 2 - 1, sid)
        cy += BADGE_H + 8
        parent, inner_w = area, _inner(node, w)
    else:
        sid = cv.rect(x, y, w, h, "step", rx=10, info=node["label"])
        left, cy, parent, inner_w = x + PAD, y + PAD, sid, w - 2 * PAD
        if num is not None:
            _num(cv, num, x - NUM / 2 + 4, y - NUM / 2, sid)
    if show_role:
        rl = _role_lines(node, roles, w, k == "step" and num is not None)
        rh = len(rl) * ROLE * LH
        row = max(ICON, rh)
        cv.icon(r["icon"], left, cy + (row - ICON) / 2, ICON, "ic-tx", parent)
        cv.text(rl, left + ICON + 8, cy + (row - rh) / 2, ROLE, 600, "tx", parent=parent)
        cy += row + 8
    lab = T.wrap(node["label"], inner_w, LABEL)
    cv.text(lab, left, cy, LABEL, 400, "tx", parent=parent)
    cv.close()
    return sid
