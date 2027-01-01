#!/usr/bin/env python3
"""Build the Africa Contract Footprints landing page + blog (stdlib only).

Reads:
  scripts/site_templates/home.html, post.html, blog_index.html
  blog_src/*.md                      (blog post sources, see blog_src/README.md)
  data/releases/v0.9.30/data.json   (stats + latest projects + hero choropleth)
  data/releases/v0.9.30/countries.csv (country display names, if present)
  data/geo/africa_countries.geojson  (hero SVG outlines)

Writes (committed; deployment serves static files as-is):
  index.html              landing page at server root
  blog/index.html         post listing
  blog/<slug>/index.html  one page per post

Run:  python3 scripts/build_site.py
"""
import csv
import html
import json
import re
import shutil
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TPL = ROOT / "scripts" / "site_templates"
BLOG_SRC = ROOT / "blog_src"
BLOG_OUT = ROOT / "blog"
DATA_JSON = ROOT / "data" / "releases" / "v0.9.30" / "data.json"
COUNTRIES_CSV = ROOT / "data" / "releases" / "v0.9.30" / "countries.csv"
GEOJSON = ROOT / "data" / "geo" / "africa_countries.geojson"
SKIP_SRC = {"README.md"}  # writing guide only, not a post


# ---------------- markdown (deliberate subset, see blog_src/README.md) ------
def inline(text: str) -> str:
    """Escape HTML, then apply code spans, images, links, bold, italic."""
    esc = html.escape(text)
    tokens = []

    def stash(fragment: str) -> str:
        tokens.append(fragment)
        return f"\x00{len(tokens) - 1}\x00"

    def fmt(part: str) -> str:
        out = []
        for i, piece in enumerate(re.split(r"`([^`]+)`", part)):
            if i % 2 == 1:
                out.append(f"<code>{piece}</code>")
                continue
            piece = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", piece)
            piece = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", piece)
            piece = re.sub(r"(?<![\w])_([^_\n]+)_(?![\w])", r"<em>\1</em>", piece)
            out.append(piece)
        return "".join(out)

    esc = re.sub(
        r"!\[([^\]]*)\]\(([^)\s]+)\)",
        lambda m: stash(f'<img alt="{m.group(1)}" src="{m.group(2)}">'),
        esc,
    )
    esc = re.sub(
        r"\[([^\]]+)\]\(([^)\s]+)\)",
        lambda m: stash(f'<a href="{m.group(2)}">{fmt(m.group(1))}</a>'),
        esc,
    )
    result = fmt(esc)
    for i, fragment in enumerate(tokens):
        result = result.replace(f"\x00{i}\x00", fragment)
    return result


def md_to_html(md: str) -> str:
    lines = md.splitlines()
    blocks, para, list_items, list_tag = [], [], [], None
    in_code, code_buf = False, []

    def flush_para():
        if para:
            blocks.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    def flush_list():
        nonlocal list_tag
        if list_items:
            items = "".join(f"<li>{inline(i)}</li>" for i in list_items)
            blocks.append(f"<{list_tag}>{items}</{list_tag}>")
            list_items.clear()
            list_tag = None

    def flush_all():
        flush_para(); flush_list()

    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        stripped = line.strip()
        if in_code:
            if stripped.startswith("```"):
                blocks.append('<pre tabindex="0" role="region" aria-label="Scrollable code example"><code>' + html.escape("\n".join(code_buf)) + "</code></pre>")
                code_buf, in_code = [], False
            else:
                code_buf.append(line)
            i += 1
            continue
        if stripped.startswith("```"):
            flush_all(); in_code = True; i += 1; continue
        if not stripped:
            flush_all(); i += 1; continue
        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            flush_all()
            level = len(m.group(1))
            blocks.append(f"<h{level}>{inline(m.group(2).strip())}</h{level}>")
            i += 1; continue
        if re.match(r"^(\*\*\*+|---+|___+)$", stripped):
            flush_all(); blocks.append("<hr>"); i += 1; continue
        if stripped.startswith(">"):
            flush_all()
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            blocks.append("<blockquote><p>" + inline(" ".join(q.strip() for q in quote)) + "</p></blockquote>")
            continue
        m = re.match(r"^[-*+]\s+(.*)$", stripped)
        if m:
            flush_para()
            if list_tag != "ul":
                flush_list(); list_tag = "ul"
            list_items.append(m.group(1)); i += 1; continue
        m = re.match(r"^\d+[.)]\s+(.*)$", stripped)
        if m:
            flush_para()
            if list_tag != "ol":
                flush_list(); list_tag = "ol"
            list_items.append(m.group(1)); i += 1; continue
        flush_list()
        para.append(stripped)
        i += 1
    if in_code:
        blocks.append('<pre tabindex="0" role="region" aria-label="Scrollable code example"><code>' + html.escape("\n".join(code_buf)) + "</code></pre>")
    flush_all()
    return "\n".join(blocks)


