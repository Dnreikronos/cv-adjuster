# Keyword Coverage Matrix - Offchain Labs, Senior Backend Engineer, Rust (Nitro)

Live Lever posting title: **Senior Backend Engineer, Rust** (Nitro team). Regenerated 2026-06-12.
Counts verified via `pdftotext -enc UTF-8` extraction of the final 2-page PDF.

## Must-Have (from "Who you are" + core work areas)

| Keyword                  | Required | Summary | Skills | Experience | Projects | Count |
|--------------------------|----------|---------|--------|------------|----------|-------|
| Rust                     | yes      | yes     | yes    | yes (OSS)  | yes      | 11    |
| Distributed systems      | yes      | yes     | yes    | yes        | no       | 4     |
| Production systems       | yes      | yes     | no     | yes        | no       | 2     |
| Performance optimization | yes      | yes     | yes    | yes        | yes      | 3     |
| Concurrency              | yes      | yes     | yes    | yes        | no       | 5     |
| State management         | yes      | yes     | yes    | yes        | no       | 3     |
| Reliability              | yes      | yes     | no     | yes        | no       | 2     |
| Security                 | yes      | yes     | no     | no         | yes      | 2     |
| Observability            | yes      | no      | yes    | yes        | no       | 2     |
| Systems programming      | yes      | no      | yes    | yes (OSS)* | no       | 1     |

\* "Compiler internals / IR / Codegen" in the OSS section (rustc, Sway) is the literal
systems-programming / execution-environment proof, even where the exact phrase is not repeated.

## Nice-to-Have

| Keyword                     | Required | Summary | Skills | Experience | Projects | Count |
|-----------------------------|----------|---------|--------|------------|----------|-------|
| WASM / WebAssembly          | nice     | yes     | yes    | no         | yes      | 8     |
| Blockchain / smart contract | nice     | yes     | yes    | yes        | yes      | 7     |
| OSS in the Rust ecosystem   | nice     | yes     | -      | yes        | -        | rustc + Zed + Sway |
| Ethereum                    | nice     | yes     | yes    | yes        | yes      | 4     |
| Solana                      | nice     | yes     | yes    | yes        | yes      | 6     |

## Result

No Must-Have keyword has Count = 0. Every Must-Have appears at least once in Experience or
Projects (not Skills alone). "State management" and "Security" were reframed into Experience and
Projects respectively (consumer state management on the Kafka consumers; the dark-pool privacy
property described as a security property), both truthful to existing work.

## Honesty notes (NOT claimed)

The production day-job experience is Go, not Rust. The Rust depth is open-source (rustc, Zed,
Sway) plus personal Web3 projects (DarkPool, zkSettle, Pattpay, Crypto-Tip). The summary states
this split explicitly ("6+ years building production backend and distributed systems, plus deep
open-source Rust work") and never implies production Rust job tenure. This is the central
judgment call for this application: the JD asks for "production-level Rust engineering
experience"; the candidate's production tenure is Go, with substantial Rust in OSS and projects.

The JD lists "network performance" (P2P blockchain networking) and "transaction execution" (an
on-chain execution engine). The candidate has no P2P-networking or on-chain
transaction-execution-engine experience, so neither is claimed. Adjacent, truthful coverage is
provided instead: execution environments / runtimes via compiler-internals OSS (rustc, Sway IR
backend) and Rust-to-WASM proof execution (DarkPool, zkSettle); performance via production
latency/throughput/query metrics and on-chain compute-unit and finality figures.

## Section order rationale

Proof-of-work order used: Summary -> Professional Experience -> Open Source Contributions ->
Projects -> Skills -> Education -> Languages. The JD lists "Open source contributions within the
Rust ecosystem" as a nice-to-have and the role is Rust-systems / compiler-adjacent (Stylus
compiles Rust to WASM). OSS (rustc/Zed/Sway) is the candidate's strongest signal, so it is
promoted above Skills. Within OSS, rustc leads as the purest Rust-ecosystem + compiler signal,
then Zed (largest body, 30 merged), then Sway (blockchain compiler / IR, closest to Stylus).
