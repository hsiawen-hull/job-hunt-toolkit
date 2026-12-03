"""Safety tests for build_panel_brief.py. Run: python3 tests/test_build_safety.py

Builds briefs from hostile JSON and checks that:
- no local file is embedded in the PDF (no /EmbeddedFile, canary text absent);
- no network request is made while building (local listener gets no hits);
- the renderer itself blocks fetches: raw, unescaped hostile HTML passed straight to
  render_pdf() embeds nothing and requests nothing (so the test fails if the fetcher is removed);
- injected HTML and non-https links are rendered as text, not markup;
- contact details, unknown keys and wrongly typed values are rejected, each with its own message;
- no HTML file is written, only the PDF;
- existing outputs are never overwritten and no temporary files are written;
- the shipped template builds.
"""
import http.server
import importlib.util
import json
import pathlib
import subprocess
import sys
import tempfile
import threading
import zlib
import re

HERE = pathlib.Path(__file__).resolve().parent
BUILDER = HERE.parent / "scripts" / "build_panel_brief.py"
CANARY = "CANARY-7f3a9c-do-not-embed"


def load_builder():
    spec = importlib.util.spec_from_file_location("build_panel_brief", BUILDER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run(json_path, pdf_path):
    return subprocess.run([sys.executable, str(BUILDER), str(json_path), str(pdf_path)],
                          capture_output=True, text=True)


def pdf_text_streams(pdf_bytes):
    out = [pdf_bytes]
    for m in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", pdf_bytes, re.S):
        try:
            out.append(zlib.decompress(m.group(1)))
        except zlib.error:
            pass
    return b"\n".join(out)


def main():
    hits = []

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            hits.append(self.path)
            self.send_response(404)
            self.end_headers()

        def log_message(self, *a):
            pass

    srv = http.server.HTTPServer(("127.0.0.1", 0), H)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()

    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        canary = tmp / "canary.txt"
        canary.write_text(CANARY)
        hostile = {
            "title": "Hostile <script>x</script>",
            "subtitle": f'<img src="http://127.0.0.1:{port}/sub.png">',
            "schedule": [[f'<a rel="attachment" href="file://{canary}">x</a>', "n", "r"]],
            "people": [{
                "name": "Test Person",
                "slot": f'<img src="http://127.0.0.1:{port}/slot.png">',
                "title": f'<a rel="attachment" href="file://{canary}">t</a>',
                "linkedin": f'https://x" rel="attachment" href="file://{canary}',
                "background": [f'<a rel="attachment" href="file://{canary}">bg</a>', "**bold** and *italic*"],
                "prep": [f'<link rel="stylesheet" href="http://127.0.0.1:{port}/x.css">'],
                "caveat": f'<object data="file://{canary}"></object>',
                "sources": [["file link", f"file://{canary}"], ["js", "javascript:alert(1)"],
                            ["remote", f"http://127.0.0.1:{port}/src"], ["ok", "https://example.com/a"],
                            ["padded", "  https://example.com/b "]],
            }],
        }
        j = tmp / "hostile.json"
        j.write_text(json.dumps(hostile))
        outdir = tmp / "briefs"
        pdf = outdir / "hostile.pdf"
        r = run(j, pdf)
        if r.returncode != 0:
            failures.append(f"hostile build failed: {r.stderr.strip()}")
        else:
            raw = pdf.read_bytes()
            body = pdf_text_streams(raw)
            if b"/EmbeddedFile" in raw:
                failures.append("PDF contains /EmbeddedFile")
            if CANARY.encode() in body:
                failures.append("canary file content found in PDF")
            if list(tmp.rglob("*.html")):
                failures.append(f"HTML file written: {[str(f) for f in tmp.rglob('*.html')]}")
            html_out = load_builder().build_html(hostile)
            for bad in ("<script", "<img", "<object", "<link", 'href="file:', 'href="javascript:', f'href="http://127.0.0.1'):
                if bad in html_out:
                    failures.append(f"raw markup survived in HTML: {bad}")
            if "<b>bold</b>" not in html_out or "<i>italic</i>" not in html_out:
                failures.append("**bold** / *italic* not converted")
            if 'href="https://example.com/a"' not in html_out:
                failures.append("valid https link was not kept")
            if 'href="https://example.com/b"' not in html_out:
                failures.append("https link with surrounding spaces was not kept")

        # A non-LinkedIn profile URL must not render under the "LinkedIn" label.
        other = {"title": "t", "people": [{"name": "Jane Example", "linkedin": "https://social.example.net/jane"},
                                          {"name": "Sam Sample", "linkedin": "https://www.linkedin.com/in/sam-sample"}]}
        out = load_builder().build_html(other)
        if "social.example.net" in out:
            failures.append("non-LinkedIn URL rendered as a LinkedIn link")
        if 'href="https://www.linkedin.com/in/sam-sample"' not in out:
            failures.append("valid linkedin.com profile URL was not kept")

        # The renderer on its own, fed raw unescaped HTML: only the fetcher stands between this and
        # a local-file attachment or a network request.
        raw_html = f"""<!doctype html><html><head>
<link rel="stylesheet" href="http://127.0.0.1:{port}/raw.css">
<style>@import url("http://127.0.0.1:{port}/import.css");</style></head><body>
<img src="http://127.0.0.1:{port}/raw.png"><img src="file://{canary}">
<a rel="attachment" href="file://{canary}">attach</a><p>raw render</p></body></html>"""
        raw = load_builder().render_pdf(raw_html)
        if b"/EmbeddedFile" in raw:
            failures.append("render_pdf embedded a local file from raw HTML")
        if CANARY.encode() in pdf_text_streams(raw):
            failures.append("render_pdf pulled canary content from raw HTML")

        def expect_rejected(label, value, message):
            jj = tmp / f"{label}.json"
            jj.write_text(json.dumps(value))
            r = run(jj, tmp / f"{label}.pdf")
            if r.returncode == 0 or "Traceback" in r.stderr or message not in r.stderr:
                failures.append(f"{label} was not rejected with '{message}': {r.stderr.strip()[-160:]}")

        expect_rejected("email", {"title": "t", "people": [{"name": "n", "background": ["reach me at someone@example.com"]}]},
                        "email address")
        expect_rejected("phone", {"title": "t", "people": [{"name": "n", "background": ["call (555) 123-4567"]}]},
                        "phone number")

        bad_types = {
            "title_number": {"title": 5, "people": [{"name": "n"}]},
            "name_number": {"title": "t", "people": [{"name": 7}]},
            "schedule_row_string": {"title": "t", "schedule": ["abc"], "people": [{"name": "n"}]},
            "columns_string": {"title": "t", "schedule_columns": "abc", "people": [{"name": "n"}]},
            "sources_string": {"title": "t", "people": [{"name": "n", "sources": "https://example.com"}]},
            "linkedin_number": {"title": "t", "people": [{"name": "n", "linkedin": 3}]},
        }
        for label, value in bad_types.items():
            expect_rejected(label, value, "must be")
        expect_rejected("unknown", {"title": "t", "people": [{"name": "n", "home_address": "x"}]}, "unknown keys")

        r = run(HERE.parent / "templates" / "panel.json", tmp / "template.pdf")
        if r.returncode != 0:
            failures.append(f"shipped template did not build: {r.stderr.strip()[-160:]}")

        before = pdf.read_bytes() if pdf.exists() else None
        r = run(j, pdf)
        if r.returncode == 0 or (before is not None and pdf.read_bytes() != before):
            failures.append("existing PDF was overwritten")
        leftovers = [str(f) for f in tmp.rglob("*.tmp")]
        if leftovers:
            failures.append(f"temporary files left behind: {leftovers}")

    srv.shutdown()
    if hits:
        failures.append(f"network requests made during build: {hits}")

    if failures:
        print("FAIL")
        for f in failures:
            print(" -", f)
        sys.exit(1)
    print("PASS: no embedded files, no network fetches (builder and raw renderer), markup escaped, contact data, "
          "unknown keys and bad types rejected with their messages, no HTML file, no overwrite, no temp files, "
          "template builds")


if __name__ == "__main__":
    main()
