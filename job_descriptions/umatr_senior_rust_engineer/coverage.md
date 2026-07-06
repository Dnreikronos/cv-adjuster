# Keyword Coverage Matrix — Senior Rust Engineer (Distributed Systems & AI Integrations)

Counts from `pdftotext joao_soares_curriculum_vitae.pdf`.

| Keyword                    | Required  | Summary | Skills | Experience | OSS/Projects | Count |
|----------------------------|-----------|---------|--------|------------|--------------|-------|
| Rust                       | yes       | yes     | yes    | no*        | yes          | 10    |
| Distributed systems        | yes       | yes     | yes    | yes        | no           | 4     |
| LLM / LLMs                 | yes       | yes     | yes    | yes        | yes          | 3     |
| MCP                        | yes       | yes     | yes    | no         | yes          | 3     |
| Model Context Protocol     | yes       | yes     | yes    | no         | yes          | 3     |
| GenAI                      | yes       | yes     | yes    | no         | no           | 2     |
| RAG                        | yes       | yes     | yes    | yes        | no           | 6     |
| Databases / Database Internals | yes   | no      | yes    | yes        | yes          | 4     |
| Performance optimization   | yes       | yes     | yes    | yes        | yes          | 5     |
| Deterministic testing      | yes       | yes     | yes    | no**       | no           | 2     |
| Real-time / real-time data | yes       | no      | yes    | yes        | yes          | 5     |
| Concurrency / debugging    | yes       | yes     | yes    | yes        | yes          | 6     |
| Remote collaboration       | soft      | yes     | no     | yes        | yes          | 6     |
| System resilience          | yes       | no      | yes    | no         | no           | 1     |
| gRPC                       | nice      | no      | yes    | no         | no           | 1     |

\* Rust does not appear in the two paid roles (those are Go/Java day jobs — truthful). Rust production proof lives in Open Source (Zed, rustc, +6,800 lines merged) and Projects (ZK Rust, Solana/Anchor), which is why those sections are promoted above Skills per the proof-of-work ordering.

\** "Deterministic testing" is carried in Summary + Skills + Testing group. Closest truthful Experience anchors: 98%+ unit test coverage across 60+ services (Platform Builders) and the self-review/human-approval loop in Auto-Issue. Not claimed as literal "deterministic testing" inside a paid bullet to avoid overstating.

## Notes / Honest gaps
- **Model training / fine-tuning: NOT claimed.** The JD requirement is an explicit OR ("training/fine-tuning/deploying models OR deeply integrating LLMs into product workflows"). The candidate satisfies the second branch only (RAG feature, MCP agent orchestration, multi-provider LLM integration). No bullet implies model training.
- **MCP** is real (used directly per candidate), anchored in the Auto-Issue project (tools wired into Claude Code / Codex / Gemini via MCP), plus Summary and Skills. Not placed in a paid-role bullet because the RD Saúde RAG feature was not described as MCP-based.
- **Section order:** Summary → Experience → Open Source → Projects → Skills → Education → Languages. Proof-of-work ordering (CLAUDE.md): Senior IC, "deep product integration not surface-level," candidate has 35+ merged PRs to notable Rust projects. The Rust artifacts are the real evaluation surface; Skills is the ATS keyword backstop below them.
- All Must-Have keywords Count >= 1. No blockers.
