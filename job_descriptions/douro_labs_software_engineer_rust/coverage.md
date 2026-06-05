# Keyword Coverage Matrix - Douro Labs (Pyth) Software Engineer (Rust)

Verified against `pdftotext joao_soares_curriculum_vitae.pdf`. Counts are extracted-text occurrences.

| Keyword                       | Required | Summary | Skills | Experience | OSS | Projects | Count |
|-------------------------------|----------|---------|--------|------------|-----|----------|-------|
| Rust                          | yes      | yes     | yes    | yes (Borderless) | yes | yes | 24 |
| 4+ years SWE                  | yes      | yes (6+)| -      | yes        | -   | -        | met   |
| Backend services              | yes      | yes     | yes    | yes        | -   | yes      | 12    |
| Smart contracts               | yes      | yes     | yes    | yes        | yes | yes      | 10    |
| Developer SDKs                | yes      | yes     | yes    | -          | yes (extension) | yes (Rust SDK/CLI) | 2 |
| Tooling                       | yes      | yes     | yes    | yes (Datadog) | yes | yes   | yes   |
| Monitoring                    | yes      | -       | yes    | yes (Datadog) | -  | -        | 2     |
| DeFi                          | yes      | yes     | yes    | yes        | -   | yes      | 6     |
| On-chain / off-chain          | yes      | yes     | -      | -          | -   | yes      | yes   |
| Mentoring                     | yes      | yes     | -      | yes (PB + Borderless) | - | -   | 4     |
| Communication / documentation | yes      | yes     | -      | -          | yes | -        | yes   |
| Startup environment           | yes      | -       | -      | yes (Borderless/OSS) | - | -    | implied |
| English proficiency           | yes      | -       | -      | -          | -   | -        | Languages section |
| Large-scale safety-critical   | nice     | -       | -      | yes (140M+ fiscal) | - | -    | 1     |
| Solidity                      | nice     | yes     | yes    | yes        | -   | yes      | 7     |
| Python                        | nice     | -       | yes    | yes        | -   | -        | 3     |
| TypeScript                    | nice     | -       | yes    | -          | -   | yes      | 4     |
| Solana                        | context  | yes     | yes    | yes        | -   | yes      | 11    |
| Anchor                        | context  | yes     | yes    | -          | -   | yes      | 5     |
| Zero-knowledge / ZK           | context  | yes     | yes    | -          | -   | yes      | 9     |
| On-call rotations             | nice     | -       | -      | yes (Datadog bullet) | - | -  | 1     |

## Notes / Decisions

- **No Must-Have at Count 0.** Every required keyword appears in context (not list-dumped) and at least once outside Skills.
- **Rust is the lead signal.** The candidate's Rust is concentrated in OSS (Zed 70k stars, rustc, Sway) and DeFi side projects rather than a Go-titled day job. This is genuine, deep Rust on serious codebases (compiler internals, GPUI rendering, ZK circuits), so the summary leads with it and the section order promotes OSS + Projects above Skills (proof-of-work order, which also matches the candidate's standing preference). No claim that Rust is the primary employment language.
- **C++ not claimed.** JD lists C++ as an alternative low-level language; the base CV has no C++, so it is omitted (Rust covers the low-level-language requirement).
- **On-call:** the JD asks for willingness, not prior on-call ownership. The Datadog observability bullet references on-call engineers truthfully (production tooling they rely on); no fabricated rotation history.
- **Oracles / market data:** not claimed directly (no Pyth/oracle production work). "DeFi market infrastructure" references the dark-pool DEX (clearing price per batch round), which is truthful market-microstructure work.
- **Section order:** Summary → Experience → Open Source → Projects → Skills → Education → Languages.
- **Length:** 3 pages (within the 1-3 page target). All projects retained per standing preference; nothing trimmed for page count.
