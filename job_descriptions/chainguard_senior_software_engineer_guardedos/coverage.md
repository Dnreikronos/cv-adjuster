# Keyword Coverage Matrix, Chainguard Senior Software Engineer, GuardedOS / Elastic Build

Section order chosen: Summary -> Professional Experience -> Open Source Contributions -> Projects -> Skills -> Education -> Languages.

Rationale: this JD is for build and update services at an open-source security company. The strongest truthful proof is recent Go/Kubernetes production work plus open-source compiler, toolchain, and editor contributions, so Open Source is promoted above Projects and Skills.

| Keyword | Required | Summary | Skills | Experience | Projects / OSS | Count |
|---|---|---|---|---|---|---|
| 4+ years software engineering | yes | yes | no | yes | yes | 5+ yrs |
| Go | yes | yes | yes | yes (10x) | yes | 10+ |
| Backend systems | yes | yes | yes | yes | yes | 10+ |
| Distributed systems | yes | yes | yes | yes | yes | 5 |
| Production services at scale | yes | yes | yes | yes | no | 5 |
| Incident response / restored service | yes | yes | yes | yes | no | 3 |
| Kubernetes | yes | yes | yes | yes | no | 4 |
| Docker | high | yes | yes | yes | no | 4 |
| Cloud-native service design | yes | adjacent | no | yes | no | 2 |
| Cloud Run | yes | no | no | no | no | 0 |
| GCP | yes | no | no | no | no | 0 |
| BigQuery | yes | no | no | no | no | 0 |
| IAM | yes | no | no | no | no | 0 |
| Cloud Logging | yes | no | no | no | no | 0 |
| Terraform | yes | no | no | no | no | 0 |
| CI/CD pipelines | yes | yes | yes | yes | no | 4 |
| Debugging / problem-solving | yes | yes | no | yes | yes | 5 |
| Remote-first communication | yes | no | no | yes | no | 3 |
| Elastic Build | role-specific | no | no | no | no | 0 |
| Melange | role-specific | no | no | no | no | 0 |
| Build tooling | nice | yes | yes | no | yes | 5 |
| Packaging / package workflows | nice | no | yes | no | no | 2 |
| Linux | nice | yes | yes | yes | yes | 4 |
| Dependency workflows | nice | no | yes | no | no | 1 |
| Rebuild automation | nice | no | adjacent | no | no | 0 |
| Observability | nice | yes | yes | yes | no | 5 |
| Monitoring | nice | no | yes | no | no | 1 |
| Alerting | nice | no | yes | no | no | 1 |
| Grafana | nice | no | yes | no | no | 1 |
| Prometheus | nice | no | yes | no | no | 1 |
| ARM64 | nice | no | no | no | no | 0 |
| Looker Studio | nice | no | no | no | no | 0 |

## Honest gaps

- Cloud Run, GCP services, BigQuery, IAM, Cloud Logging, Terraform, Elastic Build, Melange, ARM64, and Looker Studio are not included in the CV because the base CV does not provide truthful experience for those terms.
- Kubernetes, CI/CD, Linux, Docker, observability, incident recovery, Go, and distributed systems are covered in Summary, Experience, and Skills.
- Build/package relevance is anchored in compiler/toolchain open source work and production CI/CD/Kubernetes service work, not in Linux distro packaging or Melange maintenance.

## Validation

- Humanizer pass applied to final CV text: removed em dashes, avoided formulaic phrasing, kept bullets technical and direct.
- Scaffolding grep clean for TODO, FIXME, XXX, lorem, placeholder templates, insert markers, horizontal rules, tables, multicolumns, photos, and icon fonts.
- `tectonic cv_output.tex` compiled successfully.
- Output PDF: `joao_soares_curriculum_vitae.pdf`.
- `pdftotext` extraction confirms contact info, Go, Kubernetes, Docker, Linux, CI/CD, distributed systems, production, incident, observability, Grafana, Prometheus, package, dependency, and remote are parseable.
- PDF length: 2 pages.
