# Rerun: Some Cool Things You've Made (links)

Here are a few things I've had a lot of fun building, roughly ordered by how close they sit to what you're working on at Rerun.

**Zed editor, Rust** : https://github.com/zed-industries/zed/pulls?q=author%3ADnreikronos

Zed is a code editor written in Rust with its own GPU-accelerated UI framework, GPUI, and I've ended up pretty hooked on it. So far that's 30 merged PRs across 15+ subsystems. The ones I'm proudest of are the gnarly low-level ones. There was a macOS deadlock deep in GPUI where re-entrant key status changes would freeze the whole UI (https://github.com/zed-industries/zed/pull/51035), and a lovely little terminal bug where the first line just vanished because of a floating-point tolerance in the layout math (https://github.com/zed-industries/zed/pull/52111). I also tracked down the SVG renderer dropping text whenever system fonts weren't available (https://github.com/zed-industries/zed/pull/51623). This is honestly the work that made me fall for digging into the layers under the code, which is exactly the thing your posting talks about.

**Rust compiler, rustc** : https://github.com/rust-lang/rust/pulls?q=author%3ADnreikronos

I also send patches to rustc itself, mostly around diagnostics and type checking. A favorite is a fix for the garbled suggestions that strict-provenance lints were spitting out inside macros (https://github.com/rust-lang/rust/pull/156861, merged). Poking around inside the compiler turned out to be the fastest way I've found to really understand how the language behaves, and it's weirdly addictive.

**DarkPool-Exchange, Rust** : https://github.com/Dnreikronos/DarkPool-Exchange

This one's a dark pool DEX, and the fun lives in the Rust core: halo2 / arkworks zero-knowledge circuits that prove an order is valid, proof generation that compiles to both WASM and a native CLI from the same code, and an aggregator that squeezes a whole batch of proofs into a single on-chain check so the cost doesn't balloon with the number of orders. A matching engine then clears the encrypted orders in batch auctions, one price per round.

**zkSettle, async Rust** : https://github.com/yuribodo/zksettle

The backend here is async Rust on axum: an issuer service, an API gateway, and a sanctions updater backed by a Sparse Merkle Tree. The part I enjoyed most was the tight budget. The on-chain verification had to fit Groth16 proofs into under 200K compute units, so a good chunk of the work was happily shaving memory and cycles to stay under that ceiling.

**Production backend at RD Saúde (Go), private**

This is the day job, so I can't link the code, but here's the gist. I look after 60+ Go microservices behind an invoicing pipeline that handles 140M+ transactions a month, and the data-heavy corners are where I spend most of my time. I moved the database layer over to PostgreSQL and reworked execution plans and indexes to knock more than a minute off the slowest queries, and I chased down a concurrency race that was quietly causing fiscal compliance failures across those transactions. I'd be glad to walk you through the details or share some screenshots on a call.
