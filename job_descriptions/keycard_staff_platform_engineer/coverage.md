# Keyword Coverage Matrix — Keycard Staff Platform Engineer

| Keyword                       | Required | Summary | Skills | Experience | OSS/Projects | Count |
|-------------------------------|----------|---------|--------|------------|--------------|-------|
| Go / Golang                   | must     | yes     | yes    | yes (3x)   | yes          | 22    |
| Rust                          | must     | yes     | yes    | no         | yes (Zed, ZK)| 13    |
| Kubernetes                    | must     | yes     | yes    | yes        | no           | 4     |
| CI/CD                         | must     | no      | yes    | yes (ArgoCD)| no          | 2     |
| Distributed systems           | must     | yes     | yes    | yes        | yes          | 7     |
| Observability                 | must     | yes     | yes    | yes (Datadog)| no         | 2     |
| Concurrency / coordination    | must     | yes     | yes    | yes        | no           | 5     |
| State management              | must     | no      | yes    | yes (Kafka idempotency)| yes | 2 |
| Developer platforms / tooling | must     | yes     | yes    | yes (internal platform)| yes (Auto-Issue)| 4 |
| Async / remote                | must     | yes     | no     | yes (Remote roles)| no    | 3     |
| 0→1 environment               | nice     | yes     | yes    | no         | yes (hackathons, projects)| 2 |
| OAuth                         | nice     | yes     | yes    | no         | yes (givemoney)| 3   |
| JWT                           | nice     | yes     | yes    | no         | yes          | 3     |
| Identity / access             | nice     | yes     | yes    | no         | yes (PDA, OAuth)| 3 |
| MCP / agent protocols         | nice     | implied | yes (Claude Code/Codex)| no | yes (Auto-Issue)| 4 |
| Claude Code                   | nice     | yes     | yes    | no         | yes          | 4     |
| Cursor                        | nice     | no      | yes    | no         | no           | 1     |
| WASM                          | nice     | no      | yes    | no         | yes (DarkPool, zkSettle)| 2 |
| eBPF / service mesh           | nice     | no      | no     | no         | no           | 0 (no truthful exposure) |
| Kubernetes operators          | nice     | no      | no     | no         | no           | 0 (no truthful exposure) |
| Audit logging                 | nice     | yes     | yes    | yes (instrumentation)| no | 2     |

## Notes / Gaps

- **Kubernetes operators** and **eBPF/service mesh**: not in candidate background. Not claimed. Adjacent platform/observability work surfaced instead (ArgoCD, Datadog Orchestrion, 60+ microservices on K8s).
- **mTLS**: not directly used; closest analog is on-chain PDA delegate-authority and JWT refresh-token rotation, framed as "identity/auth-adjacent" in summary.
- **MCP/A2A**: not explicitly implemented, but Auto-Issue's multi-provider CLI subprocess orchestration is the closest pattern; surfaced under Projects.
- **Section order**: Summary → Experience → OSS → Projects → Skills → Education → Languages. Triggered by Staff + heavy OSS signal in JD (artifacts > raw keyword density).
