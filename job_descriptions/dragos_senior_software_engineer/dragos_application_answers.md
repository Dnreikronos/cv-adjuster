# Dragos - Application Answers

## Can you briefly describe your experience (if any) with Rust?

Honest answer: I haven't been paid to write Rust yet. It's been open source and serious side projects, and the depth is there. 30 PRs merged into the Zed editor (70k+ stars), about 6,800 lines across 15+ subsystems. The ones I'd point to first: a macOS deadlock fix in the GPUI rendering framework, a terminal layout bug rooted in floating-point tolerance, and a picker-selection rework touching 11 files. Outside Zed I've shipped Rust on-chain too: halo2 / arkworks circuits plus a proof aggregator for a batch-auction DEX, and an Anchor program on Solana for a stablecoin compliance layer that verifies Groth16 proofs under 200K compute units.

My paid day job has been Golang at scale, behind services processing 140M+ monthly transactions, so the systems instincts around concurrency, debugging odd production behavior, and owning Postgres performance carry over cleanly. Treat me as someone who has been writing Rust seriously in public for a while, but who would be doing it commercially for the first time at Dragos.
