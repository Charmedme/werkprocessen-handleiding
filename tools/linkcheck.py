#!/usr/bin/env python3
"""Check the internal links of a built static site (standard library only).

Usage: python3 tools/linkcheck.py [SITE_DIR]      (default: site)

Each href and src in each .html file of SITE_DIR must point to a file in SITE_DIR.
A link with an anchor (page.html#name, or #name) must point to an id or a name in
the target page. A link that starts with "/" is an error: GitHub Pages serves the
site under a sub-path (/werkprocessen-handleiding/), so each link must be relative.
External links (http:, https:, mailto:, tel:, data:, javascript:, //host) are not checked.

Exit code 0: all links are good. 1: one or more links are broken. 2: SITE_DIR does not exist.
"""
from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK_ATTRS = {"href", "src", "xlink:href", "poster", "action"}
SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
REFRESH_URL = re.compile(r"url\s*=\s*['\"]?([^'\";]+)", re.I)


class _Page(HTMLParser):
    """Collects the anchors (id and name) and the links of one HTML page."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.anchors: set[str] = set()
        self.links: list[tuple[int, str]] = []

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        for key in ("id", "name"):
            if a.get(key) and (key == "id" or tag in ("a", "map")):
                self.anchors.add(a[key])
        line = self.getpos()[0]
        for key, value in attrs:
            if key in LINK_ATTRS and value is not None:
                self.links.append((line, value.strip()))
        if tag == "meta" and a.get("http-equiv", "").lower() == "refresh":
            m = REFRESH_URL.search(a.get("content", ""))
            if m:
                self.links.append((line, m.group(1).strip()))

    handle_startendtag = handle_starttag


def _parse(path: Path, cache: dict[Path, _Page]) -> _Page:
    if path not in cache:
        p = _Page()
        p.feed(path.read_text(encoding="utf-8", errors="replace"))
        p.close()
        cache[path] = p
    return cache[path]


def is_external(link: str) -> bool:
    return link.startswith("//") or bool(SCHEME.match(link))


def check_link(root: Path, page: Path, link: str, cache: dict[Path, _Page]) -> str | None:
    """Return a problem text for one link of one page, or None when the link is good."""
    if is_external(link):
        return None
    if link.startswith("/"):
        return "absolute link (must be relative for a sub-path): %s" % link
    parts = urlsplit(link)
    path, frag = unquote(parts.path), unquote(parts.fragment)
    target = (page.parent / path).resolve() if path else page
    if not target.is_relative_to(root):
        return "link goes outside the site: %s" % link
    if target.is_dir():
        target = target / "index.html"
    if not target.is_file():
        return "missing file: %s" % link
    if frag and target.suffix.lower() in (".html", ".htm"):
        if frag not in _parse(target, cache).anchors:
            return "missing anchor: %s" % link
    return None


def check_site(root: Path) -> list[str]:
    """Check each .html file under root. Return one line for each broken link."""
    root = root.resolve()
    cache: dict[Path, _Page] = {}
    problems = []
    for page in sorted(root.rglob("*.html")):
        for line, link in _parse(page, cache).links:
            if link == "":
                continue
            why = check_link(root, page, link, cache)
            if why:
                problems.append("%s:%d: %s" % (page.relative_to(root).as_posix(), line, why))
    return problems


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    root = Path(args[0] if args else "site")
    if not root.is_dir():
        print("linkcheck: folder not found: %s" % root, file=sys.stderr)
        return 2
    problems = check_site(root)
    pages = len(list(root.rglob("*.html")))
    for p in problems:
        print(p)
    print("linkcheck: %d pages, %d broken links" % (pages, len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
