"""SVG writer that records the box of each shape, text, icon and line segment.

The check module reads these records to find overlaps. Kinds:
  container  an area that holds other items (lane, column, card frame); lines may cross it
  shape      a node (step, gate, card); nothing may overlap it except its children
  area       the safe text area inside a shape (hexagon, pill); used for containment only
  text, icon, label  content; must stay inside the parent and must not touch other content
"""
import json
import pathlib
from xml.sax.saxutils import escape

from . import text as T
from .theme import css

_ICONS = json.loads((pathlib.Path(__file__).parent / "icons.json").read_text())["icons"]
LH = 1.3  # line height factor


class Box:
    __slots__ = ("id", "kind", "x", "y", "w", "h", "parent", "info")

    def __init__(self, id, kind, x, y, w, h, parent=None, info=""):
        self.id, self.kind, self.x, self.y, self.w, self.h = id, kind, x, y, w, h
        self.parent, self.info = parent, info


def esc(s):
    return escape(str(s), {'"': "&quot;"})


class Canvas:
    def __init__(self):
        self.els = []
        self.boxes = {}
        self.segs = []  # (conn_id, x1, y1, x2, y2, ends)
        self._n = 0

    def nid(self, prefix):
        self._n += 1
        return f"{prefix}{self._n}"

    def reg(self, kind, x, y, w, h, parent=None, id=None, info=""):
        id = id or self.nid(kind[0])
        self.boxes[id] = Box(id, kind, x, y, w, h, parent, info)
        return id

    # shapes ---------------------------------------------------------------
    def rect(self, x, y, w, h, cls, rx=0, kind="shape", parent=None, id=None, extra="", info=""):
        self.els.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" class="{cls}"{extra}/>')
        return self.reg(kind, x, y, w, h, parent, id, info) if kind else None

    def hexagon(self, x, y, w, h, cls, inset, parent=None, id=None, info=""):
        p = [(x + inset, y), (x + w - inset, y), (x + w, y + h / 2), (x + w - inset, y + h), (x + inset, y + h), (x, y + h / 2)]
        pts = " ".join(f"{a:.1f},{b:.1f}" for a, b in p)
        self.els.append(f'<polygon points="{pts}" class="{cls}"/>')
        return self.reg("shape", x, y, w, h, parent, id, info)

    def open(self, cls="", extra=""):
        self.els.append(f'<g class="{cls}"{extra}>')

    def close(self):
        self.els.append("</g>")

    def raw(self, s):
        self.els.append(s)

    # text -----------------------------------------------------------------
    def text(self, lines, x, y, size, weight=400, cls="tx", anchor="start", parent=None, kind="text"):
        """Draw lines with the top of the first line at y. Returns (id, height)."""
        if isinstance(lines, str):
            lines = [lines]
        lh = size * LH
        base = y + (lh - size) / 2 + size * 0.8
        w = T.block_width(lines, size, weight)
        tsp = "".join(
            f'<tspan x="{x:.1f}" y="{base + i * lh:.1f}">{esc(l)}</tspan>' for i, l in enumerate(lines))
        self.els.append(
            f'<text class="{cls}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{tsp}</text>')
        bx = x if anchor == "start" else (x - w / 2 if anchor == "middle" else x - w)
        h = lh * len(lines)
        return self.reg(kind, bx, y, w, h, parent, info=" / ".join(lines)), h

    def icon(self, name, x, y, size=20, cls="ic-tx", parent=None):
        body = _ICONS[name]
        s = size / 24
        self.els.append(f'<g class="ic {cls}" transform="translate({x:.1f} {y:.1f}) scale({s:.4f})">{body}</g>')
        return self.reg("icon", x, y, size, size, parent, info=name)

    # lines ----------------------------------------------------------------
    def conn(self, pts, back=False, ends=(), arrow=True):
        cid = self.nid("c")
        d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
        cls = "conn back" if back else "conn"
        mk = ' marker-end="url(#ah)"' if arrow else ""
        self.els.append(f'<path d="{d}" class="{cls}"{mk}/>')
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            self.segs.append((cid, x1, y1, x2, y2, set(ends)))
        return cid

    def line_label(self, s, cx, cy, conn_id, size=14):
        lines = [s]
        w = T.block_width(lines, size, 600) + 10
        h = size * LH + 4
        self.rect(cx - w / 2, cy - h / 2, w, h, "lblbg", rx=4, kind=None)
        tid, _ = self.text(lines, cx, cy - h / 2 + 2, size, 600, "tx", "middle", kind="label")
        self.boxes[tid].parent = conn_id
        return tid

    # output ---------------------------------------------------------------
    def svg(self, w, h, title, desc, theme=None):
        cls = "dg" + (f" dg-{theme}" if theme else "")
        head = (
            f'<svg xmlns="http://www.w3.org/2000/svg" class="{cls}" viewBox="0 0 {w:.0f} {h:.0f}" '
            f'width="{w:.0f}" height="{h:.0f}" role="img" aria-labelledby="dg-title dg-desc">'
            f'<title id="dg-title">{esc(title)}</title><desc id="dg-desc">{esc(desc)}</desc>'
            f"<style>{css()}</style>"
            '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" '
            'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" class="arrowhead"/></marker></defs>'
            f'<rect class="bg" x="0" y="0" width="{w:.0f}" height="{h:.0f}"/>'
        )
        return head + "".join(self.els) + "</svg>"
