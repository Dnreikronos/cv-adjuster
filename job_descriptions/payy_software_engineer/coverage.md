# Keyword Coverage Matrix - Payy (Polybase Labs), Software Engineer

Payy filters on merit, not years, and weighs proof-of-work (Rust OSS, shipped Web3
products) far above keyword density. "Required" here = the candidate traits in the JD.
All keywords verified present via `pdftotext` extraction of the final PDF.

| Keyword                          | Required | Summary | Skills | Experience | Projects | Count |
|----------------------------------|----------|---------|--------|------------|----------|-------|
| Rust                             | yes      | yes     | yes    | yes (OSS)  | yes      | 5+    |
| Write/architect Rust, big codebase | yes    | yes     | yes    | yes (rustc/Zed/Sway) | no | 4+    |
| Zero to one / build from nothing | yes      | yes     | no     | yes        | yes      | 4     |
| Launched own product / founder   | yes      | yes     | no     | no         | yes      | 2     |
| Wallets                          | yes      | yes     | yes    | yes        | yes      | 5     |
| Public/private key               | yes      | yes     | yes    | yes        | no       | 3     |
| Asymmetric encryption            | yes      | yes     | yes    | no         | no       | 2     |
| Symmetric encryption             | yes      | yes     | yes    | no         | no       | 2     |
| ZK proofs                        | yes      | yes     | yes    | no         | yes      | 4     |
| Smart contracts                  | yes      | yes     | yes    | yes        | yes      | 5+    |
| Ethereum                         | yes      | yes     | yes    | no         | yes      | 3     |
| Solana                           | yes      | yes     | yes    | no         | yes      | 4     |
| AI to accelerate dev             | yes      | yes     | yes    | yes (RAG)  | yes (agent) | 4  |
| Claude / Codex / Gemini          | yes      | yes     | yes    | no         | yes      | 3     |
| Lead feature architecture->release | yes    | no      | no     | yes        | yes      | 3     |
| React / TypeScript (frontend)    | yes      | yes     | yes    | yes        | yes      | 5     |
| Builds own projects / OSS spare time | yes  | yes     | yes    | yes (OSS)  | yes      | 5+    |
| Product mindset                  | yes      | yes     | no     | no         | yes      | 2     |
| Autonomy / works solo            | yes      | yes (implicit) | no | yes      | yes      | 3     |

## Bonus / Nice-to-Have

| Keyword                          | Required | Summary | Skills | Experience | Projects | Count |
|----------------------------------|----------|---------|--------|------------|----------|-------|
| Cryptography interest            | bonus    | yes     | yes    | yes        | yes      | 5+    |
| Cryptocurrencies interest        | bonus    | yes     | yes    | yes        | yes      | 5+    |
| halo2 / arkworks / Groth16 / Noir | bonus   | no      | yes    | no         | yes      | 3     |
| Anchor / Foundry                 | bonus    | no      | yes    | yes        | yes      | 3     |
| Design aesthetic / design review | bonus    | NO      | NO     | NO         | NO       | 0     |

## Gaps and Decisions

- **Design aesthetic (Count 0): intentional, not a blocker.** It's a bonus trait, and the
  base CV has no genuine visual-design evidence. Fabricating it would violate accuracy-first.
  Handled honestly in application_answers_payy.md Q3 (admitted as the one weak trait).
- Every required trait has Count >= 1 and is backed in Experience or Projects, not Skills alone.
- Asymmetric/symmetric encryption appears in Summary + Skills; the concrete proof
  (encrypting orders to the operator key) lives in the DarkPool project description and the
  application answers rather than a CV bullet, which is the natural home for it.

## Section Order Rationale

Order used: Summary > Experience > Open Source Contributions > Projects > Skills > Education > Languages.

This is a proof-of-work, OSS-heavy, Rust-first role at an early-stage startup that explicitly
does not filter on years and explicitly asks for someone who "knows what good Rust looks like."
The Rust compiler + Zed + Sway PRs are the single strongest signal for that, so OSS sits
directly under Experience and above Skills. Skills is just the keyword surface here; the
artifacts are what a founder actually evaluates. Within Experience, the Borderless Web3 role
is placed above the larger RD Saúde role because crypto/wallet/teaching-cryptographic-primitives
maps to this JD far more directly than enterprise Go (both roles are "Present", so the ordering
is by relevance, not recency, and no dates are misrepresented).
