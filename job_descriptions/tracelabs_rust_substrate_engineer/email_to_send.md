# Email to Send - Trace Labs Rust/Substrate Engineer

**To:** careers@tracelabs.io
**Subject:** Application - Rust/Substrate Engineer - João Roberto Lawall Soares
**Attachments:**
- joao_soares_curriculum_vitae.pdf
- cover_letter_tracelabs.pdf

---

## Email body

Hi,

Applying for the Rust/Substrate engineer role on the OriginTrail parachain. Resume and motivation letter are attached, GitHub link is at the bottom.

Most of my Rust shows up in public code. 30 PRs merged into the Zed editor so far, roughly 6,800 lines across 15+ subsystems. Two I keep coming back to: a macOS deadlock in the GPUI rendering framework, re-entrant key status changes were freezing the UI on certain input sequences, and a terminal rendering bug that hid the first line, which turned out to be a floating-point tolerance issue in the layout math. The on-chain Rust is in a couple of projects. I built halo2 and arkworks circuits and a proof aggregator for a batch-auction dark pool DEX (Rust client, WASM proof generation, Solidity verifier on EVM), and an Anchor program on Solana that verifies Groth16 proofs through alt_bn128 syscalls in under 200K compute units. A lot of that work is data-structure heavy: Sparse Merkle Trees, nullifier sets, state compression via Light Protocol. Not parachain internals, but adjacent to them.

The scalable software side is six years of paid backend in Go and Java: PostgreSQL, microservices on Kubernetes, Apache Kafka, CI/CD on ArgoCD. At Platform Builders I'm on RD Saúde's invoicing stack (140M+ monthly transactions). Led the Oracle to PostgreSQL migration across 60+ services there and shaved over a minute off the worst aggregations.

Honest about what's missing: I haven't shipped a Substrate chain in production, and libp2p and semantic web tech aren't in my background yet. Flagging it now rather than glossing over it. The Rust, ZK, database, EVM, and WASM pieces are solid, and the Zed work is evidence I ramp on open Rust codebases without much hand-holding.

Brazil (UTC-3). Already overlap with European teams daily, so working CET-friendly hours is fine.

Links:
- GitHub: https://github.com/Dnreikronos
- LinkedIn: https://www.linkedin.com/in/blsoaresdev/

Happy to dig into any of this on a call.

Best,
João Roberto Lawall Soares
+55 51 991363373
blsoaresdev@gmail.com
