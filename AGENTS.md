## Learned User Preferences

- Do not include personal phone numbers on the public resume site (`index.html`), GitHub Pages, or other repo-facing materials.
- When syncing resume content from LinkedIn exports, update `index.html` (and `CV_OPTIMIZED.md` if it exists again) and omit phone numbers.
- Frame `README.md` as an online CV repository, not conventional open-source project documentation; avoid deep build or folder trees unless asked.
- Remove outdated README sections instead of documenting files that are not in the repo.
- Prefer a visual GitHub README (badges, centered hero, contact links) over lengthy technical setup guides.
- Exclude Upwork from the README when the user wants a narrower public presence.
- Write U.S. job application cover letters in English unless Spanish is explicitly requested.
- For job-application audio/video intros (e.g. PITCH format), write a speakable English script grounded in `index.html`, and flag job requirements the CV does not support (e.g. AI evals) instead of inventing claims.
- Spanish is fine for planning and repo tasks; international employer deliverables stay in English when appropriate.
- Scheduled Cursor CV automations should run at 00:00 MST and skip changes already covered by open GitHub PRs.
- Keep years-of-experience copy aligned with career start year 2012 (update over time, including maintenance automations).

## Learned Workspace Facts

- `kscius.github.io` is a static GitHub Pages personal CV; `index.html` is the live published resume.
- `CV_OPTIMIZED.md` is not currently in the repo; `index.html` is the single source of resume content.
- `README.md` is the GitHub landing page for the CV repo, separate from the resume page content.
- `output/` holds Python generators and PDFs for role-specific cover letters.
- The live resume layout uses inline CSS in `index.html`; `scss/` pillar themes are optional legacy assets.
- `.cursor/rules/` contains Cursor project rules for this CV site.
