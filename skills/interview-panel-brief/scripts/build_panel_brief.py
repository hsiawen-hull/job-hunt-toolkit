"""Build an interview panel brief PDF from a panel JSON file.

Usage: python3 build_panel_brief.py <panel.json> <out.pdf>

Writes the PDF only; no HTML file is kept. Refuses to overwrite an existing PDF: use a _v2/_v3
output name instead. Other scripts can import build_html(panel_dict) to get the rendered page
as a string (it validates first).

Safety (the JSON holds text copied from the web, so treat it as untrusted):
- every field is HTML-escaped; only **bold** and *italic* are supported, applied after escaping;
- links must be https:// URLs with a host, otherwise they are shown as plain text;
- the PDF is rendered with a fetcher that loads data: URLs only, so nothing in the JSON can pull
  a local file or a remote resource into the PDF or make a network request;
- the JSON may only use the keys in TOP_KEYS / PERSON_KEYS below (../templates/panel.json shows
  each of them), every value must have the expected type, and values that look like an email
  address or US-format phone number are rejected. That filter is a backstop, not a guarantee: it
  does not catch every format, so the ban on contact details and locations in SKILL.md still
  applies.

Requires Python 3.9+ and WeasyPrint >= 70 (pip install "weasyprint>=70").
"""
import html
import json
import pathlib
import re
import sys
import urllib.parse

STR_TOP = {"title", "subtitle", "company", "sources_checked", "note"}
STR_PERSON = {"slot", "name", "aka", "title", "caveat"}
TOP_KEYS = {"title", "subtitle", "company", "sources_checked", "schedule_columns", "schedule", "note", "people"}
PERSON_KEYS = {"slot", "name", "aka", "title", "linkedin", "background", "work", "prep", "caveat", "sources"}
REQUIRED_TOP = {"title", "people"}
REQUIRED_PERSON = {"name"}

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?<![\w/.-])(?:\+?\d{1,3}[\s.-]?)?(?:\(\d{3}\)|\d{3})[\s.-]\d{3}[\s.-]\d{4}(?![\w/.-])")
DEFAULT_NOTE = ("Public professional information only. Titles differ between sources, so the newest primary "
                "source is used and differences are noted. Where no LinkedIn URL could be found, the card links "
                "to a LinkedIn people search instead of a guessed address.")


def fail(msg):
    sys.exit(f"build_panel_brief: {msg}")


def walk_strings(value, where):
    if isinstance(value, str):
        yield where, value
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from walk_strings(v, f"{where}[{i}]")
    elif isinstance(value, dict):
        for k, v in value.items():
            yield from walk_strings(v, f"{where}.{k}")


def is_str_list(v):
    return isinstance(v, list) and all(isinstance(x, str) for x in v)


def validate(d):
    if not isinstance(d, dict):
        fail("top level must be a JSON object")
    unknown = set(d) - TOP_KEYS
    if unknown:
        fail(f"unknown top-level keys: {sorted(unknown)} (allowed: {sorted(TOP_KEYS)})")
    missing = REQUIRED_TOP - set(d)
    if missing:
        fail(f"missing top-level keys: {sorted(missing)}")
    for key in STR_TOP & set(d):
        if not isinstance(d[key], str):
            fail(f"'{key}' must be a string")
    if "schedule_columns" in d and not is_str_list(d["schedule_columns"]):
        fail("'schedule_columns' must be a list of strings")
    if "schedule" in d:
        if not isinstance(d["schedule"], list):
            fail("'schedule' must be a list of rows")
        for i, row in enumerate(d["schedule"]):
            if not is_str_list(row):
                fail(f"schedule[{i}] must be a list of strings")
    if not isinstance(d["people"], list) or not d["people"]:
        fail("'people' must be a non-empty list")
    for i, p in enumerate(d["people"]):
        if not isinstance(p, dict):
            fail(f"people[{i}] must be an object")
        unknown = set(p) - PERSON_KEYS
        if unknown:
            fail(f"people[{i}] has unknown keys: {sorted(unknown)} (allowed: {sorted(PERSON_KEYS)})")
        if REQUIRED_PERSON - set(p):
            fail(f"people[{i}] is missing 'name'")
        for key in STR_PERSON & set(p):
            if not isinstance(p[key], str):
                fail(f"people[{i}].{key} must be a string")
        if p.get("linkedin") is not None and not isinstance(p["linkedin"], str):
            fail(f"people[{i}].linkedin must be a string or null")
        for key in ("background", "work", "prep"):
            if key in p and not is_str_list(p[key]):
                fail(f"people[{i}].{key} must be a list of strings")
        if "sources" in p and not isinstance(p["sources"], list):
            fail(f"people[{i}].sources must be a list of [label, url] pairs")
        for j, s in enumerate(p.get("sources", [])):
            if not (isinstance(s, list) and len(s) == 2 and all(isinstance(x, str) for x in s)):
                fail(f"people[{i}].sources[{j}] must be [label, url]")
    for where, s in walk_strings(d, "panel"):
        if EMAIL_RE.search(s):
            fail(f"{where} looks like it contains an email address; contact details are not allowed")
        if PHONE_RE.search(s):
            fail(f"{where} looks like it contains a phone number; contact details are not allowed")


