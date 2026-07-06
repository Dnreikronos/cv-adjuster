# Keyword Coverage Matrix - MagicBlock Senior Rust Engineer

Verified via `pdftotext joao_soares_curriculum_vitae.pdf` grep counts.

| Keyword                     | Required | Summary | Skills | Experience    | OSS/Projects     | Count |
|-----------------------------|----------|---------|--------|---------------|------------------|-------|
| Rust                        | yes      | yes     | yes    | no (Go roles) | yes (3 OSS)      | 12    |
| 2 years Rust                | yes      | yes (3 yrs) | no | no            | yes (proof)      | ok    |
| 5+ years software dev       | yes      | yes (6+) | no    | yes (dates)   | no               | ok    |
| Solana                      | yes      | yes     | yes    | yes (mentor)  | yes (4 proj)     | 8     |
| SVM                         | yes      | yes     | yes    | no            | yes (zkSettle)   | 3     |
| Solana Virtual Machine      | yes      | yes     | yes    | no            | no               | 2     |
| Smart contract              | yes      | yes     | yes    | yes (mentor)  | yes (Sway)       | 3     |
| Anchor                      | nice     | yes     | yes    | no            | yes (3 proj)     | 5     |
| Token-2022                  | nice     | yes     | yes    | no            | yes (3 proj)     | 5     |
| PDA / Program Derived Addr  | nice     | yes     | yes    | no            | yes (2 proj)     | 5     |
| Compute units               | nice     | yes     | yes    | no            | yes (zkSettle)   | 2     |
| Performance optimization    | yes      | yes     | yes    | yes (latency) | yes (Sway/zk)    | 4     |
| Low-level optimization      | yes      | yes     | yes    | no            | yes (compilers)  | 2     |
| Clean / readable / performant | yes    | yes     | no     | no            | yes (OSS rigor)  | ok    |
| Onchain applications        | yes      | yes     | no     | no            | yes (4 proj)     | 6     |
| Tests & documentation       | resp.    | no      | no     | yes (98% cov) | yes (OSS PRs)    | ok    |
| Architecture design         | resp.    | no      | yes    | yes (mentor)  | no               | ok    |
| English proficiency         | yes      | no      | no     | no            | Languages section| 1     |
| SVM / low-level runtimes    | bonus    | yes     | yes    | no            | yes (rustc/Sway) | ok    |

## Truthfulness decisions

- **Rust = 3 years (user-confirmed):** clears the "2 years of Rust" Must-Have. Stated plainly in the Summary ("3 years writing Rust"). No paid-Rust employment is implied; the 3 years span open-source (rustc, Zed, Sway) and shipped Solana programs.
- **5+ years software development:** 6+ years (Docile from Jan 2020), exceeds. Surfaced in Summary and via role dates.
- **"SVM validator ownership" (responsibility, not a hard requirement):** no validator experience claimed anywhere. Addressed adjacently through (a) genuine SVM program work (zkSettle compute-unit / `alt_bn128` syscall budgeting, Anchor programs) and (b) testing/documentation rigor (98%+ coverage). The cover letter frames the test discipline as transferable to "what a validator needs," not as prior validator work.
- **Bonus: SVM or low-level runtimes:** genuinely strong. SVM via zkSettle (compute units, syscalls, Token-2022 Transfer Hook) and Anchor programs; low-level runtimes via rustc (trait solver, borrow model) and Sway's IR-backend codegen optimization. Both surfaced in OSS + Projects.
- **Onchain games / gaming team:** NOT claimed. No game projects exist in the base CV, so none invented. "Onchain applications" is covered truthfully through payments (Pattpay), donations (givemoney.fun, Crypto-Tip), a compliance layer (zkSettle), and a DEX (DarkPool).
- **Professional Experience is Go, not Rust:** kept second because it proves the 5-year bar, senior scope, performance/concurrency work, and the test rigor the validator responsibility implies. The Rust proof lives in OSS + Projects, placed directly above Skills.
- **Section order:** proof-of-work order (Summary -> Experience -> Open Source -> Projects -> Skills). The JD is a Senior Rust IC role valuing low-level + onchain artifacts; the rustc/Zed/Sway PRs and Solana programs are the actual Rust evidence, so they precede the keyword-surface Skills block.

## Validation

- pdftotext extraction: every Must-Have keyword Count >= 1 and parses. Contact (email, github, linkedin) extracts clean. No broken glyphs (no U+FFFD).
- Reading order: Name -> contact -> Summary -> Experience -> Open Source -> Projects -> Skills -> Education -> Languages. Passes.
- Scaffolding grep: only hit is "placeholder self type" (genuine rustc trait-solver terminology, PR #157280), not scaffolding.
- Zero em dashes / en dashes in CV and cover letter. Length: CV 2 pages, cover letter 1 page (~230-word body).

## Blockers: none
