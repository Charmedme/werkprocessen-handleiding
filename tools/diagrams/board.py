"""Board: columns with a WIP counter, the hand-over line, and example cards.

Spec keys: columns [{name, wip (number or null), stop (optional number), cards [{title,
fields [{icon, text, strong}]}]}], handover {after: column index, title, text}, note (one
line under the board). "stop" is for a column with no limit that still has a refinement
stop (Ready): the counter then says "n · verfijnstop m" instead of "n · geen limiet".
A card shows at most 5 fields. The WIP counter says "n van max m"; over the limit it
adds a stop icon and the words "te vol".

Parts mode (when the spec has "parts"): each part is one row with a labelled bracket
above it, for example the shared backlog part and the development part of one process.
  parts     [{label, from, to}]: column indexes, inclusive; together they cover all columns
  numbered  true: the column names get the numbers 1 to n (the reading order)
  legend    [{icon, text}]: the meaning of each icon on the cards, shown under the board
  continues text: an arrow after the last column of the last row, with this text
  outside   one line under the board: the states that are not a column
"""
from . import parts as P
from . import text as T
from .canvas import Canvas, LH

M = P.MARGIN
CW = 178
GAP = 14
HGAP = 48
CPAD = 10
FS = 14


def _card_h(card, w):
    if len(card.get("fields", [])) > 5:
        raise ValueError("a card shows at most 5 fields")
    h = 12 + len(T.wrap(card["title"], w - 24, 15, 600)) * 15 * LH + 6
    for f in card.get("fields", []):
        h += max(18, len(T.wrap(f["text"], w - 24 - 24, FS, 600 if f.get("strong") else 400)) * FS * LH) + 4
    return h + 10


def _head_h(col, w):
    return 10 + len(T.wrap(col["name"], w - 2 * CPAD, 16, 600)) * 16 * LH + 8 + 26 + 16


