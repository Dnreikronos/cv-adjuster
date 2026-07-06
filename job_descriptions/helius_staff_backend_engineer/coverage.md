# Helius Staff Backend Engineer, Gatekeeper - Keyword Coverage Matrix

Generated: 2026-06-17

## Must-Have

| Keyword | Required | Summary | Skills | Experience | Projects/OSS | Count |
|---|---|---|---|---|---|---|
| High-throughput backend systems | yes | yes | yes | yes (2x) | no | 4 |
| Production systems | yes | yes | yes | yes (3x) | no | 5 |
| Distributed services | yes | yes | yes | yes | yes (Zed subsystems) | 5 |
| API gateway | yes | yes | yes | no | yes (zkSettle axum API gateway) | 3 |
| WebSockets | yes | yes | yes | no | yes (givemoney.fun) | 3 |
| HTTP APIs | yes | no | yes | yes (REST API) | yes (REST/SSE API) | 4 |
| TCP / TLS / keepalives | yes | no | yes | no | no | 3 |
| Timeouts / retries | yes | no | yes | yes (retry conditions) | no | 3 |
| Connection reuse / pooling | yes | yes | yes | yes (connection-pool management) | no | 4 |
| Load balancing | yes | no | yes | no | no | 1 |
| Backpressure | yes | no | yes | no | no | 1 |
| Performance engineering | yes | yes | yes | yes (latency, throughput, query tuning) | yes (Zed rendering fix) | 8 |
| Profiling | yes | no | yes | no | no | 1 |
| Latency / throughput | yes | yes | yes | yes (40% latency, 50% throughput) | yes (400ms finality) | 6 |
| Observability | yes | yes | yes | yes (Datadog, tracing, metrics) | yes (ELK logging) | 6 |
| Production health visibility | yes | yes | yes | yes | no | 3 |
| Security / abuse controls | yes | no | yes (rate limiting) | yes (validation service) | yes (rate limiting, OAuth, JWT) | 4 |
| Rate limiting | yes | yes | yes | no | yes (givemoney.fun) | 3 |
| Cross-team delivery | yes | no | yes | yes (engineering and DevOps teams, internal platform) | no | 3 |
| Mentorship | yes | no | yes | yes (5 engineers, 60+ engineers) | no | 3 |
| Remote collaboration | yes | yes (remote) | yes | yes (remote roles) | no | 4 |

## Nice-to-Have

| Keyword | Required | Summary | Skills | Experience | Projects/OSS | Count |
|---|---|---|---|---|---|---|
| Rust | nice | yes | yes | no | yes (Zed, Solana projects) | 10+ |
| Solana | nice | yes | yes | yes (Borderless) | yes (zkSettle, Pattpay, givemoney.fun) | 8+ |
| Helius webhooks | nice | yes | yes | no | yes (zkSettle) | 3 |
| Crypto infrastructure | nice | yes | yes | yes | yes | 5+ |
| Long-lived connections / streaming | nice | yes (WebSockets) | yes | no | yes (WebSocket, SSE, PTY streaming) | 5 |
| Internal platforms | nice | no | yes | yes (Golang internal platform) | no | 2 |
| Incident response / on-call | nice | no | not claimed | not claimed | not claimed | 0 |
| Anycast / multi-region edge | nice | not claimed | not claimed | not claimed | not claimed | 0 |
| Market data / trading systems | nice | no | no | no | yes (DarkPool not included in final CV due space) | 0 |

## Optimization Notes

- Section order is Summary, Professional Experience, Open Source Contributions, Projects, Skills, Education, Languages. This matches the JD's Staff-level proof-of-work signal: operational backend experience first, then Rust OSS and Solana artifacts before keyword lists.
- The CV does not claim anycast, multi-region edge deployments, or explicit on-call ownership because those are not present in `cv_base.tex`.
- Networking coverage is concentrated in Skills and adjacent experience: WebSockets, HTTP APIs, timeouts, retries, connection reuse, connection pooling, load balancing, rate limiting, and API gateway patterns.
- Gatekeeper-specific positioning comes from truthful overlap: high-throughput Kafka services, request latency reduction, Datadog observability, WebSocket/SSE projects, rate limiting, Solana/Helius webhook experience, and production service hardening.
