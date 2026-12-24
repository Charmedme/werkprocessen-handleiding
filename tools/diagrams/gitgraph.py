"""Git graph: branches as horizontal lanes, time from left to right.

Spec keys
  type        "gitgraph"
  title       accessible title (SVG <title>)
  heading     visible heading; subheading optional
  branches    branch names, top to bottom, at most 4. A name may hold "/", as in release/v1.4.
  colors      optional: a role slot per branch (blue, orange, green, magenta, amber, slate)
  commits     the events in time order, one column each, at most 12. Each entry:
                {"id": "m", "branch": "main", "label": "K12"}           a commit
              plus at most one of these keys, so the order of events is never ambiguous:
                "parent": "a"     on the first commit of a branch: the commit the branch
                                  starts from. Default: the newest earlier commit on the first
                                  branch.
                "merge": {"from": "feat-K12", "method": "squash|merge|rebase|ff",
                          "label": "PR"}
                                  this commit is the result of the merge into its own branch.
                                  The line starts at the newest earlier commit of "from".
                "pick": {"from": "m", "label": "cherry-pick -x"}
                                  this commit is a cherry-pick (a copy) of commit "from".
                "revert": {"of": "m", "label": "..."} (or "revert": "m")
                                  this commit undoes commit "of"; it gets a square marker.
              and optional keys on any commit:
                "parent": "a"     on a later commit of a branch: the commit starts again from
                                  "a" (no lane line from the commit before it), for example
                                  after a rebase.
                "old": true       a commit that no longer counts (for example the commit
                                  before a rebase): a dashed open ring.
              and optional "tag": "v1.5" (a tag badge above the commit).
  merges, picks, reverts, tags
              the same facts as top-level lists, accepted for the form of git-research-2 5.2.
              Each entry must name the commit entry that is its result: merges
              [{"commit": "m", "from", "method", "label"}], picks [{"commit": "p",
              "from_commit": "m", "label"}], reverts [{"commit": "r", "of": "m", "label"}],
              tags [{"commit": "m", "label": "v1.5"}].
  note        optional: one line under the graph
  desc        optional long description; else describe() writes one

Drawing
  A commit is a dot in the colour of its lane. A merge commit (method "merge") has a double
  ring: it has two parents. Squash, rebase, fast-forward and cherry-pick get a dashed line:
  no second parent. A revert is a square. Each merge and pick has a badge under its label
  with the method word ("squash", "merge commit", "rebase", "fast-forward") and the label.
  Lines use the gap between two columns, so they never cross a label. A line leaves the dot
  of its commit; next to a lane line it runs 12 px away and goes into the dot at a slant, and
  where it crosses another lane line, that lane line gets a gap (a bridge). The legend is in
  gitlegend.py.
  Each node, label, badge and tag is a Canvas record, so check.run finds each overlap.

Limits (problems from lint): at most 4 branches, at most 12 commits, each label at most
4 words. The build lint adds: text at least 14 px, no ellipsis.
"""
from . import parts as P
from . import text as T
from .canvas import Canvas, LH
from .gitlegend import LEG_ROW, _legend, _legend_kinds, _legend_rows, _legend_width

M = P.MARGIN
MAX_BRANCHES = 4
MAX_COMMITS = 12
MAX_WORDS = 4
R = 9            # radius of a commit dot
FS = 14          # text size of labels and badges
LABEL_W = 140    # wrap width of a commit label
BADGE_W = 230    # wrap width of a badge
BADGE_PAD = 8
TAG_H = 26
LANE_PAD = 14
SLOTS = ["blue", "orange", "green", "magenta"]
METHOD = {"squash": "squash", "merge": "merge commit", "rebase": "rebase", "ff": "fast-forward"}


# normal form -----------------------------------------------------------------------------
def _norm(spec):
    """Return a list of commit dicts with the keys merge, pick, revert, tag filled in."""
    commits = [dict(c) for c in spec.get("commits", [])]
    by = {c["id"]: c for c in commits}
    for m in spec.get("merges", []):
        c = by.get(m.get("commit"))
        if c is not None:
            c["merge"] = {"from": m["from"], "method": m.get("method", "merge"), "label": m.get("label", "")}
    for p in spec.get("picks", []):
        c = by.get(p.get("commit"))
        if c is not None:
            c["pick"] = {"from": p["from_commit"], "label": p.get("label", "")}
    for r in spec.get("reverts", []):
        c = by.get(r.get("commit"))
        if c is not None:
            c["revert"] = {"of": r.get("of", ""), "label": r.get("label", "")}
    for t in spec.get("tags", []):
        c = by.get(t.get("commit"))
        if c is not None:
            c["tag"] = t["label"]
    for c in commits:
        if isinstance(c.get("revert"), str):
            c["revert"] = {"of": c["revert"], "label": ""}
    return commits


