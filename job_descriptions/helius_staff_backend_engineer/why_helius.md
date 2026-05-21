# Why Helius?

Three things pull me toward this role.

First, I already build on Solana, and the pieces I keep bumping into are the ones Helius owns. My zkSettle project uses Helius webhooks to index Token-2022 attestations and pin them to Arweave; that's where I learned what "good infra" looks like on Solana from the consumer side. Working on the producer side, particularly the archival layer that sits underneath Coinbase, Phantom, and Jupiter, is the natural next step from where I am.

Second, the Archival team's problem (sub-100ms queries over a multi-petabyte ledger) is the kind of work I find genuinely interesting, not abstract scale. My day job at Platform Builders is an invoicing pipeline handling 140M+ monthly transactions on PostgreSQL and Apache Kafka, and I've spent most of the last year on schema design, execution-plan rewrites, and concurrency tuning to keep latency predictable. The ingestion / indexing / retrieval framing in the JD is the same shape of work, just larger and harder, and that's the direction I want to push my career.

Third, the Rust depth matters to me. I've put 30 merged PRs into the Zed editor across 15+ subsystems (6,800+ lines of production Rust), and I write Anchor programs on Solana that have to fit inside compute-unit budgets, including a Transfer Hook that verifies Groth16 proofs on-chain via `alt_bn128` syscalls in under 200K CUs. Helius is one of the few places where senior infrastructure work, Rust as a first-class language, and the Solana ecosystem all sit inside the same role.

One honest caveat: I'm at 6+ years, not 7, and my current title is Senior rather than Staff. What I bring is the scope behind those titles. I led the Oracle to Postgres database migration in my current role, drove the Datadog Orchestrion rollout across 60+ Golang microservices, mentored five engineers on Go concurrency and debugging, and architected the company's first RAG feature. If the team weighs demonstrated ownership over a year count, the rest of the fit is on the CV.
