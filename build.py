"""Generates the LTA website from the data files in data/.

Usage:
    python3 build.py              # writes the site into _site/
    python3 build.py --out DIR    # writes the site into DIR

Content lives in data/*.yaml: edit those files, not the generated HTML.
The generation is deterministic: the same data always produces the same site.
"""
import argparse
import datetime
import re
import shutil
import urllib.parse
import urllib.request
from html import escape
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
YEAR = datetime.date.today().year


def load(name):
    with open(ROOT / "data" / name, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


NAV = [("index.html", "Home"), ("people.html", "People"), ("projects.html", "Projects"),
       ("tools.html", "Tools"), ("publications.html", "Publications"), ("news.html", "News")]


CUR = ' aria-current="page"'


def page(filename, title, description, body, nav_items=None, prefix="", brand=None, full_title=None):
    """Full HTML page. Project sites pass their own nav_items, a prefix ("../") for shared assets and a brand."""
    nav = "".join(
        f'<li><a href="{href}"{CUR if href == filename else ""}>{label}</a></li>'
        for href, label in (nav_items or NAV))
    if full_title is None:
        full_title = "LTA – Laboratory of Software Testing and Analysis" if filename == "index.html" \
            else f"{title} – LTA, University of Milano-Bicocca"
    brand_strong, brand_sub = brand or ("LTA", "Laboratory of Software Testing and Analysis")
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full_title)}</title>
<meta name="description" content="{escape(description)}">
<meta property="og:title" content="{escape(full_title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:type" content="website">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container">
    <a class="brand" href="index.html">
      <img src="assets/logo-mark.svg" alt="">
      <span class="brand-text"><strong>{escape(brand_strong)}</strong>{f"<span>{escape(brand_sub)}</span>" if brand_sub else ""}</span>
    </a>
    <input type="checkbox" id="nav-toggle" class="nav-toggle">
    <label for="nav-toggle" class="nav-toggle-label" aria-label="Open menu"><span></span></label>
    <nav class="site-nav" aria-label="Main"><ul>{nav}</ul></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="container">
    <div>
      <a class="brand" href="{prefix}index.html">
        <img src="assets/logo-mark-white.svg" alt="">
        <span class="brand-text"><strong>LTA</strong><span>Laboratory of Software Testing and Analysis</span></span>
      </a>
    </div>
    <div>
      <p><strong style="color:#fff">Department of Informatics, Systems and Communication (DISCo)</strong></p>
      <p>University of Milano-Bicocca</p>
      <p>Viale Sarca 336, Building U14, 20126 Milano, Italy</p>
    </div>
    <div>
      <p><a href="https://www.disco.unimib.it/">DISCo website</a></p>
      <p><a href="https://www.unimib.it/">University of Milano-Bicocca</a></p>
      <p><a href="https://boa.unimib.it/">BOA – Institutional repository</a></p>
    </div>
    <p class="copy">© {YEAR} LTA – Laboratory of Software Testing and Analysis, University of Milano-Bicocca.</p>
  </div>
