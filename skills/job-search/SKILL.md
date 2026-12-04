---
name: job-search
description: Run the user's own job search in four steps - take in their resume and background, ask for example roles they want, search employers' career sites for matching openings (including location and remote/hybrid/in-person fit) and refine the list with them, then tailor a resume (and cover letter if asked) to the chosen role. Use when the user says "job search", "find me roles", "tailor my resume for …", or brings a job posting. Pairs with interview-panel-brief once an interview is scheduled.
---

# Job search

Four steps, in order, then a hand-off when an interview comes. Each step ends with the user's
confirmation before the next starts. If the user arrives mid-way (for example with a posting
already chosen), confirm that the earlier steps' outputs exist, then start at the step they
need.

This skill is for the user's **own** job search. It works with the companion skill
`interview-panel-brief` (§5): this one gets the user to an interview; that one prepares them
for the people on the panel.

## Working folder

Use one folder for the whole search, kept across applications:

```
<work>/
  log.md                        decisions, corrections, claims inventory, target profile
  background/                   resume(s), work notes, public record the user shares
  roles/                        example postings, raw search results, dated search notes
  applications/<company>/       the posting, resume and cover-letter drafts, built files
  interviews/<company>-<round>/ working folder for interview-panel-brief
```

If the user's workspace has its own folder or logging conventions, follow those instead.
Log every step, user correction and decision as it happens. Keep everything local: never
publish, upload, email or post resumes or background material, or put them in shared
documents or hosted pages, unless the user asks.

**The user acts; you prepare.** Never submit an application, create or sign in to a
careers-site account, fill in an application form, message or email a recruiter or employer,
or reply to an interview invite. Hand the user the files and the link; they apply.

## 1. Resume and background

1. Get the current resume (keep a copy in `background/`, leave the original) and anything else
   the user offers: work notes, LinkedIn text, talks, awards, publications, project lists.
2. Build a **claims inventory** in the log: each role, dates, accomplishment, number, tool,
   certification, award and public appearance, marked `confirmed` or `to confirm`. Only the
   user confirms an item. Something you find yourself (an event listing, an old bio, a press
   release) stays `to confirm` until the user says it is right and may be used.
3. Ask, in one batch, about anything ambiguous: exact dates, titles, whether a skill was
   hands-on or directed, whether numbers can be published, work authorization, travel limits.
4. Note what the user wants to emphasize, avoid, or never claim, and any phrasing rules they set.

The inventory is the only source for claims from here on. Nothing goes on a resume that is
not in it.

## 2. Ask for example roles

Ask the user for 2–5 examples of roles they want: posting links or pasted text, titles,
target companies, and any limits (level, salary floor, clearance, travel, start date). For
each example ask what draws them to it and what would rule a role out.

**Location and work mode** (ask every time; they often decide fit):

- Where the candidate is based (city or region is enough) and whether relocation is possible.
- Acceptable work modes, in order of preference: remote, hybrid, in person.
- For hybrid and in person: the longest acceptable commute (minutes or miles) and how many
  office days a week are acceptable.
- For remote: any limits on which states or countries count (remote roles are often restricted
  to certain states, time zones or a country), and willingness to travel to an office or for
  onboarding.

**Early-career candidates** (students, recent graduates, career changers with little direct
experience): suggest they keep hybrid and in-person roles in scope, not just remote. Remote
postings draw applicants from a whole country or more, while a hybrid or in-person role draws
mostly from within commuting distance, so the applicant pool is likely smaller and a newer
candidate stands out more. Present this as advice; the user's stated preference decides.

Record the home base at city or region level only, never a street address. Keep it in the
working folder; don't send it anywhere beyond what a careers-site location filter needs.

Save each example posting to `roles/` (dated). From the examples, write a short **target
profile** in the log: title keywords, must-have and nice-to-have skills, companies, home base,
work modes and commute limit, deal-breakers. Have the user confirm it.

## 3. Search for roles and refine with the user

1. **Search each target company's own careers site**, not job aggregators. Many large
   employers run their careers site on an applicant-tracking system with a public search API
   (for example Greenhouse `boards-api.greenhouse.io`, Lever `api.lever.co`, Oracle Recruiting
   Cloud `hcmRestApi/.../recruitingCEJobRequisitions`, Workday `.../wday/cxs/.../jobs`). Page
   through all openings, save the raw list to `roles/<date>_<company>-openings.json`, and
   filter locally. Aggregator listings are leads only; confirm each on the company's own site
   (roles close and get reposted; requisition numbers change).
2. **Location and work mode for each match, from the posting body**, not just the listing's
   location field. Listings often say "Remote" or name a city while the text says "hybrid, 3
   days in office", lists several eligible sites, or restricts remote work to certain states.
   Record per role: office location(s), work mode as stated (with the days-in-office number if
   given), any remote eligibility limits, travel percentage, and the approximate distance or
   drive time from the candidate's home city or region to the nearest eligible office. Estimate
   it city-to-city from what you know; ask the user before running any maps or routing lookup,
   and never send a street address. Mark work mode and location "not stated" when the posting
   doesn't say; don't guess.
3. Write a dated note per search: source, how many openings returned out of the total,
   filters used, matches (title, req number, location, work mode, distance, posted date,
   link), near misses and why. Say what the search could not see (for example a site that
   caps results).
4. Show the user a short ranked list: fit against the target profile, location and work-mode
   fit (within commute limit, remote-eligible from their state, or relocation needed), gaps
   they would need to address, and anything that rules a role out. For an early-career
   candidate, don't rank remote roles above comparable hybrid or in-person roles within their
   commute limit; note that the local roles likely face less competition. No research on recruiters
   or staff here; people research belongs to `interview-panel-brief`, and only once an
   interview is scheduled.
