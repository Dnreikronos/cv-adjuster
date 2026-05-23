# Keycard Application Answers, João Soares

## 1. Share a time when you changed your mind about a strongly held belief

For years I treated "ship fast, refactor later" as a hard rule. I'd built enough greenfield projects where speed beat polish that I was convinced any upfront design work was overhead I could skip.

That broke at Docile when I owned the NF-e fiscal validator. I rushed the first cut, skipped indexing strategy, and shipped on time. Then the Accounting team started running real rule sets against millions of documents, and the slowest aggregations took over a minute. I spent three weeks rewriting queries and indexes that a single afternoon of upfront design would have caught. Query times dropped 85% after the rewrite, but the cost of getting there was much higher than doing it right the first time.

What actually changed for me was realizing that "ship fast" and "think first" aren't opposites. They're a question of which decisions are reversible. Schema shape and concurrency primitives are expensive to change once real data lives in production. UI copy and feature flags are cheap. Now I sketch the data path and the failure modes before I write the first line, and I only fast-path the parts that are easy to undo. It feels slower at the start. It isn't.

## 2. What's the latest skill you taught yourself, and how?

Zero-knowledge proof systems in Rust. I started from "I know what a ZK proof is in theory" and ended up shipping two real projects: DarkPool-Exchange (halo2 and arkworks circuits proving order validity for a dark-pool DEX) and zkSettle (an Anchor program on Solana that verifies Groth16 BN254 proofs in under 200K compute units).

The path was deliberately hands-on. I worked through the 0xPARC ZK materials and the halo2 book, then rewrote the toy examples from scratch instead of cloning them. Once the constraint-system mental model clicked, I picked a real problem I cared about (order privacy on a DEX) and forced myself to design the circuit, write the prover, integrate the verifier on-chain, and benchmark proof generation in WASM. Every step broke something I thought I understood, which is where the actual learning happened.

The shortcut that worked best was reading other people's audited circuits line by line and writing down why each constraint existed. That one habit moved me from "I can copy patterns" to "I can spot a missing constraint in a PR review."

## 3. Tell us about impactful feedback you've received and how it changed you

Early at Platform Builders, a senior reviewer told me my Go PRs were technically correct but unreviewable. I'd been writing 800-line PRs that touched five services at once, mixing the actual fix with opportunistic cleanup. His exact line was: "I trust your code more when I can hold the whole change in my head."

That reframed how I thought about my output. Correctness was table stakes. The thing I was actually producing was a reviewable unit of work that someone else had to load into their head, evaluate, and approve. After that I broke every change into the smallest commit that still made sense on its own, kept refactors in separate PRs from behavior changes, and started writing PR descriptions that led with the failure mode I was fixing instead of the files I touched.

The downstream effect was bigger than I expected. Review turnaround dropped, on-call handoffs got cleaner because each commit was an isolated unit, and the concurrency bug I fixed in the invoicing pipeline only got merged quickly because the PR was 40 lines with a clear mutex diff and a test that reproduced the race. It also made me a better reviewer. Once I started asking other engineers for smaller PRs, I got better answers back.