</footer>
</body>
</html>
"""
    if prefix:
        html = html.replace('href="assets/', f'href="{prefix}assets/').replace('src="assets/', f'src="{prefix}assets/')
    return html


def page_hero(title, intro):
    return f'<div class="page-hero"><div class="container"><h1>{title}</h1><p>{intro}</p></div></div>'



def links_html(links, sep=""):
    return sep.join(f'<a href="{escape(l["url"])}">{escape(l["label"])}</a>' for l in links)


PHOTO_DIR = ROOT / "assets" / "people"


def slug(name):
    import unicodedata
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    return "-".join(s.split())


def avatar(name):
    """Photo from assets/people/<slug>.(jpg|png|webp) if present, otherwise initials."""
    for ext in ("jpg", "jpeg", "png", "webp"):
        if (PHOTO_DIR / f"{slug(name)}.{ext}").exists():
            return f'<img class="avatar photo" src="assets/people/{slug(name)}.{ext}" alt="" loading="lazy" width="56" height="56">'
    return f'<span class="avatar" aria-hidden="true">{initials(name)}</span>'


def initials(name):
    parts = name.split()
    return (parts[0][0] + parts[-1][0]).upper()


MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


NEWS_YEARS = 5  # the News page shows the current year and the four before it


def news_items():
    items = [n for n in load("news.yaml")["items"] if int(str(n["date"])[:4]) > YEAR - NEWS_YEARS]
    return sorted(items, key=lambda n: str(n["date"]), reverse=True)


def news_item(n):
    d = str(n["date"])
    when = f'{MONTHS[int(d[5:7]) - 1]} {d[:4]}'
    tag = '<span class="tag orange">Award</span>' if n["kind"] == "Award" else '<span class="tag">News</span>'
    link = f'<p class="links"><a href="{escape(n["link"])}">Read more</a></p>' if n.get("link") else ""
    return (f'<article class="item"><div class="item-meta"><span class="period">{when}</span>{tag}</div>'
            f'<div><h3>{escape(n["title"])}</h3><p>{escape(n["text"])}</p>{link}</div></article>')


def build_news(data):
    body = page_hero("News & Awards", "News, appointments, and awards of LTA members from the last five years.")
    body += '<section><div class="container">' + "".join(news_item(n) for n in news_items()) + "</div></section>"
    return body


def build_home(home):
    areas = "".join(
        f'<div class="card"><div class="icon">{i:02d}</div><h3>{escape(a["title"])}</h3><p>{escape(a["text"])}</p></div>'
        for i, a in enumerate(home["research_areas"], 1))
    highlights = "".join(
        f'<a class="card" href="{escape(h["link"])}" style="text-decoration:none;color:inherit"><span class="tag orange">{escape(h["kind"])}</span>'
        f'<h3 style="margin-top:12px">{escape(h["title"])}</h3><p>{escape(h["text"])}</p></a>'
        for h in home["highlights"])
    latest = "".join(news_item(n) for n in news_items()[:4])
    return f"""
<section class="hero">
  <div class="container">
    <p class="eyebrow">University of Milano-Bicocca · since 2001</p>
    <h1>Laboratory of Software Testing and Analysis</h1>
    <p class="lead">We make software reliable, from automated testing and program analysis to the engineering of AI-based systems and the use of LLM agents in software development.</p>
    <div class="btn-row">
      <a class="btn btn-primary" href="projects.html">Research projects</a>
      <a class="btn btn-ghost" href="publications.html">Publications</a>
    </div>
  </div>
</section>
<section>
  <div class="container" style="padding-top:72px">
    <h2>Research areas</h2>
    <p class="section-intro">Founded in 2001, LTA studies the analysis, testing, and engineering of software systems. Today, a large part of our work explores how Large Language Models and AI agents are changing software development: how far we can trust the code they produce, how to test the systems that embed them, and how to use them to build, test, and maintain software.</p>
    <div class="grid grid-2 areas">{areas}</div>
  </div>
</section>
<section>
  <div class="container">
    <h2>News &amp; Awards</h2>
    <p class="section-intro">The latest from the lab. <a href="news.html">All news and awards →</a></p>
    {latest}
  </div>
</section>
<section>
  <div class="container">
    <h2>Recent highlights</h2>
    <p class="section-intro">Tools, datasets, and collaborations from our latest research.</p>
    <div class="grid grid-3">{highlights}</div>
  </div>
</section>
<section>
  <div class="container">
    <div class="callout">
      <div>
        <h2 style="font-size:24px">Work with us</h2>
        <p>LTA collaborates with international research groups and industrial partners, and welcomes bachelor's, master's, and PhD students interested in software testing, program analysis, and AI for software engineering.</p>
      </div>
      <a class="btn btn-primary" href="people.html">Meet the team</a>
    </div>
  </div>