def render(spec):
    if spec.get("parts"):
        return _render_parts(spec)
    cols = spec["columns"]
    ho = spec.get("handover")
    per = spec.get("per_row", len(cols))
    rows = [list(range(i, min(i + per, len(cols)))) for i in range(0, len(cols), per)]
    cv = Canvas()
    cw_in = CW - 2 * CPAD
    head = max(_head_h(c, CW) for c in cols)
    name_h = max(len(T.wrap(c["name"], CW - 2 * CPAD, 16, 600)) * 16 * LH for c in cols)
    xs = {}
    width = 0
    for row in rows:
        x = M
        for i in row:
            xs[i] = x
            x += CW + (HGAP if ho and i == ho["after"] and i != row[-1] else GAP)
        width = max(width, x - GAP + M)
    ho_w = 2 * CW + HGAP - 20
    ho_lines = T.wrap(ho["text"], ho_w - 24, 14) if ho else []
    ho_h = (30 + len(ho_lines) * 14 * LH + 26) if ho else 0
    note_lines = T.wrap(spec.get("note", ""), width - 2 * M, 14) if spec.get("note") else []
    top0 = P.heading_height(spec, width) + M
    P.heading(cv, spec, width)
    y0 = top0
    row_geo = []
    for row in rows:
        has_ho = ho and ho["after"] in row and ho["after"] != row[-1]
        top = y0 + (ho_h if has_ho else 0)
        body = max(sum(_card_h(cd, cw_in) + 10 for cd in cols[i].get("cards", [])) for i in row) + 10
        row_geo.append((row, top, body, has_ho))
        y0 = top + head + body + 28
    height = y0 - 28 + (16 + len(note_lines) * 14 * LH if note_lines else 0) + M
    for row, top, body, has_ho in row_geo:
        for i in row:
            c = cols[i]
            x = xs[i]
            col_id = cv.rect(x, top, CW, head + body, "surf", rx=10, kind="container", info=f"column {c['name']}")
            lines = T.wrap(c["name"], CW - 2 * CPAD, 16, 600)
            cv.text(lines, x + CPAD, top + 10, 16, 600, "tx", parent=col_id)
            y = top + 10 + name_h + 8
            n = len(c.get("cards", []))
            words, over = _wip_words(c)
            ic = "octagon-x" if over else "gauge"
            pw = 18 + 6 + T.width(words, 14, 600) + 16
            cls = "badge" if over else "card"
            pid = cv.rect(x + CPAD, y, pw, 26, cls, rx=13, kind="shape", parent=col_id, info=f"wip {c['name']}")
            cv.icon(ic, x + CPAD + 8, y + 4, 18, "ic-oi" if over else "ic-mu", pid)
            cv.text([words], x + CPAD + 8 + 18 + 6, y + (26 - 14 * LH) / 2, 14, 600, "oi" if over else "tx", parent=pid)
            y = top + head
            cv.raw(f'<line x1="{x + CPAD}" y1="{y - 6:.1f}" x2="{x + CW - CPAD}" y2="{y - 6:.1f}" class="grid"/>')
            for cd in c.get("cards", []):
                ch = _card_h(cd, cw_in)
                cid = cv.rect(x + CPAD, y, cw_in, ch, "card", rx=8, kind="shape", parent=col_id, info=cd["title"])
                tl = T.wrap(cd["title"], cw_in - 24, 15, 600)
                _, th = cv.text(tl, x + CPAD + 12, y + 12, 15, 600, "tx", parent=cid)
                fy = y + 12 + th + 6
                for f in cd.get("fields", []):
                    wt = 600 if f.get("strong") else 400
                    fl = T.wrap(f["text"], cw_in - 24 - 24, FS, wt)
                    fh = max(18, len(fl) * FS * LH)
                    cv.icon(f["icon"], x + CPAD + 12, fy + 1, 16, "ic-tx" if f.get("strong") else "ic-mu", cid)
                    cv.text(fl, x + CPAD + 12 + 24, fy + (fh - len(fl) * FS * LH) / 2, FS, wt,
                            "tx" if f.get("strong") else "mu", parent=cid)
                    fy += fh + 4
                y += ch + 10
        if has_ho:
            a = ho["after"]
            lx = xs[a] + CW + HGAP / 2
            ytop = top - ho_h + 2
            cv.raw(f'<line x1="{lx}" y1="{top - 8:.1f}" x2="{lx}" y2="{top + head + body:.1f}" class="handover"/>')
            tw = 18 + 6 + T.width(ho["title"], 15, 600) + 16
            bx = min(max(lx - tw / 2, M), width - M - tw)
            bid = cv.rect(bx, ytop, tw, 28, "badge", rx=14, kind="shape", info="handover badge")
            cv.icon("arrow-right-left", bx + 8, ytop + 5, 18, "ic-oi", bid)
            cv.text([ho["title"]], bx + 8 + 24, ytop + (28 - 15 * LH) / 2, 15, 600, "oi", parent=bid)
            tx = min(max(lx, M + ho_w / 2), width - M - ho_w / 2)
            cv.text(ho_lines, tx, ytop + 34, 14, 400, "tx", "middle")
    if note_lines:
        yb = row_geo[-1][1] + head + row_geo[-1][2]
        cv.icon("flag", M, yb + 16, 16, "ic-mu")
        cv.text(note_lines, M + 24, yb + 16 - 1, 14, 400, "mu")
    return cv, width, height


def describe(spec):
    out = []
    for p in spec.get("parts", []):
        names = [spec["columns"][i]["name"] for i in range(p["from"], p["to"] + 1)]
        out.append(f"{p['label']}: " + ", ".join(names) + ".")
    for i, c in enumerate(spec["columns"]):
        wip = c.get("wip")
        cards = "; ".join(cd["title"] + " (" + ", ".join(f["text"] for f in cd.get("fields", [])) + ")" for cd in c.get("cards", []))
        out.append(f"Kolom {c['name']}" + (f", maximaal {wip}" if wip is not None else (f", geen kolomlimiet, verfijnstop {c['stop']}" if c.get("stop") is not None else ", geen limiet")) + (f": {cards}." if cards else ": leeg."))
        if spec.get("handover") and spec["handover"]["after"] == i:
            out.append(f"{spec['handover']['title']}: {spec['handover']['text']}.")
    for it in spec.get("legend", []):
        out.append(f"Teken {it['icon']}: {it['text']}.")
    for key in ("continues", "outside", "note"):
        if spec.get(key):
            out.append(spec[key])
    return " ".join(out)