def plain_text(md: str, limit: int = 200) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md)
    text = re.sub(r"[#>*_`\-]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[: limit - 1].rsplit(" ", 1)[0] + "…"


def parse_post(path: Path):
    raw = path.read_text(encoding="utf-8")
    meta, body = {}, raw
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", raw, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip().lower()] = v.strip().strip('"').strip("'")
        body = m.group(2)
    if not meta.get("title"):
        raise SystemExit(f"{path}: missing front-matter 'title:' — see blog_src/README.md")
    if not meta.get("date"):
        raise SystemExit(f"{path}: missing front-matter 'date: YYYY-MM-DD'")
    tags = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
    first_para = next((p for p in re.split(r"\n\s*\n", body) if p.strip() and not p.strip().startswith("#")), "")
    return {
        "slug": path.stem,
        "title": meta["title"],
        "date": meta["date"],
        "author": meta.get("author", ""),
        "tags": tags,
        "excerpt": meta.get("excerpt") or plain_text(first_para, 200),
        "body_html": md_to_html(body),
    }


def pretty_date(iso: str) -> str:
    try:
        return date.fromisoformat(iso[:10]).strftime("%d %B %Y")
    except ValueError:
        return iso


# ---------------- dataset-derived landing content ---------------------------
def country_names():
    names = {}
    if COUNTRIES_CSV.exists():
        with COUNTRIES_CSV.open(newline="", encoding="utf-8") as f:
            for row in csv.reader(f):
                if len(row) >= 2 and row[0] and row[0] != "iso3":
                    names[row[0]] = row[1]
    return names


def stats_cards(data):
    stats = [
        (len(data["projects"]), "projects documented"),
        (len({p["country_iso3"] for p in data["projects"]}), "countries covered"),
        (len(data["organizations"]), "organizations tracked"),
        (len(data["sources"]), "sources linked"),
    ]
    return "\n".join(
        f'<div class="stat"><b data-count="{n}">{n}</b><span>{label}</span></div>' for n, label in stats
    )


def latest_projects_cards(data, limit=3):
    names = country_names()
    recent = sorted(data["projects"], key=lambda p: (p.get("created_at") or "", p["id"]), reverse=True)[:limit]
    cards = []
    for p in recent:
        country = names.get(p["country_iso3"], p["country_iso3"])
        summary = html.escape(plain_text(p.get("summary") or "", 150))
        added = pretty_date(p.get("created_at") or "")
        cards.append(
            f'<a class="card" href="/app/#project={html.escape(p["id"])}">'
            f"<h3>{html.escape(p['canonical_name'])}</h3>"
            f"<p>{summary}</p>"
            f'<div class="meta">Country: {html.escape(country)}<br>'
            f'<span class="badge">{html.escape(p["country_iso3"])}</span>'
            f'<span class="badge">{html.escape(p.get("sectors") or "-")}</span>'
            f'<span class="badge">{html.escape(p.get("status") or "-")}</span>'
            f'<span class="badge {html.escape(p.get("location_precision") or "")}">{html.escape(p.get("location_precision") or "-")}</span>'
            f"<br>Added {added}</div>"
            f'<span class="go">See the evidence →</span></a>'
        )
    return "\n".join(cards)


def count_color(n: int) -> str:
    for threshold, color in [(15, "#0b6b3a"), (10, "#4f9e63"), (6, "#7fb98a"), (3, "#a9cfae"), (1, "#cfe3d0")]:
        if n >= threshold:
            return color
    return "#eef2ef"


def hero_svg(data):
    geo = json.loads(GEOJSON.read_text(encoding="utf-8"))
    counts = {}
    for p in data["projects"]:
        counts[p["country_iso3"]] = counts.get(p["country_iso3"], 0) + 1
    # lon -28..60, lat -38..41 -> viewBox 880x790 (decorative simplification)
    def x(lon): return round((lon + 28) / 88 * 880, 1)
    def y(lat): return round((41 - lat) / 79 * 790, 1)

    def ring_path(ring, step=4):
        pts = ring[::step]
        if pts[-1] != ring[-1]:
            pts.append(ring[-1])
        return "M" + "L".join(f"{x(lon)},{y(lat)}" for lon, lat in pts) + "Z"

    paths = []
    for f in geo["features"]:
        iso = f["properties"].get("iso3", "")
        polys = f["geometry"]["coordinates"] if f["geometry"]["type"] == "MultiPolygon" else [f["geometry"]["coordinates"]]
        d = "".join(ring_path(ring) for poly in polys for ring in poly)
        paths.append(
            f'<path d="{d}" fill="{count_color(counts.get(iso, 0))}" stroke="#ffffff" stroke-width="1.2">'
            f"<title>{html.escape(f['properties'].get('name', iso))}: {counts.get(iso, 0)} projects</title></path>"
        )
    return ('<svg viewBox="0 0 880 790" role="img" '
            'aria-label="Map of Africa shaded by number of documented projects per country">'
            + "".join(paths) + "</svg>")


# ---------------- blog cards -------------------------------------------------
def post_card(post, heading="h3"):
    tags = "".join(f'<span class="tag">{html.escape(t)}</span>' for t in post["tags"])
    return (
        f'<a class="card" href="/blog/{post["slug"]}/">'
        f"<{heading}>{html.escape(post['title'])}</{heading}>"
        f"<p>{html.escape(post['excerpt'])}</p>"
        f'<div class="meta">{pretty_date(post["date"])}{" · " + tags if tags else ""}</div>'
        f'<span class="go" style="color:var(--accent);font-weight:600;font-size:14px">Read →</span></a>'
    )


def main():
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    tpl_dir = TPL

    posts = []
    if BLOG_SRC.exists():
        for path in sorted(BLOG_SRC.glob("*.md")):
            if path.name in SKIP_SRC or path.name.startswith("_"):
                continue
            posts.append(parse_post(path))
    posts.sort(key=lambda p: p["date"], reverse=True)

    # blog outputs; remove stale generated post dirs for deleted sources
    BLOG_OUT.mkdir(exist_ok=True)
    slugs = {p["slug"] for p in posts}
    for child in BLOG_OUT.iterdir():
        if child.is_dir() and child.name not in slugs and child.name != "images":
            shutil.rmtree(child)
    post_tpl = (tpl_dir / "post.html").read_text(encoding="utf-8")
    for post in posts:
        author = f" · {html.escape(post['author'])}" if post["author"] else ""
        tags_html = '<p class="tags">' + "".join(
            f'<span class="tag">{html.escape(t)}</span>' for t in post["tags"]) + "</p>" if post["tags"] else ""
        page = (post_tpl
                .replace("__TITLE__", html.escape(post["title"]))
                .replace("__EXCERPT_ESCAPED__", html.escape(post["excerpt"], quote=True))
                .replace("__SLUG__", post["slug"])
                .replace("__DATE_ISO__", post["date"][:10])
                .replace("__DATE_PRETTY__", pretty_date(post["date"]))
                .replace("__AUTHOR__", author)
                .replace("__TAGS_HTML__", tags_html)
                .replace("__BODY__", post["body_html"]))
        out_dir = BLOG_OUT / post["slug"]
        out_dir.mkdir(exist_ok=True)
        (out_dir / "index.html").write_text(page, encoding="utf-8")

    blog_index = (tpl_dir / "blog_index.html").read_text(encoding="utf-8").replace(
        "__POST_CARDS__",
        "\n".join(post_card(p, "h2") for p in posts) or '<div class="card"><h2>First pieces soon</h2><p>Writing is on its way.</p></div>')
    (BLOG_OUT / "index.html").write_text(blog_index, encoding="utf-8")

    home = (tpl_dir / "home.html").read_text(encoding="utf-8")
    home = (home
            .replace("__STATS_CARDS__", stats_cards(data))
            .replace("__LATEST_PROJECTS__", latest_projects_cards(data))
            .replace("__LATEST_POSTS__",
                     "\n".join(post_card(p) for p in posts[:3])
                     or '<div class="card"><h3>First pieces soon</h3><p>Writing is on its way.</p></div>')
            .replace("__HERO_SVG__", hero_svg(data)))
    (ROOT / "index.html").write_text(home, encoding="utf-8")
    print(f"built: index.html, blog/index.html, {len(posts)} post(s): " + ", ".join(p["slug"] for p in posts))


if __name__ == "__main__":
    main()
