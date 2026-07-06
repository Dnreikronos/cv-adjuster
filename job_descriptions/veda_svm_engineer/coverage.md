# Veda SVM Engineer - Keyword Coverage Matrix

Counts are from `pdftotext joao_soares_curriculum_vitae.pdf` using Poppler 25.07.0.

| Keyword | Required | Summary | Skills | Experience | Projects | OSS | Count |
|---|---:|---:|---:|---:|---:|---:|---:|
| Rust | yes | yes (3x) | yes (1x) | no | yes (6x) | yes (3x) | 14 |
| Solana | yes | yes (3x) | yes (3x) | yes (1x) | yes (7x) | no | 15 |
| Solana Virtual Machine | yes | yes (1x) | yes (1x) | no | no | no | 2 |
| SVM | yes | yes (1x) | yes (2x) | no | no | no | 4 |
| Anchor | yes | yes (1x) | yes (1x) | yes (2x) | yes (3x) | no | 8 |
| Smart contracts | yes | no | yes (1x) | yes (1x) | yes (1x) | no | 3 |
| DeFi | yes | yes (1x) | yes (1x) | yes (1x) | no | no | 4 |
| Vault | yes | no | yes (1x) | no | yes (2x) | no | 3 |
| Security | yes | yes (1x) | yes (2x) | yes (1x) | no | no | 4 |
| Cryptographic principles | yes | yes (1x) | no | no | no | no | 1 |
| Solana Program Library | yes | yes (1x) | yes (1x) | no | no | no | 2 |
| SPL | yes | yes (2x) | yes (3x) | no | yes (2x) | no | 7 |
| Token-2022 | yes | yes (2x) | yes (2x) | no | yes (3x) | no | 7 |
| Transfer Hook | yes | yes (1x) | yes (1x) | no | yes (1x) | no | 3 |
| PDA | yes | yes (1x) | yes (3x) | yes (1x) | yes (4x) | no | 9 |
| Groth16 | yes | yes (1x) | yes (1x) | no | yes (1x) | no | 3 |
| BN254 | yes | yes (1x) | yes (1x) | no | yes (1x) | no | 3 |
| alt_bn128 | yes | yes (1x) | yes (1x) | no | yes (1x) | no | 3 |
| Common vulnerabilities | yes | no | yes (1x) | no | no | no | 1 |
| On-chain security | yes | yes (1x) | yes (1x) | yes (1x) | no | no | 3 |
| Parallel execution | yes | no | yes (1x) | no | no | no | 1 |
| Kafka | nice | yes (1x) | yes (1x) | yes (2x) | no | no | 4 |
| Event-driven | nice | yes (1x) | yes (1x) | yes (1x) | no | no | 3 |
| High-throughput | nice | yes (1x) | no | no | no | no | 1 |
| PostgreSQL | nice | no | yes (1x) | yes (4x) | yes (1x) | no | 6 |
| React | nice | no | yes (1x) | yes (1x) | yes (1x) | no | 3 |
| Ethereum | nice | yes (1x) | yes (1x) | no | yes (1x) | no | 3 |
| Solidity | nice | yes (1x) | yes (2x) | yes (1x) | yes (3x) | no | 7 |
| Foundry | nice | yes (1x) | yes (1x) | yes (1x) | yes (1x) | no | 4 |

## Gap analysis

- `vault`: Included as adjacent Solana primitives and architecture fit, not claimed as production vault ownership. The base CV supports delegated authority, token accounting, transfer eligibility, and settlement/payment programs, but not a shipped vault protocol.
- `yield strategies`: Omitted from the CV because the base CV does not show yield farming or yield strategy implementation.
- `audited and battle-tested smart contracts`: Not claimed. The base CV does not show a formal audit or battle-tested production contract.
- `open-source Solana projects`: Not claimed as open-source Solana ecosystem contributions. The CV instead shows open-source Rust depth through Zed and Solana project repositories.

## Section order rationale

Used: Summary, Professional Experience, Projects, Open Source Contributions, Skills, Education, Languages.

Projects are above Skills because this JD is proof-of-work heavy for SVM, Anchor, DeFi, SPL, Token-2022, PDA authorization, and cryptography. Skills still carries exact ATS phrases near the bottom, while projects provide the strongest truthful evidence.

## Tradeoffs

- Kept five Web3/Solana projects: zkSettle, DarkPool-Exchange, Pattpay, givemoney.fun, and Crypto-Tip.
- Trimmed non-Solana projects from the base CV to keep the final PDF at 2 pages.
- Kept Zed OSS work because it demonstrates serious Rust production depth, but placed it below Solana projects.
- Used Arial through `fontspec` because Poppler extracted Latin Modern ligatures as Unicode `fi`, `fl`, and `ff` glyphs. Arial produced clean `pdftotext` output with no ligature glyphs or null bytes.
