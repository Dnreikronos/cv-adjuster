# Keyword Coverage Matrix, PlanetScale Postgres SWE

| Keyword                          | Required | Summary | Skills | Experience | OSS/Projects | Count |
|----------------------------------|----------|---------|--------|------------|--------------|-------|
| Go (Golang)                      | must     | yes     | yes    | yes        | yes          | 21    |
| PostgreSQL / Postgres            | must     | yes     | yes    | yes (heavy)| yes          | 16    |
| Kubernetes                       | must     | no      | yes    | yes        | no           | 5     |
| Distributed / fault-tolerant     | must     | yes     | yes    | yes (Kafka)| no           | 8/3   |
| Containers / Docker              | must     | no      | yes    | yes        | no           | 3     |
| 5+ years SWE prod                | must     | yes (6+)| n/a    | yes        | n/a          | n/a   |
| Concurrency / multi-threading    | must     | yes     | yes    | yes        | no           | 5     |
| Memory mgmt / networking / storage | must   | no      | yes    | implied    | no           | 1     |
| Connection pooling / proxy       | nice     | no      | partial (connection mgmt)| partial | no | 1 |
| AWS / GCP / Azure (multi-cloud)  | nice     | no      | yes (multi-cloud listed)| yes | no | 1 |
| Infrastructure-as-Code           | nice     | no      | yes    | no         | no           | 1     |
| OSS contributions                | nice     | yes (Zed)| no    | no         | yes (Zed 30 PRs)| 4   |
| Remote / distributed teams       | nice     | yes     | no     | yes        | no           | 3     |
| Observability / tracing          | adjacent | yes     | yes    | yes        | no           | 3     |
| Oracle migration (DB ops)        | bonus    | yes     | no     | yes        | no           | 4     |
| Python / Ruby / Zig / Rust       | must (alt)| no     | yes    | yes (Python, Rust)| yes (Rust)| n/a |
| DBaaS / managed db               | nice     | no      | no     | no         | no           | 0 (gap, no direct exp; framed via DB ops scale instead) |

## Section order rationale
Per persistent user pref: Experience > OSS > Projects > Skills > Education > Languages. Artifacts above Skills, always. JD is keyword-heavy but candidate's Postgres operational story already lives at the top of Experience, so ATS density covered without moving Skills up.

## Honest gaps
- **DBaaS / managed db platform**: no direct experience building one. Not claimed. Closest framing: operated Postgres at 140M+ tx/month scale, ran Oracle to Postgres migration, owned query optimization across 20+ heavy queries.
- **Connection pooling (PgBouncer/Odyssey)**: not directly operated. Reframed as "connection management across 60+ Go microservices" only, no PgBouncer claim.
- **Zig**: not used. Omitted from Skills; Python and Rust cover the alt-language requirement.
