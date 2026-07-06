# Keyword Coverage Matrix - DomainTools Sr. DSE

Verified against `pdftotext` extraction of `joao_soares_curriculum_vitae.pdf` (3 pages).

## Must-Have

| Keyword                         | Required | Summary | Skills | Experience | Projects | Count |
|---------------------------------|----------|---------|--------|------------|----------|-------|
| Linux                           | yes      | yes     | yes    | yes (2x)   | no       | 5     |
| Go (Golang)                     | yes      | yes     | yes    | yes        | yes      | high  |
| Rust                            | yes      | yes     | yes    | yes (OSS)  | yes      | 10    |
| CI/CD                           | yes      | no      | yes    | yes        | no       | 3     |
| cloud deployment                | yes      | yes     | yes    | yes (K8s/ArgoCD/AWS/OCI) | no | 3+ |
| Kubernetes                      | yes      | no      | yes    | yes        | no       | 3     |
| distributed systems             | yes      | yes     | yes    | implied    | implied  | 2     |
| microservices                   | yes      | yes     | yes    | yes        | no       | 7     |
| monolithic                      | yes      | yes     | yes    | yes (migration) | no  | 2     |
| cloud-native                    | yes      | yes     | yes    | no         | no       | 2     |
| concurrent vs parallel          | yes      | yes     | yes    | yes        | yes      | 5+    |
| event-driven                    | yes      | yes     | yes    | yes        | no       | 3     |
| object-oriented (paradigms)     | yes      | no      | implied| yes (Java/Spring) | no | -     |
| peer review / in-depth review   | yes      | yes     | no     | yes (reviewed PRs) | OSS PRs | 3 |
| secure coding                   | yes      | no      | yes    | implied (compliance) | yes (ZK) | 1+ |
| recommend solutions to leadership | yes    | no      | no     | yes        | no       | 1     |
| C                               | yes (OR) | no      | no     | no         | no       | 0     |

Note on **C**: the requirement is "C, Rust, **or** Go" (inclusive OR). Satisfied through 6+ years of production Go and open-source Rust (rustc, Zed). C is not claimed anywhere because there is no genuine production C experience. This is intentional, not a gap to fix.

## Nice-to-Have

| Keyword                          | Nice | Summary | Skills | Experience | Projects | Count |
|----------------------------------|------|---------|--------|------------|----------|-------|
| Python                           | nice | no      | yes    | yes (RPA)  | no       | 3     |
| Python integration with C/Rust   | nice | no      | no     | no         | no       | 0     |
| remote / distributed teams / time zones | nice | yes | no   | yes (Remote roles) | no | 2 |
| packaging / release engineering  | nice | no      | partial (CI/CD, ArgoCD) | partial | no | - |
| TCP/IP                           | nice | no      | yes    | implied    | yes (WebSocket/OAuth) | 1 |
| DNS                              | nice | no      | no     | no         | no       | 0     |
| BGP                              | nice | no      | no     | no         | no       | 0     |

## Honest gaps (intentionally not fabricated)

- **C**: not claimed. Covered by the OR (Go + Rust).
- **Python integration with C or Rust** (FFI): no genuine experience, so not claimed. Python appears only where it is real (RPA automations).
- **DNS / BGP**: no production experience. TCP/IP is listed because real networked services (WebSocket, OAuth, IP-based rate limiting) back it. Passive-DNS / BGP domain knowledge would be ramp-up, addressed honestly in the cover letter and interview rather than keyword-stuffed.

All Must-Have keywords that can be claimed truthfully have Count >= 1 and appear in Experience or Projects, not Skills alone.
