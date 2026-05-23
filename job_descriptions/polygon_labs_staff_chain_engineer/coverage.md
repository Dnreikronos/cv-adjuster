# Keyword Coverage Matrix — Polygon Labs Staff Engineer, Chain Engineering

| Keyword                          | Required | Summary | Skills | Experience | Projects | OSS | Count |
|----------------------------------|----------|---------|--------|------------|----------|-----|-------|
| Go / Golang                      | yes      | yes     | yes    | yes (3x)   | yes      | -   | 22    |
| Distributed systems              | yes      | yes     | yes    | yes        | -        | -   | 7     |
| Blockchain infrastructure        | yes      | yes     | yes    | yes        | yes (6x) | -   | 10+   |
| Ethereum / EVM                   | yes      | yes     | yes    | yes        | yes      | -   | 6     |
| Solidity                         | nice     | -       | yes    | yes        | yes (3x) | -   | 6     |
| Solana                           | nice     | yes     | yes    | yes        | yes (4x) | -   | 12    |
| Geth                             | yes      | -       | -      | -          | -        | -   | 0 (gap — see notes) |
| Consensus mechanisms             | yes      | -       | yes    | -          | yes (DEX matching) | - | 1 |
| Performance optimization         | yes      | yes     | yes    | yes        | -        | -   | 5     |
| Low-latency / throughput         | yes      | yes     | yes    | yes        | yes      | -   | 4     |
| Concurrency / threading          | yes      | yes     | yes    | yes (3x)   | -        | -   | 7     |
| Kubernetes                       | nice     | yes     | yes    | yes        | -        | -   | 3     |
| Kafka                            | nice     | yes     | yes    | yes        | -        | -   | 4     |
| PostgreSQL                       | nice     | yes     | yes    | yes        | yes      | -   | 8     |
| MEV mitigation                   | yes      | yes     | yes    | -          | yes      | -   | 3     |
| PBS (proposer-builder separation)| yes      | -       | -      | -          | -        | -   | 0 (gap — see notes) |
| Parallel execution               | nice     | -       | -      | yes (goroutines/concurrency) | yes | - | adjacent |
| Stablecoin payment lanes         | yes      | yes     | yes    | -          | yes (2x) | -   | 6     |
| ZK / proofs                      | nice     | yes     | yes    | -          | yes (3x) | -   | 7     |
| AI-assisted development (daily)  | yes      | yes     | yes    | yes        | yes      | -   | 4+    |
| Claude / Cursor                  | yes      | yes     | yes    | yes        | yes      | -   | 6     |
| Public OSS / protocols           | nice     | yes     | -      | -          | -        | yes (Zed) | 1 strong |
| Async distributed teams          | yes      | -       | -      | yes        | -        | -   | 2     |
| Mentorship                       | yes      | -       | -      | yes (2x)   | -        | -   | 2     |

## Honest Gaps (not claimed)

- **Geth**: No production contributions to go-ethereum. Solidity/EVM exposure is via writing and deploying contracts, not modifying clients. Per CLAUDE.md truthfulness rule, not claimed anywhere in the CV. JD itself states "Hands-on experience with Ethereum clients (such as Geth) or similar systems" — adjacent client-level work (Anchor program execution path knowledge, Zed editor systems-level Rust work) is the nearest analog.
- **PBS (proposer-builder separation)**: No direct PBS implementation experience. Adjacent: DarkPool-Exchange handles the order-flow privacy and matching-fairness problem that PBS targets at the L1 layer.
- **7+ years staff/senior scope**: Candidate is at 6 years with two senior-titled Go roles + heavy OSS/protocol artifacts. JD explicitly invites applicants who don't meet every point. Tailoring keeps actual titles (no inflation), surfaces cross-system architecture and mentorship signals where they truthfully exist.

## Section Order Rationale

Proof-of-work order: Summary → Experience → OSS (Zed/Rust) → Projects → Skills → Education → Languages.

JD is a Staff IC role at an AI-native blockchain protocol company. Two signals drove the order:

1. **OSS preferred qualification** explicitly listed → Zed contributions (Rust, systems-level, public protocol-adjacent) move above Skills.
2. **Web3/protocol artifacts** are the strongest evidence the candidate can ramp on protocol work (DarkPool batch auctions for MEV, Pattpay for Solana payment lanes, zkSettle for ZK + stablecoins) → Projects sit before Skills.

Skills section still leads with Languages (Go, Rust) and a Blockchain & Protocol group front-loaded with EVM / MEV / payment-lane terms to satisfy ATS keyword density near the document head.
