# Keyword Coverage Matrix - Feldera Rust Backend Engineer

OSS = Open Source Contributions section (rustc / Zed / Sway), which is the primary Rust proof for this role.

| Keyword                         | Required | Summary | Skills | Experience | Projects/OSS | Count | Notes |
|---------------------------------|----------|---------|--------|------------|--------------|-------|-------|
| Rust                            | yes      | yes     | yes    | no (Go job)| yes (OSS+Proj)| 10   | rustc + Zed + Sway = systems-Rust proof |
| Go / Golang (comparable lang)   | yes      | yes     | yes    | yes (heavy)| yes (Proj)   | 15    | 6+ yrs production |
| Data integrations / pipelines   | yes      | yes     | yes    | yes        | yes (indexer)| 4     | "data pipeline" |
| Connectors / ingest adapters    | yes      | yes(ingestion)| yes(Data&Streaming)| yes (Kafka ingestion)| yes (webhook indexer)| 3+ | reframed truthfully, not "connector" verbatim |
| Apache Kafka                    | yes      | yes     | yes    | yes        | no           | 4     | |
| Postgres / PostgreSQL           | yes      | yes     | yes    | yes        | yes          | 9     | Oracle->Postgres migration |
| Delivery semantics              | yes      | no      | yes    | yes(idempotent)| no       | 1+    | idempotency x3 |
| Ordering                        | yes      | no      | yes    | yes        | no           | 1+    | "correct, ordered processing" |
| Fault tolerance / recovery      | yes      | yes     | yes    | yes(dedup) | no           | 2+    | |
| Idempotency                     | yes      | yes     | yes    | yes        | no           | 3     | 99.99% |
| Distributed systems             | yes      | yes     | yes    | yes        | no           | 3     | |
| Troubleshooting / debugging     | yes      | yes(debugs)| yes | yes(Debugged)| yes (OSS ICEs)| 3+ | across system boundaries |
| Protobuf                        | yes      | no      | yes    | no         | no           | 1     | via gRPC |
| JSON                            | yes      | no      | yes    | no         | no           | 1     | REST/JSON |
| gRPC                            | nice     | no      | yes    | no         | no           | 1     | |
| Concurrency                     | yes      | no      | yes    | yes        | no           | 3     | goroutines, mutex, race fixes |
| Remote / async / self-directed  | yes      | yes     | no     | yes(distributed)| no      | 5     | contact line + summary |
| Performance / throughput        | yes      | no      | no     | yes(+50%, latency -40%)| yes | 2+ | |

## Deliberate truthful omissions (NOT blockers)

The JD requires "one or more of: Kafka, Delta Lake, Iceberg, Postgres" and "working knowledge of ... e.g. Avro, Protobuf, JSON, Parquet". João satisfies both via genuine experience, so the following are intentionally NOT claimed (no production/serious usage exists):

| Keyword     | Status        | Why omitted |
|-------------|---------------|-------------|
| Delta Lake  | not claimed   | No experience. Requirement satisfied by Kafka + Postgres. |
| Iceberg     | not claimed   | No experience. Requirement satisfied by Kafka + Postgres. |
| Parquet     | not claimed   | No experience. Serialization req satisfied by Protobuf + JSON. |
| Avro        | not claimed   | No experience. Serialization req satisfied by Protobuf + JSON. |
| CDC         | not claimed as skill | No CDC pipeline built. Adjacent work (idempotent/ordered Kafka ingestion) surfaced in Experience + cover letter, framed honestly. CDC is a job responsibility, not a minimum requirement. |
| Checkpointing | not claimed | No explicit checkpointing work. Adjacent reliability work (idempotency, dedup, fault tolerance) covers the broader requirement. |

## Result

All Must-Have minimum requirements that João genuinely meets have Count >= 1 and appear in context (Summary/Experience/OSS), not Skills alone. The lakehouse/serialization gaps are covered by the JD's "one or more of" / "e.g." phrasing and are left unclaimed to preserve truthfulness.
