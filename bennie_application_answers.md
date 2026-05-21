# Bennie Application, Staff Software Engineer

## What languages do you feel comfortable coding in? Which one would be your preference to continue to work with on a daily basis and why?

I'm comfortable across a few stacks. Day-to-day I write Go and Java in production, with TypeScript and React on the front-end side. Outside of work I write a lot of Rust, mostly for Zed contributions (30 PRs merged so far across 15+ subsystems) and for the on-chain side of Web3 projects. I'll reach for Python when I need to script around data or automate something quickly.

If I get to pick one for daily work, it's Go. The reasons are practical, not romantic. Concurrency is in the language instead of bolted on, so I can reason about a goroutine pool the same way two months from now as I did the day I wrote it. The standard library covers most of what a backend service needs without pulling in a tree of dependencies. Compile times stay short enough that the feedback loop holds up even as a codebase grows. And the code I write today still reads cleanly when someone six months newer than me has to debug it at 2am, which matters more than people admit.

I like Rust a lot and would happily write it full time if a role called for it. For a backend microservice on a team, though, Go is what I'd bet on.

## Can you describe in a few sentences a complex software project that you have participated in/led?

Earlier this year at Platform Builders I owned the fix and follow-up work on a concurrency bug in the invoicing pipeline at RD Saúde, Brazil's largest pharmaceutical retailer. The system handles roughly 140 million transactions a month, so the bug had real teeth: it was generating duplicate invoices, which is the kind of thing that gets flagged by fiscal authorities pretty quickly. The interesting part was that it only showed up at scale, since under load two consumers could pick up the same Kafka message and race past each other before either committed. I traced it back to a missing lock on the deduplication path, added mutex-based synchronization, and reworked the consumer logic so duplicates couldn't be processed regardless of timing. Idempotency went up to 99.99% and the fiscal compliance failures stopped. While I was in there I also led the migration of the database access layer from Oracle to PostgreSQL, ported execution plans, and added indexes that cut the worst queries by over a minute. About $10k a year in Oracle licensing and JVM compute fell out as a side effect.
