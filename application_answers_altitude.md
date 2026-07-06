# Altitude - Product Engineer - Why we should interview you

You're building money infrastructure on Solana, and the closest thing I've built is zkSettle, a compliance layer for stablecoin issuers. It's an Anchor program with a Token-2022 transfer hook that verifies Groth16 proofs on-chain, behind an Axum and Postgres backend, with proof generation pushed into the browser so user PII never leaves the device. Before that I built Pattpay, a Solana payment gateway that charges recurring subscriptions through a delegate PDA at roughly 400ms finality. Solana, stablecoins, Token-2022, recurring money movement, an Axum and Postgres stack: none of these are things I'm hoping to pick up on the job. I've already shipped them.

The full-stack side is real too. I take products from idea to live, TypeScript and React on the front, Go or Rust on the back, including wallet flows people actually used.

The part of your post about caring for the details nobody asks about is most of my open-source work on Zed, the Rust editor. A macOS deadlock from re-entrant key events. The agent panel stealing focus from a modal and breaking keyboard shortcuts. A terminal dropping its first line because of a floating-point rounding error in the layout math. Nobody opens a ticket for those. I find them and fix them anyway.

On correctness: my day job is invoicing for a pharmacy chain running 140M+ transactions a month. I fixed a race condition that was causing fiscal compliance failures and took the Kafka consumers to 99.99% idempotency. When money moves 24/7, a duplicate is worse than a delay, and that is already how I think about the code.

I do my best work with a clear problem and no ticket queue. That is the job you described.
