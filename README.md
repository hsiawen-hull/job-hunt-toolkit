# job-hunt-toolkit

Two agent skills for running **your own** job search. They are separate skills that work as a
pair:

| Skill | What it does |
|---|---|
| [`job-search`](skills/job-search/SKILL.md) | 1. Takes in your resume and background and builds a claims inventory. 2. Asks for example roles and builds a target profile, including your location and remote / hybrid / in-person limits (early-career candidates are steered to keep hybrid and in-person roles in scope, since they likely draw fewer applicants). 3. Searches employers' own careers sites, records location and work mode for each match, and refines the list with you. 4. Tailors a resume (and cover letter if asked) to the chosen role, using only confirmed claims and the [technical resume rules](skills/job-search/references/technical-resume.md). |
| [`interview-panel-brief`](skills/interview-panel-brief/SKILL.md) | Once you have an interview: researches the people named on your invite (public professional information only) and builds a sourced one-card-per-person PDF brief, with prep notes tied to the posting and your resume. |

`job-search` hands off to `interview-panel-brief` when an interview is scheduled, and they
share one working folder:

```
<work>/
  log.md
  background/                   your resume(s) and background
  roles/                        example postings, search results and notes
  applications/<company>/       posting, resume drafts, built files
  interviews/<company>-<round>/ interview-panel-brief's working folder
```

Each skill also works on its own.

## Install

- **Claude Code plugin:** this folder is a plugin and its own marketplace
  (`.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`). From the repository that
  holds it:
  ```
  /plugin marketplace add hsiawen-hull/job-hunt-toolkit
  /plugin install job-hunt-toolkit@job-hunt-toolkit
  ```
  Or load it locally with `claude --plugin-dir <path-to-this-folder>`.
- **Any agent that reads Agent Skills:** copy the folders under `skills/` into your agent's
  skills directory.

Requirements for the PDF builder are in
[`skills/interview-panel-brief/README.md`](skills/interview-panel-brief/README.md).
`job-search` needs web access; building a `.docx` resume uses python-docx.

## Use and data

- Only for your own job search and your own interview panel, from an invite you received.
- The agent prepares; you act. Neither skill submits applications, creates careers-site
  accounts, or contacts recruiters or employers.
- Resume claims come only from what you confirm.
- Your resume, background and location stay in your working folder. Neither skill uploads,
  posts or emails them.
- Panel research is other people's personal data: see `interview-panel-brief`'s limits and
  retention rule (delete it when the hiring process ends, including synced or backed-up copies).

## License

MIT. See `LICENSE`.
