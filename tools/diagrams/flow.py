"""Step flow: at most 12 nodes, left to right (up to 6 nodes) or top down.

Spec keys: roles {key: {name, icon, slot}}, steps [{id, kind, label, role, arrow}],
returns [{from, to, label}] (at most 2, dashed), direction auto | lr | tb.
"arrow" on a step is the label (0-2 words) of the arrow that leaves the step.
"""
from . import nodes as N
from . import parts as P
from . import text as T
from .canvas import Canvas

M = P.MARGIN


def _measure(spec):
    roles, steps = spec["roles"], spec["steps"]
    n = len(steps)
    if n > 12:
        raise ValueError("a flow holds at most 12 steps")
    if len(spec.get("returns", [])) > 2:
        raise ValueError("a flow holds at most 2 return arrows")
    d = spec.get("direction", "auto")
    if d == "auto":
        d = "lr" if n <= 6 else "tb"
    return roles, steps, d


def render(spec):
    roles, steps, d = _measure(spec)
    return _lr(spec, roles, steps) if d == "lr" else _tb(spec, roles, steps)


def _numbers(steps):
    out, i = {}, 0
    for s in steps:
        if s.get("kind", "step") in ("step", "gate"):
            i += 1
            out[s["id"]] = i
    return out


def _kinds(spec):
    ks = {s.get("kind", "step") for s in spec["steps"]}
    out = [k for k in ("step", "gate") if k in ks]
    if any(s.get("optional") for s in spec["steps"]):
        out.append("opt")
    if spec.get("returns"):
        out.append("back")
    return out


def _lr(spec, roles, steps):
    cv = Canvas()
    num = _numbers(steps)
    W = max([196] + [N.min_w(s, roles) for s in steps])
    gaps = [max(56, T.width(s.get("arrow", ""), 14, 600) + 28) for s in steps[:-1]]
    hs = [N.height(s, W, roles) for s in steps]
    H = max(h for s, h in zip(steps, hs) if s.get("kind", "step") in ("step", "gate"))
    width = M * 2 + W * len(steps) + sum(gaps)
    rets = spec.get("returns", [])
    kinds = _kinds(spec)
    width = max(width, M * 2 + P.legend_width(kinds))
    top = P.heading_height(spec, width) + M
    lbl_room = 24 if any(s.get("arrow") for s in steps) else 0
    top += lbl_room
    ret_h = (24 + 40 * len(rets)) if rets else 0
    height = top + H + ret_h + 28 + 28 + M
    y = P.heading(cv, spec, width)
    xs, x = [], M
    for i, s in enumerate(steps):
        xs.append(x)
        x += W + (gaps[i] if i < len(gaps) else 0)
    cy = top + H / 2
    ids = {}
    for i, s in enumerate(steps):
        k = s.get("kind", "step")
        h = H if k in ("step", "gate") else hs[i]
        ids[s["id"]] = (N.draw(cv, s, xs[i], cy - h / 2, W, h, roles, num.get(s["id"])), xs[i], cy - h / 2, h)
    for i, s in enumerate(steps[:-1]):
        a, b = ids[s["id"]], ids[steps[i + 1]["id"]]
        c = cv.conn([(xs[i] + W, cy), (xs[i + 1], cy)], ends=(a[0], b[0]))
        if s.get("arrow"):
            mx = xs[i] + W + gaps[i] / 2
            tid, _ = cv.text([s["arrow"]], mx, cy - 8 - 14 * 1.3, 14, 600, "tx", "middle", kind="label")
            cv.boxes[tid].parent = c
    for k, r in enumerate(rets):
        a, b = ids[r["from"]], ids[r["to"]]
        ya = a[2] + a[3]
        yb = b[2] + b[3]
        sx, tx = a[1] + W / 2 + 14, b[1] + W / 2 - 14
        ych = top + H + 28 + 40 * k
        c = cv.conn([(sx, ya), (sx, ych), (tx, ych), (tx, yb)], back=True, ends=(a[0], b[0]))
        if r.get("label"):
            cv.line_label(r["label"], (sx + tx) / 2, ych, c)
    P.legend(cv, kinds, M, height - M - 28)
    return cv, width, height


