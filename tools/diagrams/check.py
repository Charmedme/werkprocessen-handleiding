"""Overlap check on the records of a Canvas. Returns a list of problems (empty = clean)."""

TOL = 0.5
CONTENT = {"shape", "text", "icon", "label", "tag"}


def _inter(a, b, tol=TOL):
    return (a.x + tol < b.x + b.w and b.x + tol < a.x + a.w and a.y + tol < b.y + b.h and b.y + tol < a.y + a.h)


def _inside(a, b, pad=0.0):
    return (a.x >= b.x + pad - TOL and a.y >= b.y + pad - TOL and a.x + a.w <= b.x + b.w - pad + TOL
            and a.y + a.h <= b.y + b.h - pad + TOL)


def _ancestors(boxes, bid):
    out = set()
    p = boxes[bid].parent
    while p and p in boxes and p not in out:
        out.add(p)
        p = boxes[p].parent
    return out


def _seg_hits(x1, y1, x2, y2, b, shrink=3.0):
    # Most lines are horizontal or vertical. Shrink the ends a little.
    if abs(y1 - y2) < 0.01:
        lo, hi = sorted((x1, x2))
        lo, hi = lo + shrink, hi - shrink
        return b.y + TOL < y1 < b.y + b.h - TOL and lo < b.x + b.w and b.x < hi
    if abs(x1 - x2) < 0.01:
        lo, hi = sorted((y1, y2))
        lo, hi = lo + shrink, hi - shrink
        return b.x + TOL < x1 < b.x + b.w - TOL and lo < b.y + b.h and b.y < hi
    # A diagonal line: test points along it, without the ends.
    import math
    n = max(2, int(math.hypot(x2 - x1, y2 - y1) / 2))
    for k in range(n + 1):
        t = k / n
        px, py = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        if math.hypot(px - x1, py - y1) < shrink or math.hypot(px - x2, py - y2) < shrink:
            continue
        if b.x + TOL < px < b.x + b.w - TOL and b.y + TOL < py < b.y + b.h - TOL:
            return True
    return False


def run(cv, width, height):
    boxes = cv.boxes
    probs = []
    anc = {k: _ancestors(boxes, k) for k in boxes}
    for b in boxes.values():
        if b.x < -TOL or b.y < -TOL or b.x + b.w > width + TOL or b.y + b.h > height + TOL:
            probs.append(f"outside canvas: {b.kind} {b.id} '{b.info}'")
        if b.parent and b.parent in boxes and b.kind not in ("label", "tag"):
            par = boxes[b.parent]
            pad = 2.0 if b.kind in ("text", "icon") else 0.0
            if not _inside(b, par, pad):
                probs.append(f"not inside its parent: {b.kind} '{b.info}' in {par.kind} '{par.info}'")
    items = [b for b in boxes.values() if b.kind in CONTENT]
    for i, a in enumerate(items):
        for b in items[i + 1:]:
            if a.id in anc[b.id] or b.id in anc[a.id]:
                continue
            if _inter(a, b):
                probs.append(f"overlap: {a.kind} '{a.info}' and {b.kind} '{b.info}'")
    for cid, x1, y1, x2, y2, ends in cv.segs:
        skip = set(ends)
        for e in ends:
            skip |= {k for k, v in anc.items() if e in v}  # children of the end shapes
        for b in items:
            if b.id in skip or (b.kind == "label" and b.parent == cid):
                continue
            if _seg_hits(x1, y1, x2, y2, b):
                probs.append(f"line {cid} crosses {b.kind} '{b.info}'")
    return probs
