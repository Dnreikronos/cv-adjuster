# Helius Solutions Engineer — Keyword Coverage Matrix

JD: Solutions Engineer. Developer-facing hybrid of technical support, solutions engineering, and internal engineering. Junior-leaning (1-2 years), so staff/leadership signals were trimmed and developer-experience / Solana / Rust / OSS signals were promoted. Section order: Summary, Professional Experience, Open Source Contributions, Projects, Skills, Education, Languages (artifacts above Skills, since OSS + Solana projects are the strongest proof for a Solana developer-tooling role).

Counts are from `pdftotext` extraction of the compiled PDF.

## Must-Have

| Keyword                          | Required | Summary | Skills | Experience            | OSS/Projects                          | Count |
|----------------------------------|----------|---------|--------|-----------------------|----------------------------------------|-------|
| Rust (preferred lang)            | yes      | yes     | yes    | adjacent (Borderless) | Zed, rustc, Sway, zkSettle, DarkPool, Pattpay | 23 |
| TypeScript (preferred lang)      | yes      | yes     | yes    | yes (Docile stack)    | n/a                                    | 3     |
| Solana ecosystem                 | yes      | yes     | yes    | yes (Borderless)      | zkSettle, DarkPool, Pattpay            | 12    |
| Distributed systems              | yes      | yes     | yes    | yes (microservices)   | n/a                                    | 3     |
| Reproduce bugs / troubleshoot    | yes      | yes     | yes    | yes (race condition)  | Zed/rustc/Sway bug fixes               | 5+    |
| Debugging                        | yes      | yes     | yes    | yes (Datadog, pairing)| Zed terminal/deadlock fixes            | 3+    |
| APIs / streaming products        | yes      | yes     | yes    | yes (REST, RAG)       | zkSettle (Helius webhooks), Auto-Issue (SSE) | 8 |
| Developer experience / DX        | yes      | yes     | yes    | yes (Borderless)      | n/a                                    | 2     |
| Developer tooling                | yes      | yes     | yes    | no                    | Auto-Issue, Zed, Sway                  | 3     |
| Communication / breaking down    | yes      | yes     | no     | yes (60+ eng, workshops) | OSS PRs (written collaboration)     | 2+    |
| Documentation / tutorials / guides | yes    | yes     | yes    | yes (Borderless)      | n/a                                    | 2+    |
| Code samples / demos             | yes      | no      | yes    | yes (Borderless)      | n/a                                    | 3     |
| AI-assisted systems / automation | yes      | yes     | yes    | yes (RAG, RPAs)       | Auto-Issue (Claude/Codex/Gemini)       | 2+    |

## Nice-to-Have / Differentiators

| Keyword                  | Bucket | Summary | Skills | Experience | OSS/Projects                  | Count |
|--------------------------|--------|---------|--------|------------|-------------------------------|-------|
| Open-source contributions | nice   | yes     | n/a    | no         | Zed (30 merged), rustc (5 merged), Sway | OSS section (entire) |
| SDK design               | nice   | no      | yes    | no         | DarkPool (WASM CLI), wallet integrations | 1 |
| Helius (Webhooks)        | nice   | yes     | yes    | no         | zkSettle (Helius-webhook indexer) | 3 |
| Anchor                   | nice   | no      | yes    | no         | zkSettle, Pattpay             | 4     |
| Token-2022               | nice   | yes     | yes    | no         | zkSettle, Pattpay             | 4     |
| Startup / fast-moving    | nice   | no      | no     | yes (Platform Builders, Borderless) | hackathon projects | implicit |
| DeFi / on-chain markets  | nice   | no      | yes    | yes (Borderless) | DarkPool (DEX), Pattpay      | 3+    |

## Gaps (acknowledged, not fabricated)

| Keyword                    | Status                | Mitigation                                                                                  |
|----------------------------|-----------------------|---------------------------------------------------------------------------------------------|
| Discord / Telegram         | not claimed verbatim  | Cannot verify the candidate ran these specific channels. Covered by "grew the developer community by 200%" and live workshop/mentoring of 60+ engineers (Borderless). Surface in cover letter. |
| "internet capital markets" | exact phrase not used | Buzz phrase; concept covered by DeFi/DEX (DarkPool), stablecoin compliance (zkSettle), and on-chain payments (Pattpay). |
| TypeScript depth           | secondary language    | TS usage is real (React/TS frontends, Node/Express + TypeScript) but not the primary stack. Compensated by very strong Rust (the other preferred language) across OSS + Solana programs. |

## Notes on Seniority Handling

JD asks for 1-2 years; candidate has 6+. Per the seniority-alignment rule, trimmed to avoid overqualified auto-reject:
- Removed the cost-ownership bullet ($10k Oracle licensing savings) and the team-velocity leadership metric.
- Summary leads with "Engineer" (not "Senior") and frames around developer experience, debugging, and Solana/Rust, not architecture leadership.
- Kept truthful role titles (Senior Golang Engineer, Senior Fullstack Engineer) per the never-falsify-titles rule.
- Promoted OSS + Solana projects (the proof a Solana DX hiring manager actually evaluates) above Skills.
