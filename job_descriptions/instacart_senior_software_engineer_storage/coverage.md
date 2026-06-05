# Keyword Coverage Matrix — Instacart Senior SWE II, Storage

Counts from `pdftotext joao_soares_curriculum_vitae.pdf`.

| Keyword                     | Required | Summary | Skills | Experience | Projects/OSS | Count | Notes |
|-----------------------------|----------|---------|--------|------------|--------------|-------|-------|
| Go (Golang)                 | yes      | yes     | yes    | yes (many) | yes          | 21    | Primary language, 6+ yrs |
| Python                      | yes      | no      | yes    | yes        | no           | 3     | RPAs/automation, not heavy |
| Rust                        | yes      | yes     | yes    | no         | yes (OSS+proj)| 13   | Deep: rustc, Zed, Sway, Solana |
| PostgreSQL                  | yes      | yes     | yes    | yes (3x)   | yes          | 11    | Oracle→PG migration, index work |
| 5+ yrs SWE / large-scale    | yes      | yes     | -      | yes        | -            | 1     | "6+ years" + 140M+ txns scale |
| Large-scale DB (1+ yr)      | yes      | yes     | yes    | yes        | -            | n/a   | PG + Mongo at production scale |
| Control-plane software (1+) | yes      | no      | no     | no         | no           | 0     | GENUINE GAP — not fabricated. Closest truthful: Datadog instrumentation + DB migration ownership (operating infra, not building control plane) |
| Back-end web in production  | yes      | yes     | yes    | yes        | yes          | n/a   | Microservices, distributed systems |
| Large codebase / cross-fn   | yes      | yes     | -      | yes        | -            | n/a   | 60+ services, cross-team |
| Ownership / root-cause      | yes      | yes     | -      | yes        | -            | n/a   | Concurrency race fix, Kafka idempotency |
| Mentor engineers            | yes(soft)| yes     | -      | yes        | -            | n/a   | Mentored 5 + 60 cohort engineers |
| Amazon RDS                  | stack    | no      | yes    | no         | no           | 3     | Skills only (no deep evidence) |
| EC2                         | stack    | no      | yes    | no         | no           | 1     | Skills only |
| GCP                         | stack    | no      | yes    | no         | yes (Gemini) | 1     | Gemini API use only |
| Datadog                     | stack    | yes     | yes    | yes        | no           | 4     | Orchestrion rollout, 60+ services |
| CloudWatch                  | stack    | no      | yes    | no         | no           | 1     | Skills only |
| Sentry                      | stack    | no      | no     | no         | no           | 0     | Not used — omitted (truthful) |
| Snowflake                   | stack    | no      | no     | no         | no           | 0     | Not used — omitted (truthful) |
| Distributed systems         | nice     | yes     | yes    | no         | yes          | 2     | |
| Distributed databases       | nice     | no      | no     | no         | no           | 0     | GAP — Yugabyte/CRDB/TiDB none. Not fabricated |
| Yugabyte / CockroachDB/TiDB | nice     | no      | no     | no         | no           | 0     | GAP — no experience |
| Bachelor's CS               | nice     | -       | -      | -          | -            | 1     | BS Computer Science, Univates |
| Kubernetes                  | context  | no      | yes    | yes        | no           | 3     | |
| Concurrency                 | context  | yes     | yes    | yes        | no           | 4     | Go concurrency core strength |

## Gaps (honest, not fixable without fabrication)

1. **Control-plane software (required, 1+ yr) — Count 0.** Per CLAUDE.md "Accuracy First", not claimed. João operates infra (Datadog instrumentation, owned a DB migration) but has not *built* control-plane software. This is the single biggest risk to the application and is disclosed honestly. Surfaced once in the cover letter as a comparison ("close to the kind of debugging a storage and control-plane team lives in"), not as a claimed CV skill.
2. **Distributed databases (preferred) — Count 0.** No Yugabyte/CRDB/TiDB. Not claimed.
3. **Sentry, Snowflake — Count 0.** Not used; left out rather than padded.

## Decisions

- **Section order:** Summary → Experience → Open Source → Projects → Skills → Education → Languages. Proof-of-work Senior IC role; systems-depth Rust OSS (rustc + Zed) is the strongest differentiator, so artifacts sit above Skills. rustc moved ahead of Zed in OSS because compiler/systems-internals work maps closest to database-internals depth.
- **Summary** leads Go + Rust + PostgreSQL (Instacart's exact stack), foregrounds DB migration + Datadog observability as the closest truthful storage/infra signals.
- **Skills** reordered to lead with the JD stack: Languages (Go, Python, Rust), then Databases (PostgreSQL, RDS first), then Cloud/Infra, then Observability (Datadog, CloudWatch).
- **Title** kept truthful (Senior Golang Engineer / Senior Fullstack Engineer); header tagline mirrors "Senior Software Engineer" since scope genuinely matches.
- All body text pure black; section headers navy (#003366, darker than #444444); no italics on keywords; no rules; single-level bullets; dates same-line via `\hfill`; Company→Role→Dates order. 2 pages.