def text(s):
    """Escape, then allow **bold** and *italic* only."""
    s = html.escape(str(s or ""), quote=True)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", s)
    return s


def safe_url(u):
    """Return the URL if it is https with a host, else None."""
    if not isinstance(u, str):
        return None
    u = u.strip()
    try:
        p = urllib.parse.urlsplit(u)
    except ValueError:
        return None
    if p.scheme != "https" or not p.netloc or any(c in u for c in "\"'<> \n\r\t"):
        return None
    return u


def linkedin_url(u):
    """Return the URL only if it is an https link on linkedin.com, else None."""
    good = safe_url(u)
    if good is None:
        return None
    host = (urllib.parse.urlsplit(good).hostname or "").lower()
    return good if host == "linkedin.com" or host.endswith(".linkedin.com") else None


def link(u, label=None):
    good = safe_url(u)
    shown = html.escape(label if label is not None else str(u or ""), quote=True)
    if good is None:
        return shown
    return f'<a href="{html.escape(good, quote=True)}">{shown}</a>'


def ul(items):
    return "<ul>" + "".join(f"<li>{text(i)}</li>" for i in items) + "</ul>" if items else ""


def build_html(d):
    """Validate a panel dict and return the brief as an HTML string (nothing is written)."""
    validate(d)

    company = d.get("company", "")
    checked = d.get("sources_checked", "")

    def card(p):
        if p.get("linkedin") and linkedin_url(p["linkedin"]):
            li = link(p["linkedin"])
        else:
            q = urllib.parse.quote(f'{p["name"]} {company}'.strip())
            search = f"https://www.linkedin.com/search/results/people/?keywords={q}"
            li = "No profile URL found. " + link(search, f'Search LinkedIn for “{p["name"]} {company}”'.replace(" ”", "”"))
        srcs = "".join(f"<li>{html.escape(t)}: {link(u)}</li>" for t, u in p.get("sources", []))
        return f"""
<section class="person">
  <p class="slot">{text(p.get('slot'))}</p>
  <h2>{html.escape(p['name'])}</h2>
  {f'<p class="aka">{text(p["aka"])}</p>' if p.get('aka') else ''}
  <p class="title">{text(p.get('title'))}</p>
  <p class="li"><b>LinkedIn:</b> {li}</p>
  <h3>Background</h3>{ul(p.get('background', []))}
  {'<h3>Public work</h3>' + ul(p['work']) if p.get('work') else ''}
  <h3>Prep notes</h3>{ul(p.get('prep', []))}
  {f'<p class="caveat"><b>Caveat:</b> {text(p["caveat"])}</p>' if p.get('caveat') else ''}
  {f'<h3>Sources (checked {html.escape(checked)})</h3><ul class="src">' + srcs + '</ul>' if srcs else ''}
</section>"""

    cols = d.get("schedule_columns", ["When", "Interviewer", "Role"])
    rows = "".join("<tr>" + "".join(f"<td>{text(c)}</td>" for c in r) + "</tr>" for r in d.get("schedule", []))
    sched = (f'<table class="sched"><tr>{"".join(f"<th>{text(c)}</th>" for c in cols)}</tr>{rows}</table>'
             if rows else "")

    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{html.escape(d['title'])}</title><style>{CSS}</style></head><body>
