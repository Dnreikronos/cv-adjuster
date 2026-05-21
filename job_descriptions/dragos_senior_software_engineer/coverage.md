# Dragos - Keyword Coverage Matrix

| Keyword                     | Required | Summary | Skills | Experience | OSS  | Projects | Count |
|-----------------------------|----------|---------|--------|------------|------|----------|-------|
| Rust                        | must     | yes     | yes    | no         | yes  | yes      | 11    |
| Backend systems (5+ yrs)    | must     | yes     | yes    | yes (3x)   | no   | yes      | 9+    |
| PostgreSQL (3+ yrs)         | must     | yes     | yes    | yes (3x)   | no   | yes      | 9     |
| Postgres                    | must     | yes     | yes    | yes (3x)   | no   | yes      | 9     |
| Elasticsearch (3+ yrs)      | must     | no      | yes    | no         | no   | no       | 1     |
| Microservices (3+ yrs)      | must     | yes     | yes    | yes (4x)   | no   | no       | 9     |
| AI tools / models           | must     | yes     | yes    | yes (RAG)  | no   | yes      | 19    |
| RAG / LLM integration       | must     | yes     | yes    | yes        | no   | yes      | 7     |
| Third-party integration     | must     | yes     | no     | yes (Kafka, Datadog, OCI) | no | yes (Helius, OAuth) | 1+ |
| VLAN / SDN / VXLAN          | must     | no      | no     | no         | no   | no       | 0  <-- GAP, not fabricated |
| Networking devices/security | nice     | no      | no     | no         | no   | no       | 0  <-- not claimed |
| Go (production)             | nice     | yes     | yes    | yes        | no   | yes      | 18    |
| Python (production)         | nice     | no      | yes    | yes        | no   | no       | 3     |
| Kotlin                      | nice     | no      | no     | no         | no   | no       | 0  <-- not claimed |
| Cloud-first development     | nice     | no      | yes    | yes (K8s, AWS) | no | no       | 2     |
| Information security        | nice     | no      | yes    | no         | yes (deadlock fix) | yes (ZK, smart contract security) | 3+ |
| Microsegmentation           | nice     | no      | no     | no         | no   | no       | 0  <-- not claimed |
| Kafka                       | implied  | yes     | yes    | yes (2x)   | no   | no       | 4     |
| Kubernetes                  | implied  | yes     | yes    | yes        | no   | no       | 3     |
| Docker                      | implied  | no      | yes    | yes        | no   | no       | 2     |
| Anchor / Solana             | nice (Rust depth) | yes | yes | no       | no   | yes      | 10    |
| Concurrency / debugging     | implied  | yes     | no     | yes        | yes  | no       | 5+    |
| Peer feedback / mentorship  | soft     | no      | no     | yes (mentor 5 + 60+) | no | no | 2     |
| Remote                      | soft     | yes (header) | no | yes        | no   | no       | 4     |

## Blockers

- None on Must-Haves except **VLAN/SDN/VXLAN** which is intentionally not fabricated (no production network engineering experience). Flagged honestly in cover letter.
- **Elasticsearch** count = 1 (skills only). User has listed it in base CV, no Experience-bullet usage. Treated as "familiar / nice-to-have" weight. Not claimed as 3+ years.

## Section Order Justification

Order: Summary > Experience > OSS > Projects > Skills > Education > Languages.

Reason: Dragos is a proof-of-work role for Rust. Candidate's Rust depth lives in OSS (Zed, 30 merged PRs) and on-chain projects (zkSettle, DarkPool, Pattpay). Skills below artifacts so the hiring manager reaches Rust evidence before keyword surface. Matches user's standing preference (gotchas.md, memory feedback_section_order).
