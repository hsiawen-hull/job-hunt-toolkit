# interview-panel-brief

An agent skill that helps a job candidate prepare for **their own** interview. Give it the
names on your interview invite; it researches each interviewer's public professional
background and builds a sourced, one-card-per-person PDF brief with prep notes.

Part of **job-hunt-toolkit**, alongside the `job-search` skill: that one takes you from your
background to a tailored resume, and this one prepares you for the panel once you have an
interview. Each works on its own.

Works with any LLM agent that can run web searches and Python. `SKILL.md` holds the
instructions (its name/description frontmatter follows the open Agent Skills format; agents
that don't use it can ignore it).

## Acceptable use

- Only for people named on an interview invite or schedule **you** received for your own
  candidacy, and only their professional background.
- Not for researching anyone else, finding contact details or locations, or identifying a
  person from partial information.

## What it will not do

The brief never includes contact details, personal or home addresses, any location other than
the office on the invite, photos, age, relatives, personal social media, politics, religion,
health, salary, or anything from breach or leaked data. The builder rejects common email and US
phone formats, any field the builder does not know (the template shows every allowed one) and any value of
the wrong type. That check is a
backstop: it misses other formats and cannot see locations. These limits are also written into
`SKILL.md`. Like any prose guardrail in an open-source repo they can be deleted, which is why
the template and builder are narrow by design.

## Data handling

- You are processing other people's personal data: collect the minimum, keep it local, and
  delete the sources, `panel.json` and the briefs when the hiring process ends. If the folder is
  synced, backed up or kept in version control, those copies need deleting too.
- Web searches send the names you search to your search provider. Don't upload briefs or
  notes to other third-party services.
- LinkedIn blocks automated access; the skill uses labeled search snippets instead and never
  works around the block.

## Requirements

- An agent with web search.
- Python 3.9+.
- WeasyPrint 70 or newer: `pip install "weasyprint>=70"` (needs Pango; see WeasyPrint's
  install docs for your OS).
- DejaVu or Liberation fonts (Arial works as a fallback).
- Optional: poppler-utils (`pdftoppm`) to preview pages as images.

## Usage

1. Ask your agent to research your interview panel; it follows `SKILL.md`.
2. It fills a copy of `templates/panel.json`, then builds the PDF:
   ```
   python3 scripts/build_panel_brief.py <work>/panel.json <work>/briefs/panel-brief.pdf
   ```
   Use absolute paths for `<work>`; the skill folder may be a read-only plugin cache.
3. To try it with the fictional "Example Corp" template:
   ```
   python3 scripts/build_panel_brief.py templates/panel.json /tmp/example/example.pdf
   ```

## How the builder handles untrusted text

Panel text is copied from web pages, so the builder treats it as hostile:

- every field is HTML-escaped; only `**bold**` and `*italic*` are converted after escaping;
- links must be `https://` with a host, otherwise they are shown as plain text;
- the PDF is rendered by WeasyPrint's Python API with a fetcher that allows `data:` URLs only,
  so nothing in the data can embed a local file in the PDF or make a network request;
- unknown keys, wrongly typed values and common email/phone formats are rejected;
- only the PDF is written (no HTML file); an existing PDF is never overwritten;
- other scripts can `import` the builder and call `build_html(panel)` to get the page as a string.

`tests/test_build_safety.py` builds a deliberately hostile panel file (local-file attachment
links, remote images and stylesheets, attribute-breaking URLs, `javascript:` links, an email,
a phone number and wrongly typed values) and checks that none of it gets through:

```
python3 tests/test_build_safety.py
```

## License

MIT. See `LICENSE`.
