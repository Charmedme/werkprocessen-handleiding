"""Swimlane: at most 4 lanes (one role each) and 12 steps.

Spec keys: roles, lanes [role keys, top to bottom], steps [{id, lane, kind, label, col,
arrow}], returns [{from, to, label}]. A step without col goes to the next column, or to the
same column as the step before when it is in another lane and the cells between are free
(a straight down or up arrow).
"""
from . import nodes as N
from . import parts as P
from . import text as T
from .canvas import Canvas, LH

M = P.MARGIN
HEADW = 150
GAPX = 44
LANE_PAD = 22


def _cols(spec):
    lanes = spec["lanes"]
    cols, used = {}, set()
    prev = None
    for s in spec["steps"]:
        li = lanes.index(s["lane"])
        if "col" in s:
            c = s["col"]
        elif prev is None:
            c = 0
        else:
            pc, pl = prev
            lo, hi = sorted((pl, li))
            free = all((pc, l) not in used for l in range(lo, hi + 1) if l != pl)
            c = pc if (li != pl and free) else pc + 1
        cols[s["id"]] = (c, li)
        used.add((c, li))
        prev = (c, li)
    return cols


def render(spec):
    roles, lanes, steps = spec["roles"], spec["lanes"], spec["steps"]
    if len(lanes) > 4 or len(steps) > 12:
        raise ValueError("a swimlane holds at most 4 lanes and 12 steps")
    cv = Canvas()
    pos = _cols(spec)
    ncol = max(c for c, _ in pos.values()) + 1
    W = max([180] + [N.min_w(s, roles, show_role=False) for s in steps])
    num = {}
    for s in steps:
        if s.get("kind", "step") in ("step", "gate"):
            num[s["id"]] = len(num) + 1
    hs = {s["id"]: N.height(s, W, roles, show_role=False) for s in steps}
    H = max(hs.values())
    head_lines = {l: T.wrap(roles[l]["name"], HEADW - 28 - 28, 15, 600) for l in lanes}
    laneH = max([H + 2 * LANE_PAD] + [28 + len(v) * 15 * LH + 28 for v in head_lines.values()])
    rets = spec.get("returns", [])
    kinds = [k for k in ("step", "gate") if any(s.get("kind", "step") == k for s in steps)]
    if rets:
        kinds.append("back")
    width = M * 2 + HEADW + ncol * W + (ncol + 1) * GAPX
    width = max(width, M * 2 + P.legend_width(kinds))
    top = P.heading_height(spec, width) + M
    ret_h = (16 + 40 * len(rets)) if rets else 0
    height = top + laneH * len(lanes) + ret_h + 24 + 28 + M
    P.heading(cv, spec, width)
    x0 = M + HEADW
    lane_w = width - M - x0
    for i, l in enumerate(lanes):
        r = roles[l]
        y = top + i * laneH
        cv.open(f"s-{r['slot']}")
        cv.rect(x0, y, lane_w, laneH, "lane", kind="container", info=f"lane {r['name']}")
        hid = cv.rect(M, y, HEADW, laneH, "lanehead", kind="container", info=f"head {r['name']}")
        lines = head_lines[l]
        th = len(lines) * 15 * LH
        block = 24 + 6 + th
        by = y + (laneH - block) / 2
        cv.icon(r["icon"], M + 14, by, 24, "ic-tx", hid)
        cv.text(lines, M + 14, by + 30, 15, 600, "tx", parent=hid)
        cv.close()
    ids = {}
    for s in steps:
        c, li = pos[s["id"]]
        x = x0 + GAPX + c * (W + GAPX)
        cy = top + li * laneH + laneH / 2
        h = H if s.get("kind", "step") in ("step", "gate") else hs[s["id"]]
        sid = N.draw(cv, s, x, cy - h / 2, W, h, roles, num.get(s["id"]), show_role=False)
        ids[s["id"]] = dict(id=sid, x=x, y=cy - h / 2, w=W, h=h, cx=x + W / 2, cy=cy, li=li, c=c)
    for a_s, b_s in zip(steps, steps[1:]):
        a, b = ids[a_s["id"]], ids[b_s["id"]]
        lab = a_s.get("arrow")
        if a["c"] == b["c"]:
            y1, y2 = (a["y"] + a["h"], b["y"]) if b["li"] > a["li"] else (a["y"], b["y"] + b["h"])
            cid = cv.conn([(a["cx"], y1), (a["cx"], y2)], ends=(a["id"], b["id"]))
            if lab:
                tid, _ = cv.text([lab], a["cx"] + 10, (y1 + y2) / 2 - 9, 14, 600, "tx", kind="label")
                cv.boxes[tid].parent = cid
        elif a["li"] == b["li"]:
            cid = cv.conn([(a["x"] + W, a["cy"]), (b["x"], b["cy"])], ends=(a["id"], b["id"]))
            if lab:
                tid, _ = cv.text([lab], (a["x"] + W + b["x"]) / 2, a["cy"] - 8 - 14 * LH, 14, 600, "tx", "middle", kind="label")
                cv.boxes[tid].parent = cid
        else:
            xg = b["x"] - GAPX / 2
            cid = cv.conn([(a["x"] + W, a["cy"]), (xg, a["cy"]), (xg, b["cy"]), (b["x"], b["cy"])], ends=(a["id"], b["id"]))
            if lab:
                tid, _ = cv.text([lab], xg + 8, (a["cy"] + b["cy"]) / 2 - 9, 14, 600, "tx", kind="label")
                cv.boxes[tid].parent = cid
    base = top + laneH * len(lanes)
    for k, r in enumerate(rets):
        a, b = ids[r["from"]], ids[r["to"]]
        pts = _route_back(a, b, ids, W, top, laneH, base + 20 + 40 * k)
        cid = cv.conn(pts, back=True, ends=(a["id"], b["id"]))
        if r.get("label"):
            seg = max(zip(pts, pts[1:]), key=lambda s: abs(s[0][0] - s[1][0]) + abs(s[0][1] - s[1][1]))
            (x1, y1), (x2, y2) = seg
            cv.line_label(r["label"], (x1 + x2) / 2, (y1 + y2) / 2, cid)
    bottom = max(b.y + b.h for b in cv.boxes.values())
    bottom = max([bottom] + [max(s[2], s[4]) for s in cv.segs])
    height = bottom + 32 + 28 + M
    P.legend(cv, kinds, M, height - M - 28)
    return cv, width, height


