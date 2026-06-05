# Keyword Coverage Matrix — Wynd Labs Senior Rust Engineer (Backend)

Verified against `pdftotext joao_soares_curriculum_vitae.pdf`. Counts are case-insensitive grep hits in the extracted text.

| Keyword                        | Required | Summary | Skills | Experience | Projects/OSS | Count |
|--------------------------------|----------|---------|--------|------------|--------------|-------|
| Rust                           | yes      | yes     | yes    | no         | yes (OSS+proj)| 15    |
| Go (Golang)                    | yes      | yes     | yes    | yes (5x+)  | yes          | 20    |
| Node.js                        | yes      | no      | yes    | yes (1x)   | no           | 2     |
| PostgreSQL                     | yes      | yes     | yes    | yes (3x)   | yes          | 8     |
| Redis                          | yes      | yes     | yes    | no         | no           | 2     |
| Python                         | yes      | no      | yes    | yes (1x)   | no           | 3     |
| Kubernetes                     | yes      | yes     | yes    | yes (1x)   | no           | 3     |
| AWS                            | yes      | yes     | yes    | no         | no           | 2     |
| AWS EKS                        | yes      | no      | yes    | no         | no           | 1     |
| AWS Elasticache                | yes      | no      | yes    | no         | no           | 1     |
| AWS RDS                        | yes      | no      | yes    | no         | no           | 2     |
| AWS Amplify                    | nice     | no      | yes    | no         | no           | 1     |
| Large scalable systems         | yes      | yes     | yes    | yes        | no           | 2+    |
| CI/CD (continuous integration / deployment) | yes | no | yes | yes (ArgoCD) | no       | 3     |
| Backend API services           | yes      | yes     | yes    | yes (1x)   | no           | 3     |
| Debugging intricate live systems | yes   | yes     | no     | yes (Kafka/concurrency) | yes | 2+    |
| Clear, tested, documented code | yes      | yes     | no     | yes (98%+ cov, design/docs) | no | tested 2 / documented 1 |
| High-quality, maintainable code| yes      | yes     | yes    | yes        | no           | covered |
| BS/MS STEM degree              | yes      | n/a     | n/a    | n/a        | Education: BSc CS | 1 |
| English proficiency            | yes      | n/a     | n/a    | n/a        | Languages: Professional | 1 |
| Mobile/desktop/server apps     | context  | yes     | no     | no         | yes (Electron desktop, Zed) | covered |

## Notes / Decisions

- **No Must-Have with Count = 0.** No blockers.
- **Rust title vs. Go stack mismatch.** The role is titled "Senior Rust Engineer" but the listed stack (Node.js, PostgreSQL, Redis, Go, Python, Kubernetes, AWS) contains no Rust. Candidate's professional backend experience is 6+ yrs Go; Rust is genuine but OSS/personal-project (Zed editor, rustc, Sway, Solana programs, axum, WASM). Handled by: Rust prominent in Summary + Skills + OSS + Projects (the artifacts a hiring manager evaluates), Go carrying the professional Experience bullets. No fabrication of professional Rust backend tenure.
- **Section order:** Summary → Experience → Open Source → Projects → Skills → Education → Languages. Proof-of-work order (artifacts above Skills) chosen because the OSS Rust contributions are what legitimize the candidate against a "Rust Engineer" title, and per user's standing section-order preference.
- **Redis** appears in Summary + Skills only (no professional Redis bullet exists in the base CV). Truthful: listed where the candidate has genuine usage, not forced into an Experience bullet.
- **EKS/Elasticache/RDS** surfaced explicitly in the AWS skills line to mirror the JD's exact parenthetical.
- **Node.js** mapped from NestJS/Express experience (both are Node.js frameworks the candidate has used); labeled "NestJS (Node.js)" in the Docile tech stack.
- Two pages, all validation passes (keyword grep, contact extraction, reading-order, layout cross-check, zero em dashes, scaffolding clean).
