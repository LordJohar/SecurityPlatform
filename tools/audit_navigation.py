#!/usr/bin/env python3
"""Audit the presentation route, local HTML links and anchors (stdlib only)."""
from html.parser import HTMLParser
from pathlib import Path
from collections import Counter
from urllib.parse import urlsplit, unquote
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = {"integrity.html", "master-product.html", "00-original/enterprise-security-product-strategy-v0.2.html"}

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.ids, self.links, self.nav, self.current = [], [], [], []
        self.rel = {"prev": [], "next": []}
        self.feed(path.read_text(encoding="utf-8-sig"))
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.append(a["name"])
        if tag in {"a", "link", "img", "script", "iframe", "source"}:
            h = a.get("href") or a.get("src")
            if h:
                self.links.append(h)
                if "nav-item" in a.get("class", "").split():
                    self.nav.append(h)
                    if "current" in a.get("class", "").split():
                        self.current.append(h)
                if a.get("rel") in self.rel:
                    self.rel[a["rel"]].append(h)

def resolve(src, href):
    u = urlsplit(href)
    if u.scheme or u.netloc:
        return None, None
    target = (src.parent / unquote(u.path)).resolve() if u.path else src
    return target, unquote(u.fragment)

def run():
    pages = {p.resolve(): Page(p.resolve()) for p in ROOT.rglob("*.html")}
    route = [resolve(ROOT / "index.html", h)[0] for h in pages[ROOT / "index.html"].nav]
    errors, archive_warnings = [], []
    def add(p, msg):
        name = p.relative_to(ROOT).as_posix()
        (archive_warnings if name in ARCHIVE else errors).append({"file": name, "issue": msg})
    if len(route) != len(set(route)) or len(route) != 83:
        errors.append({"file": "index.html", "issue": "Expected 83 unique route entries"})
    for p, page in pages.items():
        for key, n in Counter(page.ids).items():
            if n > 1:
                add(p, "Duplicate id/name: " + key)
        for h in set(page.links):
            try:
                target, fragment = resolve(p, h)
                if target is None:
                    continue
                if not target.is_file():
                    add(p, "Missing local file: " + h)
                elif fragment and target in pages and fragment not in pages[target].ids:
                    add(p, "Missing anchor: " + h)
            except (ValueError, OSError) as exc:
                add(p, "Invalid link: " + h + " (" + str(exc) + ")")
        if p not in route:
            if p.relative_to(ROOT).as_posix() not in ARCHIVE:
                add(p, "HTML file outside route")
            continue
        i = route.index(p)
        if [resolve(p, h)[0] for h in page.nav] != route:
            add(p, "Sidebar order mismatch")
        if [resolve(p, h)[0] for h in page.current] != [p]:
            add(p, "Wrong current page")
        if "contents" not in page.ids:
            add(p, "Missing local contents")
        for key, neighbor in (("prev", route[i-1] if i else None), ("next", route[i+1] if i+1 < len(route) else None)):
            expected = [neighbor, neighbor] if neighbor else []
            if [resolve(p, h)[0] for h in page.rel[key]] != expected:
                add(p, "Incorrect " + key + " navigation")
    report = {"html_files": len(pages), "route_documents": len(route), "errors": errors, "archive_warnings": archive_warnings}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return bool(errors)

if __name__ == "__main__":
    sys.exit(run())
