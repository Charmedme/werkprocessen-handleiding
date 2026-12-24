"""Role cards: icon, name, one-line purpose, 3 bullets. One to 6 cards, 3 in a row.

Spec keys: roles {key: {name, icon, slot}}, cards [{role, purpose, bullets [3 strings]}].
"""
from . import parts as P
from . import text as T
from .canvas import Canvas, LH

M = P.MARGIN
CARD_W = 360
GAP = 24
PAD = 20


def _h(card, roles):
    inner = CARD_W - 2 * PAD
    r = roles[card["role"]]
    name = T.wrap(r["name"], inner - 56, 20, 600)
    pur = T.wrap(card["purpose"], inner, 15)
    h = PAD + max(44, len(name) * 20 * LH) + 14 + len(pur) * 15 * LH + 14 + 1 + 14
    for b in card["bullets"]:
        h += len(T.wrap(b, inner - 26, 15)) * 15 * LH + 10
    return h + PAD - 10


def render(spec):
    roles, cards = spec["roles"], spec["cards"]
    if not 1 <= len(cards) <= 6 or any(len(c["bullets"]) != 3 for c in cards):
        raise ValueError("1 to 6 cards, each with exactly 3 bullets")
    per = min(spec.get("per", 3), len(cards))
    rows = [cards[i:i + per] for i in range(0, len(cards), per)]
    width = M * 2 + per * CARD_W + (per - 1) * GAP
    cv = Canvas()
    top = P.heading_height(spec, width) + M
    row_h = [max(_h(c, roles) for c in row) for row in rows]
    height = top + sum(row_h) + GAP * (len(rows) - 1) + M
    P.heading(cv, spec, width)
    y = top
    inner = CARD_W - 2 * PAD
    for ri, row in enumerate(rows):
        for ci, card in enumerate(row):
            r = roles[card["role"]]
            x = M + ci * (CARD_W + GAP)
            cv.open(f"s-{r['slot']}")
            cid = cv.rect(x, y, CARD_W, row_h[ri], "card", rx=12, kind="container", info=r["name"])
            clip = f"clip{ri}{ci}"
            cv.raw(f'<clipPath id="{clip}"><rect x="{x:.1f}" y="{y:.1f}" width="{CARD_W}" height="{row_h[ri]:.1f}" rx="12"/></clipPath>'
                   f'<rect x="{x:.1f}" y="{y:.1f}" width="7" height="{row_h[ri]:.1f}" class="dot" clip-path="url(#{clip})"/>')
            did = cv.rect(x + PAD, y + PAD, 44, 44, "lanehead", rx=22, parent=cid, info="icon disc")
            cv.icon(r["icon"], x + PAD + 10, y + PAD + 10, 24, "ic-tx", did)
            name = T.wrap(r["name"], inner - 56, 20, 600)
            nh = len(name) * 20 * LH
            row = max(44, nh)
            cv.text(name, x + PAD + 56, y + PAD + (row - nh) / 2, 20, 600, "tx", parent=cid)
            cy = y + PAD + row + 14
            pur = T.wrap(card["purpose"], inner, 15)
            _, ph = cv.text(pur, x + PAD, cy, 15, 400, "mu", parent=cid)
            cy += ph + 14
            cv.raw(f'<line x1="{x + PAD}" y1="{cy:.1f}" x2="{x + CARD_W - PAD}" y2="{cy:.1f}" class="grid"/>')
            cy += 15
            for b in card["bullets"]:
                bl = T.wrap(b, inner - 26, 15)
                cv.icon("check", x + PAD, cy + 1, 18, "ic-rl", cid)
                _, bh = cv.text(bl, x + PAD + 26, cy, 15, 400, "tx", parent=cid)
                cy += bh + 10
            cv.close()
        y += row_h[ri] + GAP
    return cv, width, height


def describe(spec):
    roles = spec["roles"]
    return " ".join(f"{roles[c['role']]['name']}: {c['purpose']} " + " ".join(f"- {b}." for b in c["bullets"]) for c in spec["cards"])
