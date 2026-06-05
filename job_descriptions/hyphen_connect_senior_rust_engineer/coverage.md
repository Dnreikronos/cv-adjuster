# Keyword Coverage Matrix: Hyphen Connect, Senior Rust Engineer (Perp DEX / Solana)

Counts from `pdftotext` extraction of the generated CV.

| Keyword                       | Required | Summary | Skills | Experience | Projects/OSS | Count | Status |
|-------------------------------|----------|---------|--------|------------|--------------|-------|--------|
| Rust                          | yes      | yes     | yes    | yes (OSS)  | yes          | 23    | strong |
| Solana                        | yes      | yes     | yes    | yes        | yes          | 15    | strong |
| Solana Virtual Machine (SVM)  | yes      | yes     | yes    | no         | yes          | 4     | ok     |
| Anchor                        | yes      | yes     | yes    | no         | yes          | 6     | strong |
| Smart contracts               | yes      | yes     | yes    | yes        | yes          | 10    | strong |
| Memory safety                 | yes      | yes     | yes    | no         | no           | 1     | ok     |
| Concurrency                   | yes      | yes     | yes    | yes        | no           | 5     | strong |
| Performance optimization      | yes      | yes     | yes    | yes        | no           | 2     | ok     |
| High-throughput execution     | yes      | yes     | yes    | no         | no           | 2     | ok     |
| DEX                           | yes      | yes     | yes    | no         | yes          | 12    | strong |
| Exchange logic                | yes      | yes     | no     | no         | yes (DarkPool)| 1    | ok     |
| On-chain settlement           | yes      | yes     | yes    | no         | yes          | 4     | strong |
| Token-2022 / SPL Token        | nice     | yes     | yes    | no         | yes          | 5     | strong |
| alt_bn128 syscalls            | nice     | yes     | no     | no         | yes          | 2     | ok     |
| Decentralized protocols       | yes      | yes     | yes    | yes        | yes          | many  | strong |
| Audits / verification         | nice     | no      | no     | no         | yes (verifier)| 1    | weak   |

## Honest Gaps: NOT claimed (Accuracy-First)

The base CV shows **no production experience** with the following JD must-haves. They were deliberately **not** added to the CV. No fabrication.

| JD Requirement                | In CV? | Why / nearest genuine adjacent experience |
|-------------------------------|--------|-------------------------------------------|
| Perpetual futures             | no     | No perps experience. DarkPool is a spot/dark-pool DEX, not a perp DEX. |
| Funding rate mechanisms       | no     | Never built funding-rate logic. |
| Liquidation engines           | no     | Never built a liquidation engine. |
| Margin systems                | no     | No margin-system experience. |
| Automated Market Makers (AMMs)| no     | DarkPool uses batch auctions + clearing price, not an AMM curve. |
| Hybrid liquidity models       | no     | No liquidity-model design experience. |
| Derivatives mechanics / exchange economics | no | DeFi exposure via mentoring (Borderless Coding) only, not derivatives design. |
| Yield aggregators             | no     | Never shipped a yield aggregator. |

### Reframing applied (truthful adjacents)
- "Exchange logic / matching engine / clearing price / front-running + MEV" → DarkPool-Exchange (genuine spot DEX matching engine in Rust).
- "Production-grade Solana programs under SVM constraints" → zkSettle (Anchor + Token-2022 Transfer Hook, alt_bn128 under 200K compute units), Pattpay, givemoney.fun, Crypto-Tip.
- "Expert-level Rust, memory safety, concurrency, performance" → rustc / Sway / Zed merged PRs + day-job concurrency/perf work in Go.

## Assessment

This is a **strong match on Rust + Solana + DEX/exchange engineering**, but a **clear gap on the perpetual-futures / derivatives / AMM / liquidation domain** that the role centers on. The candidate has shipped a DEX and multiple production Solana programs, but no perps, funding-rate, margin, or liquidation work exists in the base CV. Recommend applying only if comfortable framing the derivatives domain as a fast-ramp area, since the core Rust/Solana foundation is genuinely there. The gap is real and is not papered over in the CV.