def _badge_text(c):
    if c.get("merge"):
        m = c["merge"]
        word = METHOD.get(m.get("method", "merge"), m.get("method", ""))
        return word + (": " + m["label"] if m.get("label") else "")
    if c.get("pick"):
        lab = c["pick"].get("label") or ""
        if not lab or lab.startswith("cherry-pick"):
            return lab or "cherry-pick"
        return "cherry-pick: " + lab
    if c.get("revert") and c["revert"].get("label"):
        return c["revert"]["label"]
    return ""


def lint(spec):
    """Problems in the spec itself: limits, unknown names, order of events."""
    out = []
    branches = spec.get("branches", [])
    commits = _norm(spec)
    if len(branches) > MAX_BRANCHES:
        out.append(f"more than {MAX_BRANCHES} branches: {len(branches)}")
    if len(commits) > MAX_COMMITS:
        out.append(f"more than {MAX_COMMITS} commits: {len(commits)}")
    seen = {}
    texts = []
    for c in commits:
        cid = c.get("id")
        if cid in seen:
            out.append(f"commit id used twice: '{cid}'")
        if c.get("branch") not in branches:
            out.append(f"commit '{cid}' on unknown branch '{c.get('branch')}'")
        kinds = [k for k in ("merge", "pick", "revert") if c.get(k)]
        if len(kinds) > 1:
            out.append(f"commit '{cid}' has more than one of merge, pick, revert")
        m = c.get("merge")
        if m:
            if m.get("method") not in METHOD:
                out.append(f"merge into '{cid}': unknown method '{m.get('method')}'")
            if not any(s["branch"] == m.get("from") for s in seen.values()):
                out.append(f"merge into '{cid}': branch '{m.get('from')}' has no earlier commit")
            texts.append(("merge label", m.get("label", "")))
        p = c.get("pick")
        if p:
            if p.get("from") not in seen:
                out.append(f"pick '{cid}': commit '{p.get('from')}' is not earlier")
            texts.append(("pick label", p.get("label", "")))
        rv = c.get("revert")
        if rv:
            if rv.get("of") not in seen:
                out.append(f"revert '{cid}': commit '{rv.get('of')}' is not earlier")
            texts.append(("revert label", rv.get("label", "")))
        if c.get("parent") and c["parent"] not in seen:
            out.append(f"commit '{cid}': parent '{c['parent']}' is not earlier")
        texts.append(("label", c.get("label", "")))
        if c.get("tag"):
            texts.append(("tag", c["tag"]))
        seen[cid] = c
    for kind, s in texts:
        if len(s.split()) > MAX_WORDS:
            out.append(f"{kind} longer than {MAX_WORDS} words: '{s}'")
    return out


# layout ------------------------------------------------------------------------------------
def _measure(spec, commits):
    branches = spec["branches"]
    lab = {c["id"]: T.wrap(c.get("label", ""), LABEL_W, FS) if c.get("label") else [] for c in commits}
    bad = {}
    for c in commits:
        s = _badge_text(c)
        bad[c["id"]] = T.wrap(s, BADGE_W, FS, 600) if s else []
    col_w = []
    for c in commits:
        w = max(60.0, T.block_width(lab[c["id"]], FS), T.block_width(bad[c["id"]], FS, 600) + 2 * BADGE_PAD)
        if c.get("tag"):
            w = max(w, 18 + 6 + T.width(c["tag"], FS, 600) + 2 * BADGE_PAD)
        col_w.append(spec.get("col_w") or w + 36)
    below = 0.0
    for c in commits:
        h = len(lab[c["id"]]) * FS * LH
        if bad[c["id"]]:
            h += 6 + len(bad[c["id"]]) * FS * LH + 6
        below = max(below, h)
    has_tag = any(c.get("tag") for c in commits)
    above = (TAG_H + 8) if has_tag else 0
    lane_h = LANE_PAD + above + 2 * R + 8 + below + LANE_PAD
    head_w = max(120, max(T.width(b, 15, 600) for b in branches) + 40)
    return lab, bad, col_w, above, lane_h, head_w


def _slot(spec, i):
    cols = spec.get("colors") or []
    return cols[i] if i < len(cols) else SLOTS[i % len(SLOTS)]


