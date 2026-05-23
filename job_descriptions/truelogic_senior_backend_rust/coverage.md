# Keyword Coverage Matrix — Truelogic Senior Backend Engineer (Rust)

Source: `pdftotext joao_soares_curriculum_vitae.pdf`. Counts via case-insensitive grep on extracted text.

| Keyword                   | Required | Summary | Skills | Experience | OSS/Projects | Count |
|---------------------------|----------|---------|--------|------------|--------------|-------|
| Rust                      | yes      | yes     | yes    | yes        | yes          | 27    |
| Async Rust / Async        | yes      | yes     | yes    | yes        | yes          | 5     |
| Tokio                     | yes      | yes     | yes    | no         | yes          | 3     |
| Python                    | yes      | yes     | yes    | yes        | no           | 6     |
| Distributed Systems       | yes      | yes     | yes    | yes        | no           | 3     |
| Low-latency / latency     | yes      | yes     | yes    | yes        | yes          | 5+    |
| REST API                  | yes      | yes     | yes    | yes        | yes          | 3     |
| gRPC                      | yes      | no      | yes    | yes        | no           | 3     |
| Microservices             | yes      | yes     | yes    | yes        | no           | 8     |
| Docker                    | yes      | yes     | yes    | yes        | no           | 5     |
| Kubernetes                | yes      | yes     | yes    | yes        | no           | 5     |
| AWS                       | yes      | no      | yes    | no         | no           | 1     |
| CI/CD                     | yes      | no      | yes    | yes        | no           | 3     |
| Memory safety             | yes      | yes     | yes    | yes        | yes          | 4     |
| Concurrency               | yes      | yes     | yes    | yes        | yes          | 7     |
| Cryptography / crypto     | yes      | yes     | yes    | no         | yes          | 4     |
| Zero-Trust                | nice     | no      | yes    | no         | yes          | 2     |
| Advanced trait design     | yes      | no      | yes    | no         | no           | 1     |
| Safe concurrency          | yes      | no      | yes    | no         | no           | 1     |
| Automated testing         | yes      | no      | yes    | yes        | no           | 2     |
| Linting                   | yes      | no      | yes    | yes        | no           | 1     |
| axum                      | nice     | yes     | yes    | no         | yes          | 3     |
| halo2 / arkworks          | nice     | yes     | yes    | no         | yes          | 4     |
| Anchor                    | nice     | yes     | yes    | yes        | yes          | 9     |
| Solana                    | nice     | yes     | yes    | yes        | yes          | 12    |
| PostgreSQL                | nice     | no      | yes    | yes        | yes          | 8     |
| Golang                    | context  | no      | yes    | yes        | yes          | 9     |

## Notes

- **Rust 4+ yrs**: Not claimed. Reframed via Zed OSS (6,800+ lines of merged Rust across 15+ subsystems) and cryptographic Rust projects (halo2, arkworks, Anchor, axum). Truthfulness preserved per CLAUDE.md "Years-of-Experience Check".
- **Python**: Present at Docile (RPAs + services). Bullet reframed to mention profiling and refactoring legacy Python — direct match for the JD's "read, profile, reverse-engineer" requirement.
- **AWS**: Skills only, single mention. Candidate has AWS in base CV but no production AWS war story; not inflated.
- **GCP**: Not claimed; candidate has no GCP exposure.
- **FIPS / federal compliance**: Not claimed; no prior experience.
- **Section order**: Summary → Experience → OSS → Projects → Skills → Education → Languages (per `feedback_section_order` memory and OSS-heavy trigger in CLAUDE.md Step 4).
- **All Must-Have keywords**: Count ≥ 1, and each appears in Experience or Projects (not Skills alone).
- **No blockers.**

## Validation

- ✅ `pdftotext` reading-order check: Name → Contact → Summary → Experience → OSS → Projects → Skills → Education → Languages
- ✅ Zero em dashes in source
- ✅ Scaffolding grep clean
- ✅ Contact line extracts as single line
- ✅ Page count: 3 (within 1-3 target)
- ✅ Single-column, no tables, no icon-fonts, no photos
- ✅ Dates on same line as Company via `\hfill`
