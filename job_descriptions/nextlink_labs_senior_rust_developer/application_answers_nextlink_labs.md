# NextLink Labs, Senior Rust Developer, Application Answers

> Notes before you paste (delete this block before sending):
> - These are written truthfully against your base CV. I did not invent CQRS, Event Sourcing, or a long-running production Rust backend service, because they aren't in your CV.
> - You flagged **Event Sourcing** as real experience but gave no specifics. Q3 below is the conservative, honest version built from your Kafka event-driven work. If you have a genuinely event-sourced system (event store as source of truth, replay, projections), send me 2-3 specifics and I'll rewrite Q3.
> - Heads-up on the job: it requires US work authorization with no sponsorship, now or future. You're Brazil-based. That is often a hard filter. Your call on whether to apply.

---

## Briefly describe your most significant Rust project in production.

My most significant Rust work is DarkPool-Exchange, a dark-pool DEX where orders stay private until they settle. I built the whole Rust layer: halo2 and arkworks circuits that prove an order is valid without revealing it, client-side proof generation compiled to both WASM and a native CLI, and an aggregator that batches many proofs into a single on-chain verification against a Solidity verifier and settlement contract. Orders only reveal their size and price after each batch auction closes, which is what kills the front-running and MEV.

Alongside that, I work in production Rust almost every day as an open-source contributor: 5 merged PRs to the Rust compiler (rustc) and 30 merged to the Zed editor, a code editor with 70k+ GitHub stars that ships to thousands of users. Recent ones include a macOS deadlock in the rendering layer and a set of compiler diagnostics fixes.

I'll be straight about the shape of my experience: my paid backend work has mostly been in Go, and my deepest Rust lives in open source and on-chain systems rather than in a long-running Rust backend service.

---

## Describe a time you designed a backend system using Clean Architecture and CQRS.

At Docile Alimentos I broke a Java/JSF monolith into Spring Boot microservices and built each service on Clean Architecture lines: domain logic in the center, use cases around it, and the framework, database, and HTTP living at the edges behind interfaces. The core never imported the framework or the persistence layer, which made the services testable in isolation and cut feature delivery by about three days per task.

On CQRS I'll be precise, because I don't want to oversell it. I've applied command-query separation at the service level and split read-optimized query paths from write paths in the fiscal-document validation tool, but I haven't built a formal CQRS system with fully independent write and read models behind a separate event store. I understand the pattern and would be comfortable building it into the workspace-crate layout you described (model, domain, data, service).

---

## Explain how you've used Event Sourcing in a production system.

At Platform Builders the invoicing pipeline is event-driven on Apache Kafka: services emit domain events (invoice issued, corrected, cancelled) to durable, append-only topics, and the downstream consumers build their state from that stream instead of from direct calls. The hard part was correctness on top of an at-least-once log. I added lock-based deduplication on the consumers to reach 99.99% idempotency, so replays and duplicate deliveries never produce a duplicate invoice, which is the same exactly-once-effect problem event sourcing has to solve.

In practice the Kafka log was the ordered record of what happened, and the consumers derived their projections from it. Where a fully event-sourced design would go further is treating the event store itself as the single source of truth and rebuilding state by replaying events into projections, with snapshots for speed. That fits the model NextLink described, and it's the direction I'd want to take this.

---

## Describe a production incident in a Rust microservice you owned end-to-end.

The clearest case of me owning a Rust production issue end to end is a deadlock in the Zed editor's GPUI rendering framework, which ships to tens of thousands of users. On macOS, re-entrant key status changes could re-enter the same path and freeze the whole UI. I reproduced it, traced the re-entrancy through the event handling, fixed the locking so the re-entrant call couldn't deadlock, and landed the patch (PR #51035, merged).

I'll be honest that Zed is a desktop app, not a backend microservice. The closest microservice incident I've owned was in Go at Platform Builders: a race condition in the invoicing pipeline was failing fiscal compliance across 140M+ monthly transactions. I found the concurrent access, fixed it with mutex-based synchronization, then hardened the Kafka consumers with deduplication so idempotency sat at 99.99% and it couldn't come back. Same loop either way: reproduce, find the root cause, fix, then harden so it stays fixed.

---

## Have you worked in a client-facing or consulting role before?

Yes, in two ways. At Borderless Coding I'm a technical mentor and ambassador, which is client facing by definition: I run live workshops and demos for 60+ engineers, take questions in real time, and adjust the material to each cohort, with a 95% satisfaction rate so far.

Inside my engineering jobs the client has usually been internal, business teams rather than outside customers. At Docile I worked directly with Commercial, Marketing, and Accounting to pull requirements, demo what I'd built, and fold in their feedback. The campaign-management platform and the fiscal-document validation tool were both built shoulder to shoulder with the people who used them.

I haven't held a formal external-consultant title on a client account, but demoing work, taking feedback, and turning business needs into systems is normal for me. That lines up with how you describe integrating into a client's engineering team.

---

## Do you have any questions for us, or is there anything else you'd like us to know about you?

A few questions. How is the Rust codebase split across the workspace crates today (model, domain, data, service), and how much of the work is greenfield design versus extending services that already exist? On storage, what's driving the time-series and graph choices, TimescaleDB and Neo4j, and how settled is that part of the platform? And since this sits in the consulting team, how much does a senior engineer move across client engagements versus owning one system for a long stretch?

One thing about me: my strongest production backend experience is in Go, on high-throughput Kafka systems, and my Rust depth comes from compiler and editor work in open source plus on-chain systems. I'm deliberately trying to pull my day-to-day backend work over to Rust, and this is exactly the kind of systems engineering I want to be doing. I also pick up unfamiliar codebases quickly, which is most of what contributing to a compiler actually is.
