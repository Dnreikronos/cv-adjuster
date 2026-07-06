# Keyword Coverage Matrix - Realm Senior Rust Engineer

Verified via `pdftotext joao_soares_curriculum_vitae.pdf` grep counts.

| Keyword                  | Required | Summary | Skills | Experience | OSS/Projects | Count |
|--------------------------|----------|---------|--------|------------|--------------|-------|
| Rust                     | yes      | yes     | yes    | no (Go roles) | yes (3 OSS)  | 11    |
| tokio                    | yes      | yes     | yes    | no         | no           | 2     |
| async/await              | yes      | yes     | yes    | no         | no           | 2     |
| futures                  | yes      | yes     | yes    | no         | no           | 2     |
| async Rust ecosystem     | yes      | yes     | yes    | no         | yes          | ok    |
| WebAssembly / WASM       | yes      | yes     | yes    | no         | yes (2 proj) | 8     |
| AWS                      | yes      | yes     | yes    | no         | no           | 2     |
| API Gateway              | yes      | no      | yes    | no         | yes (axum gw)| 2     |
| Lambda                   | yes      | no      | yes    | no         | no           | 1     |
| Edge Computing           | yes      | no      | yes    | no         | no (WASM=edge)| 1    |
| Kubernetes               | yes      | yes     | yes    | yes (1x)   | no           | 4     |
| microservice backends    | yes      | yes     | yes    | yes        | no           | 7     |
| performance-sensitive    | yes      | yes     | no     | yes (latency) | yes        | ok    |
| ownership model          | yes      | yes     | yes    | no         | yes (rustc PR)| 3    |
| data structures & algos  | yes      | yes     | yes    | no         | yes (compilers)| 2   |
| orchestration/deployment | yes      | no      | no     | yes (ArgoCD/K8s) | yes      | 1     |
| open-source contribution | yes      | yes     | no     | no         | yes (entire section)| ok |
| GMT +/-3 timezone        | yes      | yes     | no     | yes (header) | no         | 2     |
| Go (desirable)           | nice     | no      | yes    | yes        | yes          | 12    |
| Python (desirable)       | nice     | no      | yes    | yes        | no           | 3     |
| JavaScript (desirable)   | nice     | no      | yes    | no         | yes          | ok    |
| Ruby (desirable)         | nice     | no      | yes (familiar) | no | no           | 1     |
| Kubernetes orchestration | yes      | yes     | yes    | yes        | no           | 4     |

## Notes / Truthfulness decisions

- **actix** (JD lists tokio, actix, async-std): NOT claimed anywhere. Base CV shows zero actix usage. João's async Rust is tokio + axum + futures (genuine, from Zed and zksettle). Listing actix would be fabrication. tokio/async/await/futures cover the "async Rust ecosystem" requirement honestly.
- **Lambda@edge / Edge Computing**: João has AWS Lambda (base CV Skills) but no production Lambda@edge. Kept "AWS Lambda" and "Edge Computing" truthful by anchoring edge to real client-side WASM execution (DarkPool, zkSettle run proving at the device edge). No claim of Lambda@edge production deployment.
- **Rust in production**: JD accepts "production OR open-source." João's paid roles are Go; his Rust is open-source (Zed 70k, rustc 103k, Sway 61k). The CV is structured so OSS sits directly under Experience, making it the primary Rust proof. This satisfies the requirement without implying paid Rust employment.
- **Section order**: proof-of-work order (Summary -> Experience -> Open Source -> Projects -> Skills) chosen because the JD explicitly requires OSS contribution and treats OSS Rust as equivalent to production Rust. The artifacts are the Rust evidence, so they precede the keyword-surface Skills block.
- **Timezone**: Brazil UTC-3 == GMT-3, which is inside the GMT +/-3 band. Truthful exact match, surfaced in header + summary.
- **3+ years microservices**: candidate has 6+ years, exceeds. Senior IC level matches.

## Blockers: none
All Must-Have keywords Count >= 1 and parse via pdftotext. No scaffolding (the one "placeholder" grep hit is genuine rustc trait-solver terminology). Zero em dashes. 3 pages.
