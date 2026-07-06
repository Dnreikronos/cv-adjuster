# Gotchas

## CV PDF filename
- Always deliver compiled CV as `joao_soares_curriculum_vitae.pdf`. Never `cv_output.pdf`.
- Tectonic ignores `--outfile`. Compile then rename:
  `tectonic cv_output.tex && mv cv_output.pdf joao_soares_curriculum_vitae.pdf`

## Section order — proof-of-work, NOT ATS-driven
- User has repeatedly requested: Experience > OSS > Projects > Skills > Education > Languages.
- Skills section goes AFTER artifacts (Experience, OSS, Projects), not before. Even when CLAUDE.md Step 4 would suggest ATS-driven order, default to proof-of-work order unless user explicitly requests otherwise.
- Reason: artifacts are the real proof for senior/staff roles, Skills is just keyword surface.

## Tectonic + ligatures
- Tectonic uses xelatex. `\pdfgentounicode` does not exist there.
- Without fix, lmodern emits `ﬀ` (U+FB00), `ﬁ` (U+FB01), `ﬂ` (U+FB02) into PDF stream → pdftotext extracts these as ligature chars, breaking ATS keyword search for "Staff", "fiscal", "workflows", etc.
- Fix: use `fontspec` with file-based font loading + `Ligatures={TeX,NoCommon}`. Avoid `\setmainfont{Latin Modern Roman}` (triggers system font scan that may panic tectonic). Use `\setmainfont{lmroman10-regular.otf}` with explicit BoldFont/ItalicFont overrides.

## Never drop Projects from base CV without explicit request
- User pushed back when Rust/ZK projects (DarkPool-Exchange, zkSettle, Pattpay) were cut from a Go-focused JD.
- Reason: Projects are strong interview-conversation hooks even when stack does not exactly match. Distributed-systems / low-level / OSS proof-of-work transfers across roles.
- Default: keep ALL base-CV projects unless overflow forces cuts. When trimming for length, cut older Experience bullets first (per CLAUDE.md page-overflow rule), NOT projects.

## Education \hfill date splits in extraction
- `\textbf{University} \hfill 2021 - 2025` in Education section causes pdftotext to push the date to the very end of the extracted text (after Languages section).
- The `\role` macro in Experience does not have this problem because the role+date block has more surrounding content.
- Fix: for Education, use inline pipe separator: `\textbf{University} | 2021 - 2025`.

## Application answers live INSIDE the package folder
- The per-opportunity `application_answers_<company>.md` belongs in `job_descriptions/<company>_<role>/`, next to jd.md, coverage.md, cv_output.tex, and the PDF. NOT loose in the repo root.
- Reason: the answers are specific to that opportunity; the package folder is the self-contained, durable record for the application.
- Root-level `application_answers_*.md` from older runs are legacy. New ones go in the package.
