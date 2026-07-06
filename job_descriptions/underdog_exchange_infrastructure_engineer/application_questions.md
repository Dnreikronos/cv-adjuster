# Underdog application questions

## 1. What is your interest in fantasy sports, sports betting, or just sports in general?

Sports have always been part of my life. I grew up in southern Brazil, so football was the default, and I still follow Gremio most weekends. NBA is the other one I make time for.

I got more interested in prediction markets through the Web3 side of my work, especially while building DarkPool-Exchange and digging into how batch auctions, clearing prices, and matching behave when incentives get messy. Polymarket and sports contracts pulled me further in. The sports angle makes the market structure harder in an interesting way: short event windows, fast information changes, casual users on one side, sharper traders on the other, and a system that still has to stay fair and responsive when both hit it at once.

That is the part of Underdog that stands out to me. The product is sports on the surface, but there is real exchange infrastructure underneath it, and that is the kind of backend work I like spending time on.

## 2. What is an achievement, accomplishment, or passion project that you are proud of?

DarkPool-Exchange is the one I would pick. It is a dark-pool DEX where orders stay encrypted until settlement, then a batch-auction matching engine clears them every five seconds at one uniform price per round.

I built the Rust and Web3 side from scratch: halo2 and arkworks circuits for order validity, client-side proof generation in Rust compiled to WASM and as a native CLI, a proof aggregator that batches individual proofs into one on-chain check, and the integration with the Solidity verifier and settlement contract.

What I am proud of is how much of it forced me out of comfortable territory. I started without a deep zero-knowledge background, then worked through papers, circuit API edge cases, failing constraints, and a lot of debugging before the full matching path worked. The design keeps order size and price hidden until the round closes, which reduces front-running around the matching process. It taught me a lot about where exchange systems break.

## 3. Is there anything else relating to your background or experience that you would like to highlight?

My strongest fit is the production backend side. I have spent 6+ years building Go services, including an invoicing pipeline at RD Saude that processes more than 140 million transactions a month. There, I fixed a race condition in a compliance-sensitive path, hardened Kafka consumers to 99.99% idempotency, reduced request latency by 40%, and worked on PostgreSQL query plans where slow paths mattered.

I also have real Rust exposure outside toy projects. I contribute to Zed, with 30 merged PRs across editor, GPUI, terminal, language server, and platform paths, plus compiler work in rustc. That matters for this role because I am comfortable moving between Go and Rust when the performance profile calls for it.

Remote work is normal for me. I work from Brazil in UTC-3, overlap with US hours every day, and have done remote delivery across employers, open source, and mentoring. The prediction-market fit is also not incidental: DarkPool-Exchange, Pattpay, and my Web3 work are already where I spend a lot of side-project time.