def _free(pts, ids, skip):
    from .canvas import Box
    from .check import _seg_hits
    for n in ids.values():
        if n["id"] in skip:
            continue
        b = Box("n", "shape", n["x"] - 6, n["y"] - 6, n["w"] + 12, n["h"] + 12)
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if _seg_hits(x1, y1, x2, y2, b, shrink=0):
                return False
    return True


def _route_back(a, b, ids, W, top, laneH, ych):
    """Shortest clean path for a return arrow: an L shape if it crosses no node, else a channel."""
    skip = {a["id"], b["id"]}
    off = 14
    cands = []
    if a["li"] != b["li"]:
        side_x = a["x"] if b["cx"] < a["cx"] else a["x"] + W
        edge_b = b["y"] + b["h"] if a["li"] > b["li"] else b["y"]
        cands.append([(side_x, a["cy"]), (b["cx"] + off, a["cy"]), (b["cx"] + off, edge_b)])
        edge_a = a["y"] if a["li"] > b["li"] else a["y"] + a["h"]
        side_b = b["x"] + W if b["cx"] < a["cx"] else b["x"]
        cands.append([(a["cx"] - off, edge_a), (a["cx"] - off, b["cy"]), (side_b, b["cy"])])
    for c in cands:
        if _free(c, ids, skip):
            return c
    la = top + (a["li"] + 1) * laneH - 9
    lb = top + (b["li"] + 1) * laneH - 9
    xa = a["x"] + W + GAPX / 2 + 10
    xb = b["x"] - GAPX / 2 - 10
    return [(a["cx"] + 12, a["y"] + a["h"]), (a["cx"] + 12, la), (xa, la), (xa, ych), (xb, ych), (xb, lb),
            (b["cx"] - 12, lb), (b["cx"] - 12, b["y"] + b["h"])]


def describe(spec):
    roles = spec["roles"]
    out = ["Rollen: " + ", ".join(roles[l]["name"] for l in spec["lanes"]) + "."]
    for i, s in enumerate(spec["steps"], 1):
        who = roles[s["lane"]]["name"]
        pre = "beslist" if s.get("kind") == "gate" else "doet"
        out.append(f"{i}. {who} {pre}: {s['label']}.")
    for r in spec.get("returns", []):
        out.append(f"Terug: {r.get('label', '')}.")
    return " ".join(out)