def _tb(spec, roles, steps):
    cv = Canvas()
    num = _numbers(steps)
    W = max([spec.get("node_w", 400)] + [N.min_w(s, roles) for s in steps])
    hs = [N.height(s, W, roles) for s in steps]
    gaps = [52 if s.get("arrow") else 44 for s in steps[:-1]]
    rets = spec.get("returns", [])
    ret_lw = max([0] + [T.width(r.get("label", ""), 14, 600) + 10 for r in rets])
    chan = (40 * len(rets) + ret_lw / 2 + 16) if rets else 0
    arrow_lw = max([0] + [T.width(s.get("arrow", ""), 14, 600) + 14 for s in steps])
    kinds = _kinds(spec)
    width = max(M * 2 + W + max(chan, 0), M * 2 + W / 2 + arrow_lw + W / 2, M * 2 + P.legend_col_width(kinds))
    top = P.heading_height(spec, width) + M
    leg_h = P.legend_stack_height(kinds)
    height = top + sum(hs) + sum(gaps) + 28 + leg_h + M
    P.heading(cv, spec, width)
    x = M
    ys, y = [], top
    for i, h in enumerate(hs):
        ys.append(y)
        y += h + (gaps[i] if i < len(gaps) else 0)
    ids = {}
    for i, s in enumerate(steps):
        ids[s["id"]] = (N.draw(cv, s, x, ys[i], W, hs[i], roles, num.get(s["id"])), ys[i], hs[i])
    cx = x + W / 2
    for i, s in enumerate(steps[:-1]):
        a, b = ids[s["id"]], ids[steps[i + 1]["id"]]
        c = cv.conn([(cx, ys[i] + hs[i]), (cx, ys[i + 1])], ends=(a[0], b[0]))
        if s.get("arrow"):
            mid = ys[i] + hs[i] + gaps[i] / 2
            tid, _ = cv.text([s["arrow"]], cx + 10, mid - 14 * 1.3 / 2, 14, 600, "tx", kind="label")
            cv.boxes[tid].parent = c
    for k, r in enumerate(rets):
        a, b = ids[r["from"]], ids[r["to"]]
        ya, yb = a[1] + a[2] / 2, b[1] + b[2] / 2
        chx = x + W + 28 + 40 * k
        c = cv.conn([(x + W, ya), (chx, ya), (chx, yb), (x + W, yb)], back=True, ends=(a[0], b[0]))
        if r.get("label"):
            # Put the label in a gap between two nodes, so that it never touches a shape.
            lo, hi = sorted((ya, yb))
            gapc = [ys[i] + hs[i] + gaps[i] / 2 for i in range(len(gaps)) if lo < ys[i] + hs[i] + gaps[i] / 2 < hi]
            mid = (ya + yb) / 2
            ly = min(gapc, key=lambda g: abs(g - mid)) if gapc else mid
            cv.line_label(r["label"], chx, ly, c)
    P.legend_stack(cv, kinds, M, height - M - leg_h)
    return cv, width, height


def describe(spec):
    roles = spec["roles"]
    parts = []
    for i, s in enumerate(spec["steps"], 1):
        k = s.get("kind", "step")
        who = roles.get(s.get("role"), {}).get("name", "")
        if k == "gate":
            parts.append(f"{i}. Beslissing van {who}: {s['label']}.")
        elif k in ("start", "end"):
            parts.append(f"{i}. {'Start' if k == 'start' else 'Einde'}: {s['label']}.")
        else:
            parts.append(f"{i}. {who}: {s['label']}.")
    for r in spec.get("returns", []):
        parts.append(f"Terug: {r.get('label', '')} (van '{_lab(spec, r['from'])}' naar '{_lab(spec, r['to'])}').")
    return " ".join(parts)


def _lab(spec, sid):
    return next(s["label"] for s in spec["steps"] if s["id"] == sid)
