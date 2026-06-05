# Rerun Application: Cool Things I've Made

## Zed Editor (70k+ stars, Rust)

https://github.com/zed-industries/zed

I've been contributing to Zed for several months now. 30 merged PRs across 15+ subsystems, around 6,800 lines. Most of my work is in GPUI (Zed's custom async UI framework), the terminal, editor core, and platform-level code on macOS and Linux.

The ones I enjoyed most were the bugs that took real digging:

- Found a macOS deadlock in GPUI where re-entrant key status changes during rendering froze the entire UI. Took a while to trace through the locking order (#51035)
- Terminal was dropping its first line of output. Turned out to be a floating-point tolerance issue in the layout calculation, one of those bugs where the fix is tiny but finding it is the whole challenge (#52111)
- Reworked picker selection logic across 11 files so non-selectable entries can't confirm unintended actions in the command palette (#50705, +185/-51)
- Fixed the SVG renderer failing when system fonts aren't available (#51623)
- Fixed semantic tokens not showing up when opening a buffer from multibuffer (#53712)

Also worked on font fallback, the DAP debugger, drag states, markdown rendering, and platform-specific fixes.

All PRs: https://github.com/zed-industries/zed/pulls?q=author%3ADnreikronos


## DarkPool-Exchange (Rust + Solidity)

https://github.com/Dnreikronos/DarkPool-Exchange

ZK dark pool DEX with batch auctions. I wrote the Rust layer: halo2/arkworks circuits for order validity proofs, client-side proof generation (WASM + native CLI), and a proof aggregator that batches individual proofs into one on-chain verification. The interesting part was getting proof aggregation to work efficiently while keeping orders encrypted until the auction round closes.


## zkSettle (Rust + Solana)

https://github.com/yuribodo/zksettle

Compliance infrastructure for stablecoin fintechs on Solana. I built an Anchor program (Rust) with a Token-2022 Transfer Hook that verifies Groth16 proofs via Solana's alt_bn128 syscalls in under 200K compute units. The off-chain workspace is also Rust: issuer service, OFAC sanctions updater backed by a Sparse Merkle Tree, a Helius-webhook indexer that pins attestations to Arweave, and an axum API gateway. The constraint budget on Solana made this one a fun puzzle.


## Auto-Issue (Go + Electron)

https://github.com/yuribodo/auto-issue

Desktop tool that drives GitHub issues through AI agents (Claude Code, OpenAI Codex, Gemini). I built the Go backend: REST + SSE API, per-issue git worktree isolation so agents don't step on each other, multi-provider orchestration with self-review and human-approval loops, and PostgreSQL state.
