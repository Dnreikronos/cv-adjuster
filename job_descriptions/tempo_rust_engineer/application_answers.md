# Tempo - Application Answers

Humanized per the project rules: no em dashes, no triplet padding, concrete detail with problem, solution, and result.

---

## Why Tempo?

I've spent the last couple of years building the things a chain like Tempo would make unnecessary to build from scratch. Pattpay is a Solana payment gateway I wrote for recurring subscriptions, where a delegate-authority PDA charges subscribers automatically. zkSettle is a compliance layer for stablecoin issuers that proves sanctions and travel-rule conformance without putting anyone's data on-chain. Every one of those projects hit the same wall: the base layer wasn't built for payments, so I spent as much time fighting fees and finality as I did building the actual product.

A payments-first L1 in Rust, with Stripe's read on how money actually moves and Paradigm's protocol engineering behind it, is the thing I'd want to exist. I also want to work on the rails themselves, not the layer sitting on top of them. Getting to do that in Rust, on performance-critical paths where benchmarking is part of the job rather than an afterthought, is most of why I'm applying. The design-partner list doesn't hurt either. If Visa, Nubank, and Shopify are putting it through real load, the constraints are real and the work matters.

---

## Provide (2) examples of your exceptional engineering abilities.

**1. Fixed a macOS deadlock in Zed's GPUI rendering framework.**

Zed is a code editor written in Rust with 70k+ GitHub stars. The bug: on macOS, certain re-entrant key status changes tried to take a lock the rendering path was already holding, and the whole UI would freeze. It was intermittent and hard to reproduce, which is why it had survived for a while. I traced the re-entrancy through the platform input handling, found where the borrow was being taken a second time, and restructured the call path so the status change could no longer re-enter the locked section. The fix merged as PR #51035 and shipped to every macOS user of the editor. The result was that a class of hard freezes disappeared from a tool people use all day.

**2. Killed a concurrency bug in an invoicing pipeline at RD Saúde, Brazil's largest pharmacy chain.**

The pipeline processes 140M+ transactions a month. A race condition was letting duplicate invoices through and causing fiscal-compliance failures, which in Brazil carries real tax and legal exposure, not just a bad log line. I fixed the race with mutex-based synchronization on the critical section, then hardened the Apache Kafka consumers with lock-based deduplication so a redelivered message could no longer generate a second invoice. That brought idempotency to 99.99%. The result was that duplicate-invoice and compliance failures stopped across all 140M+ monthly transactions, on a path where a wrong number is a regulatory problem rather than a cosmetic one.
