# Keyword Coverage Matrix - DEX (AMM) Senior Software Engineer

Counts from `pdftotext joao_soares_curriculum_vitae.pdf` (case-insensitive). Every Must-Have has Count >= 1 and appears in Experience or Projects, not Skills alone.

## Must-Have

| Keyword | Required | Summary | Skills | Experience | Projects/OSS | Count |
|---------------------------------|----------|---------|--------|------------|--------------|-------|
| 5+ years (6+ years) | yes | yes | no | yes | no | 1 |
| Smart contracts (Solidity/Rust) | yes | yes | yes | yes (Borderless) | yes | 9 |
| Solidity | yes | yes | yes | yes (Borderless) | yes (DarkPool, crypto-tip, givemoney) | 6 |
| Rust | yes | yes | yes | no | yes (DarkPool, pattpay, Sway, rustc) | 10 |
| DeFi systems | yes | yes | yes | yes (Borderless) | yes | 4 |
| AMM design (understanding) | yes | no | yes | yes (Borderless) | no | 2 |
| Ethereum | yes | yes | yes | yes (Borderless) | yes (crypto-tip, givemoney) | 4 |
| Blockchain ecosystems (Solana/Fuel) | yes | yes | yes | yes | yes | Solana 7, Sway/Fuel listed |
| Systems design / backend engineering | yes | yes | yes | yes | no | distributed systems 5 |
| Production-grade distributed systems | yes | yes | yes | yes (140M+ tx, Kafka) | no | 5 |

## Responsibility / Nice-to-Have keywords

| Keyword | Where | Count |
|------------------------------|---------------------------------------------------|-------|
| DEX | Summary, Skills, DarkPool, Borderless | 7 |
| On-chain settlement | Summary, Skills, DarkPool | 3 |
| MEV mitigation / front-running | Summary, Skills, DarkPool | 3 (MEV) |
| Trading / matching engine | DarkPool (batch-auction matching) | yes |
| Indexing / analytics / monitoring | Datadog bullet (Platform Builders), zkSettle indexer | yes |
| Gas efficiency | Skills, Sway PR (bytecode/gas) | yes |
| Scalability / performance | Latency 40%, throughput 50%, query optimization | yes |
| Protocol design / risk controls | DarkPool (MEV/risk), zkSettle (sanctions/compliance) | yes |
| Security / harden contracts | Foundry/OpenZeppelin, ZK verifier, Kafka hardening | yes |
| Apache Kafka | Summary, Skills, Platform Builders | 4 |
| Foundry / Anchor | Skills, Borderless, givemoney, pattpay, zkSettle | Foundry 3, Anchor 4 |

## Truthfulness notes

- **AMM / liquidity pool logic:** the candidate has NOT shipped a production constant-product AMM. DarkPool-Exchange is a batch-auction DEX (clearing price per round), not an AMM. "AMM" is therefore carried as domain knowledge only: in Skills and in the Borderless DeFi-mentoring context ("DeFi protocols, including AMMs and DEX mechanics"), which is defensible since AMMs are the canonical DeFi teaching protocol. No bullet claims a built AMM or liquidity pool.
- **DEX, on-chain settlement, swaps, MEV/front-running:** genuine (DarkPool-Exchange).
- **Gas efficiency:** genuine, scoped to the Sway compiler bytecode-optimization PR.
- All metrics (140M+ tx, 99.99% idempotency, 40% latency, 85% query, 200% community) carried verbatim from the base CV.

## Validation summary

- Pages: 2 (within 1-3 target)
- All Must-Have keywords parse via pdftotext (counts above)
- Contact line extracts: blsoaresdev@gmail.com, github.com/Dnreikronos, linkedin.com/in/blsoaresdev
- Reading order: Name -> Contact -> Summary -> Experience -> Projects -> Open Source -> Skills -> Education -> Languages
- UTF-8: name renders "João" correctly (c3 a3) under `pdftotext -enc UTF-8`
- Zero em dashes; no exotic bullet glyphs; no nested itemize; dates same-line via \hfill