</section>
"""


def build_people(people):
    body = page_hero("People", "The faculty, researchers, and students of the Laboratory of Software Testing and Analysis.")
    body += '<section><div class="container">'
    for group in people["groups"]:
        body += f'<div class="people-group"><h2>{escape(group["name"])}</h2><div class="person-grid">'
        for m in group["members"]:
            links = []
            if m.get("url"):
                links.append(f'<a href="{escape(m["url"])}" target="_blank" rel="noopener">Personal page</a>')
            if m.get("orcid"):
                links.append(f'<a href="https://orcid.org/{escape(m["orcid"])}" target="_blank" rel="noopener">ORCID</a>')
            if m.get("email"):
                links.append(f'<a href="mailto:{escape(m["email"])}">Email</a>')
            body += (f'<div class="person">{avatar(m["name"])}<span><strong>{escape(m["name"])}</strong>'
                     f'<span class="person-link">{" · ".join(links)}</span></span></div>')
        body += "</div></div>"
    body += '<div class="people-group"><h2>Past members</h2><ul class="past-list">'
    body += "".join(f"<li>{escape(n)}</li>" for n in people["past"])
    body += "</ul></div></div></section>"
    return body


def project_item(p):
    facts = " · ".join(f"<b>{escape(f['label'])}:</b> {escape(f['value'])}" for f in p["facts"])
    tag = '<span class="tag green">Ongoing</span>' if p["ongoing"] else ""
    links = links_html(p["links"])
    return (f'<article class="item"><div class="item-meta"><span class="period">{escape(p["period"])}</span>{tag}</div>'
            f'<div><h3>{escape(p["title"])}</h3><p>{escape(p["description"])}</p>'
            + (f'<p class="facts">{facts}</p>' if facts else "")
            + (f'<p class="links">{links}</p>' if links else "") + "</div></article>")


def build_projects(projects):
    body = page_hero("Projects", "LTA participates in national and international research projects, and collaborates with industrial partners to transfer its results into practice.")
    for heading, ongoing in (("Ongoing projects", True), ("Past projects", False)):
        body += f'<section><div class="container"><h2 style="margin-bottom:20px">{heading}</h2>'
        body += "".join(project_item(p) for p in projects if p["ongoing"] == ongoing)
        body += "</div></section>"
    return body


def build_tools(tools):
    body = page_hero("Tools and datasets", "LTA develops and releases tools and datasets that implement the results of its research. Most of them are open source.")
    for section in tools["sections"]:
        body += f'<section><div class="container"><h2 style="margin-bottom:24px">{escape(section["title"])}</h2><div class="grid grid-2">'
        for t in section["items"]:
            cls = "orange" if t["kind"] == "Dataset" else ""
            body += (f'<div class="card"><span class="tag {cls}">{escape(t["kind"])}</span><h3 style="margin-top:12px">{escape(t["name"])}</h3>'
                     f'<p>{escape(t["description"])}</p><p class="links" style="margin-top:14px">{links_html(t["links"])}</p></div>')
        body += "</div></div></section>"
    body += '<section><div class="container"><h2>Legacy tools</h2><p class="section-intro">Tools from earlier research of the lab, no longer actively maintained.</p><div class="grid grid-3">'
    body += "".join(f'<div class="card"><h3>{escape(t["name"])}</h3><p>{escape(t["description"])}</p></div>' for t in tools["legacy"])
    body += "</div></div></section>"
    return body


FILTER_JS = """<script>
const f = document.getElementById('pub-filter');
f.addEventListener('input', () => {
  const q = f.value.trim().toLowerCase();
  document.querySelectorAll('.pub li').forEach(li => {
    li.style.display = !q || li.textContent.toLowerCase().includes(q) ? '' : 'none';
  });
  document.querySelectorAll('.year').forEach(y => {
    const any = [...y.querySelectorAll('li')].some(li => li.style.display !== 'none');
    y.style.display = any ? '' : 'none';
  });
});
</script>"""


def boa_search_url(profiles):
    """One BOA search over all current members, newest first."""
    from urllib.parse import quote
    query = " OR ".join(f"author_authority:{b['rp']}" for b in profiles)
    return f"https://boa.unimib.it/simple-search?query={quote(query)}&sort_by=dc.date.issued_dt&order=desc"


def build_publications(data):
    body = page_hero("Publications", 'Publications of LTA members from the last five years. Complete lists are available on <a href="#boa">BOA</a>, the institutional repository of the University of Milano-Bicocca.')
    body += '<section><div class="container"><div class="filter"><input type="search" id="pub-filter" placeholder="Filter by author, title, or venue" aria-label="Filter publications"></div>'
    years = sorted({p["year"] for p in data["publications"]}, reverse=True)
    for year in years:
        body += f'<div class="year"><h2>{year}</h2><ul class="pub">'
        for p in (p for p in data["publications"] if p["year"] == year):
            venue = f'<span class="venue">{escape(p["venue"])}</span>, {year}. ' if p.get("venue") else f"{year}. "
            body += (f'<li><span class="title">{escape(p["title"])}</span><span class="authors">{escape(p["authors"])}</span>'
                     f'{venue}<span class="links">{links_html(p["links"])}</span></li>')
        body += "</ul></div>"
    profiles = " · ".join(
        f'<a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv={b["id"]}">{escape(b["name"])}</a>'
        for b in data["boa_profiles"])
    body += (f'<p class="section-intro" id="boa"><a href="{escape(boa_search_url(data["boa_profiles"]))}">'
             f'All publications of LTA members on BOA</a>, newest first.</p>'
             f'<p class="section-intro">Publication lists on BOA of each member: {profiles}</p></div></section>{FILTER_JS}')
    return body


def build_project_site(site, out):
    """A small archive website for a research project, served at /<slug>/."""
    slug, short = site["slug"], site["short"]
    nav_items = [(p["file"], p["label"]) for p in site["pages"]] + [("../projects.html", "LTA ↗")]
    brand = (short, site.get("subtitle", ""))
    d = out / slug
    d.mkdir(parents=True, exist_ok=True)

    def hero(title, intro_html):
        return (f'<div class="page-hero"><div class="container"><p class="eyebrow project-eyebrow">{escape(site["tagline"])}</p>'
                f'<h1>{escape(title)}</h1><p>{intro_html}</p></div></div>')

    def para(p):
        if isinstance(p, dict):
            return "<ul>" + "".join(f"<li>{escape(x)}</li>" for x in p["list"]) + "</ul>"
        return f"<p>{escape(p)}</p>"

    def pages():
        facts = "".join(f'<li><b>{escape(f["label"])}:</b> {escape(f["value"])}</li>' for f in site["facts"])
        links = links_html(site.get("links", []), " · ")
        body = hero(site["title"], "Project website, archived by the Laboratory of Software Testing and Analysis (LTA).")
        body += '<section><div class="container prose">' + "".join(para(p) for p in site["overview"])
        if site.get("areas"):
            body += f'<p>{escape(site["areas_intro"])}</p></div><div class="container"><div class="grid grid-3">'
            body += "".join(f'<div class="card"><h3>{escape(a["title"])}</h3><p>{escape(a["text"])}</p></div>' for a in site["areas"])
            body += '</div></div><div class="container prose">'
        body += f'<h2>Project facts</h2><ul class="facts-list">{facts}</ul>'
        if links:
            body += f'<p class="links">{links}</p>'
        body += "</div></section>"
        yield "index.html", short, body

        if "people" in site:
            def plist(xs):
                return "".join(f'<li><strong>{escape(p["name"])}</strong><span>{escape(p["role"])}</span></li>' for p in xs)
            body = hero("People", "Researchers who worked on the project.")
            body += f'<section><div class="container"><h2>Members</h2><ul class="role-list">{plist(site["people"]["members"])}</ul>'
            body += f'<h2 style="margin-top:40px">Former members</h2><ul class="role-list">{plist(site["people"]["former"])}</ul></div></section>'
            yield "people.html", "People", body

        if "partners" in site:
            body = hero("Partners", "The research units of the project.")
            body += '<section><div class="container"><ul class="role-list">' + "".join(
                f"<li><strong>{escape(p)}</strong></li>" for p in site["partners"]) + "</ul></div></section>"
            yield "partners.html", "Partners", body

        pubs = site.get("publications")
        if isinstance(pubs, list):
            body = hero("Publications", "Publications produced within the project.")
            body += '<section><div class="container">'
            for year in sorted({p["year"] for p in pubs}, reverse=True):
                body += f'<div class="year"><h2>{year}</h2><ul class="pub">'
                for p in (p for p in pubs if p["year"] == year):
                    body += (f'<li><span class="title">{escape(p["title"])}</span><span class="authors">{escape(p["authors"])}</span>'
                             f'<span class="venue">{escape(p["venue"])}</span>, {year}. <span class="links">{links_html(p["links"])}</span></li>')
                body += "</ul></div>"
            body += "</div></section>"
            yield "publications.html", "Publications", body
        elif isinstance(pubs, dict):
            body = hero("Publications", "Papers produced within the project by the partners, and background papers of each research unit.")
            body += '<section><div class="container"><h2>Project papers</h2><ul class="pub plain">'
            body += "".join(f"<li>{escape(x)}</li>" for x in pubs["project"]) + "</ul>"
            body += '<h2 style="margin-top:48px">Background papers</h2>'
            for g in pubs["background"]:
                body += f'<h3 style="margin-top:28px">{escape(g["group"])}</h3><ul class="pub plain">'
                body += "".join(f"<li>{escape(x)}</li>" for x in g["items"]) + "</ul>"
            body += "</div></section>"
            yield "publications.html", "Publications", body

        if "meetings" in site:
            body = hero("Meetings", "Project meetings, agendas, and presentations.")
            body += '<section><div class="container">'
            for m in site["meetings"]:
                body += f'<article class="item"><div class="item-meta"><span class="period">{escape(m["where"])}</span></div><div><h3>{escape(m["title"])}</h3>'
                if m.get("files"):
                    body += f'<p class="links">{links_html(m["files"])}</p>'
                for s in m.get("sessions", []):
                    body += f'<p style="margin:14px 0 4px"><b>{escape(s["name"])}</b></p><ul class="talks">'
                    body += "".join(f'<li><a href="{escape(x["url"])}">{escape(x["label"])}</a></li>' for x in s["talks"]) + "</ul>"
                body += "</div></article>"
            body += "</div></section>"
            yield "meetings.html", "Meetings", body

        if "software" in site:
            body = hero("Software", "Tools and prototypes released by the project partners.")
            body += '<section><div class="container"><div class="grid grid-2">'
            body += "".join(f'<div class="card"><h3>{escape(s["name"])}</h3><p>{escape(s["text"])}</p>'
                            f'<p class="links" style="margin-top:12px"><a href="{escape(s["url"])}">Code</a></p></div>' for s in site["software"])
            body += "</div></div></section>"
            yield "software.html", "Software", body

    for filename, title, body in pages():
        full = f'{short} – {title}' if filename != "index.html" else site["title"]
        html = page(filename, title, f'{site["title"]}. A research project of LTA, University of Milano-Bicocca.', body,
                    nav_items=nav_items, prefix="../", brand=brand, full_title=full)
        (d / filename).write_text(html, encoding="utf-8")
        print("wrote", f"{out.name}/{slug}/{filename}")


# Old WordPress addresses (lta.disco.unimib.it) that must keep working once the domain points to this site.
REDIRECTS = {
    "Learn/index.html": "../learn/index.html",
    "learn/people-2/index.html": "../people.html",
    "learn/publications/index.html": "../publications.html",
    "gauss/partners/index.html": "../partners.html",
    "gauss/publications/index.html": "../publications.html",
    "gauss/meetings/index.html": "../meetings.html",
    "gauss/software/index.html": "../software.html",
    "people/index.html": "../people.html",
    "projects/index.html": "../projects.html",
    "tools/index.html": "../tools.html",
    "publications/index.html": "../publications.html",
    # personal pages of members on the old site (replaced by a copy of the site, see MIRRORS)
    "oliviero.riganelli/index.html": "https://oliviero.gitlab.io/",
}


STATIC_DIRS = ["gauss/files"]

# Personal sites of members served under this domain with their own address kept in the browser:
# path on this site -> address of the original site. The pages are copied at build time, so they
# follow the original site at every deploy (the workflow also rebuilds daily). If the original
# site cannot be reached, the redirect written by write_redirects stays in place.
MIRRORS = {
    "oliviero.riganelli": "https://oliviero.gitlab.io/",
}
SITE_URL = "https://lta.disco.unimib.it/"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "lta-site-builder"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def mirror_sites(out, fetch=fetch):
    for path, source in MIRRORS.items():
        try:
            html = fetch(source).decode("utf-8")
            files = {}
            # local assets referenced by the page (images, styles, scripts), e.g. img/portrait.jpg
            for ref in sorted(set(re.findall(r'(?:src|href)="([^"#?]+)"', html))):
                if re.match(r"^([a-z]+:|//|#|/)", ref) or ref.endswith((".html", "/")):
                    continue
                files[ref] = fetch(urllib.parse.urljoin(source, ref))
        except Exception as e:  # keep the redirect
            print(f"warning: could not mirror {source} ({e}); keeping the redirect for {path}/")
            continue
        here = f"{SITE_URL}{path}/"
        html = re.sub(r'<link rel="canonical"[^>]*>', "", html)
        html = html.replace("</head>", f'<link rel="canonical" href="{here}">\n</head>', 1)
        d = out / path
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(html, encoding="utf-8")
        for ref, data in files.items():
            f = d / ref
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(data)
        print("mirrored", source, "->", f"{out.name}/{path}/", f"({len(files)} assets)")


def write_redirects(out):
    for path, target in REDIRECTS.items():
        f = out / path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Redirecting…</title>
<meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{target}">
<meta name="robots" content="noindex"></head>
<body><p>This page has moved: <a href="{target}">continue</a>.</p></body></html>
""", encoding="utf-8")


