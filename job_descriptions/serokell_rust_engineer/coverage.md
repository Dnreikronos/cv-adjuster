# Keyword Coverage Matrix - Serokell Rust Engineer

Verified via `pdftotext joao_soares_curriculum_vitae.pdf` grep counts.

| Keyword                       | Required | Summary | Skills | Experience | OSS/Projects | Count |
|-------------------------------|----------|---------|--------|------------|--------------|-------|
| Rust                          | yes      | yes     | yes    | yes        | yes          | 12    |
| Type system                   | yes      | yes     | yes    | no         | no           | 2     |
| Generics                      | yes      | yes     | yes    | no         | yes          | 3     |
| Lifetimes                     | yes      | yes     | yes    | no         | yes          | 3     |
| serde                         | yes      | yes     | yes    | no         | no           | 2     |
| std                           | yes      | no      | yes    | no         | no           | 1     |
| Error handling                | yes      | yes     | yes    | no         | no           | 2     |
| Logging                       | yes      | no      | yes    | yes        | no           | 2     |
| Project structure             | yes      | no      | yes    | no         | no           | 1     |
| tokio                         | yes      | yes     | yes    | no         | no           | 2     |
| futures                       | yes      | yes     | yes    | no         | no           | 2     |
| streams (async)               | yes      | yes     | yes    | no         | no           | 3     |
| Unit tests                    | yes      | no      | yes    | yes        | no           | 2     |
| Integration tests             | yes      | no      | yes    | no         | no           | 1     |
| Algorithms                    | yes      | no      | yes    | no         | no           | 1     |
| Data structures               | yes      | no      | yes    | no         | no           | 1     |
| Concurrent programming        | yes      | yes     | yes    | yes        | yes          | 4     |
| HTTP                          | yes      | yes     | yes    | yes        | no           | 3     |
| TCP/IP                        | yes      | yes     | yes    | yes        | no           | 3     |
| Poll-based sync               | yes      | yes     | yes    | no         | yes          | 3     |
| Push-based sync               | yes      | yes     | yes    | no         | yes          | 4     |
| WebSocket / SSE               | yes      | yes     | yes    | no         | yes          | 3     |
| Code reviews                  | yes      | no      | no     | yes        | no           | 1     |
| Blockchain                    | nice     | yes     | yes    | yes        | yes          | 4     |

## Notes

- No Must-Have keyword has Count = 0. No blockers.
- `std` and `project structure` live in Skills only (hard to surface naturally in bullets without padding); acceptable since they are basics-checklist items, not differentiators.
- **Truthfulness call**: Professional day-job experience is Golang, not Rust. Per accuracy rules, the CV does NOT claim "3+ years professional Rust" in a job title. Instead it proves Rust depth through artifacts a reviewer can verify: merged PRs to the Rust compiler (async-fn rustdoc fix, lifetime/borrow capture work, trait solver), Zed (concurrency deadlock fix), Sway compiler, and production-grade Rust projects (Anchor programs, axum services, halo2/arkworks circuits, WASM proof generation). Summary says "writing Rust across compilers, developer tooling, and onchain systems" - true and checkable.
- poll-vs-push requirement matched concretely: WebSocket (push, givemoney.fun OBS alerts), webhook indexer (push, zkSettle Helius), SSE (skills), scheduled poller (zkSettle OFAC updater).
- Section order: Summary -> Experience -> Open Source -> Projects -> Skills -> Education -> Languages. Artifacts promoted above Skills because Serokell (FP consultancy, test-task-first) evaluates on proof-of-work, and Rust lives in OSS/projects rather than job titles.
