# Helius Staff Engineer (Data Streaming) — Keyword Coverage Matrix

JD: Staff Engineer, Data Streaming team. Owns Laserstream and related real-time Solana state delivery.

## Must-Have

| Keyword                       | Required | Summary | Skills | Experience       | OSS/Projects     | Count |
|-------------------------------|----------|---------|--------|------------------|------------------|-------|
| Rust                          | yes      | yes     | yes    | yes (RD stack)   | Zed, zkSettle, Pattpay, DarkPool, Crypto-Tip | 8+ |
| Backend engineering           | yes      | yes     | yes    | yes (all roles)  | n/a              | 5+    |
| Streaming systems             | yes      | yes     | yes    | yes (Kafka)      | givemoney.fun (WebSocket), Auto-Issue (SSE) | 5+ |
| Apache Kafka                  | yes      | yes     | yes    | yes (RD)         | n/a              | 3     |
| PostgreSQL                    | yes      | yes     | yes    | yes (RD, Docile) | Pattpay, Auto-Issue | 6+ |
| Production operations         | yes      | yes     | yes    | yes (RD Datadog) | n/a              | 4     |
| High-throughput / low-latency | yes      | yes     | yes    | yes (140M+, 40% latency) | zkSettle (<200K CU), Pattpay (400ms) | 6+ |
| Mentorship / leadership       | yes      | no      | no     | yes (RD 5 eng, Borderless 60+) | n/a | 3 |
| Linux internals               | yes      | no      | yes    | yes (tech stack) | n/a              | 2     |
| Distributed systems           | yes      | yes (implicit) | yes | yes (microservices, RD) | n/a       | 3+    |
| Observability                 | yes      | yes     | yes    | yes (Datadog, ELK, Zap) | givemoney.fun | 4+ |
| Communication / writing       | yes      | no      | no     | yes (mentorship) | OSS PRs (proof)  | 2+    |

## Nice-to-Have / Differentiators

| Keyword               | Bucket | Summary | Skills | Experience | Projects                       | Count |
|-----------------------|--------|---------|--------|------------|--------------------------------|-------|
| Solana                | nice   | yes     | yes    | no         | zkSettle, Pattpay, givemoney.fun, Crypto-Tip | 6+ |
| Anchor                | nice   | no      | yes    | no         | zkSettle, Pattpay, givemoney.fun, Crypto-Tip | 5 |
| Helius Webhooks       | nice   | yes     | yes    | no         | zkSettle                       | 3     |
| Token-2022            | nice   | yes     | yes    | no         | zkSettle, Pattpay, givemoney.fun | 4 |
| WebSocket / SSE       | nice   | no      | yes    | no         | givemoney.fun, Auto-Issue      | 3     |
| Concurrency           | nice   | no      | yes    | yes (goroutines, mutex, throughput 50%) | n/a | 3+ |
| ZK Proofs             | nice   | no      | yes    | no         | zkSettle, DarkPool, Proof-of-Learn | 4 |

## Gaps (acknowledge, do not fabricate)

| Keyword     | Status         | Mitigation                                                                 |
|-------------|----------------|----------------------------------------------------------------------------|
| ClickHouse  | not in base CV | Compensated by PostgreSQL query-optimization track record (85% reduction, index rewrites) and schema design experience. Mention willingness to ramp in cover letter. |
| RocksDB     | not in base CV | Compensated by general DB internals fluency, Light Protocol state compression (zkSettle), and Mongo/Postgres index tuning. |
| NATS        | not in base CV | Kafka + RabbitMQ + SQS coverage demonstrates pub/sub fluency. |
| Flink       | not in base CV | Event-driven architecture coverage demonstrates stream-processing fundamentals. |
| Kinesis     | not in base CV | SQS + Kafka show equivalent AWS streaming concepts. |
| 8+ yrs backend | candidate has 6+ | Reframed honestly in summary; depth + Staff-level scope (140M+ tx, 60+ microservices, Datadog rollout) demonstrated through achievements rather than year count. |
| C++         | not in base CV | Rust covers systems-language requirement (JD says "Rust or equivalent"). |

## Section Order Rationale

Order chosen: Summary → Professional Experience → Open Source Contributions → Projects → Skills → Education → Languages.

Reason: Helius is a Solana infra company that values proof of work. Candidate's strongest signals are (1) the Solana projects (especially zkSettle, which explicitly integrates Helius webhooks) and (2) the Rust OSS contributions to Zed. Putting OSS + Projects above Skills surfaces the artifacts a Staff-level hiring manager actually evaluates on, rather than burying them under a keyword surface.

## Blockers

None. Every Must-Have appears at least once in Experience or Projects (not Skills alone). Gaps are limited to specific database engines (ClickHouse, RocksDB) and specific stream tools (NATS, Flink, Kinesis), which are not present in the base CV and will not be fabricated.
