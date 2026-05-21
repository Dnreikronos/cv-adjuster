# Keyword Coverage Matrix - Tenki (Luxor) Golang Engineer: Cloud Platform

| Keyword                          | Required | Summary | Skills | Experience | Projects | Count |
|----------------------------------|----------|---------|--------|------------|----------|-------|
| Go / Golang                      | yes      | yes     | yes    | yes (many) | yes      | 35    |
| Concurrency / Goroutines         | yes      | yes     | yes    | yes (3x)   | yes      | 5+    |
| Distributed Systems              | yes      | yes     | yes    | no         | no       | 5     |
| Microservices                    | yes      | yes     | yes    | yes (3x)   | no       | 10    |
| gRPC                             | yes      | no      | yes    | no         | no       | 2     |
| REST API                         | yes      | no      | yes    | yes        | yes      | 3+    |
| OAuth2 / OAuth                   | yes      | no      | yes    | no         | yes      | 3     |
| OIDC                             | yes      | no      | yes    | no         | no       | 1     |
| JWT                              | yes      | no      | yes    | no         | yes      | 3     |
| Immutable Infrastructure         | yes      | yes (ArgoCD GitOps) | yes | yes | no | 1+   |
| Kubernetes                       | yes      | yes     | yes    | yes        | no       | 4     |
| ArgoCD / GitOps                  | yes      | yes     | yes    | yes        | no       | 7     |
| PostgreSQL                       | yes      | no      | yes    | yes (2x)   | yes      | 8     |
| Networking                       | yes      | no      | yes    | no         | no       | 1     |
| API Gateway / Rate Limiting      | yes      | no      | yes    | no         | yes      | 2     |
| GitHub Actions                   | nice     | no      | yes    | no         | yes (Auto-Issue context) | 1 |
| Rust                             | nice     | yes     | yes    | yes (OSS)  | yes      | 10    |
| Engineering Requirement Docs     | nice     | no      | yes    | no         | no       | 1     |
| Event-Driven Architecture        | nice     | no      | yes    | yes        | no       | 3     |

## Gaps and Honest Treatment

- **ConnectRPC**: explicit bonus. Not on the CV; truthfully no production experience. Skipped rather than fabricated. Standard gRPC is in Skills.
- **Ory stack (Kratos, Keto, Hydra)**: not on the CV. Adjacent OAuth2/OIDC/JWT experience (givemoney.fun Twitch + Kick OAuth, JWT refresh-token rotation) covers the broader Identity & Auth requirement without false specificity.
- **WireGuard / service mesh**: no production exposure. Skipped. "Networking" remains in Skills as a generic competency.
- **eBPF / DDoS mitigation**: no production exposure. Skipped. IP-based rate limiting on givemoney.fun is the closest truthful adjacent signal.

## Section Order Rationale

Order: Summary > Experience > Open Source (Zed) > Projects > Skills > Education > Languages.

Rationale: Tenki is a startup-within-startup that explicitly says "you drive the engineering process", "thrive in ambiguity", and "grit and ownership". The Zed Rust contributions (30 PRs merged, GPUI macOS deadlock fix, terminal floating-point bug, semantic tokens fix) and the Auto-Issue project (Go backend driving GitHub issues through AI agents, the exact GitHub Actions-adjacent territory Tenki is starting with) carry more signal than a Skills keyword list. Skills stays high enough to satisfy ATS, but artifacts come first.

## Location Match

- Brazil = LATAM = GMT-3, which exactly matches Tenki's required LATAM (GMT-3) core hours.
- Contact line updated to "Brazil, LATAM (UTC-3 / GMT-3) | Remote | Full English Working Proficiency" to surface the time zone match in the first parser pass.
