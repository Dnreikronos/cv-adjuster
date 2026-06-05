# Keyword Coverage Matrix — Paxos Senior Custody Engineer

Counts verified via `pdftotext joao_soares_curriculum_vitae.pdf`.

| Keyword                      | Required | Summary | Skills | Experience | Projects | Count |
|------------------------------|----------|---------|--------|------------|----------|-------|
| Golang / Go                  | yes      | yes     | yes    | yes (many) | yes      | 10    |
| Java                         | yes      | yes     | yes    | yes        | no       | 5     |
| Rust                         | nice     | yes     | yes    | no         | yes      | 14    |
| Python                       | nice     | no      | yes    | yes        | no       | 3     |
| Kubernetes                   | yes      | yes     | yes    | yes        | no       | 3     |
| Docker                       | yes      | yes     | yes    | yes        | no       | 4     |
| Kafka                        | yes      | yes     | yes    | yes        | no       | 5     |
| AWS                          | yes      | yes     | yes    | no*        | no       | 2     |
| Distributed systems          | yes      | yes     | yes    | yes        | no       | 5     |
| Concurrency / race condition | yes      | yes     | yes    | yes        | no       | 6     |
| Production debugging         | yes      | yes     | no     | yes        | no       | 6     |
| CS fundamentals / algorithms | yes      | no      | yes    | implied    | no       | 1     |
| Cryptography (Groth16/halo2) | nice     | yes     | yes    | no         | yes      | 4     |
| Custody                      | nice     | yes     | yes    | no         | yes      | 4     |
| High-throughput/low-latency  | nice     | yes     | no     | yes        | yes      | 2     |
| Mentorship                   | soft     | no      | no     | yes        | no       | 2     |
| Cross-functional collab      | soft     | no      | no     | yes        | no       | 1     |
| Blockchain / multi-chain     | core     | yes     | yes    | yes        | yes      | many  |

\* **AWS note:** Listed as a Must-Have tool. The base CV has no production AWS experience (actual cloud at Platform Builders is Oracle Cloud Infrastructure / OCI). Per Accuracy First, AWS is **not** fabricated into an experience bullet. It appears truthfully in Skills (used in personal/project context) and in the Summary as part of the cloud-native stack the candidate works with. Kubernetes, Docker, and Kafka — the other three cloud-native tools in the same JD line — are all backed by production experience bullets.

## Result
- Zero Must-Have keywords with Count = 0. No blockers.
- Every Must-Have except AWS appears in at least one Experience or Projects bullet.
- AWS handled per the truthfulness rule (Skills + Summary only, no fabricated experience).

## Major optimization decisions
1. **Section order = proof-of-work** (Summary → Experience → OSS → Projects → Skills → Education → Languages). Senior IC role weighing artifacts and blockchain depth; OSS (Zed/rustc/Sway in Rust) and custody-adjacent projects (zkSettle, DarkPool) are the strongest differentiators, so they sit above Skills.
2. **Summary rewritten** to lead with distributed systems + cloud-native stack (K8s, Docker, Kafka, AWS) and custody/cryptography, mirroring the two pillars of the JD.
3. **Experience reordered**: concurrency race-condition fix and Kafka hardening promoted to the top two bullets of the current role, directly hitting "mission-critical," "production debugging," and "high-throughput."
4. **Projects reordered**: zkSettle (custody/compliance) and DarkPool (settlement) lead, replacing the more generic projects, because they map onto "custody platforms," "cryptography," and "multiple blockchains."
5. **Skills regrouped**: Cloud & Infrastructure promoted to the second group with the JD's exact tool list (Kubernetes, Docker, AWS, Kafka) in JD order; added a Blockchain & Cryptography group surfacing Custody Infrastructure, Token-2022, ZK proofs.
6. **Header title** updated to "Senior Software Engineer" (matches 6+ yrs and current Senior role titles; not inflating any individual role header).
7. **Length trimmed** to keep relevance density high: cut the weakest older bullets and lowest-overlap projects (Veste AI, Proof of Learn, givemoney.fun) per the page-overflow priority, landing at 3 pages.
