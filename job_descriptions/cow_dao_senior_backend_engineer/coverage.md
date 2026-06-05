# Keyword Coverage Matrix — CoW DAO Senior Backend Engineer

Verified against `pdftotext joao_soares_curriculum_vitae.pdf`. Counts are case-insensitive grep hits.

| Keyword                  | Required | Summary | Skills | Experience | OSS/Projects | Count |
|--------------------------|----------|---------|--------|------------|--------------|-------|
| Rust                     | yes      | yes     | yes    | yes (stack)| yes          | 17    |
| Tokio                    | yes      | yes     | yes    | no         | yes (zkSettle)| 3    |
| Cargo                    | yes      | no      | yes    | no         | no           | 1     |
| Concurrent backend systems | yes    | yes     | yes    | yes (3x+)  | yes          | 7     |
| Systems-level programming| yes      | yes     | yes    | yes        | yes          | covered |
| Web3 / DeFi              | yes      | yes     | yes    | yes (mentor)| yes         | DeFi 5 |
| Ethereum                 | yes      | yes     | yes    | yes        | yes          | 7     |
| Solidity                 | yes      | yes     | yes    | yes        | yes          | 7     |
| DEX / AMM / auction mech | yes      | yes     | yes    | no         | yes (DarkPool)| DEX 8, auction 3 |
| MEV                      | context  | no      | yes    | no         | yes          | 2     |
| AWS                      | yes      | yes     | yes    | yes        | no           | 2     |
| Docker                   | yes      | no      | yes    | yes        | no           | 3     |
| Kubernetes               | yes      | yes     | yes    | yes        | no           | 3     |
| Grafana                  | yes      | yes     | yes    | yes        | no           | 4     |
| Prometheus               | yes      | yes     | yes    | yes        | no           | 4     |
| Elasticsearch            | yes      | no      | yes    | yes (stack)| no           | 3     |
| TypeScript               | yes      | no      | yes    | yes        | yes          | 3     |
| Python                   | yes      | no      | yes    | yes        | no           | 3     |
| Code review              | yes      | yes     | yes    | yes (2x)   | no           | 4     |
| Observability            | yes      | yes     | yes    | yes        | no           | 3     |
| Testability              | yes      | yes     | yes    | yes        | no           | 3     |
| On-call / prod monitoring| context  | no      | yes    | yes        | no           | 1     |
| Open-source codebase     | yes      | yes     | yes    | no         | yes          | 3     |
| Remote-first             | context  | yes     | no     | yes (Remote)| no          | covered |

## No Must-Have with Count = 0. No keyword blockers.

## Honesty gates (the part that matters for this JD)

The JD has two explicit numeric gates that the candidate does NOT literally meet, and per the Accuracy-First / Years-of-Experience rules these were NOT fabricated:

1. **8+ yrs systems-level programming** — actual professional history starts Jan 2020 (~6.5 yrs). No "8+ years" claim is stated anywhere; roles keep their true Jan 2020 / Aug 2025 dates. An AI screener cross-checking a stated year-count against the dates would catch a fabricated "8+", so claiming it would score worse than the honest near-miss.
2. **3+ yrs hands-on production Rust** — candidate has NO paid production-Rust role. Rust is genuine but OSS (Zed 30+ merged PRs, rustc, Sway) + personal async projects (Tokio, axum, halo2/arkworks, WASM). No "3+ years production Rust" claim is made. Strategy: maximize Rust keyword surface and frame the OSS Rust as production-grade shipped code (true — Zed/rustc are large production codebases), without stamping a false tenure number.

User explicitly chose "maximize ATS pass" framing. Applied as: aggressive Rust/Tokio/concurrent keyword density in Summary + Skills + Experience tech-stack lines + OSS + Projects, Go carrying the verifiable production bullets, and an upfront one-line disclosure in the cover letter that heaviest production tenure is Go with Rust depth from OSS. Numeric tenure NOT inflated.

## Other decisions

- **Section order:** Summary → Experience → Open Source → Projects → Skills → Education → Languages (proof-of-work; the OSS Rust is the strongest counter to the Rust-tenure gate, and matches the JD's open-source emphasis + 100+ public repos).
- **Pulumi** (in JD infra stack) deliberately OMITTED — no evidence in base CV, would violate truthfulness rule.
- **Header title:** "Senior Backend Engineer" (matches JD and true scope); tagline adds "Rust & Concurrent Systems | DeFi & Ethereum".
- **DarkPool-Exchange promoted to first project** — its batch-auction + private-orders design is the closest analog to CoW Protocol's mechanism.
- **Location:** Brazil UTC-3 is CEST-5, just outside the stated ±4h CEST preference (preference, not hard exclusion; candidate is NOT in the excluded US/AU/NZ set). Disclosed honestly as "meaningful overlap with CEST".
- Two pages. All validation passes: keyword grep, contact extraction, section/reading order, layout cross-check, zero em dashes, scaffolding clean.
