"""Text width and word wrap without a browser.

Widths come from fontmetrics.json: the widest of Liberation Sans (Arial, Helvetica) and Noto
Sans (Segoe UI, system sans), plus a margin. Wrap breaks only between words, after a hyphen,
or at a soft hyphen (U+00AD), where it shows a hyphen. It never cuts a word and never adds
an ellipsis. A word that does not fit makes the layout wider (see min_width).
"""
import json
import pathlib

_DATA = json.loads((pathlib.Path(__file__).parent / "fontmetrics.json").read_text())["widths"]
MARGIN = 1.05
SHY = "\u00ad"


def width(s, size, weight=400):
    tbl = _DATA["600" if weight >= 600 else "400"]
    return sum(tbl.get(ch, tbl["M"]) for ch in s.replace(SHY, "")) * size / 100 * MARGIN


def _pieces(word):
    """Split a word at soft hyphens and after real hyphens: [(text, needs_dash)]."""
    out = []
    for part_i, part in enumerate(word.split(SHY)):
        sub = part.split("-")
        for j, s in enumerate(sub):
            last_sub = j == len(sub) - 1
            out.append([s + ("" if last_sub else "-"), False])
        out[-1][1] = part_i < len(word.split(SHY)) - 1
    return [(t, d) for t, d in out if t]


def min_width(text, size, weight=400):
    """Width of the widest piece that cannot break."""
    best = 0.0
    for para in text.split("\n"):
        for w in para.split():
            for t, dash in _pieces(w):
                best = max(best, width(t + ("-" if dash else ""), size, weight))
    return best


def wrap(text, max_w, size, weight=400):
    lines = []
    for para in text.split("\n"):
        line = ""
        for word in para.split():
            cand = (line + " " + word) if line else word
            if width(cand, size, weight) <= max_w:
                line = cand
                continue
            if line and width(word, size, weight) <= max_w:
                lines.append(line)  # the whole word fits on a line of its own
                line = word
                continue
            # The word is wider than a line: break it at a hyphen or soft hyphen.
            pieces = _pieces(word)
            k = 0
            prefix = line + " " if line else ""
            while k < len(pieces):
                acc = prefix
                took = 0
                for t, dash in pieces[k:]:
                    nxt = acc + t
                    if width(nxt + ("-" if dash else ""), size, weight) <= max_w:
                        acc = nxt
                        took += 1
                        last_dash = dash
                    else:
                        break
                if took == 0:
                    if prefix.strip():
                        lines.append(prefix.strip())
                        prefix = ""
                        continue
                    t, dash = pieces[k]  # too long alone; the layout must be wider
                    acc, took, last_dash = t, 1, dash
                k += took
                if k < len(pieces):
                    lines.append(acc + ("-" if last_dash else ""))
                    prefix = ""
                else:
                    line = acc
                    break
            else:
                line = ""
        lines.append(line)
    return [ln.replace(SHY, "") for ln in lines if ln != "" or len(lines) == 1]


def block_width(lines, size, weight=400):
    return max((width(l, size, weight) for l in lines), default=0)
