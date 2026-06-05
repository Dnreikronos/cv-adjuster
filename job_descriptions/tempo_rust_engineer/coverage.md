# Keyword Coverage Matrix - Tempo Software Engineer (Rust)

Verified against `pdftotext joao_soares_curriculum_vitae.pdf`. Counts are extracted-text occurrences.

| Keyword                          | Required | Summary | Skills | Experience | OSS | Projects | Count |
|----------------------------------|----------|---------|--------|------------|-----|----------|-------|
| Rust                             | yes      | yes     | yes    | yes (Borderless) | yes | yes | 24 |
| Scalable distributed systems     | yes      | yes     | yes    | yes (Go microservices/Kafka) | - | yes (DEX engine, off-chain Rust) | 4 |
| Performance / benchmarking       | yes      | yes     | yes    | yes (latency 40%, throughput 50%) | - | yes (200K CU, ~400ms finality) | 5 |
| Ownership / full lifecycle       | yes      | -       | -      | yes        | yes | yes      | implied |
| Communication / collaboration    | yes      | yes     | -      | yes (mentoring, 20+ workshops) | yes | - | yes |
| Ethereum                         | yes      | yes     | yes    | -          | -   | yes      | 4     |
| EVM                              | yes      | yes     | yes    | -          | -   | yes (Solidity verifier on EVM) | 3 |
| Solidity                         | context  | yes     | yes    | yes        | -   | yes      | 8     |
| Foundry                          | context  | yes     | yes    | yes        | -   | yes      | 5     |
| Stablecoins                      | domain   | yes     | yes    | -          | -   | yes (zkSettle) | 4 |
| Payments                         | domain   | -       | yes    | -          | -   | yes (Pattpay, givemoney) | 5 |
| Concurrency                      | context  | yes     | yes    | yes        | -   | -        | 5     |

## GAPS (flagged, not faked)

The JD's central technical ask is Ethereum-core / client-level. The base CV does not contain it, so it is intentionally absent:

| Missing keyword         | Required | Why omitted |
|-------------------------|----------|-------------|
| reth                    | yes (ideal) | No experience with the reth Ethereum execution client. Not claimed. |
| Execution Layer (internals) | yes  | Candidate's EVM exposure is application-level (writing/deploying Solidity contracts, integrating on-chain verifiers), not client/EL-internals. Not claimed. |
| Consensus mechanisms    | yes      | No protocol/consensus-engineering experience. Not claimed. |

## Decisions

- **Honest positioning, partial fit.** Strongest genuine overlap: deep Rust systems work (Zed, rustc, and Sway, a blockchain smart-contract compiler at Fuel), performance-critical DeFi systems in Rust (DarkPool matching engine, zkSettle off-chain Rust workspace), EVM application/contract work, and the payments/stablecoin domain (Pattpay, givemoney, zkSettle). This is a strong Rust + EVM-app + blockchain-compiler engineer, not an Ethereum-core/client engineer.
- **No Must-Have at Count 0 among the overlap set.** The three gap items above are real gaps in background; faking them would violate accuracy rules. Surfaced here so the candidate decides whether to apply and how to address reth/consensus/EL in interview.
- **Sway = closest adjacent signal.** Compiler internals for a blockchain smart-contract language (FuelVM target) is the nearest thing to VM/protocol-level work and is emphasized in the summary and OSS section.
- **Section order:** Summary → Experience → Open Source → Projects → Skills → Education → Languages (proof-of-work; Paradigm/Tempo is OSS-heavy and Rust-systems-heavy, so artifacts lead).
- **Length:** 3 pages, within target. All projects retained.
