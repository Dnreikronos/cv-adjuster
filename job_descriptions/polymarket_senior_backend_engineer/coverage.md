# Polymarket Senior Backend Engineer — Keyword Coverage Matrix

| Keyword                          | Required | Summary | Skills | Experience | OSS | Projects | Count |
|----------------------------------|----------|---------|--------|------------|-----|----------|-------|
| Go (Golang)                      | yes      | yes     | yes    | yes (5x)   | no  | yes (3x) | 18    |
| Rust                             | yes      | yes     | yes    | no         | yes | yes (4x) | 13    |
| Concurrency                      | yes      | yes     | yes    | yes        | yes | no       | 5     |
| Lock contention                  | yes      | yes     | yes    | yes        | no  | no       | 2     |
| Race condition                   | yes      | no      | yes    | yes        | no  | no       | 3     |
| Mutex                            | yes      | no      | yes    | yes        | no  | no       | 2     |
| Goroutines                       | yes      | no      | yes    | yes        | no  | no       | 2     |
| Low-latency                      | yes      | yes     | yes    | yes        | no  | no       | 4     |
| Observability / tracing          | yes      | yes     | yes    | yes        | no  | no       | 2     |
| Datadog                          | yes      | yes     | yes    | yes        | no  | no       | 4     |
| Prometheus                       | nice     | yes     | yes    | no         | no  | no       | 2     |
| Metrics                          | yes      | no      | yes    | yes        | no  | no       | 2     |
| Logs / structured logging        | yes      | no      | yes    | no         | no  | yes      | 2     |
| Distributed tracing              | yes      | yes     | yes    | yes        | no  | no       | 2     |
| EVM                              | yes      | yes     | yes    | yes        | no  | yes (2x) | 4     |
| Ethereum                         | yes      | no      | yes    | yes        | no  | yes      | 2     |
| Solana                           | nice     | yes     | yes    | yes        | no  | yes (4x) | 9     |
| Matching engine                  | nice     | yes     | yes    | no         | no  | yes      | 4     |
| Settlement                       | yes      | yes     | yes    | no         | no  | yes (3x) | 7     |
| On-chain / off-chain             | yes      | yes     | yes    | no         | no  | yes (4x) | 10    |
| Smart contracts / Solidity       | nice     | yes     | yes    | yes        | no  | yes (2x) | 5     |
| Reorgs / transaction lifecycle   | nice     | no      | no     | yes        | no  | no       | 1     |
| PostgreSQL                       | nice     | yes     | yes    | yes (2x)   | no  | yes      | 8     |
| Redis                            | nice     | yes     | yes    | no         | no  | no       | 2     |
| gRPC                             | nice     | no      | yes    | no         | no  | no       | 1     |
| Protobuf                         | nice     | no      | yes    | no         | no  | no       | 1     |
| Kubernetes                       | nice     | no      | yes    | yes        | no  | no       | 2     |
| AWS                              | nice     | no      | yes    | no         | no  | no       | 1     |
| Kafka / messaging                | -        | no      | yes    | yes        | no  | no       | 4     |
| Backpressure / Worker pools      | yes      | no      | yes    | yes        | no  | no       | 2     |
| ZK Proofs                        | -        | yes     | yes    | no         | no  | yes (2x) | 5     |
| DEX                              | bonus    | yes     | yes    | no         | no  | yes      | 8     |
| MEV / front-running              | bonus    | no      | yes    | no         | no  | yes      | 2     |

## Gaps & Notes
- gRPC and Protobuf are listed as plus items; covered in Skills only — no direct production bullet (truthful: candidate's production work is REST-heavy).
- AWS covered in Skills; production work is OCI-primary, AWS is project/secondary. Not inflated.
- pprof specifically: not explicitly named; "runtime metrics" and "Datadog auto-instrumentation" in Experience cover the observability surface truthfully without claiming pprof-specific work.
- Reorg handling: zkSettle and DarkPool-Exchange involve on-chain/off-chain reconciliation, which is the closest truthful framing; reorgs are not explicitly claimed.

## Section Order Justification
Senior IC role with strong artifact signal (matching engine project + Zed Rust contributions). Order: Summary → Experience → OSS → Projects → Skills → Education → Languages. Artifacts above Skills so the DarkPool-Exchange matching engine and Zed deadlock fix surface before keyword density takes over.
