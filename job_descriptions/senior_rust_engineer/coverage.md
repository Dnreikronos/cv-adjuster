# Keyword Coverage Matrix — Senior Rust Engineer

Counts from `pdftotext -enc UTF-8` extraction of the delivered PDF (2 pages).

## Must-Have

| Keyword                         | Required | Summary | Skills | Experience | OSS        | Projects | Count |
|---------------------------------|----------|---------|--------|------------|------------|----------|-------|
| Rust (expert)                   | yes      | yes     | yes    | no (Go job)| yes (3 repos) | yes   | 25    |
| Ownership Model                 | yes      | no      | yes    | no         | yes (#157270 capture) | no | 3   |
| Borrow Checker                  | yes      | yes     | yes    | no         | yes (E0621, Sway ref-mut) | no | 6 |
| Lifetimes                       | yes      | no      | yes    | no         | yes (#157280 region) | no  | 3   |
| Traits                          | yes      | yes     | yes    | no         | yes (trait solver) | no  | 4     |
| Macros                          | yes      | yes     | yes    | no         | yes (#156861)     | no   | 5     |
| Systems programming             | yes      | yes     | yes    | no         | yes (Zed/Sway)    | yes  | ok    |
| Multithreading                  | yes      | no      | yes    | yes (mutex/race) | yes (Zed deadlock) | no | 2 |
| Concurrent programming          | yes      | yes     | yes    | yes (3x)   | yes (deadlock)    | no   | 8     |
| Performance-critical            | yes      | yes     | yes    | yes (latency/query) | yes (Sway opt) | yes | 4 |
| Async / async-await             | yes      | yes     | yes    | no         | yes (rustc async ICE) | yes (axum/Tokio) | 6 |
| Tokio                           | yes      | yes     | yes    | no         | no                | yes (zkSettle) | 3 |
| Scalable backend services       | yes      | yes     | yes    | yes (140M+) | no               | yes  | ok    |
| Distributed systems             | yes      | yes     | yes    | yes (Kafka/microservices) | no | yes | 7   |
| Cargo / Rust toolchain          | yes      | yes     | yes    | no         | yes (build system) | no  | 2     |
| Git / version control           | yes      | yes     | yes    | implicit   | yes (all PRs)     | yes  | 11    |
| CI/CD pipelines                 | yes      | yes     | yes    | yes (test bullet) | no         | no   | 4     |

No Must-Have at Count 0. Every Must-Have appears in Experience, OSS, or Projects (not Skills alone).

## Nice-to-Have

| Keyword                       | Required | Where                                    | Count | Note |
|-------------------------------|----------|------------------------------------------|-------|------|
| Real-time systems             | nice     | Skills, Projects (WebSocket, 5s auctions, ~400ms) | 3 | covered |
| Web containers (WASM)         | nice     | Skills, Projects (DarkPool/zkSettle WASM) | 2 | covered as WASM/browser |
| Publishing on multiple platforms | nice  | Projects (givemoney.fun Twitch + Kick)   | 1 | covered |
| WebRTC                        | nice     | —                                        | 0 | GAP: no genuine experience, not claimed |
| Video processing              | nice     | —                                        | 0 | GAP: no genuine experience, not claimed |

## Honesty notes

- Day-job roles (Platform Builders, Docile) are **Golang**, not Rust. Rust proof comes entirely from OSS (rustc / Zed / Sway) and personal projects; the CV does not imply production Rust at the day job.
- Tokio surfaced via the zkSettle axum gateway (axum runs on Tokio) and Skills; not over-claimed as a day-job framework.
- WebRTC and video processing are absent and deliberately not fabricated.

## Section order

Proof-of-work order (Summary → Experience → Open Source → Projects → Skills → Education → Languages), with **rustc promoted to the top of Open Source** since rustc contributions are the most direct evidence of the JD's "Ownership, Borrow Checker, Lifetimes, Traits, Macros" requirement.
