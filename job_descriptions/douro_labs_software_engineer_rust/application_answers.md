# Douro Labs (Pyth) - Application Answers

Humanized per the project rules: no em dashes, no triplet padding, concrete detail from real work.

---

## What have you been up to lately that makes you the best fit for the job?

Most of my time outside work lately has gone into Rust, in the open. I've landed 30 merged PRs into Zed, the editor, across the GPUI rendering framework, the terminal, and the LSP layer, including a macOS deadlock that was freezing the UI. I've opened PRs against the Rust compiler around diagnostics and type inference, and contributed to Sway's compiler internals at Fuel Labs.

On the DeFi side I built DarkPool-Exchange, a dark-pool DEX that keeps orders private until settlement using halo2 circuits and batch auctions, and zkSettle, a Solana compliance layer where an Anchor program verifies Groth16 proofs on-chain in under 200K compute units. At my day job I fixed a concurrency bug in an invoicing pipeline that was breaking fiscal compliance across 140M+ monthly transactions, and I spend a few hours a week mentoring smart-contract engineers.

It maps onto this role pretty directly. The Rust isn't from a course, it's from shipping on hard codebases. I've built both the on-chain and off-chain halves of these systems myself, I've run backend services under real reliability pressure, and contributing in public is what taught me to write SDKs and docs that other people can actually use.

---

## Do you want to be the best in the world at what you do? How are you going to make that happen?

I won't pretend I'm there. But yes, I want to be in the conversation for low-level Rust systems work, and the only honest way I know to get there is reps on hard, real codebases instead of tutorials.

That's why I contribute to compilers and rendering engines. Zed and rustc make me reason about things I'd never hit on my own projects: a re-entrant deadlock on macOS, a misattributed type-inference span, a terminal that dropped its first line because of a floating-point tolerance. I read more code than I write. I ship in public, where people can pick my PRs apart and I have to defend the calls I made. And I pick problems a bit above my current level on purpose.

Doing that next to a team already working at the frontier of on-chain market data would speed it up. I learn fastest around people who are better than me.

---

## How would you describe what we do at Douro Labs?

Douro Labs is the core engineering team behind Pyth Network. You build the oracle infrastructure that pulls first-party market data straight from the exchanges, trading firms, and market makers that generate the prices in the first place, and publishes it on-chain so DeFi protocols across a lot of different chains can settle against real-time prices instead of stale or manipulable feeds.

From the job post, the team splits roughly in half: people writing the on-chain programs, SDKs, and tooling, and people working with the data providers and the developer community the network runs on. So the short version: you're building the price layer that a big chunk of decentralized finance quietly runs on.
