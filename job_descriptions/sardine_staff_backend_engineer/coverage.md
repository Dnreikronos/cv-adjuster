# Sardine Staff Backend Engineer — Keyword Coverage Matrix

Built from `pdftotext joao_soares_curriculum_vitae.pdf` extraction, not `.tex` source.

| Keyword                       | Required | Summary | Skills | Experience | Projects | Count |
|-------------------------------|----------|---------|--------|------------|----------|-------|
| Golang / Go                   | must     | yes     | yes    | yes        | yes      | 10    |
| backend                       | must     | yes     | yes    | yes        | yes      | 10    |
| high-throughput data processing | must   | yes     | yes    | no         | no       | 2     |
| real-time (screening / pipelines) | must | yes     | yes    | yes        | no       | 3     |
| highly available APIs         | must     | yes     | yes    | no         | no       | 2     |
| complex system integrations   | must     | yes     | yes    | yes        | no       | 3     |
| English (proficient)          | must     | no      | no     | no         | no       | 1 (Languages) |
| Kafka (real-time event pipeline) | must  | yes     | yes    | yes        | no       | 4     |
| microservices                 | must     | yes     | yes    | yes        | no       | 7     |
| concurrency / distributed     | must     | yes     | yes    | yes        | no       | 4     |
| Kubernetes                    | strong   | yes     | yes    | yes        | no       | 3     |
| PostgreSQL                    | strong   | no      | yes    | yes        | yes      | 7     |
| 7+ years experience           | must     | NO (6+ years claimed truthfully)            | --    | --         | --       | gap (see notes) |
| Staff (title language)        | strong   | no (header says "Staff Backend Engineer")   | no    | no         | no       | 1 (header)      |
| compliance                    | nice→key | yes     | yes    | yes        | yes      | 9     |
| regulatory reporting          | nice→key | yes     | yes    | yes        | no       | 2     |
| auditability / audit          | nice→key | yes     | yes    | yes        | no       | 5     |
| AML / AML rule engines        | nice→key | no      | no     | yes (Docile bullet) | yes (zkSettle) | 3 |
| KYC                           | nice     | no      | no     | no         | yes (zkSettle) | 1     |
| sanctions screening           | nice     | no      | no     | no         | yes (zkSettle) | 3     |
| transaction monitoring        | nice     | no      | yes    | no         | no       | 1     |
| alert pipelines / workflows   | nice     | no      | yes    | no         | no       | 1     |
| SAR / STR filing              | nice     | no      | no     | no         | no       | 0 (gap, no real exp)     |
| GoAML                         | nice     | no      | no     | no         | no       | 0 (gap, no real exp)     |
| case management               | nice     | no      | no     | no         | no       | 0 (gap, no real exp)     |
| investigator workflows        | nice     | no      | no     | no         | no       | 0 (gap, no real exp)     |
| false positives               | nice     | no      | no     | no         | no       | 0 (gap, no real exp)     |
| HIPAA / PCI-DSS               | nice     | no      | no     | no         | no       | 0 (gap, no real exp)     |
| financial services            | nice     | no      | no     | no         | no       | 0 (NF-e fiscal used as analog) |
| mentorship / leadership       | strong   | yes     | no     | yes        | no       | 4     |

## Gaps and Reasoning

### Must-Have Gaps

**7+ years experience** — JD requires 7+; candidate has ~6+ years (Jan 2020 to now). Per CLAUDE.md year-check rule, cannot fabricate dates. Summary truthfully claims "6+ years". Mitigation: lead on Staff-level scope (140M+ tx, system ownership, mentorship, cross-team architecture) so screeners can override the year-count filter on substance. Some ATS auto-filter on year-count fields independent of content; risk acknowledged.

All other Must-Haves: covered. Go, backend, high-throughput, real-time, highly available APIs, complex system integrations, English — all present with strong counts.

### Nice-to-Have Gaps (Acceptable)

- **SAR/STR, GoAML, case management, investigator workflows, false positives, HIPAA, PCI-DSS**: candidate has no real experience. Per CLAUDE.md, do not fabricate; skipped entirely rather than name-dropping. The compliance/regulatory bridge is built via NF-e fiscal compliance (an actual regulated domain with auditability and rule-engine work) and via the zkSettle project (KYC, sanctions screening, AML reporting — a genuine artifact, not a claim).

### Strengths to Lean On

1. **NF-e fiscal compliance at RD Saúde**: regulated-domain analog to AML. 140M+ monthly transactions, real-time Kafka pipeline, idempotency hardening, audit traceability.
2. **zkSettle project**: direct on-chain overlap with KYC, sanctions screening, OFAC, AML reporting workflows.
3. **Scale + reliability metrics**: 140M+ tx, 99.99% idempotency, 98%+ test coverage, 40% latency reduction, 85% query improvement, 60+ Go microservices.
4. **Staff-level scope**: cross-team mentorship (5 engineers at PB, 60+ via Borderless), end-to-end system ownership (Java/Oracle → Go/Postgres migration), distributed systems design.

### Section Order Used

ATS-driven order: Summary → Experience → Skills → Open Source → Projects → Education → Languages. Reason: JD has heavy must-have tech list (Go, integrations, Kafka, high-throughput) and is recruiter-style. Keeping Skills near top maximizes keyword density for ATS scoring.

## Validation

- pdftotext extraction: passes, no ligature corruption (`Staff`, `fiscal`, `workflows`, `first` all clean)
- Em-dash count: 0
- Scaffolding grep: clean
- Pages: 2
- Reading order: Name → Contact → Summary → Experience → Skills → OSS → Projects → Education → Languages (top-to-bottom, matches visual order)
