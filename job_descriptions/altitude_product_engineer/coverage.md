# Keyword Coverage Matrix - Altitude Product Engineer

Counts verified by extracting `joao_soares_curriculum_vitae.pdf` with pdfminer.six (`pdftotext`/poppler is not installed on this machine).

| Keyword                | Required | Summary | Skills | Experience | Projects | Count |
|------------------------|----------|---------|--------|------------|----------|-------|
| TypeScript             | yes      | yes     | yes    | yes        | yes      | 7     |
| React                  | yes      | yes     | yes    | yes        | yes      | 6     |
| Full-stack             | yes      | yes     | no     | yes        | yes      | 3     |
| Customer-facing        | yes      | yes     | no     | no         | yes      | 2     |
| SPA                    | yes      | no      | yes    | no         | no       | 1     |
| Rust                   | bonus    | yes     | yes    | no         | yes      | 21    |
| Axum                   | bonus    | no      | yes    | no         | yes (1x) | 2     |
| PostgreSQL / Postgres  | bonus    | yes     | yes    | yes        | yes      | 9     |
| Redis                  | bonus    | yes     | yes    | no         | no       | 2     |
| AWS                    | bonus    | no      | yes    | no         | no       | 1     |
| Solana                 | bonus    | yes     | yes    | yes        | yes      | 10    |
| Stablecoins            | bonus    | yes     | yes    | no         | yes      | 5     |
| Payments / Payment     | bonus    | yes     | no     | no         | yes      | 6     |
| Smart accounts (PDA)   | bonus    | no      | no     | no         | yes      | 4     |
| Token-2022             | bonus    | no      | yes    | no         | yes      | 4     |
| Anchor                 | bonus    | yes     | yes    | no         | yes      | 6     |
| Fintech / correctness  | bonus    | yes     | no     | yes        | yes      | 3+    |
| Design system          | bonus    | no      | no     | no         | no       | 0     |

## Notes / gaps

- **Tanstack (Start, DB, Form), ElectricSQL, Zod, PandaCSS, Temporal**: NOT in base CV. Not claimed anywhere. JD explicitly says "You do not need every item on that list." These are framework/library specifics; React + TypeScript + SPA fundamentals are covered, which is what the requirement actually weighs ("strong fundamentals in TypeScript and React").
- **Design system**: Count 0. No genuine experience in the base CV. Left out per accuracy-first rule. It is bonus, not required.
- **Axum**: truthful, used in the zkSettle project (axum API gateway). Surfaced in Skills and Projects.
- All required keywords (TypeScript, React, full-stack, customer-facing products end to end) have Count >= 1 and appear in Experience or Projects, not Skills alone. No blockers.

## Section order rationale

Summary → Experience → **Projects** → Open Source → Skills → Education → Languages.

The JD is a product-engineering role that explicitly asks candidates to "point to products you are proud of," and its bonus stack (Solana, stablecoins, payments) lives in the candidate's project portfolio. Projects therefore lead the artifact block as the domain bullseye (zkSettle stablecoin compliance, Pattpay payment gateway, Crypto-Tip / givemoney.fun customer-facing full-stack payment apps). Open Source (Zed, Rust) follows as the craft / careful-systems-code signal the JD calls "care for craft in the details nobody asked about." Skills sits below the artifacts, used as the ATS keyword surface.

## Version note (regenerated 2026-06-11)

New version generated at the candidate's request. Prior version preserved in git history (commit `59b6881`). Changes:

- Corrected stale Open Source counts to match the current base CV: rustc now 12 PRs / 5 merged (was 6 / 1), Sway now 7 PRs / 1 merged (was 6 / 0). PR statuses updated (e.g. #156892 is merged, not open) and the merged Sway PR #7629 is now surfaced. Zed unchanged (56 / 30).
- Header tagline now leads "Fintech & Payments" (was "Web3 & Payments") so the bonus keyword "fintech" extracts cleanly from the PDF. Solana / Web3 remains covered 10x in the body.
- Docile promo-campaign platform bullet keeps its "React/TypeScript frontend" framing: candidate confirmed they built that frontend, so the claim is truthful and strengthens React + TypeScript coverage in Experience.

Note: lowercase `fi`/`fl`/`ff` ligatures (e.g. "fiscal", "financial", body "fintechs") extract as ligature glyphs because tectonic uses the XeTeX engine, where the `\pdfgentounicode` ligature-to-ASCII guard is skipped. No Must-Have keyword is affected. A clean fix needs a font swap (fontspec could not locate Latin Modern in this environment); deferred to avoid a template-wide visual change.
