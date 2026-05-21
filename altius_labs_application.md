# Altius Labs, Blockchain Protocol Engineer (Rust Developer)

## What interests you about working for this company?

I have spent the last two years going deep into Rust at the protocol layer, and this is the kind of role I have been working toward. I write halo2 and arkworks circuits for a dark-pool DEX, built an Anchor program on Solana that verifies Groth16 proofs through alt_bn128 syscalls under 200K compute units, and have contributed 6,800+ lines of Rust across 15+ subsystems of the Zed editor (70k stars on GitHub, 30 PRs merged so far). Most of the bugs I have hunted there are the kind your JD calls out: a macOS deadlock in the GPUI rendering framework from re-entrant key status changes, a terminal first-line render bug caused by floating-point tolerance in layout, semantic tokens dropping silently when buffers came in via multibuffer. Low-level, hard to reproduce, and only obvious once you have the right mental model.

On the production side, my day job is Senior Golang Engineer at RD Saúde (Brazil's largest pharmaceutical retailer), where I fixed a concurrency bug in the invoicing pipeline that was breaking fiscal compliance across 140M+ monthly transactions. The fix was a few lines of mutex code, but getting there meant a week of reading goroutine dumps and Kafka offsets. That kind of ownership, from root-cause through deployment and post-deploy monitoring, is what I want to bring to a Rust protocol team.

Altius stands out to me because the JD reads like it was written by people who actually care about the execution and networking layers, not just the application layer on top. Deterministic CI/CD, reproducibility under adversarial conditions, profiling and benchmarking as actual job requirements: most Web3 teams I have talked to gesture at this stuff and then ship a Solidity contract. I would rather work somewhere it is the whole job. I have also been reading op-geth internals on the side and would like to keep that going somewhere it is useful.

Timezone: I am in GMT-3 (Brazil), which overlaps cleanly with Eastern, Central, and Mountain, and catches Pacific in my afternoon. Remote-first for 5+ years across teams in Brazil, the UK, and the US.
