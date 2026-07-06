# Keyword Coverage Matrix - Instacart Senior Software Engineer, Key-Value Storage

Counts verified from `pdftotext joao_soares_curriculum_vitae.pdf` after compilation.

| Keyword | Required | Summary | Skills | Experience | Projects | Count | Notes |
|---|---|---|---|---|---|---:|---|
| 4+ years software engineer | yes | yes | no | yes | no | 1 | Summary states 6+ years. |
| Large-scale cloud services | yes | yes | yes | yes | no | 3 | 140M+ transactions, 60+ services, Kubernetes. |
| Go | stack | yes | yes | yes | yes | 19 | Primary production language. |
| Python | stack | no | yes | yes | no | 2 | Automation and RAG work. |
| Rust | stack | yes | yes | no | yes | 10 | OSS and Web3 systems work. |
| Valkey | stack | no | no | no | no | 0 | Not in base CV, omitted to avoid fabrication. |
| Redis | yes | no | yes | no | no | 1 | Skills only; no 1+ year production evidence in base CV. |
| Memcd / Memcached | stack | no | no | no | no | 0 | Not in base CV, omitted to avoid fabrication. |
| In-memory datastore | yes | no | no | no | no | 0 | Gap. Redis appears in Skills, but no hands-on duration is supported by the base CV. |
| Cloud-based control-plane software | yes | no | no | no | no | 0 | Gap. Closest truthful evidence is platform API ownership, Kubernetes operations, observability rollout, and automation. |
| Database proxies | context | no | no | no | no | 0 | Not in base CV. |
| Snapshotting / backups | context | no | no | no | no | 0 | Not in base CV. |
| EC2 | stack | no | yes | no | no | 1 | AWS skills only. |
| Datadog | stack | yes | yes | yes | no | 4 | Rolled out across 60+ Go microservices. |
| CloudWatch | stack | no | no | no | no | 0 | Not in final CV because base CV does not show use. |
| Sentry | stack | no | no | no | no | 0 | Not in base CV. |
| Snowflake | stack | no | no | no | no | 0 | Not in base CV. |
| Distributed systems | yes | no | yes | yes | no | 2 | Skills plus mentorship/workshop wording. |
| Backend web technologies | yes | yes | yes | yes | yes | 6 | REST, gRPC, APIs, Go services. |
| Ownership | yes | yes | yes | yes | yes | 4 | Storage migration, data model ownership, platform API ownership. |
| Root cause | yes | yes | no | yes | yes | 2 | Race condition and rendering/debugging fixes. |
| High availability / resiliency | yes | no | yes | yes | no | 2 | Reliability, idempotency, deployment operations. |
| Monitoring / observability | yes | yes | yes | yes | yes | 6 | Datadog, tracing, ELK, production visibility. |
| Mentorship | yes | no | no | yes | no | 3 | Mentored 5 engineers and 60+ cohort members. |
| Cross-functional team | yes | yes | no | yes | no | 2 | Business-user platform and remote collaboration evidence. |
| Bachelor's degree CS | nice | no | no | no | no | 1 | Education section. |

## Honest Gaps

- **In-memory datastore, Valkey/Redis/Memcd:** The base CV lists Redis as a skill but does not provide a role, project, or duration proving 1+ years delivering Redis/Valkey/Memcd at scale. I left Redis in Skills only and did not claim the requirement.
- **Cloud-based control-plane software:** The CV shows platform APIs, Kubernetes operations, Datadog instrumentation, and automation, but not a cloud control plane. I did not add a false claim.
- **CloudWatch, Sentry, Snowflake, Memcd, Valkey:** Not present in the base CV, so they are omitted from the final CV.

## Section Order Rationale

Instacart's JD is ATS-heavy and stack-specific, but the strongest truthful evidence is in recent production experience: Go services, PostgreSQL storage migration, Kafka ingestion, Kubernetes operations, and Datadog rollout. The chosen order is Summary, Professional Experience, Skills, Open Source Contributions, Projects, Education, Languages. Skills stays above OSS because the JD filters heavily on backend, storage, cloud, and observability keywords.

## Humanizer Pass

Applied to the final CV text. Removed promotional phrasing, kept bullets concrete, avoided em dashes, avoided buzzword stacking, and preserved the honest gap around Redis/control-plane experience.
