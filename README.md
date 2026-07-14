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

## Generation workflow

Driven by Claude Code per `CLAUDE.md`. High level:

1. Provide the job description and any extra target skills.
2. The base CV (`cv_base.tex`) is read as the content source of truth.
3. Requirements and keywords are analyzed (Must-Have vs Nice-to-Have, location/visa, seniority).
4. A tailored `cv_output.tex` is generated, sections ordered by JD signal.
5. A keyword coverage matrix is built; Must-Have gaps are fixed.
6. Humanizer pass runs (zero em dashes, no AI-style filler).
7. Compile and validate:

   ```bash
   tectonic cv_output.tex && mv cv_output.pdf joao_soares_curriculum_vitae.pdf
   pdftotext joao_soares_curriculum_vitae.pdf - > /tmp/cv_extracted.txt
   ```

8. Archive under `job_descriptions/<company>_<role>/`.
9. Record the application in Applika (see next section).

The hard rules (accuracy, ATS formatting, truthfulness) are non-negotiable and documented in `CLAUDE.md`.

## Applika tracking integration

[Applika](https://github.com/ProgramadoresSemPatria/applika) is a job-application tracker. Every generated application is also logged there via its CLI.

**Scope:** Applika stores application *metadata only* (company, role, platform, date, URLs, salary). It does **not** store or attach the CV/PDF. The tailored PDF stays in the local archive; Applika holds the tracking entry.

### One-time setup (per device)

Already installed in this environment via `pipx` (binary at `~/.local/bin/applika.exe`, on PATH). To reproduce on a new machine:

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
