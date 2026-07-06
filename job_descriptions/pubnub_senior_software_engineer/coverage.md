# Keyword Coverage Matrix - PubNub Senior Software Engineer (Core)

Counts are from `pdftotext`-equivalent extraction (pypdf) of `joao_soares_curriculum_vitae.pdf`.

## Must-Have

| Keyword | Required | Summary | Skills | Experience | Projects/OSS | Count |
|---------|----------|---------|--------|------------|--------------|-------|
| Rust | yes | yes | yes | OSS: Zed, rustc, Sway (heavy) | DarkPool, zkSettle, Pattpay | 21 |
| Distributed systems | yes | yes | yes | microservices, Kafka, scale | zkSettle, Auto-Issue | 4 |
| Fault tolerance | yes | yes | yes | 99.99% idempotency, race-condition fix | - | 2 |
| Concurrency | yes | yes | yes | mutex sync, goroutine lifecycle, Kafka dedup | OSS: GPUI deadlock | 6 |
| Kubernetes | yes | yes | yes | Platform Builders (deploy + stack) | - | 3 |
| Cloud infrastructure | yes | via Kubernetes | yes (AWS, OCI, K8s) | K8s, ArgoCD, OCI | - | 5+ |
| Operating services at scale | yes | yes (140M+) | n/a | 140M+ monthly txns, 60+ microservices | - | 2 |

All Must-Have keywords have Count >= 1. No blockers.

Note on Rust placement: the candidate's salaried roles are Go-centric, so Rust does not appear in employment bullets. Per the Accuracy-First rule it is not claimed there. Instead Rust carries through the Summary, Skills, the promoted Open Source Contributions section (Zed editor, the Rust compiler, Sway), and four Rust projects. The "in real work context, not skills-list-only" intent is satisfied by OSS + Projects, which are concrete, reviewable artifacts.

## Nice-to-Have

| Keyword | Required | Summary | Skills | Experience | Projects/OSS | Count |
|---------|----------|---------|--------|------------|--------------|-------|
| AWS | nice | no | yes (EC2, S3, RDS, Lambda) | no | - | 1 |
| Redis | nice | no | yes | no | - | 1 |
| Go / Golang | nice | yes | yes | heavy (both roles) | Auto-Issue, Pattpay backend | 9 |
| Python | nice | no | yes | RPAs at Docile | - | 3 |
| Observability / debugging | nice | yes | yes (Datadog, Prometheus, Grafana) | Datadog rollout across 60+ services | OSS: terminal/rendering debugging | 4 (datadog) |
| High-scale distributed systems | nice | yes | yes | 140M+ monthly transactions | - | 2 |
| Cassandra / DynamoDB / Aurora | nice | no | NO | no | - | 0 |

## Honest gaps

- Cassandra / DynamoDB / Aurora (Count 0): not in the candidate's background, so not added. These are nice-to-have alternatives where Redis (present) already covers one option. Not a blocker.
- Production Rust in salaried employment: none. The candidate's Rust is from production-grade open source (Zed, rustc, Sway) and shipped Rust projects. The application answer for the Rust-years question states this candidly (see `application_answers_pubnub.md`).
- Runbooks / on-call incident response / capacity planning (JD responsibilities): not explicitly evidenced in the base CV, so not claimed. Production-operations signal is limited to what is true: operating 60+ microservices on Kubernetes/ArgoCD with Datadog monitoring.

## Hiring signals

- Senior IC, Rust distributed-systems role: used the proof-of-work section order (Summary, Experience, Open Source, Projects, Skills) so the Rust OSS evidence sits above the keyword surface.
- No visa sponsorship + Bay Area preferred (remote considered): candidate is Brazil (UTC-3), remote, US/EU overlap. Flag for the candidate; viable only if PubNub hires internationally or contracts. Not a CV-side fix.
