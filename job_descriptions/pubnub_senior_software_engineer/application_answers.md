# PubNub - Senior Software Engineer (Core) - Application Answers

## How many years of professional experience do you have building production software systems in Rust?

About three years, and I want to be straight about where it comes from: almost all of it is systems-level open source rather than a salaried Rust job. The bulk is the Zed editor, a Rust desktop app with 70k+ GitHub stars, where I have 30+ merged pull requests. I tracked down a GPUI rendering deadlock, fixed an SVG renderer that dropped text when system fonts were missing, and repaired semantic-token handling in the editor core. I also have five merged fixes in the Rust compiler itself, across diagnostics and trait solving. On the project side I built a ZK dark-pool DEX with halo2/arkworks proofs in Rust, running both as WASM and native, plus several Solana programs in Anchor. My paid roles have been Go-heavy, so the three years is open-source and project depth rather than employment, but it is real and all of it is public on GitHub.

## Share a portfolio, GitHub profile, LinkedIn profile, or other relevant work samples.

GitHub: github.com/Dnreikronos
LinkedIn: linkedin.com/in/blsoaresdev

This is a Rust role, so the open-source work is the most relevant:
- Zed editor (Rust, 70k+ stars), 30 merged PRs: github.com/zed-industries/zed/pulls?q=author:Dnreikronos
- Rust compiler / rustc, 5 merged PRs: github.com/rust-lang/rust/pulls?q=author:Dnreikronos
- Sway / Fuel Labs (Rust): github.com/FuelLabs/sway/pulls?q=author:Dnreikronos

Two Rust projects worth opening:
- DarkPool-Exchange, a ZK dark-pool DEX with batch auctions; halo2/arkworks proving and proof aggregation written in Rust: github.com/Dnreikronos/DarkPool-Exchange
- zkSettle, a Solana stablecoin compliance layer; off-chain Rust workspace plus an Anchor program: github.com/yuribodo/zksettle
