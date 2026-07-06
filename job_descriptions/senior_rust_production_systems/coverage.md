# Keyword Coverage Matrix — Senior Rust Software Engineer

Section order: Summary → Experience → Open Source → Projects → Skills → Education → Languages
(proof-of-work order: OSS/Projects promoted above Skills, since the strongest Rust signal is merged compiler/editor OSS).

| Keyword                     | Required | Summary | Skills | Experience | OSS / Projects | Count |
|-----------------------------|----------|---------|--------|------------|----------------|-------|
| Rust                        | yes      | yes     | yes    | no (Go roles) | yes (Zed, rustc, Sway, ZK) | 25 |
| production (Rust)           | yes      | yes     | no     | yes        | yes            | 4     |
| concurrency                 | yes      | yes     | yes    | yes        | yes (Zed #51035) | 8   |
| memory (management)         | yes      | yes     | yes    | yes        | no             | 4     |
| performance                 | yes      | yes     | yes    | yes        | yes            | 5     |
| low-latency                 | yes      | yes     | yes    | no         | no             | 1     |
| high-throughput             | yes      | no      | yes    | yes        | no             | 2     |
| backend (engineering)       | yes      | yes     | yes    | yes        | yes (Go backend) | 12  |
| systems engineering         | yes      | yes     | yes    | yes        | yes            | 12    |
| clean, reliable code        | yes      | yes     | no     | no         | implied        | 1     |
| system design / architecture| yes      | yes     | yes    | yes        | no             | 5     |
| distributed systems         | nice     | yes     | yes    | yes        | no             | 4     |
| cloud infrastructure        | nice     | yes     | yes    | no         | no             | 2     |
| C/C++                       | nice     | no      | yes    | no         | no             | 1     |
| Go                          | nice     | yes     | yes    | yes        | yes            | many  |

## Notes

- All Must-Have keywords have Count >= 1. No blockers.
- **Rust** appears 0x in salaried Experience by design: the day-jobs are Go. Rust is carried by OSS (Zed, rustc, Sway) and Projects (DarkPool halo2/arkworks, zkSettle Anchor), which is the truthful framing agreed with the user. The summary states this plainly ("production Rust to the Zed code editor and the Rust compiler").
- **production Rust** is grounded in merged PRs to Zed (70k stars) and rustc (103k stars), not a Rust salaried role. No claim of Rust-as-day-job is made.
- **memory** as a standalone systems concept appears in summary + skills + the latency/goroutine bullet; not forced into OSS.
- **C/C++** marked "(familiar)" in Skills — honest, not claimed as production.
- Verified via: `pdftotext joao_soares_curriculum_vitae.pdf` then per-keyword grep. Contact (email/github/linkedin) extracts cleanly. 3 pages.
