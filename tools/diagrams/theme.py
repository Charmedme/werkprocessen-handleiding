"""Colour tokens, role slots and the CSS of the visual style guide (doc-research.md 10(b)).

Light and dark come from CSS variables. The SVG follows prefers-color-scheme; the class
"dg-dark" or "dg-light" on the svg element forces one theme. Print always uses light.
"""

FONT = '"Segoe UI", "Noto Sans", "Helvetica Neue", Arial, "Liberation Sans", sans-serif'

BASE = {  # token: (light, dark)
    "bg": ("#FFFFFF", "#0F1318"),
    "surface": ("#F5F6F8", "#1A2028"),
    "text": ("#1B1F24", "#E8EAED"),
    "muted": ("#4B5563", "#A8B0BB"),
    "line": ("#6B7280", "#8B95A3"),
    "ink": ("#1B1F24", "#E8EAED"),
    "on-ink": ("#FFFFFF", "#0F1318"),
    "link": ("#0B57D0", "#8AB4F8"),
}

# Six role slots: (light line, light fill, dark line, dark fill). Names follow the guide.
SLOTS = {
    "blue": ("#0072B2", "#E0EEF6", "#56B4E9", "#1C303E"),     # product owner
    "orange": ("#B84E00", "#F6EAE0", "#F08A4B", "#382821"),   # software engineer
    "green": ("#007A5A", "#E0EFEB", "#2FC29A", "#15322F"),    # test engineer
    "magenta": ("#9A4F7C", "#F3EAEF", "#E08DBA", "#352935"),  # QA engineer
    "amber": ("#8F6100", "#F2ECE0", "#E69F00", "#362C14"),    # release manager
    "slate": ("#4B5563", "#E9EBEC", "#A8B0BB", "#2B2F35"),    # solo developer / agent
}


def _vars(i):
    out = [f"--{k}:{v[i]};" for k, v in BASE.items()]
    for name, s in SLOTS.items():
        line, fill = (s[0], s[1]) if i == 0 else (s[2], s[3])
        out.append(f"--{name}-line:{line};--{name}-fill:{fill};")
    return "".join(out)


def css():
    light, dark = _vars(0), _vars(1)
    slots = "".join(
        f".s-{n}{{--rl:var(--{n}-line);--rf:var(--{n}-fill);}}" for n in SLOTS)
    return (
        f".dg{{{light}font-family:{FONT};}}"
        f"@media (prefers-color-scheme: dark){{.dg:not(.dg-light){{{dark}}}}}"
        f".dg.dg-dark{{{dark}}}"
        f"@media print{{.dg{{{light}}}}}"
        f"{slots}"
        ".bg{fill:var(--bg);}"
        ".tx{fill:var(--text);}.mu{fill:var(--muted);}.oi{fill:var(--on-ink);}"
        ".ic{fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}"
        ".ic-tx{stroke:var(--text);}.ic-mu{stroke:var(--muted);}.ic-oi{stroke:var(--on-ink);}.ic-rl{stroke:var(--rl);}"
        ".step{fill:var(--rf);stroke:var(--rl);stroke-width:2;}"
        ".gate{fill:var(--surface);stroke:var(--ink);stroke-width:3;}"
        ".opt{stroke-dasharray:8 6;}"
        ".term{fill:var(--bg);stroke:var(--ink);stroke-width:2;}"
        ".badge{fill:var(--ink);}.numtag{fill:var(--ink);stroke:var(--bg);stroke-width:2;}"
        ".surf{fill:var(--surface);stroke:var(--line);stroke-width:1.5;}"
        ".surf-plain{fill:var(--surface);}"
        ".card{fill:var(--bg);stroke:var(--line);stroke-width:1.5;}"
        ".lane{fill:var(--rf);fill-opacity:.45;stroke:var(--line);stroke-width:1;}"
        ".lanehead{fill:var(--rf);stroke:var(--rl);stroke-width:2;}"
        ".rolefill{fill:var(--rf);}.roleline{fill:none;stroke:var(--rl);stroke-width:2;}"
        ".conn{fill:none;stroke:var(--ink);stroke-width:2;}"
        ".conn.back{stroke-dasharray:7 5;}"
        ".handover{stroke:var(--ink);stroke-width:3;stroke-dasharray:10 6;}"
        ".grid{stroke:var(--line);stroke-width:1;stroke-opacity:.5;}"
        ".lblbg{fill:var(--bg);}"
        ".mark{fill:var(--rl);}"
        ".mark-open{fill:var(--bg);stroke:var(--rl);stroke-width:2;stroke-dasharray:5 4;}"
        ".dot{fill:var(--rl);}"
        ".arrowhead{fill:var(--ink);}"
        ".glane{fill:var(--rf);fill-opacity:.35;stroke:none;}"
        ".ghead{fill:var(--rf);stroke:none;}"
        ".gl{fill:none;stroke:var(--rl);stroke-width:3;}"
        ".gl.dash{stroke-dasharray:8 6;}"
        ".gring{fill:var(--bg);stroke:var(--rl);stroke-width:3;}"
        ".gold{fill:var(--bg);stroke:var(--rl);stroke-width:2.5;stroke-dasharray:4 3;}"
        ".gnode-rv{fill:var(--bg);stroke:var(--rl);stroke-width:4;}"
        ".gbadge{fill:var(--bg);stroke:var(--rl);stroke-width:1.5;}"
    )
