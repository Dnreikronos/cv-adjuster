# Veda Backend Engineer - Keyword Coverage Matrix

Counts verified from `pdftotext -enc UTF-8 joao_soares_curriculum_vitae.pdf cv_reading_order.txt` after compiling with Tectonic.

| Keyword | Required | Summary | Skills | Experience | Projects | OSS | Count |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6+ years | yes | yes | no | no | no | no | 1 |
| Backend engineer | yes | yes | no | yes | no | no | 2 |
| Go | yes | yes | yes | yes | yes | no | 20 |
| Python | yes | yes | yes | yes | no | no | 4 |
| Java | yes | yes | yes | yes | no | no | 6 |
| Rust | yes | yes | yes | no | yes | yes | 17 |
| REST APIs | yes | yes | yes | yes | yes | no | 5 |
| PostgreSQL | yes | yes | yes | yes | yes | no | 9 |
| MySQL | yes | no | yes | no | no | no | 1 |
| Service-based architecture | yes | yes | yes | yes | no | no | 3 |
| Git | yes | no | yes | yes | yes | yes | 13 |
| Unit test / unit testing | yes | yes | yes | yes | no | no | 3 |
| Integration testing | yes | no | yes | no | no | no | 1 |
| CI/CD pipelines | yes | yes | yes | yes | no | no | 3 |
| AWS | yes | no | yes | no | no | no | 1 |
| Docker | yes | yes | yes | yes | no | no | 4 |
| Kubernetes | yes | yes | yes | yes | no | no | 3 |
| Production ownership | yes | no | yes | yes | no | no | 1 |
| Scoping | yes | no | no | yes | no | no | 3 |
| Design | yes | yes | yes | yes | no | no | 7 |
| Implementation | yes | yes | no | yes | no | no | 2 |
| Production delivery | yes | no | no | yes | no | no | 1 |
| Legacy components | yes | yes | yes | yes | no | no | 2 |
| Observability | yes | yes | yes | yes | no | no | 2 |
| Performance | yes | no | yes | yes | no | no | 2 |
| Data architecture | yes | no | yes | no | no | no | 1 |
| DeFi | preferred | yes | yes | yes | yes | no | 5 |
| Fintech | preferred | no | yes | no | yes | no | 2 |
| Crypto | preferred | yes | yes | no | yes | no | 2 |
| Asynchronous task queues | preferred | no | yes | no | no | no | 1 |
| Event-driven architecture | preferred | yes | yes | yes | no | no | 2 |
| Distributed systems design | preferred | no | yes | no | no | no | 1 |
| Open-source | preferred | yes | no | no | no | yes | 1 |

## Gap analysis

- AWS is present in Skills only. The base CV supports production cloud work on OCI with Docker, Kubernetes, ArgoCD, and Datadog, and the JD allows "AWS, GCP, Azure, or similar." I did not fabricate production AWS ownership.
- On-call rotation is not claimed. The JD allows on-call rotation or production ownership, and the CV truthfully emphasizes production ownership, incident debugging, observability, and reliability work.
- Yield vault implementation is not claimed. The CV uses DeFi, settlement, Solana, Solidity, ZK compliance, and crypto payments as adjacent proof without inventing vault experience.

## Section order rationale

Used: Summary, Professional Experience, Skills, Projects, Open Source Contributions, Education, Languages.

This JD is backend and ATS-heavy, with explicit requirements for languages, REST APIs, relational databases, service architecture, testing, CI/CD, cloud, Docker, and Kubernetes. Skills stays high after Experience for keyword proximity. Projects and Open Source Contributions follow to prove DeFi, fintech, crypto, production Rust, and open-source depth.

## Humanizer pass

Applied the `humanizer` skill checklist to the final CV text before delivery. Removed semicolons that extracted poorly, avoided em and en dashes, avoided generic AI-style filler, and kept wording concrete.

## Applika tracking

Skipped remote Applika creation because `applika whoami` failed with `AuthError: Please run applika login first.`

To record it later, first run `applika login`, then confirm the platform where this JD came from. The metadata already known from the JD is company `Veda`, role `Backend Engineer`, mode `active`, date `2026-06-21`, work mode `remote`, and experience level `senior`.
