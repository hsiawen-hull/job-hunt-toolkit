# Technical resume rules

For security, IT, network and engineering roles. These rules add to **How the resume should
read** in `SKILL.md`; where they are more specific, they win. Accuracy rules still come first:
every claim comes from the claims inventory.

## The page

- **One column, standard section headings** (Summary, Technical Skills, Experience, Projects,
  Certifications, Education). No tables, text boxes, icons, photos, skill bars or graphics.
  Applicant tracking systems read top to bottom, left to right.
- **Nothing important in headers or footers.** Some parsers skip them; put the name and contact
  line in the body.
- **One standard font** (Calibri, Arial, Garamond or similar), 10–11 pt body, name larger.
  Margins 0.5–1 inch. Cut words before shrinking either.
- **Role line, same every time:** **Title** | Employer | City, ST | Mon YYYY – Present.
  Add a short italic context line only when the reader needs it (for example two roles held at
  once, or a host organization).
- **Bold lead-in labels** on bullets where it helps scanning: `**Named project or outcome.**`
  followed by one sentence. Use them in a "Selected work" section and sparingly elsewhere.
- **File:** submit the format the posting asks for; otherwise a PDF built from the .docx. Do a
  plain-text test: copy the PDF text into a plain editor and check that the order and
  characters survive (bullets, dashes, ligatures such as "attack-surface" split across lines).

## Section order

| Candidate | Order |
|---|---|
| Experienced in the field | Summary, Selected work (optional), Technical Skills, Experience, Certifications and Education, Recognition |
| Early career with relevant work | Summary, Technical Skills, Experience, Projects, Certifications, Education |
| Student, little relevant work | Summary, Education, Certifications, Projects, Technical Skills, Experience |

**Selected work** is a short section (three to five bullets) right after the Summary for the
strongest work that matches the posting: named investigations, research, tools built,
disclosures, assessments. It lets the best evidence sit at the top instead of under an older
job title.

## Summary

- Start with the role noun the posting uses ("Security analyst…", "Network engineer…"), then
  scope, then the two or three strongest matches, then credentials. Under about 50 words for
  early career; four sentences at most for anyone.
- One sentence may say what the candidate does for people ("turns threat research into
  guidance teams can act on"). No adjectives about character ("dependable", "passionate",
  "detail-oriented"), no "aspiring".

## Bullets

- **Action, context, result:** what was done, with what or for whom, and what changed. Google's
  "accomplished X, as measured by Y, by doing Z" is the same idea.
- **Name the technology inside the bullet,** not only in the skills list: the tool, protocol,
  framework or platform used. A skill that appears in a bullet is proven; a skill only in the
  list is claimed.
- **Quantify honestly:** counts (hosts, sites, users, alerts, reports), scope (systems,
  locations, team size), time (same day, hours ahead of an advisory, time to triage) and
  frequency (daily, weekly). Only numbers the user confirmed and can share.
- **Credit the right unit.** "I" work stays "I"; team work says "our team" or "as part of a
  five-person team", once, plainly. Don't claim team totals as personal ones.
- **Specific beats generic:** "Traced a web-server intrusion through logs to shared attack
  infrastructure and published block lists" beats "Investigated security incidents."

## Technical skills

- Three to five lines, each `**Category:** item, item, item`. Categories follow the posting
  (for example Threat intelligence, Detection and hunting, Networking, Systems, Cloud,
  Scripting and automation).
- Use the posting's terms. Spell out an acronym once if the posting uses the long form.
- No proficiency ratings, no "basic"/"familiar with". If the honest level needs a qualifier,
  show it in a project bullet instead.
- Leave out what any candidate has (Microsoft Office, email, generic lookups) unless the
  posting asks for it.

## Projects and labs

- **Ask what the lab is before naming it.** A home lab, a school lab, an employer's test
  environment and a teaching environment the user built for others are different claims, and
  calling an enterprise environment a "home lab" undersells it. Use the user's description.
- Heading names the project and what kind of lab it is, once: `**Home lab: segmented network
  (Proxmox, FortiGate)**` or `**Enterprise security lab: teaching environment (Proxmox,
  FortiGate)**`. Bullets say what was built or tested, who uses it, and what it showed.
- At least two for students. Link a public repo or write-up when one exists and is clean.
- A capstone or project in progress says so once, with the expected date.

## Certifications and education

- Full certification name, issuer, month and year: "CompTIA Security+, CompTIA, May 2026".
  In progress only with a scheduled or expected date.
- Degree, school, and month/year (or "expected Mon YYYY"). GPA only if strong and asked about;
  coursework only for students, and only courses that match the posting.

## Security-specific rules

- **Nothing sensitive.** No client or district names covered by confidentiality, internal
  hostnames or IPs, unpatched vulnerability details, exploit specifics, or incident details that
  aren't public. Generalize: "a public-sector organization", "a widely used authentication
  product".
- **Offensive work is framed as authorized** (assessments, penetration tests, CTFs, labs).
  Public CVEs and disclosures may be named once public.
- **Competitions** with year, event and result ("2026 regional CCDC, 2nd of 12 teams").
- **Clearance** only if the user holds one and is comfortable listing it, with level and status.
- **Partners and frameworks** (MITRE ATT&CK, NIST, ISACs, agencies) are named when the work
  actually used or involved them.

## Templates that follow these rules

- Jake's Resume (LaTeX, single column, MIT license): https://github.com/jakegut/resume.
  Archived August 2024 but still usable as a starting point.
- Tech Interview Handbook resume guide (software engineering, not security, but sound on
  one-page layout, ATS and bullet structure): https://www.techinterviewhandbook.org/resume/
- When the user has their own resume, keep its look (see step 4 in `SKILL.md`); use these only
  when there is nothing to start from.
