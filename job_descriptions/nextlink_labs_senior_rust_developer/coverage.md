# Keyword Coverage Matrix, NextLink Labs Senior Rust Developer

Counts verified via `pdftotext -enc UTF-8 joao_soares_curriculum_vitae.pdf`.

## Must-Have

| Keyword / Requirement            | Required | Summary | Skills | Experience | Projects | Count | Notes |
|----------------------------------|----------|---------|--------|------------|----------|-------|-------|
| Rust                             | yes      | yes     | yes    | yes (OSS)  | yes      | 12    | Strong via rustc + Zed OSS and Solana/Anchor |
| 5+ yrs backend services          | yes      | yes     | n/a    | yes        | yes      | ok    | 6+ yrs, primarily Go |
| 2-3 yrs **production Rust**       | yes      | partial | yes    | OSS only   | yes      | thin  | OSS + on-chain Rust, NOT a long-running Rust backend service. Honest gap. |
| Clean Architecture               | yes      | no      | yes    | adjacent   | no       | 1     | Skills + Docile monolith-to-microservices refactor (adjacent) |
| CQRS                             | yes      | no      | no     | no         | no       | 0     | **GAP. Not in background. Not fabricated.** |
| Event Sourcing                   | yes      | no      | no     | event-driven | no     | 0     | **GAP.** Kafka event-driven present, not formal event sourcing. Pending your specifics. |
| Actor-based concurrency          | yes      | no      | no     | no         | no       | 0     | **GAP.** Go uses goroutines/CSP, not the actor model. |
| gRPC APIs                        | yes      | yes     | yes    | no         | no       | 2     | thin: Summary + Skills only, no backing project. You claimed it; add detail to back it. |
| Relational databases             | yes      | yes     | yes    | yes        | yes      | 8+    | PostgreSQL strong |
| Time-series databases            | yes      | no      | no     | no         | no       | 0     | **GAP.** No TimescaleDB or time-series work. |
| Graph databases                  | yes      | no      | no     | no         | no       | 0     | **GAP.** No Neo4j or graph DB work. |
| Unit + integration testing       | yes      | yes     | yes    | yes        | no       | 3     | 98%+ coverage, unit + integration |
| JWT auth & authorization         | yes      | yes     | yes    | no         | yes      | 3     | givemoney.fun: JWT refresh-token rotation |
| Scalable / distributed systems   | yes      | yes     | yes    | yes        | yes      | ok    | Strong |

## Nice-to-Have

| Keyword                          | Bucket | Skills | Elsewhere | Count | Notes |
|----------------------------------|--------|--------|-----------|-------|-------|
| Tokio / async runtime            | nice   | yes    | projects  | 1+    | Rust async projects |
| SQLx                             | nice   | no     | no        | 0     | gap |
| Dapr / Restate                   | nice   | no     | no        | 0     | gap |
| Axum + WebSocket                 | nice   | yes    | projects  | 3/2   | zkSettle Axum, givemoney.fun WebSocket |
| Apache Kafka                     | nice   | yes    | experience| 4     | Strong |
| Kubernetes                       | nice   | yes    | experience| 3     | Strong; AKS/Azure not present |
| Grafana                          | nice   | yes    | no        | 1     | listed |
| OpenTelemetry                    | nice   | no     | no        | 0     | Datadog tracing present, OTel specifically not. Honest gap. |
| Tracing / observability          | nice   | yes    | experience| 2     | Datadog auto-instrumentation |
| Other backend lang (Go/Py/Java)  | nice   | yes    | yes       | 8+    | Go is primary; Python, Java present |
| Ownership / debugging / RCA      | nice   | n/a    | yes       | ok    | Multiple incident-ownership bullets |

## Honest Gap Summary

These Must-Haves are **not** covered and were **not** fabricated to fill the matrix:

- **CQRS** (0): no real experience; not claimed.
- **Event Sourcing** (0): Kafka event-driven work only; pending your specifics if a true event-sourced system exists.
- **Actor-based concurrency** (0): Go concurrency is CSP/goroutines, not actors.
- **2-3 yrs production Rust backend** (thin): Rust depth is OSS (rustc, Zed) and on-chain (Solana/Anchor), not a long-running backend service.
- **gRPC** (thin): listed, but no backing project. Needs detail to be credible.
- **Time-series / graph DBs, TimescaleDB, Neo4j** (0): no experience.

Per the project's Accuracy-First rule, truthfulness overrides keyword completeness. Closing these gaps would require fabrication, so they are left open and disclosed.

Also note: JD requires **US work authorization, no sponsorship**. Candidate is Brazil-based (UTC-3, remote). Likely a hard ATS filter.