PAGES = [
    ("index.html", "Home", "The Laboratory of Software Testing and Analysis (LTA) at the University of Milano-Bicocca studies software testing, program analysis, and AI for software engineering.", "home.yaml", build_home),
    ("people.html", "People", "Faculty, researchers, and students of the LTA lab at the University of Milano-Bicocca.", "people.yaml", build_people),
    ("projects.html", "Projects", "National and international research projects of the LTA lab.", "projects.yaml", build_projects),
    ("tools.html", "Tools", "Tools and datasets released by the LTA lab.", "tools.yaml", build_tools),
    ("publications.html", "Publications", "Publications of the LTA lab from the last five years.", "publications.yaml", build_publications),
    ("news.html", "News", "News and awards of the LTA lab.", "news.yaml", build_news),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", default="_site", help="output directory (default: _site)")
    out = ROOT / parser.parse_args().out
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(ROOT / "assets", out / "assets")
    (out / ".nojekyll").write_text("")
    for filename, title, description, datafile, builder in PAGES:
        html = page(filename, title, description, builder(load(datafile)))
        (out / filename).write_text(html, encoding="utf-8")
        print("wrote", out.name + "/" + filename)
    for f in sorted((ROOT / "data" / "sites").glob("*.yaml")):
        build_project_site(load("sites/" + f.name), out)
    write_redirects(out)
    mirror_sites(out)
    for d in STATIC_DIRS:  # files kept in the repository and served as they are
        shutil.copytree(ROOT / d, out / d, dirs_exist_ok=True)


if __name__ == "__main__":
    main()
