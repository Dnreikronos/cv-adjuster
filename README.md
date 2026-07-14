# Wassup

I'm Joao, a senior backend engineer (6+ years in Go) who spends the rest of his time on zero-knowledge cryptography and on-chain code. The day job pays the bills; ZK circuits and smart contracts on Ethereum and Solana are the part I actually care about.

**Highlights:**
- A ZK dark pool DEX (halo2 + arkworks) and a Solana compliance layer that runs Groth16 verification inside a Token-2022 transfer hook under 200k compute units.
- 49 merged PRs across Rust open source: 30 in [Zed](https://github.com/zed-industries/zed), 18 in the [Rust compiler](https://github.com/rust-lang/rust), 1 in [Sway](https://github.com/FuelLabs/sway).
- Web3 mentor at Borderless Coding: 60+ engineers, 20+ live workshops.

---

## What I'm building right now

**[DarkPool-Exchange](https://github.com/Dnreikronos/DarkPool-Exchange)**, a ZK dark pool DEX. Orders stay private until settlement. The engine matches them in batch auctions every 5 seconds with one clearing price per round, which kills most front-running and MEV. I work on the Rust and Web3 side: halo2 and arkworks circuits, WASM and native proof generation, the proof aggregator, and the Solidity verifier integration.

**[zksettle](https://github.com/yuribodo/zksettle)**, a Solana compliance layer for stablecoin fintechs. Proves travel-rule and sanctions conformance without putting any PII on-chain. A Token-2022 Transfer Hook verifies Groth16 proofs in under 200k compute units. Off-chain side is a Rust workspace: issuer service, OFAC sanctions updater with a Sparse Merkle Tree, Helius-webhook indexer that pins attestations to Arweave, and an axum API gateway.

---

## Other Web3 projects

- **[Crypto-Tip](https://github.com/Dnreikronos/crypto-tip)** (35 stars): decentralized tipping platform. Solidity contracts on Ethereum plus a Solana program in Rust, integrated with MetaMask and Phantom.
- **[Pattpay](https://github.com/Dnreikronos/pattpay)** (26 stars, Cypherpunk Hackathon): Solana payment gateway for one-time and recurring subscriptions. Anchor programs use a delegate-authority PDA to charge subscribers automatically. Supports SPL Token and Token-2022.
- **givemoney.fun** ([backend](https://github.com/Dnreikronos/givememoney.fun-backend) · [contracts](https://github.com/Dnreikronos/givememoney.fun-crypto)): crypto donation platform for Twitch and Kick streamers. Solidity `StreamerDonations` contract on Ethereum (Foundry + OpenZeppelin) and an Anchor program on Solana for SOL and SPL Token-2022 donations.
- **[Proof Of Learn](https://github.com/Dnreikronos/proof-of-learn)** (NearX and ZKVerify Hackathon): AI-generated learning roadmaps validated by Circom ZK circuits, with on-chain NFT credentials issued via Solidity smart contracts (Foundry).

---

## Web3 community

Web3 Technical Mentor and Ambassador at **Borderless Coding** (USA). Mentored 60+ engineers on Solidity smart contracts and blockchain architecture, ran 20+ live workshops with Foundry, Hardhat, and Remix, and helped grow the technical community by 200%.

---

## Open source

**[Zed](https://github.com/zed-industries/zed)** (Rust, 70k+ stars): 56 PRs submitted, 30 merged across 15+ subsystems, around 6,800 lines. A few I'm proud of:

- [#51035](https://github.com/zed-industries/zed/pull/51035): found and fixed a macOS deadlock in the GPUI rendering framework. Re-entrant key status changes were freezing the UI.
- [#50705](https://github.com/zed-industries/zed/pull/50705): reworked picker selection logic across 11 files so non-selectable entries can no longer confirm unintended actions in the command palette.
- [#51623](https://github.com/zed-industries/zed/pull/51623): SVG renderer was failing to render text when system fonts were unavailable.
- [#53712](https://github.com/zed-industries/zed/pull/53712): semantic tokens weren't appearing when opening a buffer from a multibuffer.

Plus 5 merged PRs on the OCaml extension (Dune support, MLX files, LSP argument forwarding, project root detection). [All my Zed PRs](https://github.com/zed-industries/zed/pulls?q=author%3ADnreikronos).

**[Rust compiler](https://github.com/rust-lang/rust)** (Rust, 114k+ stars): 29 PRs submitted, 18 merged across diagnostics, type checking, traits, rustdoc, pin projection, formatting diagnostics, and bootstrap.

- [#158637](https://github.com/rust-lang/rust/pull/158637): fixed HIR type lowering by avoiding self type lookup for inherent aliases.
- [#158222](https://github.com/rust-lang/rust/pull/158222): fixed foreign-format diagnostic hints around `println!` newlines.
- [#158081](https://github.com/rust-lang/rust/pull/158081): recovered deferred closure calls after trait-system errors.
- [#157835](https://github.com/rust-lang/rust/pull/157835): expanded free alias types in the auto-trait orphan check.
- [#157223](https://github.com/rust-lang/rust/pull/157223): fixed a rustdoc ICE on delegated async functions.
- [#156861](https://github.com/rust-lang/rust/pull/156861): suppressed garbled strict-provenance lint suggestions inside macros.

Current open rustc work covers eager invocation parent handling, invalid direct const-arg owner rejection, rustdoc auto-trait normalization, anonymous const recovery, binder diagnostics, next-solver region constraints, proc-macro spans, and const-arg tuple-call lowering.

```bash
pipx install applika-cli      # or: uv tool install applika-cli
applika login                 # GitHub OAuth, session saved to ~/.config/applika/session.json
applika whoami                # confirm the session
```

`login` is interactive (opens a browser) and auto-refreshes, so it is needed only once per device. In a Claude Code session, run it yourself with `! applika login`.

### AI skill

The `applika-cli` skill is installed under `~/.claude/skills/applika-cli/`. It triggers whenever Applika is mentioned and provides the full command reference. Reinstall with:

```bash
applika skill --dir "C:\Users\<user>\.claude\skills"
```

> Note: on Windows the CLI throws a harmless `UnicodeEncodeError` when printing its success arrow (`→`) under the cp1252 console. The copy completes before the crash; verify the directory exists rather than trusting the exit code.

### Recording an application

Run after the archive folder is populated, using metadata extracted from the JD:

```bash
applika applications new \
  --company "<company>" \
  --role "<role title>" \
  --platform "<LinkedIn | Email | company site | ...>" \
  --mode active \
  --date <YYYY-MM-DD> \
  --job-url "<JD link if known>" \
  --work-mode <remote | hybrid | on_site> \
  --country "<country if stated>" \
  --experience-level <intern..principal>
```

Rules:

- Required: `--company`, `--role`, `--platform`, `--mode`, `--date`.
- `--mode active` when you applied; `--mode passive` when a recruiter reached out first.
- Salary rule: if any salary flag (`--expected-salary`, `--salary-min`, `--salary-max`) is passed, both `--currency` and `--salary-period` become mandatory.
- Omit optional flags whose value is unknown rather than guessing.
- This writes to your remote Applika account, an outward-facing action: confirm before running.
- If `applika whoami` fails or the CLI is missing, skip tracking and run the one-time setup, rather than failing the CV workflow.

### Other Applika commands

```bash
applika applications list
applika applications edit [ID]
applika applications steps list [ID]
applika applications steps add [ID] --step <step> --date <YYYY-MM-DD>
applika applications finalize [ID] --step <step> --feedback <text> --date <YYYY-MM-DD>
```

## Output rules (non-negotiable)

- Final CV PDF is always `joao_soares_curriculum_vitae.pdf`.
- Cover letters are per-company: `cover_letter_<company>.pdf` / `.tex`.
- Every Must-Have keyword must appear in the CV and pass `pdftotext` extraction.
- Zero em dashes anywhere (CV, cover letter, outreach).
- No fabricated experience, metrics, or certifications.
