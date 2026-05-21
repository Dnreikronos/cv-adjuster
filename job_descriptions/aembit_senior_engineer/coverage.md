# Aembit Senior Engineer - Keyword Coverage Matrix

## Must-Have

| Keyword                          | Required | Summary | Skills | Experience | Projects | OSS | Count |
|----------------------------------|----------|---------|--------|------------|----------|-----|-------|
| Go (Golang)                      | yes      | yes     | yes    | yes (many) | yes      | -   | 17+   |
| Rust                             | yes      | yes     | yes    | -          | yes (4x) | yes | 12    |
| 5+ years systems software        | yes      | yes (6+y Go) | -    | yes        | -        | -   | covered |
| Test-Driven Development (TDD)    | yes      | yes     | yes    | yes        | -        | -   | 4     |
| Multithreading                   | yes      | -       | yes    | -          | -        | -   | 1     |
| async/await                      | yes      | yes     | yes    | -          | -        | -   | 2     |
| Thread pools                     | yes      | yes     | yes    | yes (worker-pool) | - | -   | 2     |
| Concurrency                      | yes      | yes     | yes    | yes (3x)   | -        | yes (deadlock) | 5 |
| Interest in mastering Rust       | yes      | yes     | yes    | -          | yes      | yes (Zed) | covered |

## Nice-to-Have

| Keyword                | Preferred | Summary | Skills | Experience | Projects | OSS | Count | Notes |
|------------------------|-----------|---------|--------|------------|----------|-----|-------|-------|
| 2+ years production Rust| nice     | partial | yes    | -          | yes      | yes | -     | OSS Zed contribs + 4 Rust projects, not 2 yrs paid employment |
| Network programming    | nice      | -       | yes (gRPC, WebSocket, HTTP/2, SSE) | yes (Kafka) | yes (WebSocket alerts) | - | covered | reframed via networking protocols |
| AWS                    | nice      | -       | yes    | -          | -        | -   | 1     | listed honestly |
| Azure                  | nice      | -       | no     | -          | -        | -   | 0     | NOT CLAIMED (no experience) |
| GCP                    | nice      | -       | no     | -          | -        | -   | 0     | NOT CLAIMED (no experience) |
| OAuth                  | nice      | yes     | yes    | -          | yes (givemoney.fun) | - | 3     | Twitch + Kick OAuth |
| SAML                   | nice      | -       | no     | -          | -        | -   | 0     | NOT CLAIMED (no experience) |
| JWT                    | nice      | yes     | yes    | -          | yes (givemoney.fun) | - | 3     | refresh-token rotation |
| PKI                    | nice      | -       | no     | -          | -        | -   | 0     | NOT CLAIMED (no X.509/CA work); cryptographic verification adjacent |
| Docker                 | nice      | -       | yes    | yes        | -        | -   | 3     |
| Kubernetes             | nice      | yes     | yes    | yes (2x)   | -        | -   | 4     |
| EKS                    | nice      | -       | no     | -          | -        | -   | 0     | NOT CLAIMED (used self-managed K8s + OCI) |
| AKS                    | nice      | -       | no     | -          | -        | -   | 0     | NOT CLAIMED |
| GKE                    | nice      | -       | no     | -          | -        | -   | 0     | NOT CLAIMED |

## Domain Signal (from JD intro)

| Domain               | Status      | Where |
|----------------------|-------------|-------|
| Identity             | covered     | OAuth, JWT, refresh-token rotation, PDA authorization |
| Security             | covered     | ZK proofs, Groth16, halo2, signature verification, deadlock fix |
| Networking           | covered     | gRPC, WebSocket, HTTP/2, SSE, Kafka, REST |
| Cloud Infrastructure | covered     | AWS, OCI, Docker, Kubernetes, ArgoCD |
| Kubernetes           | covered     | 60+ microservices on K8s, ArgoCD |
| Big Data Analytics   | partial     | 140M+ monthly transactions, Kafka pipelines |

## Section Order Decision

Used proof-of-work order: Summary → Experience → OSS → Projects → Skills → Education → Languages.

Rationale: Rust signal lives in OSS (Zed editor, 70k stars, 30 merged PRs) and Projects (4 Rust projects), not in paid roles. Aembit explicitly says "we support engineers transitioning to our codebase" → they care about systems engineering + Rust enthusiasm + OSS proof, not 2yr Rust employment minimum. Surfacing OSS + Projects above Skills puts proof-of-work in front of the hiring manager early.

## Visa Blocker

JD requires US legal work authorization. Candidate is Brazil-based and not US-authorized. This will likely fail any pre-filter checkbox.

## Gaps Not Filled (intentional, no fabrication)

- C++/C: candidate has none. JD accepts Go (disjunction "Rust, C++, C, or Go") so this is satisfied by Go experience.
- Azure, GCP, EKS, AKS, GKE: never used in production. Listed nowhere.
- SAML, PKI: never built/operated production identity infrastructure with these. Listed nowhere.
- 2+ years paid Rust: candidate has Rust OSS work and 4 Rust projects but not 2 years in a Rust-titled job. CV does not claim it; positions Rust as OSS strength + project portfolio.
