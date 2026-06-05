# Keyword Coverage Matrix — ClickHouse Senior SWE (Postgres Initiative)

Counts from `pdftotext joao_soares_curriculum_vitae.pdf`.

| Keyword                     | Required | Summary | Skills | Experience | Projects/OSS | Count | Notes |
|-----------------------------|----------|---------|--------|------------|--------------|-------|-------|
| Go (Golang)                 | yes      | yes     | yes    | yes (many) | yes          | 21    | Primary language, 6+ yrs |
| Rust                        | yes      | yes     | yes    | no         | yes (OSS+proj)| 13   | Systems Rust: rustc, Zed, Sway |
| PostgreSQL                  | yes      | yes     | yes    | yes        | yes          | 12    | Oracle->PG migration, config/index/tuning |
| Python                      | yes(opt) | no      | yes    | yes        | no           | 3     | One of "one or several of" |
| TypeScript                  | stack    | yes     | yes    | yes        | no           | 3     | Control plane is Ruby/Go/TS |
| Ruby                        | opt      | no      | no     | no         | no           | 0     | GENUINE GAP. "one or several of"; not required alone. Disclosed in cover letter |
| 6+ years                    | yes      | yes     | -      | yes        | -            | 1     | Matches exactly |
| Postgres config/extensions/tuning | yes | yes     | yes    | yes        | -            | n/a   | "configuration, extensions, indexing, performance tuning" in Skills + Experience |
| Control plane / services    | yes      | no      | yes    | no         | yes (Auto-Issue)| 1  | Skills group + orchestration backend project |
| Orchestration               | yes      | yes     | yes    | no         | yes          | 4     | Multi-provider agent orchestration |
| Automation / tooling        | yes      | yes     | yes    | yes        | yes          | 3     | CI/CD, ArgoCD, RPA automations |
| Cluster lifecycle mgmt      | yes      | no      | yes    | no         | yes          | n/a   | Skills + Auto-Issue lifecycle state |
| Kubernetes                  | yes      | no      | yes    | yes        | no           | 3     | Production deploys via ArgoCD |
| Terraform                   | yes(opt) | no      | no     | no         | no           | 0     | GAP. One of "familiarity with" tools; covered by K8s/CI-CD/ArgoCD. Not fabricated |
| CI/CD                       | yes      | no      | yes    | yes        | no           | 1     | |
| Distributed systems         | yes      | yes     | yes    | no         | yes          | 2     | |
| Data replication            | yes      | no      | yes    | no         | no           | 1     | Listed in Distributed Systems skills group |
| Service orchestration       | yes      | no      | yes    | no         | yes          | n/a   | |
| Observability               | yes      | yes     | yes    | yes        | no           | 2     | Datadog rollout |
| Datadog                     | context  | yes     | yes    | yes        | no           | 3     | Orchestrion, 60+ services |
| APIs / integrations         | yes      | no      | yes    | yes        | yes          | n/a   | REST/gRPC/GraphQL, SSE API |
| C / C++                     | opt      | no      | no     | no         | no           | 0     | Data-plane agents are "C, C++ or Rust" -> Rust satisfies. No C/C++ claimed |
| Bachelor's CS               | nice     | -       | -      | -          | -            | 1     | BS Computer Science, Univates |

## Gaps (honest, not fixable without fabrication)

1. **Ruby — Count 0.** Required only as one option in "one or several of Ruby, Go, Rust, C or Python." João has Go/Rust/Python, so the requirement is met. Ruby gap disclosed in the cover letter rather than hidden.
2. **Terraform — Count 0.** One of several "familiarity with" automation tools. Covered functionally by Kubernetes, CI/CD, and ArgoCD. Not claimed since no genuine Terraform use.
3. **C/C++ — Count 0.** Data-plane agents accept "C, C++ or Rust"; João's strong systems Rust satisfies this line. No C/C++ claimed.

## Decisions

- **Section order:** Summary -> Experience -> Open Source -> Projects -> Skills -> Education -> Languages. Proof-of-work Senior IC, systems-internals Rust (rustc + Zed) is the differentiator, so artifacts sit above Skills. rustc first in OSS: compiler/internals depth maps to "Postgres internals" and "data plane agents in Rust."
- **Summary** leads Go + Rust + PostgreSQL + TypeScript (ClickHouse control-plane + data-plane languages), foregrounds the Postgres migration and the Auto-Issue orchestration/automation backend (closest control-plane signal).
- **Auto-Issue promoted to first project** because its Go orchestration backend (provisioning, worktree isolation, review loop, Postgres-backed lifecycle state) is the nearest analogue to "orchestrate and manage database clusters" + "lifecycle management."
- **Skills** reordered: Languages lead with Go/Rust/PostgreSQL/Python/TypeScript; new "Platform & Automation" group (control plane, orchestration, lifecycle management) and "Distributed Systems" group (data replication, service orchestration) added to mirror JD phrasing. PostgreSQL line spells out "configuration, extensions, indexing, performance tuning" to match the JD's Postgres expertise bullet.
- **Title** kept truthful; header tagline "Database & Cloud Platforms" reflects genuine scope.
- ATS formatting: pure-black body, navy headers (#003366), no italics on keywords, no rules, single-level bullets, dates same-line via \hfill, Company->Role->Dates order. 2 pages. Cover letter 302 words.