<h1>{html.escape(d['title'])}</h1>
<p class="sub">{text(d.get('subtitle'))}</p>
{sched}
<p class="note">{text(d.get('note', DEFAULT_NOTE))}</p>
{''.join(card(p) for p in d['people'])}
</body></html>"""


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src = pathlib.Path(sys.argv[1]).resolve()
    out_pdf = pathlib.Path(sys.argv[2]).resolve()
    if out_pdf.suffix.lower() != ".pdf":
        fail("output must end in .pdf")
    if out_pdf.exists():
        fail(f"{out_pdf} exists; use a _v2 name instead of overwriting")

    try:
        from weasyprint import __version__ as wp_version
    except ImportError:
        fail('WeasyPrint is not installed: pip install "weasyprint>=70"')
    if int(wp_version.split(".")[0]) < 70:
        fail(f"WeasyPrint {wp_version} found; version 70 or newer is required")

    try:
        d = json.loads(src.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        fail(f"cannot read {src}: {e}")
    doc = build_html(d)

    data = render_pdf(doc)             # render fully in memory: a failed render writes nothing
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(out_pdf, "xb") as fh:  # O_EXCL: never overwrites, never follows a symlink
            fh.write(data)
    except FileExistsError:
        fail(f"{out_pdf} appeared while building; not overwritten")
    print(out_pdf)


def render_pdf(html_str):
    """Render HTML to PDF bytes. Only data: URLs are fetched, so no local file or network
    resource can be read, embedded or requested, whatever the HTML says."""
    from weasyprint import HTML
    from weasyprint.urls import URLFetcher
    fetcher = URLFetcher(allowed_protocols={"data"}, allow_redirects=False)
    return HTML(string=html_str, base_url=None, url_fetcher=fetcher).write_pdf()


CSS = """
@page { size: Letter; margin: 0.7in 0.75in; @bottom-right { content: counter(page) " / " counter(pages); font-size: 8pt; color: #777; } }
body { font-family: "DejaVu Sans", "Liberation Sans", Arial, sans-serif; font-size: 9.6pt; color: #222; line-height: 1.42; }
h1 { font-size: 19pt; color: #b4161b; margin: 0 0 2pt; }
.sub { color: #555; margin: 0 0 10pt; }
table.sched { border-collapse: collapse; width: 100%; margin: 6pt 0 12pt; font-size: 9pt; }
table.sched th, table.sched td { border-bottom: 1px solid #ddd; padding: 4pt 6pt; text-align: left; }
table.sched th { background: #f3f3f3; }
.person { border-top: 2.5pt solid #b4161b; padding-top: 6pt; margin-top: 14pt; }
.slot { font-size: 8.5pt; font-weight: bold; color: #b4161b; text-transform: uppercase; letter-spacing: .04em; margin: 0; }
h2 { font-size: 14pt; margin: 2pt 0 0; }
.aka { color: #666; font-style: italic; margin: 0; }
.title { font-weight: bold; margin: 3pt 0; }
.li { margin: 3pt 0 4pt; word-break: break-all; }
h3 { font-size: 10pt; margin: 7pt 0 2pt; color: #333; }
ul { margin: 0 0 0 14pt; padding: 0; }
li { margin: 1.5pt 0; }
ul.src li { font-size: 8pt; color: #555; word-break: break-all; }
.caveat { background: #fff6e0; border-left: 3px solid #d79a00; padding: 4pt 6pt; font-size: 8.8pt; }
a { color: #1a5aa6; text-decoration: none; }
.note { font-size: 8.5pt; color: #555; }
"""

if __name__ == "__main__":
    main()
