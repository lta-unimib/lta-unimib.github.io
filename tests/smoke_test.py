"""Smoke tests for the generated LTA website.

They check that the generation "more or less worked" before the site is
published: all pages exist, the faculty are listed, every publication in the
data shows up, internal links resolve, and nothing was silently lost.

Usage:
    python3 tests/smoke_test.py                       # checks _site/
    python3 tests/smoke_test.py --site _site --baseline old_publications.yaml
    python3 tests/smoke_test.py --check-external      # also probes external links

Exit code 0 means all checks passed; 1 means at least one check failed.
"""
import argparse
import datetime
import re
import sys
import urllib.error
import urllib.parse
from html import unescape as html_unescape
import urllib.request
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["index.html", "people.html", "projects.html", "tools.html", "publications.html", "news.html"]
FACULTY = ["Mauro Pezzè", "Leonardo Mariani", "Giovanni Denaro", "Oliviero Riganelli", "Pietro Braione"]
LEFTOVERS = ["[:it]", "[:en]", 'href="#"', "TODO", "lorem ipsum"]
MAX_PUBLICATION_DROP = 0.10

failures = []
warnings = []


def check(condition, message):
    if not condition:
        failures.append(message)
    return condition


def load(name):
    with open(ROOT / "data" / name, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.title, self.h1, self.nav_links = [], "", 0, 0
        self._in_title = self._in_nav = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.append(attrs[key])
        if tag == "title":
            self._in_title = True
        if tag == "h1":
            self.h1 += 1
        if tag == "nav":
            self._in_nav = True
        if tag == "a" and self._in_nav:
            self.nav_links += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "nav":
            self._in_nav = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def text_of(html):
    return unescape(re.sub(r"<[^>]+>", " ", html))


def check_pages(site):
    parsed = {}
    for name in PAGES:
        path = site / name
        if not check(path.exists(), f"missing page: {name}"):
            continue
        html = path.read_text(encoding="utf-8")
        p = LinkParser()
        p.feed(html)
        parsed[name] = (html, p)
        check(p.title.strip() != "", f"{name}: empty <title>")
        check(p.h1 == 1, f"{name}: expected one <h1>, found {p.h1}")
        check(p.nav_links == len(PAGES), f"{name}: menu has {p.nav_links} links, expected {len(PAGES)}")
        check(len(html) > 2000, f"{name}: suspiciously small ({len(html)} bytes)")
        for bad in LEFTOVERS:
            check(bad not in html, f"{name}: contains leftover text {bad!r}")
    return parsed


def check_internal_links(site, parsed):
    for name, (_, p) in parsed.items():
        for link in p.links:
            if re.match(r"^(https?:|mailto:|#)", link):
                continue
            target = (site / link.split("#")[0]).resolve()
            check(target.exists(), f"{name}: broken internal link {link}")


def check_people(parsed):
    if "people.html" not in parsed:
        return
    text = text_of(parsed["people.html"][0])
    for name in FACULTY:
        check(name in text, f"people.html: faculty member missing: {name}")
    people = load("people.yaml")
    for group in people["groups"]:
        check(len(group["members"]) > 0, f"people.yaml: group {group['name']} is empty")
        for m in group["members"]:
            check(m["name"] in text, f"people.html: member missing: {m['name']}")
            if m.get("orcid"):
                check(re.match(r"^\d{4}-\d{4}-\d{4}-\d{3}[\dX]$", m["orcid"]) is not None, f"people.yaml: bad ORCID for {m['name']}")
            if m.get("url"):
                check(m["url"].startswith("https://"), f"people.yaml: {m['name']} has a non-https url {m['url']}")
    # Every current member should have a BOA profile, so that their publications are collected;
    # past members are no longer listed there.
    boa = load("publications.yaml").get("boa_profiles", [])
    boa_names = [b.get("name") for b in boa]
    members = [m["name"] for g in people["groups"] for m in g["members"]]
    for name in members:
        # New members may not have a BOA profile yet: warn, do not fail.
        if name not in boa_names:
            warnings.append(f"no BOA profile for member {name}: their publications are not collected")
    for b in boa:
        check(b.get("name") in members, f"publications.yaml: BOA profile for {b.get('name')}, who is not a current member")
        check(str(b.get("id", "")).isdigit(), f"publications.yaml: bad BOA id for {b.get('name')}")
        check(re.match(r"^rp\d+$", str(b.get("rp", ""))) is not None, f"publications.yaml: bad BOA rp id for {b.get('name')}")
    check(len(boa_names) == len(set(boa_names)), "publications.yaml: duplicate BOA profiles")
    pub_html = parsed.get("publications.html")
    if pub_html:
        ptext = pub_html[1].links if hasattr(pub_html[1], "links") else []
        search = [l for l in ptext if l.startswith("https://boa.unimib.it/simple-search")]
        check(len(search) == 1, "publications.html: the combined BOA search link is missing")
        query = urllib.parse.parse_qs(urllib.parse.urlsplit(html_unescape(search[0])).query).get("query", [""])[0] if search else ""
        in_search = set(re.findall(r"author_authority:(rp\d+)", query))
        for b in boa:
            check(b.get("rp") in in_search, f"publications.html: BOA search does not include {b.get('name')}")
            check(any(f"lv={b.get('id')}" in l for l in ptext), f"publications.html: BOA link missing for {b.get('name')}")


def check_publications(parsed, baseline):
    data = load("publications.yaml")
    pubs = data["publications"]
    this_year = datetime.date.today().year
    check(len(pubs) > 0, "publications.yaml: no publications")
    seen = set()
    for p in pubs:
        label = p.get("title", "<no title>")[:60]
        check(bool(p.get("title")), f"publication without title: {p}")
        check(bool(p.get("authors")), f"publication without authors: {label}")
        check(isinstance(p.get("year"), int) and 2000 <= p["year"] <= this_year + 1, f"bad year for: {label}")
        if " et al" in p.get("authors", "") and "including" not in p["authors"]:
            warnings.append(f"truncated author list: {label}")
        if not p.get("links"):
            warnings.append(f"publication without links: {label}")
        key = (p.get("year"), p.get("title", "").lower())
        check(key not in seen, f"duplicate publication: {label}")
        seen.add(key)
    if "publications.html" in parsed:
        html = parsed["publications.html"][0]
        text = text_of(html)
        for p in pubs:
            check(p["title"] in text, f"publications.html: publication not rendered: {p['title'][:60]}")
        rendered = html.count('<li><span class="title">')
        check(rendered == len(pubs), f"publications.html: {rendered} entries rendered, {len(pubs)} in data")
    for author in FACULTY[1:4]:
        check(any(author in p["authors"] for p in pubs), f"no publications at all by faculty member {author}")
    if baseline:
        with open(baseline, encoding="utf-8") as fh:
            old = yaml.safe_load(fh)["publications"]
        drop = (len(old) - len(pubs)) / len(old) if old else 0
        check(drop <= MAX_PUBLICATION_DROP,
              f"publications dropped from {len(old)} to {len(pubs)} (more than {MAX_PUBLICATION_DROP:.0%})")
    return len(pubs)


def check_news(parsed):
    items = load("news.yaml")["items"]
    check(len(items) > 0, "news.yaml: no items")
    for n in items:
        check(n.get("kind") in ("Award", "News"), f"news.yaml: bad kind for {n.get('title')}")
        check(bool(n.get("title")) and bool(n.get("text")), f"news.yaml: item without title or text: {n}")
        check(re.match(r"^\d{4}-\d{2}-\d{2}$", str(n.get("date"))) is not None, f"news.yaml: bad date for {n.get('title')}")
    if "news.html" in parsed:
        text = text_of(parsed["news.html"][0])
        first_year = datetime.date.today().year - 4  # the page shows the last five years
        for n in items:
            shown = int(str(n["date"])[:4]) >= first_year
            if shown:
                check(n["title"] in text, f"news.html: item not rendered: {n['title'][:60]}")
            else:
                check(n["title"] not in text, f"news.html: item older than five years still shown: {n['title'][:60]}")


PROJECT_SITES = {"learn": ["index.html", "people.html", "publications.html"],
                 "gauss": ["index.html", "partners.html", "publications.html", "meetings.html", "software.html"]}
OLD_URLS = ["learn/index.html", "Learn/index.html", "gauss/index.html", "gauss/publications/index.html",
            "people/index.html", "projects/index.html", "tools/index.html", "publications/index.html",
            "oliviero.riganelli/index.html"]


def check_project_sites_and_old_urls(site):
    for slug, pages in PROJECT_SITES.items():
        for name in pages:
            path = site / slug / name
            if not check(path.exists(), f"missing project page: {slug}/{name}"):
                continue
            p = LinkParser()
            p.feed(path.read_text(encoding="utf-8"))
            for link in p.links:
                if re.match(r"^(https?:|mailto:|#)", link):
                    continue
                check((path.parent / link.split("#")[0]).resolve().exists(), f"{slug}/{name}: broken internal link {link}")
    for u in OLD_URLS:
        check((site / u).exists(), f"old address no longer served: /{u}")


def check_projects_and_tools(parsed):
    projects = load("projects.yaml")
    check(any(p["ongoing"] for p in projects), "projects.yaml: no ongoing project")
    if "projects.html" in parsed:
        text = text_of(parsed["projects.html"][0])
        for p in projects:
            check(p["title"] in text, f"projects.html: project not rendered: {p['title'][:60]}")
    tools = load("tools.yaml")
    if "tools.html" in parsed:
        text = text_of(parsed["tools.html"][0])
        for section in tools["sections"]:
            for t in section["items"]:
                check(t["name"] in text, f"tools.html: tool not rendered: {t['name']}")


def check_dois(parsed):
    """Every doi.org link must resolve: a 404 from the DOI resolver means the DOI does not exist."""
    dois = sorted({l for _, p in parsed.values() for l in p.links if l.startswith("https://doi.org/")})
    for url in dois:
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "lta-site-smoke-test"})
        opener = urllib.request.build_opener(_NoRedirect)
        try:
            opener.open(req, timeout=15)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                failures.append(f"DOI does not exist (doi.org returned 404): {url}")
            elif e.code not in (301, 302, 303, 307, 308):
                warnings.append(f"DOI resolver returned {e.code}: {url}")
        except Exception as e:  # noqa: BLE001
            warnings.append(f"DOI resolver unreachable ({type(e).__name__}): {url}")
    return len(dois)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Only ask doi.org whether the DOI exists; do not follow it to the publisher."""
    def redirect_request(self, *args, **kwargs):
        return None


def check_external(parsed):
    urls = sorted({l for _, p in parsed.values() for l in p.links if l.startswith("http")})
    for url in urls:
        if "fonts.g" in url:
            continue
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "lta-site-smoke-test"})
        try:
            urllib.request.urlopen(req, timeout=15)
        except urllib.error.HTTPError as e:
            if e.code in (403, 405, 429):
                continue  # many publishers refuse HEAD or bots; not a real failure
            warnings.append(f"external link returned {e.code}: {url}")
        except Exception as e:  # noqa: BLE001
            warnings.append(f"external link unreachable ({type(e).__name__}): {url}")
    return len(urls)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--site", default="_site", help="generated site directory (default: _site)")
    parser.add_argument("--baseline", help="previous data/publications.yaml, to detect lost publications")
    parser.add_argument("--check-dois", action="store_true", help="check that every doi.org link resolves (fails on 404)")
    parser.add_argument("--check-external", action="store_true", help="also probe external links (warnings only)")
    args = parser.parse_args()
    site = ROOT / args.site

    parsed = check_pages(site)
    check_internal_links(site, parsed)
    check_people(parsed)
    n_pubs = check_publications(parsed, args.baseline)
    check_projects_and_tools(parsed)
    check_news(parsed)
    check_project_sites_and_old_urls(site)
    n_doi = check_dois(parsed) if args.check_dois else 0
    n_ext = check_external(parsed) if args.check_external else 0

    print(f"Checked {len(parsed)} pages, {n_pubs} publications" + (f", {n_doi} DOIs" if n_doi else "") + (f", {n_ext} external links" if n_ext else ""))
    for w in warnings:
        print(f"WARNING: {w}")
    for f in failures:
        print(f"FAIL: {f}")
    print("Smoke tests " + ("FAILED" if failures else "passed"))
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