def render(spec):
    branches = spec["branches"]
    commits = [c for c in _norm(spec) if c.get("branch") in branches]
    cv = Canvas()
    lab, bad, col_w, above, lane_h, head_w = _measure(spec, commits)
    grid_w = head_w + 12 + sum(col_w)
    kinds = _legend_kinds(commits)
    # The legend wraps to more rows, so it never makes the diagram wider than the graph
    # (a minimum of 640 px keeps small graphs from a legend of many rows).
    width = M * 2 + max(grid_w, min(_legend_width(kinds), 640))
    leg_rows = _legend_rows(kinds, width - 2 * M)
    note_lines = T.wrap(spec["note"], width - 2 * M, 15) if spec.get("note") else []
    top = P.heading_height(spec, width) + M
    lanes_h = lane_h * len(branches)
    P.heading(cv, spec, width)
    x0 = M + head_w + 12  # left edge of column 0
    lane_y = {b: top + i * lane_h for i, b in enumerate(branches)}
    slot = {b: _slot(spec, i) for i, b in enumerate(branches)}

    def cy(b):
        return lane_y[b] + LANE_PAD + above + R

    left = [x0 + sum(col_w[:i]) for i in range(len(col_w) + 1)]

    def cx(i):
        return left[i] + col_w[i] / 2

    # lanes
    for b in branches:
        y = lane_y[b]
        cv.open(f"s-{slot[b]}")
        cv.rect(M, y + 2, width - 2 * M, lane_h - 4, "glane", rx=8, kind="container", info=f"lane {b}")
        hid = cv.rect(M, y + 2, head_w, lane_h - 4, "ghead", rx=8, kind="container", info=f"head {b}")
        cv.raw(f'<rect x="{M}" y="{y + 2:.1f}" width="6" height="{lane_h - 4:.1f}" rx="3" class="mark"/>')
        cv.text([b], M + 16, cy(b) - 15 * LH / 2, 15, 600, "tx", parent=hid)
        cv.close()

    col = {c["id"]: i for i, c in enumerate(commits)}
    node = {}
    # lane lines: first to last commit of each branch. They go on top of the connectors (a
    # connector runs along a lane only where it leaves or enters it) and under the nodes.
    lane_lines = []
    lane_spans = []  # (branch, x1, x2) of each lane line
    for b in branches:
        own = [c for c in commits if c["branch"] == b]
        for p, q in zip(own, own[1:]):
            if q.get("parent"):
                continue  # q starts again from another commit (for example after a rebase)
            lane_spans.append((b, cx(col[p["id"]]), cx(col[q["id"]])))
            lane_lines.append(f'<g class="s-{slot[b]}"><line x1="{cx(col[p["id"]]):.1f}" y1="{cy(b):.1f}" '
                              f'x2="{cx(col[q["id"]]):.1f}" y2="{cy(b):.1f}" class="gl"/></g>')
    nodes_at = len(cv.els)

    gap_use = {}

    def gap_x(g):
        """x of a vertical line in the gap left of column g; the next line in a gap moves 10 px."""
        k = gap_use.get(g, 0)
        gap_use[g] = k + 1
        off = [0, 8, -8, 14][k % 4]
        return left[g] + off

    # nodes, labels, badges, tags
    for c in commits:
        i, b = col[c["id"]], c["branch"]
        x, y = cx(i), cy(b)
        cv.open(f"s-{slot[b]}")
        if c.get("old"):
            cv.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R}" class="gold"/>')
            nid = cv.reg("shape", x - R - 2, y - R - 2, 2 * R + 4, 2 * R + 4, info=f"old commit {c['id']}")
        elif c.get("revert"):
            nid = cv.rect(x - R - 1, y - R - 1, 2 * R + 2, 2 * R + 2, "gnode-rv", rx=2, info=f"revert {c['id']}")
        elif c.get("merge") and c["merge"].get("method") == "merge":
            cv.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R + 4}" class="gring"/>')
            cv.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R - 2}" class="mark"/>')
            nid = cv.reg("shape", x - R - 5, y - R - 5, 2 * R + 10, 2 * R + 10, info=f"merge commit {c['id']}")
        else:
            cv.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R}" class="mark"/>')
            nid = cv.reg("shape", x - R, y - R, 2 * R, 2 * R, info=f"commit {c['id']}")
        node[c["id"]] = dict(id=nid, x=x, y=y, b=b, i=i, cid=c["id"])
        ty = y + R + 8
        if lab[c["id"]]:
            _, h = cv.text(lab[c["id"]], x, ty, FS, 400, "tx", "middle", kind="label")
            ty += h
        if bad[c["id"]]:
            bl = bad[c["id"]]
            bw = T.block_width(bl, FS, 600) + 2 * BADGE_PAD
            bh = len(bl) * FS * LH + 6
            bid = cv.rect(x - bw / 2, ty + 6, bw, bh, "gbadge", rx=6, kind="tag", info=f"badge {' '.join(bl)}")
            cv.text(bl, x, ty + 9, FS, 600, "tx", "middle", parent=bid)
        if c.get("tag"):
            tw = 18 + 6 + T.width(c["tag"], FS, 600) + 2 * BADGE_PAD
            tyy = y - R - 8 - TAG_H
            tid = cv.rect(x - tw / 2, tyy, tw, TAG_H, "badge", rx=6, kind="tag", info=f"tag {c['tag']}")
            cv.icon("tag", x - tw / 2 + BADGE_PAD, tyy + 4, 18, "ic-oi", parent=tid)
            cv.text([c["tag"]], x - tw / 2 + BADGE_PAD + 24, tyy + (TAG_H - FS * LH) / 2, FS, 600, "oi", parent=tid)
        cv.close()

    obstacles = [bx for bx in cv.boxes.values() if bx.kind in ("shape", "label", "tag", "text", "icon")]

    def free(pts, skip):
        from .check import _seg_hits
        for bx in obstacles:
            if bx.id in skip or (bx.parent in skip):
                continue
            for (a1, b1), (a2, b2) in zip(pts, pts[1:]):
                if _seg_hits(a1, b1, a2, b2, bx, shrink=0):
                    return False
        return True

    E = 12  # a line that joins or leaves a lane with a lane line runs this far from it

    own_of = {b: [c for c in commits if c["branch"] == b] for b in branches}

    def line_after(cid):
        """True when a lane line leaves commit cid to the right."""
        c = commits[col[cid]]
        own = own_of[c["branch"]]
        k = own.index(c)
        return k + 1 < len(own) and not own[k + 1].get("parent")

    def line_before(cid):
        """True when a lane line comes into commit cid from the left."""
        c = commits[col[cid]]
        own = own_of[c["branch"]]
        return own.index(c) > 0 and not c.get("parent")

    def path(src, dst, gx, arrow):
        """Points from node src to node dst with the vertical part at gx.

        The line leaves the dot itself, so a branch never starts where there is no commit.
        Where a lane line runs, the line keeps E px away from it and goes into the dot at a
        slant, so it never lies on top of the lane line."""
        (sx, sy), (dx, dy) = (src["x"], src["y"]), (dst["x"], dst["y"])
        sg = 1 if dy > sy else -1
        if line_after(src["cid"]):
            pts = [(sx, sy), (gx, sy + sg * E)]
        else:
            pts = [(sx + R + 2, sy), (gx, sy)]
        end_r = (R + 6) if arrow else R
        if line_before(dst["cid"]) or (arrow and dst["cid"] in starts):
            ax, ay = gx, dy - sg * E
            ux, uy = dx - ax, dy - ay
            n = (ux * ux + uy * uy) ** 0.5
            pts += [(ax, ay), (dx - ux / n * end_r, dy - uy / n * end_r)]
        else:
            pts += [(gx, dy), (dx - end_r, dy)]
        return pts

    def route(src, dst, prefer, arrow):
        """Path from node src to node dst through a column gap."""
        (sx, sy), (dx, dy) = (src["x"], src["y"]), (dst["x"], dst["y"])
        if abs(sy - dy) < 0.5:  # same lane
            return [(sx + R + 2, sy), (dx - R - 6, dy)]
        gaps = []
        for kind in prefer:
            g = dst["i"] if kind == "late" else src["i"] + 1
            if g not in gaps:
                gaps.append(g)
        # a gap that another line uses already comes last, so two lines never run side by side
        gaps.sort(key=lambda g: gap_use.get(g, 0) > 0)
        skip = {src["id"], dst["id"]}
        for g in gaps:
            if free(path(src, dst, left[g], arrow), skip):
                return path(src, dst, gap_x(g), arrow)
        return path(src, dst, gap_x(gaps[0]), arrow)

    crossings = []  # (x, y of the lane line, lane slot, line slot, dashed)

    def draw(pts, b, dashed, ends, arrow=True, lanes=()):
        cv.open(f"s-{slot[b]}")
        cid = cv.conn(pts, ends=ends, arrow=arrow)
        cv.els[-1] = cv.els[-1].replace('class="conn"', 'class="gl gconn' + (' dash' if dashed else '') + '"')
        cv.close()
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if abs(x1 - x2) > 0.01:
                continue
            lo, hi = sorted((y1, y2))
            for lb, a, z in lane_spans:
                if lb in lanes:
                    continue
                ly = cy(lb)
                if lo + 1 < ly < hi - 1 and a + 1 < x1 < z - 1:
                    crossings.append((x1, ly, slot[lb], slot[b], dashed))
        return cid

    conns_at = len(cv.els)
    first_of = {}
    for c in commits:
        first_of.setdefault(c["branch"], c["id"])
    # first commits that a branch line comes into from the left
    starts = {fid for b, fid in first_of.items() if b != branches[0] or commits[col[fid]].get("parent")}
    # commits with an explicit parent (not the newest earlier commit of their own branch)
    for c in commits:
        par = c.get("parent")
        if par in node and c["id"] != first_of[c["branch"]]:
            pts = route(node[par], node[c["id"]], ("early", "late"), False)
            draw(pts, c["branch"], False, (node[par]["id"], node[c["id"]]["id"]), arrow=False,
                 lanes=(node[par]["b"], c["branch"]))
    # branch starts
    for b, fid in first_of.items():
        c = commits[col[fid]]
        par = c.get("parent")
        if not par:
            if b == branches[0]:
                continue
            older = [o for o in commits[: col[fid]] if o["branch"] == branches[0]]
            if not older:
                continue
            par = older[-1]["id"]
        if par in node:
            pts = route(node[par], node[fid], ("early", "late"), False)
            draw(pts, b, False, (node[par]["id"], node[fid]["id"]), arrow=False, lanes=(node[par]["b"], b))
    # merges and picks
    for c in commits:
        dst = node[c["id"]]
        if c.get("merge"):
            src_b = c["merge"]["from"]
            older = [o for o in commits[: col[c["id"]]] if o["branch"] == src_b]
            if not older:
                continue
            src = node[older[-1]["id"]]
            pts = route(src, dst, ("late", "early"), True)
            draw(pts, src_b, c["merge"].get("method") != "merge", (src["id"], dst["id"]), lanes=(src_b, dst["b"]))
        elif c.get("pick") and c["pick"].get("from") in node:
            src = node[c["pick"]["from"]]
            pts = route(src, dst, ("late", "early"), True)
            draw(pts, src["b"], True, (src["id"], dst["id"]), lanes=(src["b"], dst["b"]))

    conn_els = cv.els[conns_at:]
    # A line that crosses the lane line of another lane gets a bridge: a gap in the lane line,
    # so it does not look like a join with that lane.
    hops = []
    for x, y, lslot, cslot, dashed in crossings:
        seg = f'M{x - 7:.1f} {y:.1f} L{x + 7:.1f} {y:.1f}'
        hops.append(f'<g class="s-{lslot}"><path d="{seg}" style="fill:none;stroke:var(--bg);stroke-width:7"/>'
                    f'<path d="{seg}" style="fill:none;stroke:var(--rf);stroke-opacity:.35;stroke-width:7"/></g>')
        hops.append(f'<g class="s-{cslot}"><path d="M{x:.1f} {y - 9:.1f} L{x:.1f} {y + 9:.1f}" '
                    f'class="gl{" dash" if dashed else ""}"/></g>')
    cv.els = cv.els[:nodes_at] + conn_els + lane_lines + hops + cv.els[nodes_at:conns_at]

    y = top + lanes_h + 16
    if note_lines:
        _, h = cv.text(note_lines, M, y, 15, 400, "mu")
        y += h + 12
    y = _legend(cv, leg_rows, M, y)
    height = y - LEG_ROW + 28 + M
    return cv, width, height


def describe(spec):
    commits = _norm(spec)
    out = ["Branches van boven naar beneden: " + ", ".join(spec["branches"]) + "."]
    for n, c in enumerate(commits, 1):
        s = f"{n}. Op {c['branch']}: {c.get('label', '')}"
        if c.get("merge"):
            m = c["merge"]
            s += f" ({METHOD.get(m.get('method'), m.get('method'))} van {m['from']}"
            s += (f", {m['label']})" if m.get("label") else ")")
        if c.get("pick"):
            s += f" (cherry-pick van commit {c['pick']['from']})"
        if c.get("revert"):
            s += f" (revert van commit {c['revert']['of']})"
        if c.get("tag"):
            s += f", tag {c['tag']}"
        out.append(s + ".")
    if spec.get("note"):
        out.append(spec["note"])
    return " ".join(out)
