# OpenYield - Application Answers

## How many years of professional development experience do you have?

6 years, full-time since January 2020.

## What solutions have you shipped using C++ or Rust?

My Rust work has gone into open source and on-chain systems rather than C++.

In open source, I contribute to the Zed editor, a high-performance editor written in Rust (70k+ stars), where I've had 30 PRs merged across 15+ subsystems. A few I'm proud of: a macOS deadlock in the GPUI rendering framework where re-entrant key status changes froze the whole UI, a terminal bug where the first line went missing because of floating-point tolerance in the layout math, and semantic tokens that wouldn't show up when you opened a buffer from a multibuffer. I've also landed work in the Rust compiler (diagnostics and type checking) and the Sway compiler (backend instruction optimization and mutability checks).

On Solana I've shipped a few Rust systems end to end. DarkPool-Exchange is a dark-pool DEX where orders stay private until settlement and the engine matches them in periodic batch auctions, one clearing price per round. I wrote the Rust core: the halo2/arkworks circuits, client-side proof generation as both WASM and a native CLI, and the aggregator that batches individual proofs into a single on-chain check. zkSettle is a compliance layer whose Anchor program uses a Token-2022 transfer hook to verify Groth16 proofs in under 200K compute units. Pattpay is a Solana subscription payment gateway in Anchor with roughly 400ms finality.

For the last six years my day-to-day production language has been Go, and that's where most of my work on latency, concurrency, and reliability lives. I don't have C++ in my background, and I'd rather be straight about that than imply otherwise.

## Describe the type of work conditions you thrive in.

I do my best work on small teams where ownership is the default and there's no layer between me and the problem. In my current role I'm one of a handful of engineers responsible for an invoicing backend handling 140M+ monthly transactions, so when something breaks in production, I'm the one debugging it and shipping the fix. I like having direct access to the people who actually understand the domain, short feedback loops, and the room to make architecture calls and defend them. I work remotely from Brazil with good overlap with US and EU hours, and I'm comfortable with async communication and writing things down. The problems I find most worth doing are the hard, low-level ones where correctness and performance both have to be right.

## Provide a link to a repo containing code you are proud to share.

https://github.com/Dnreikronos/DarkPool-Exchange

A ZK dark-pool exchange in Rust with batch-auction matching and a per-round clearing price. It's the closest thing in my portfolio to the systems and trading work in this role: order matching, settlement, proof aggregation, and the performance trade-offs that come with all of it.

## Where did you hear about us?

[Required dropdown. Pick the option that matches how you actually found the role. If it came through LinkedIn, choose LinkedIn.]