5. Refine with the user: drop, add, change keywords or companies, and search again. Record
   each round and the reason. Stop when the user picks the role(s) to apply for.
6. If the user wants a repeating check, agree the cadence and record it; don't schedule one on
   your own.

## 4. Build the resume around the role

1. Save the chosen posting to `applications/<company>/`. Map each requirement to the claims
   inventory: **strong match**, **partial** (say how to frame it honestly), or **gap** (leave
   out, or ask the user if they have it).
2. Start from the most recent submitted or approved resume, not from scratch. Draft in
   Markdown in `applications/<company>/`, versioned (`resume_<company>_vN_draft_<date>.md`).
   - Reorder and reword to the posting's language; lead with the strongest matches.
   - Every claim must come from the inventory. Put `[CONFIRM: …]` on anything not yet
     confirmed, and don't build or hand over a draft while one remains.
   - Keep the user's phrasing rules (step 1). Don't inflate titles, numbers or tools.
   - Write it to the rules in **How the resume should read** below, then run its read-through
     check before showing anything.
3. Show the user the draft and the requirement map, including what was left out and why.
   Revise until they approve.
4. Build the final file in the format the user submits (usually `.docx`), reusing the styles
   of the user's own resume file so the look stays theirs; with python-docx, open their
   resume as the template and rebuild the body from the draft. Keep the build script in the
   working folder so revisions rebuild the same way. Never overwrite a built file; each
   revision is `_v2`, `_v3`, … . Check the output (open it or render a PDF) before reporting,
   and ask the user to check page breaks in Word.
5. Cover letter only if asked: same rules.
6. Log the submitted version when the user applies (company, req number, date, file). If a
   submitted resume later turns out to contain an error, record it and make a corrected copy;
   don't touch the submitted file.

### How the resume should read

For technical roles (security, IT, network, engineering), also follow
[`references/technical-resume.md`](references/technical-resume.md): page layout, section order
by career stage, bullet and skills format, projects and labs, and security-specific limits.

The reader is a recruiter or hiring manager outside the user's organization who will skim the
page in under a minute. Accuracy rules decide *what* goes on the page; they are not wording.

- **Length.** One page for anyone with under about five years in the field; two at most
  otherwise. Cut weaker lines rather than shrink margins or font.
- **Summary: two or three lines.** Target role, the two or three strongest qualifications for
  this posting, and what the user brings. Don't repeat job titles and employers that appear
  just below, and don't list tasks.
- **Bullets: action, what, result or scale.** Start with a strong verb; present tense for the
  current role, past tense for earlier ones. One line where possible, two at most. Three to
  five bullets for the most relevant role, one or two for unrelated roles. Lead each role with
  the bullet that best matches the posting.
- **Plain terms an outsider knows.** Replace internal labels (priority codes, team names,
  internal tool or report names, acronyms the posting doesn't use) with the plain equivalent.
  *Not* "classify each asset by P1-P4 criticality"; *instead* "prioritize assets by business
  criticality."
- **No process wording.** How the work was checked or kept safe (verified against primary
  sources, human-validated, sanitized, synthetic, privacy-first) belongs in the inventory, not
  on the resume, unless the posting asks for it. Honesty means leaving a claim out or scoping
  it once, not hedging every line. Describe a lab once, in its heading, instead of tagging
  each skill "(lab)", and ask what kind of lab it is before naming it.
- **No defensive or tangled sentences.** If a line needs a colon, parentheses and a
  qualifier to be accurate, rewrite it as a simpler, smaller claim. *Not* "Scanned 40
  sites as one of a team of 5, each scanning individually: external review of …";
  *instead* "Performed external attack-surface reviews of public-sector networks as part of a
  five-person team."
- **Skills: three or four grouped lines,** limited to what the posting asks for or the bullets
  prove. Drop generic utilities and self-undercutting qualifiers ("basic", "familiar with").
  If a skill needs a qualifier to be true, move it to a project bullet that shows what was
  done.
- **Consistent layout.** Every role line has the same fields in the same order (title,
  employer, city and state, dates), dates in one format, and the same tense pattern.
  Contact line: city and state, phone, email, LinkedIn; no street address or ZIP code.
- **Early-career candidates.** Keep unrelated jobs when experience is short (they show
  reliability and tenure) with one bullet on transferable skills: training others, customer
  escalations, leadership, with a number if there is one. Put projects that prove
  hands-on skills right after experience. Put certifications and education near the top only
  when they are stronger than the experience.

**Read-through check** (do this on the rendered page, not the Markdown): read it as the
hiring manager. Flag any line an outsider would not understand, any line over two lines, any
word that describes your own process, any repeated fact, any qualifier that weakens a
confirmed claim, and any inconsistency in the role lines or dates. Fix them, then show the
user.

## 5. Hand-off: interview scheduled

When the user has an interview, switch to the `interview-panel-brief` skill with its working
folder at `interviews/<company>-<round>/`. Give it, from this folder:

- the posting and the submitted resume, for its prep notes (its §5: tie each person to the job);
- the user's public record from `background/` (talks, events), for shared-event openers.

Prep material for the interview itself (talking points, stories mapped to the posting) can
live in the same `interviews/` folder. When the process with that company ends, follow
`interview-panel-brief`'s retention rule for the panel research; the application files here
are the user's own and stay unless they say otherwise.
