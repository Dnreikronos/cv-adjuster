# Keyword Coverage Matrix - NVIDIA Financial Systems Engineering

Extraction source: `pdftotext joao_soares_curriculum_vitae.pdf`. Counts are case-insensitive,
ligature-normalized (NFKC) to match how modern ATS pipelines parse the PDF.

| Keyword                  | Required | Summary | Skills | Experience | Projects | Count |
|--------------------------|----------|---------|--------|------------|----------|-------|
| Transactional integrity  | yes      | yes     | yes    | yes        | no       | 3     |
| Idempotency              | yes      | yes (2x)| yes    | yes        | no       | 4     |
| Financial accuracy       | yes      | yes     | no     | no         | no       | 1     |
| High-volume ingestion    | yes      | yes     | yes    | yes        | no       | 3     |
| Apache Kafka             | yes      | yes     | yes    | yes (2x)   | no       | 4     |
| Distributed systems      | yes      | yes     | yes    | yes        | no       | 5     |
| Golang                   | nice     | yes     | yes    | yes        | yes      | 11    |
| Java                     | nice     | yes     | yes    | yes        | no       | 6     |
| Kubernetes               | nice     | yes     | yes    | yes        | no       | 3     |
| Docker                   | nice     | yes     | yes    | yes        | no       | 4     |
| CI/CD                    | nice     | yes     | yes    | yes        | no       | 3     |
| AWS                      | nice     | no      | yes    | no         | no       | 1     |
| Observability            | nice     | yes     | yes    | yes        | no       | 4     |
| Reliability engineering  | nice     | no      | yes    | no         | no       | 1     |
| Rating engine / rating   | yes      | no      | yes    | yes        | no       | 3     |
| Invoicing / invoice      | yes      | yes     | yes    | yes        | yes      | 9     |
| PDF / localized invoices | yes      | yes(impl)| no    | yes        | no       | 2     |
| Regulatory / compliance  | yes      | yes     | yes    | yes        | no       | 3+    |
| Tax / fiscal (NF-e)      | yes      | yes     | yes    | yes        | no       | 3     |
| Billing / payments       | nice     | no      | yes    | no         | yes      | 2     |
| Bachelor's CS            | yes      | -       | -      | -          | -        | Education |
| PostgreSQL               | -        | no      | yes    | yes        | yes      | 8     |

## Must-Have status: every Must-Have has Count >= 1 and appears in Experience or Projects.

## GAPS (truthful, not papered over)

1. **12+ years experience** -- JD requires 12+ years delivering scalable financial services.
   Candidate has 6+ years. NOT claimed anywhere. Summary leads with domain match, not a year
   count. This is the primary auto-screen risk; flagged to the user.

2. **Spark / Flink** -- JD requires a processing framework (Spark OR Flink) alongside Kafka.
   Candidate has strong Kafka (the streaming half) but no genuine Spark/Flink experience.
   NOT claimed. Pipeline/streaming strength is conveyed via real Kafka + high-volume ingestion
   work only. This is the second hard gap.

3. **Master's degree** -- nice-to-have. Candidate has a Bachelor's (CS). Not claimed.

## Strong genuine matches (the case for applying despite the gaps)

- Owns an end-to-end **invoicing pipeline** at 140M+ monthly transactions: the single closest
  real-world analog to NVIDIA's "financial data lifecycle, ingestion to reporting" mission.
- **Idempotency at 99.99%** on Kafka consumers and **transactional integrity** under fiscal
  compliance: these are the exact words in the JD, backed by real production work.
- **Immutable fiscal invoices (NF-e)** under strict Brazilian tax/regulatory requirements:
  direct analog to "immutable, localized PDF invoices meeting strict regulatory requirements"
  and "integrating external tax engines."
- **Golang and Java** both production; **AWS / Kubernetes / Docker / CI/CD / observability**
  all genuine. Billing/Payments/FinTech domain present via current role + Pattpay.
