# Keyword Coverage Matrix — Underdog Exchange Engineer

| Keyword                       | Required | Summary | Skills | Experience | Projects | OSS | Count |
|-------------------------------|----------|---------|--------|------------|----------|-----|-------|
| Go / Golang                   | yes      | yes     | yes    | yes (3x)   | yes      | -   | 21    |
| Rust                          | yes      | yes     | yes    | -          | yes (4x) | yes | 12    |
| Java                          | nice     | -       | yes    | yes        | -        | -   | 3     |
| Low-latency systems           | yes      | yes     | yes    | -          | yes      | -   | 2     |
| High-throughput / high-volume | yes      | yes     | yes    | yes        | -        | -   | 2     |
| Concurrency / threading       | yes      | yes     | yes    | yes (3x)   | -        | -   | 6     |
| Order matching                | yes      | -       | yes    | -          | yes (2x) | -   | 3     |
| Trade execution / settlement  | yes      | -       | yes    | -          | yes (3x) | -   | 5+    |
| REST APIs                     | yes      | -       | yes    | yes (2x)   | yes      | -   | 4     |
| WebSockets                    | yes      | -       | yes    | -          | yes      | -   | 2     |
| FIX protocol                  | yes      | -       | -      | -          | -        | -   | 0 (gap, not in candidate's background — left out per truthfulness rule) |
| Market data / data feeds      | yes      | -       | yes    | -          | yes      | -   | 2     |
| Crypto exchange / DEX         | nice     | yes     | yes    | -          | yes (3x) | -   | 7     |
| Apache Kafka                  | nice     | yes     | yes    | yes        | -        | -   | 4     |
| PostgreSQL                    | nice     | yes     | yes    | yes (2x)   | yes      | -   | 8     |
| Kubernetes                    | nice     | yes     | yes    | yes        | -        | -   | 3     |
| Distributed systems           | yes      | yes     | yes    | yes        | -        | -   | 3     |
| Observability / Datadog       | nice     | yes     | yes    | yes        | -        | -   | 3     |
| Solana / Solidity (Web3)      | nice     | yes     | yes    | yes        | yes      | -   | 10+   |
| Consumer-facing systems       | nice     | -       | -      | yes        | yes      | -   | 2     |
| Remote-first                  | nice     | yes     | -      | yes        | -        | -   | 2     |

## Notes

- FIX protocol is a stated requirement but candidate has no production FIX experience. Per CLAUDE.md "Accuracy First", it is NOT claimed anywhere. REST and WebSockets are emphasized as the comparable strengths.
- DarkPool-Exchange (batch-auction order matching, ZK proofs, on-chain settlement) and Pattpay (Solana payment exchange with ~400ms finality, position management, clearing) are positioned as the primary proof of exchange-infrastructure capability.
- High-performance/concurrency emphasis routed through the Platform Builders role (140M+ tx/month, mutex synchronization, Kafka idempotency, 40% latency reduction via goroutine refactoring).

## Section Order Rationale

Used proof-of-work order: Summary → Experience → OSS (Zed/Rust) → Projects → Skills → Education → Languages. Underdog values demonstrable exchange-building and Rust capability; the Zed PRs and DarkPool-Exchange project carry that signal harder than a Skills keyword list. Per memory feedback, artifacts always go above Skills.
