"""Render diagram specs (JSON) to SVG and run the checks.

Usage: python3 -m diagrams.build SPEC.json [SPEC.json ...] --out DIR [--theme light|dark]
Exit 1 when a check finds a problem. The SVG is still written, so you can look at it.
"""
import argparse
import json
import pathlib
import sys

from . import board, check, flow, gitgraph, roles, swimlane, timeline

TYPES = {"flow": flow, "swimlane": swimlane, "board": board, "roles": roles, "timeline": timeline,
         "gitgraph": gitgraph}
MIN_TEXT = 14


def render(spec, theme=None):
    mod = TYPES[spec["type"]]
    cv, w, h = mod.render(spec)
    desc = spec.get("desc") or mod.describe(spec)
    svg = cv.svg(w, h, spec["title"], desc, theme)
    probs = check.run(cv, w, h)
    probs += _lint(spec, svg)
    return svg, probs, (w, h)


def _lint(spec, svg):
    import re
    out = []
    mod = TYPES.get(spec.get("type"))
    if hasattr(mod, "lint"):
        out += mod.lint(spec)
    for size in re.findall(r'font-size="([0-9.]+)"', svg):
        if float(size) < MIN_TEXT:
            out.append(f"text smaller than {MIN_TEXT} px")
    if "\u2026" in svg or "..." in svg:
        out.append("ellipsis in the output")
    for s in spec.get("steps", []):
        if len(s["label"].split()) > 6:
            out.append(f"label longer than 6 words: '{s['label']}'")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("specs", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--theme", choices=["light", "dark"])
    a = ap.parse_args(argv)
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    bad = 0
    for p in a.specs:
        spec = json.loads(pathlib.Path(p).read_text())
        svg, probs, (w, h) = render(spec, a.theme)
        dest = out / (pathlib.Path(p).stem + ".svg")
        dest.write_text(svg)
        print(f"{dest.name}: {w:.0f}x{h:.0f}, {len(probs)} problem(s)")
        for pr in probs:
            print("  -", pr)
        bad += bool(probs)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
