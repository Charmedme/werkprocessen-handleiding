"""Timeline of a period: the events of a cadence on a day grid, with who attends.

Spec keys: roles, days [labels], weeks [{label, from, to}] (day index range), events
[{name, length, icon, role (organiser, sets the colour), days [indices] or "on_demand",
who [role keys], note}]. A day with an event gets a mark; on demand is a dashed band.
"""
from . import parts as P
from . import text as T
from .canvas import Canvas, LH

M = P.MARGIN
LABW = 250
DAYW = 62
WHOW = 300
ROWPAD = 14


def _row_h(ev, roles):
    nl = len(T.wrap(ev["name"], LABW - 40, 16, 600)) * 16 * LH + 2 + len(T.wrap(ev.get("length", ""), LABW - 40, 14)) * 14 * LH
    who = _who_lines(ev, roles)
    wh = len(who) * 24
    return max(nl, wh, 32) + 2 * ROWPAD


def _who_lines(ev, roles):
    """Pack the attendees (icon + name) in lines that fit WHOW."""
    lines, cur, cw = [], [], 0
    for k in ev["who"]:
        w = 20 + 6 + T.width(roles[k]["name"], 14) + 14
        if cur and cw + w > WHOW - 16:
            lines.append(cur)
            cur, cw = [], 0
        cur.append(k)
        cw += w
    if cur:
        lines.append(cur)
    return lines


def render(spec):
    roles, days, events = spec["roles"], spec["days"], spec["events"]
    cv = Canvas()
    gridw = len(days) * DAYW
    width = M * 2 + LABW + gridw + 16 + WHOW
    top = P.heading_height(spec, width) + M
    head = 28 + 26
    rows = [_row_h(e, roles) for e in events]
    height = top + head + sum(rows) + M
    P.heading(cv, spec, width)
    gx = M + LABW
    for wk in spec.get("weeks", []):
        x1, x2 = gx + wk["from"] * DAYW, gx + (wk["to"] + 1) * DAYW
        cv.raw(f'<rect x="{x1 + 2}" y="{top}" width="{x2 - x1 - 4}" height="24" rx="6" class="surf-plain"/>')
        cv.text([wk["label"]], (x1 + x2) / 2, top + (24 - 14 * LH) / 2, 14, 600, "tx", "middle")
    cv.text(["Wie is erbij"], gx + gridw + 16, top + 28 + (26 - 14 * LH) / 2, 14, 600, "mu")
    for i, d in enumerate(days):
        cv.text([d], gx + i * DAYW + DAYW / 2, top + 28 + (26 - 14 * LH) / 2, 14, 600, "mu", "middle")
    y = top + head
    for i in range(len(days) + 1):
        x = gx + i * DAYW
        cls = "grid"
        cv.raw(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + sum(rows):.1f}" class="{cls}"/>')
    for ev, rh in zip(events, rows):
        r = roles[ev["role"]]
        cv.raw(f'<line x1="{M}" y1="{y:.1f}" x2="{width - M}" y2="{y:.1f}" class="grid"/>')
        cv.open(f"s-{r['slot']}")
        cv.icon(ev.get("icon", r["icon"]), M, y + ROWPAD, 24, "ic-tx")
        nl = T.wrap(ev["name"], LABW - 40, 16, 600)
        _, nh = cv.text(nl, M + 34, y + ROWPAD, 16, 600, "tx")
        if ev.get("length"):
            cv.text(T.wrap(ev["length"], LABW - 40, 14), M + 34, y + ROWPAD + nh + 2, 14, 400, "mu")
        my = y + rh / 2
        if ev["days"] == "on_demand":
            bid = cv.rect(gx + 6, my - 15, gridw - 12, 30, "mark-open", rx=15, info="on demand")
            cv.text([ev.get("note", "Wanneer nodig")], gx + gridw / 2, my - 14 * LH / 2, 14, 600, "tx", "middle", parent=bid)
        else:
            for d in ev["days"]:
                cv.rect(gx + d * DAYW + 10, my - 10, DAYW - 20, 20, "mark", rx=10, info=f"{ev['name']} {days[d]}")
        wy = y + (rh - len(_who_lines(ev, roles)) * 24) / 2
        for line in _who_lines(ev, roles):
            wx = gx + gridw + 16
            for k in line:
                rr = roles[k]
                cv.open(f"s-{rr['slot']}")
                cv.icon(rr["icon"], wx, wy + 2, 20, "ic-tx")
                cv.text([rr["name"]], wx + 26, wy + (24 - 14 * LH) / 2, 14, 400, "tx")
                cv.close()
                wx += 20 + 6 + T.width(rr["name"], 14) + 14
            wy += 24
        cv.close()
        y += rh
    cv.raw(f'<line x1="{M}" y1="{y:.1f}" x2="{width - M}" y2="{y:.1f}" class="grid"/>')
    return cv, width, height


def describe(spec):
    roles, days = spec["roles"], spec["days"]
    out = []
    for e in spec["events"]:
        when = e.get("note", "wanneer nodig") if e["days"] == "on_demand" else ", ".join(days[d] for d in e["days"])
        out.append(f"{e['name']} ({e.get('length', '')}): {when}; wie: " + ", ".join(roles[k]["name"] for k in e["who"]) + ".")
    return " ".join(out)
