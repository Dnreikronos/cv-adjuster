# Keyword Coverage Matrix

Focus: Golang, AWS, Docker, K6 + AI (Claude, Codex, LLMs, RAG). No formal JD; focus areas treated as Must-Have.

Counts verified via PDF text extraction (pypdf + pdfminer.six) on the compiled `joao_soares_curriculum_vitae.pdf`.

| Keyword                          | Required | Summary | Skills | Experience | Projects | Count |
|----------------------------------|----------|---------|--------|------------|----------|-------|
| Golang / Go                      | yes      | yes     | yes    | yes        | yes      | 11    |
| AWS                              | yes      | yes     | yes    | no*        | no       | 2     |
| Docker                           | yes      | yes     | yes    | yes        | no       | 5     |
| K6                               | yes      | no**    | yes    | yes (2x)   | no       | 4     |
| Kubernetes                       | yes      | yes     | yes    | yes        | no       | 4     |
| Apache Kafka                     | yes      | yes     | yes    | yes        | no       | 4     |
| PostgreSQL                       | support  | no      | yes    | yes        | yes      | 8     |
| RAG / Retrieval-Augmented Gen.   | yes      | yes     | yes    | yes        | no       | 8     |
| LLM                              | yes      | yes     | yes    | no         | no       | 4     |
| Claude / Claude Code             | yes      | yes     | yes    | no         | yes      | 5     |
| OpenAI Codex                     | yes      | yes     | yes    | no         | yes      | 3     |
| Google Gemini                    | support  | yes     | yes    | no         | yes      | 5     |
| CI/CD                            | support  | no      | yes    | no         | no       | 1     |
| Microservices                    | support  | yes     | yes    | yes        | no       | 7     |

\* AWS: base CV has no production AWS experience (real cloud is OCI). Not fabricated. Prominent in Skills + Summary only.
\** K6: kept out of Summary by design (user: "don't focus on it, put on bullets"). Present in 2 Experience bullets + Skills + a Tech Stack line.

No Must-Have keyword has Count = 0. No blockers.