# Parts mode ---------------------------------------------------------------------------

def _wip_words(c):
    n = len(c.get("cards", []))
    wip = c.get("wip")
    if wip is None:
        if c.get("stop") is not None:
            return f"{n} · verfijnstop {c['stop']}", False
        return f"{n} · geen limiet", False
    over = n > wip
    return f"{n} van max {wip}" + (" · te vol" if over else ""), over


def _name(spec, i):
    c = spec["columns"][i]
    return f"{i + 1}. {c['name']}" if spec.get("numbered") else c["name"]


def _flow_items(cv, items, x0, y0, width, draw=True):
    """Icon and text pairs from left to right; wraps to a new row. Returns the height."""
    x, y, rowh = x0, y0, 22
    for it in items:
        w = 18 + 6 + T.width(it["text"], 14) + 24
        if x > x0 and x + w - 24 > x0 + width:
            x, y = x0, y + rowh + 6
        if draw:
            cv.icon(it["icon"], x, y + 2, 18, "ic-mu")
            cv.text([it["text"]], x + 24, y + (rowh - 14 * LH) / 2, 14, 400, "tx")
        x += w
    return y - y0 + rowh


def _render_parts(spec):
    cols = spec["columns"]
    parts = spec["parts"]
    ho = spec.get("handover")
    cv = Canvas()
    names = [_name(spec, i) for i in range(len(cols))]
    name_h = max(len(T.wrap(n, CW - 2 * CPAD, 16, 600)) * 16 * LH for n in names)
    head = 10 + name_h + 8 + 26 + 16
    cw_in = CW - 2 * CPAD
    cont = spec.get("continues")
    cont_lines = T.wrap(cont, 200, 14, 600) if cont else []
    cont_w = (8 + 40 + 8 + T.block_width(cont_lines, 14, 600)) if cont else 0
    row_w = []
    for p in parts:
        idx = list(range(p["from"], p["to"] + 1))
        w = len(idx) * CW + (len(idx) - 1) * GAP
        if ho and ho["after"] in idx and ho["after"] != idx[-1]:
            w += HGAP - GAP
        row_w.append(w)
    width = max(row_w) + 2 * M + (cont_w if cont else 0)
    width = max(width, 2 * M + 520)
    top = P.heading_height(spec, width) + M
    P.heading(cv, spec, width)
    ho_w = 2 * CW + HGAP - 20
    ho_lines = T.wrap(ho["text"], ho_w - 24, 14) if ho else []
    ho_h = (30 + len(ho_lines) * 14 * LH + 14) if ho else 0
    y = top
    last_row = None
    for ri, p in enumerate(parts):
        idx = list(range(p["from"], p["to"] + 1))
        xs, x = {}, M
        for i in idx:
            xs[i] = x
            x += CW + (HGAP if ho and i == ho["after"] and i != idx[-1] else GAP)
        x_end = x - GAP
        # bracket with the label of the part
        lab = T.wrap(p["label"], x_end - M, 15, 600)
        _, lh = cv.text(lab, M, y, 15, 600, "tx")
        by = y + lh + 6
        cv.raw(f'<path d="M{M} {by + 8:.1f} L{M} {by:.1f} L{x_end} {by:.1f} L{x_end} {by + 8:.1f}" '
               f'fill="none" stroke="currentColor" class="conn" />')
        y = by + 18
        has_ho = ho and ho["after"] in idx and ho["after"] != idx[-1]
        ctop = y + (ho_h if has_ho else 0)
        body = max(sum(_card_h(cd, cw_in) + 10 for cd in cols[i].get("cards", [])) for i in idx) + 10
        for i in idx:
            c = cols[i]
            cx = xs[i]
            col_id = cv.rect(cx, ctop, CW, head + body, "surf", rx=10, kind="container", info=f"column {c['name']}")
            lines = T.wrap(names[i], CW - 2 * CPAD, 16, 600)
            cv.text(lines, cx + CPAD, ctop + 10, 16, 600, "tx", parent=col_id)
            yy = ctop + 10 + name_h + 8
            words, over = _wip_words(c)
            ic = "octagon-x" if over else "gauge"
            pw = 18 + 6 + T.width(words, 14, 600) + 16
            pid = cv.rect(cx + CPAD, yy, pw, 26, "badge" if over else "card", rx=13, kind="shape", parent=col_id,
                          info=f"wip {c['name']}")
            cv.icon(ic, cx + CPAD + 8, yy + 4, 18, "ic-oi" if over else "ic-mu", pid)
            cv.text([words], cx + CPAD + 8 + 18 + 6, yy + (26 - 14 * LH) / 2, 14, 600, "oi" if over else "tx", parent=pid)
            yy = ctop + head
            cv.raw(f'<line x1="{cx + CPAD}" y1="{yy - 6:.1f}" x2="{cx + CW - CPAD}" y2="{yy - 6:.1f}" class="grid"/>')
            for cd in c.get("cards", []):
                ch = _card_h(cd, cw_in)
                cid = cv.rect(cx + CPAD, yy, cw_in, ch, "card", rx=8, kind="shape", parent=col_id, info=cd["title"])
                tl = T.wrap(cd["title"], cw_in - 24, 15, 600)
                _, th = cv.text(tl, cx + CPAD + 12, yy + 12, 15, 600, "tx", parent=cid)
                fy = yy + 12 + th + 6
                for f in cd.get("fields", []):
                    wt = 600 if f.get("strong") else 400
                    fl = T.wrap(f["text"], cw_in - 24 - 24, FS, wt)
                    fh = max(18, len(fl) * FS * LH)
                    cv.icon(f["icon"], cx + CPAD + 12, fy + 1, 16, "ic-tx" if f.get("strong") else "ic-mu", cid)
                    cv.text(fl, cx + CPAD + 12 + 24, fy + (fh - len(fl) * FS * LH) / 2, FS, wt,
                            "tx" if f.get("strong") else "mu", parent=cid)
                    fy += fh + 4
                yy += ch + 10
        if has_ho:
            a = ho["after"]
            lx = xs[a] + CW + HGAP / 2
            ytop = y
            cv.raw(f'<line x1="{lx}" y1="{ctop - 8:.1f}" x2="{lx}" y2="{ctop + head + body:.1f}" class="handover"/>')
            tw = 18 + 6 + T.width(ho["title"], 15, 600) + 16
            bx = min(max(lx - tw / 2, M), width - M - tw)
            bid = cv.rect(bx, ytop, tw, 28, "badge", rx=14, kind="shape", info="handover badge")
            cv.icon("arrow-right-left", bx + 8, ytop + 5, 18, "ic-oi", bid)
            cv.text([ho["title"]], bx + 8 + 24, ytop + (28 - 15 * LH) / 2, 15, 600, "oi", parent=bid)
            tx = min(max(lx, M + ho_w / 2), width - M - ho_w / 2)
            cv.text(ho_lines, tx, ytop + 34, 14, 400, "tx", "middle")
        if cont and ri == len(parts) - 1:
            ax = x_end + 8
            ay = ctop + head / 2
            cv.conn([(ax, ay), (ax + 40, ay)])
            cv.text(cont_lines, ax + 48, ay - len(cont_lines) * 14 * LH / 2, 14, 600, "tx")
        y = ctop + head + body + 28
        last_row = (ctop, head, body)
    y -= 12
    inner = width - 2 * M
    if spec.get("legend"):
        _, lh = cv.text(["Legenda van de kaarten"], M, y, 15, 600, "tx")
        y += lh + 6
        y += _flow_items(cv, spec["legend"], M, y, inner) + 12
    for key, icon in (("outside", "ban"), ("note", "file-text")):
        if spec.get(key):
            lines = T.wrap(spec[key], inner - 24, 14)
            cv.icon(icon, M, y + 1, 16, "ic-mu")
            _, h = cv.text(lines, M + 24, y, 14, 400, "tx" if key == "outside" else "mu")
            y += h + 8
    height = y + M - 8
    return cv, width, height
