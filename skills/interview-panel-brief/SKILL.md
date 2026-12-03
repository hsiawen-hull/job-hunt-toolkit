---
name: interview-panel-brief
description: Prepare for your own job interview by researching the interviewers named on an invite or schedule you received, using public professional sources only, and building a sourced one-card-per-person PDF brief. Use when the user pastes their interview panel ("who am I meeting", "research my panel", "second-round interview with …"). Not for researching anyone who is not on the user's own interview panel.
---

# Interview panel brief

## Purpose and limits

This skill helps a candidate prepare for **their own** interview: who is on the panel, what
each person works on, and how to connect the candidate's experience to them. It researches
only the people named on an interview invite or schedule the user received for their own
candidacy, and only their professional background.

Do not use it to research people outside that panel, to find someone's contact details,
location or personal life, or to identify a person from partial information. That includes
recruiters or hiring managers who are not on the invite, former colleagues, and anyone the
user just wants to "look up". If the request drifts there, stop and say so.

**Before any research**, have the invite or schedule: the user pastes or shares it, or states
that they received it and gives the employer, role and interview date. Record that in the
working folder's log. Without an interview context, don't start. A panel is a handful of
people; if the list is much longer than a plausible panel, ask why before going further.

You are handling other people's personal data. Collect the minimum needed for the interview,
keep it local, and delete it when the hiring process ends (§7).

## Working folder

Use one folder per interview process, for example:

```
<work>/
  log.md        the invite details (§1) and decisions
  sources/      saved pages and research notes (same limits as the brief, §4)
  panel.json    the brief's data (filled-in copy of templates/panel.json)
  briefs/       generated PDFs
```

If the user's workspace has its own folder or logging conventions, follow those instead.
Use an absolute path for `<work>`: the builder runs from the skill folder, which may be a
plugin cache.

**With the job-search skill.** This skill is the companion to `job-search`. When that skill's
working folder exists, use `interviews/<company>-<round>/` inside it as `<work>`, and take the
job posting and the submitted resume from its `applications/<company>/` folder for the prep
notes (§5) and the user's public record from its `background/` folder (§2, step 5). Without
it, ask the user for the posting and their resume.

## 1. Take the panel as given

- Record each name exactly as the user gave it, plus the employer, interview length, order,
  date and time if known. Don't hold the work for missing times; put "date and time to
  confirm" in the slot.
- The employer on the invite is the anchor for all research (§3).

## 2. Research each person (public professional information only)

Work in this order and save what you read to `<work>/sources/` as you go. Save only the
professional content you need; the §4 limits apply to `sources/` and your notes as well as the
brief, so trim anything else out before saving.

1. **The employer's own pages first:** team and leadership pages, company bios, blogs, press
   releases, and the speaker and agenda pages of the company's own events (find them from its
   events listing).
2. **Recent public work:** conference talks, podcasts, trade-press interviews, reports they
   presented. Prefer items from the last two years; note the date on each.
3. **Search summaries are leads, not sources.** Label anything seen only in a search snippet
   "(search summary)" on the card.
4. **Titles drift.** When sources disagree, use the newest primary source and say so in the
   caveat.
5. **Connections to the user:** if the user has shared their own public record (talks,
   events), note shared events or sessions. A shared event is a good opener, not a credential.

## 3. When a name doesn't resolve

- Search the exact spelling with the invite's employer, then **at most five** variants (a
  dropped or swapped vowel, full and short forms of the first name, compound surnames split or
  joined), always with that employer.
- Ask the user once to confirm the spelling from the invite. Invites can themselves be
  misspelled; one missing or extra vowel in a surname is a common cause.
- A near match is a **possible lead**, labeled as such, until two independent sources agree.
- **Career history:** use the employer's pages, the person's own published bios (talks,
  articles, event pages) and professional-profile search snippets, labeled. **Never use
  people-search, background-check or contact-data sites** (or their search snippets): they
  carry age, home location, relatives and phone numbers, which this skill must not collect.
  If a search result comes from one, skip it. A primary employer page is needed for
  "confirmed"; two independent professional sources make it "likely".
- **Former employers:** search a former employer only after a source already ties the person
  to the invite's employer (a professional profile snippet or bio listing that employer), and
  only to explain their current title or how long they have held it. Never use a former employer to
  find a match in the first place.
- Check previous years' events before saying someone has no public footprint. Many managers
  and non-technical staff have none; say what that implies for the interview.
- **Stop rule.** If the confirmed spelling plus five variants finds nothing tied to the
  invite's employer, stop. Write "not found; confirm title with the recruiter" on the card. Do
  not widen the search to other employers, other people with the name, or open-ended "who is
  this" searching. If the only candidate match looks like a private individual with no
  professional footprint, stop and do not build a timeline.

## 4. What never goes in the brief, the notes or `sources/`

- Contact details: email addresses, phone numbers, personal or home addresses.
- Location of any kind, other than the office or site named on the invite.
- Photos, age or birth year, education beyond degree and institution, relatives, personal
  social-media accounts, politics, religion, health, salary or compensation.
- Anything from breach dumps, paste sites or leaked data.
- Anything not tied to the person's work.

The builder also rejects common email and US phone formats, any field it does not know (the
template shows every allowed field) and any value of the wrong type. That is a backstop, not a filter you can rely on: it misses other
phone and address formats and cannot see locations. Keeping these out is on you.

Other limits:

- **LinkedIn blocks automated fetches** (HTTP 999). Don't retry or work around it. Use search
  snippets, labeled, and give the profile URL if a snippet shows it; otherwise the builder
  links a LinkedIn people search. Never guess a profile address.
- **Data sent elsewhere:** web searches send the names you search to the search provider. Don't
  upload the brief, the notes or the names to any other third-party service (shared documents,
  paste sites, public pages) unless the user asks.

## 5. Prep notes: tie each person to the job

For each card, map the person's focus to the job posting (and the resume the user submitted
for it): what they will probe, which of the user's experiences fits them, and one or two
likely questions. Research and engineering staff
→ technical depth; executives → strategy, partnerships, "why us, first 90 days"; managers
→ how the role fits the team and how they measure success.

## 6. Build the PDF

1. Copy `templates/panel.json` to `<work>/panel.json` and fill it in. All fields are plain
   text; `**bold**` and `*italic*` are the only formatting. Links must be `https://` URLs.
2. From the skill folder, run:
   ```
   python3 scripts/build_panel_brief.py <work>/panel.json <work>/briefs/panel-brief.pdf
   ```
   It escapes every field, renders with no access to local files or the network, and refuses
   to overwrite an existing PDF. It writes the PDF only, no HTML file. Revisions go to
   `_v2`, `_v3`, … .
3. Look at the result before reporting: open the PDF, or render pages with
   `pdftoppm -r 55 -png` if poppler is installed.
4. The PDF is generated: edit `panel.json` and rebuild, never hand-edit.

## 7. Report, then clean up

- Report per person: confirmed title (with source), the one or two things that matter most for
  the interview, and anything unresolved. List sources as links. Flag what came only from
  search summaries.
- **Retention:** keep the brief, notes and saved pages local. When the hiring process ends
  (offer accepted or declined, or rejection), delete `<work>/sources/`, `log.md`, `panel.json` and the
  briefs. Remind the user of this when the process wraps up.
- **Copies elsewhere:** if the working folder is synced, backed up or snapshotted (a git
  history, a backup job, a cloud sync), deleting the folder does not delete those copies. Keep
  the working folder out of them, or remove it from them too, and tell the user which copies
  remain.
