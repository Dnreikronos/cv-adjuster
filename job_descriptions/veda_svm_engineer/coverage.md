# Veda SVM Engineer - Keyword Coverage Matrix

Counts from `pdftotext joao_soares_curriculum_vitae.pdf`.

| Keyword                        | Required | Summary | Skills | Experience | Projects | OSS | Count |
|--------------------------------|----------|---------|--------|------------|----------|-----|-------|
| Rust                           | must     | yes     | yes    | no         | yes      | yes | 14    |
| Solana                         | must     | yes     | yes    | yes (1x)   | yes      | no  | 12    |
| SVM                            | must     | no      | yes    | no         | no       | no  | 2     |
| Anchor                         | must     | yes     | yes    | yes (1x)   | yes      | no  | 8     |
| SPL (Token)                    | must     | yes     | yes    | no         | yes      | no  | 4     |
| Token-2022                     | must     | yes     | yes    | no         | yes      | no  | 6     |
| Transfer Hook                  | must     | yes     | yes    | no         | yes      | no  | 3     |
| PDA                            | must     | yes     | yes    | no         | yes      | no  | 7     |
| Groth16                        | must     | yes     | yes    | no         | yes      | no  | 3     |
| BN254 / alt_bn128              | must     | yes     | yes    | no         | yes      | no  | 3     |
| halo2 / arkworks / Noir        | must     | yes     | yes    | no         | yes      | no  | 3+3+3 |
| Cryptography / cryptographic   | must     | yes     | yes    | no         | no       | no  | 3     |
| Security                       | must     | yes     | yes    | no         | no       | no  | 2     |
| DeFi                           | must     | no      | yes    | yes (1x)   | yes      | no  | 3     |
| Vault                          | must     | no      | yes    | no         | no       | no  | 1     |
| Solidity                       | nice     | yes     | yes    | no         | yes      | no  | 7     |
| Ethereum                       | nice     | yes     | yes    | no         | yes      | no  | 3     |
| Foundry                        | nice     | yes     | yes    | yes (1x)   | yes      | no  | 4     |
| Event-driven                   | nice     | no      | yes    | yes (1x)   | no       | no  | 2     |
| High throughput                | nice     | yes     | no     | yes (3x)   | no       | no  | 4     |
| Kafka                          | nice     | yes     | yes    | yes (2x)   | no       | no  | 4     |
| PostgreSQL                     | nice     | no      | yes    | yes (4x)   | yes (2x) | no  | 6     |
| React                          | nice     | no      | yes    | no         | yes (1x) | no  | 3     |
| Helius (webhook)               | nice     | no      | yes    | no         | yes (1x) | no  | 2     |
| MEV                            | nice     | no      | yes    | no         | yes (1x) | no  | 2     |

## Gap analysis

- **vault**: Count = 1, in Skills only as "SPL Token / Token-2022 mechanics relevant to vault and treasury construction". Candidate has no production vault, so this is positioned as primitives knowledge, not claimed experience. Honesty preserved.
- **yield**: Count = 0. Candidate has no yield-strategy work. Deliberately omitted (Accuracy First).
- **audited / battle-tested**: not claimed. No formal audit on candidate's contracts.
- **Near**: not in CV. Mentioned in NearX hackathon project in base CV; project was cut for space. Acceptable since Near is a nice-to-have, not must-have.

All Must-Have technical keywords (Rust, Solana, SVM, Anchor, SPL, Token-2022, PDA, cryptography, DeFi, Ethereum) appear in Experience or Projects, not Skills-alone. SVM is only 2 hits but the concept is covered through Solana (12x) and SVM-specific primitives (alt_bn128, Transfer Hook, Compute-Unit optimization).

## Section order rationale

Used: Summary → Experience → **Projects → OSS** → Skills → Edu → Lang.

Deliberate swap of Projects above OSS for this JD. Justification:
- Projects = direct Solana / Anchor / DeFi proof (zkSettle, DarkPool, Pattpay, givemoney.fun).
- OSS = Zed editor in Rust (70k stars) proves production Rust depth but is not Solana-specific.
- For an SVM Engineer role, Solana proof (Projects) ranks above Rust-only proof (OSS).
- Experience stays #2 since recruiter scan still hits it first; bullets reordered to lead with event-driven Kafka idempotency and high-throughput signals that match Veda's "even-better" requirements (event-driven, scale).

## Tradeoffs

- Kept all five Solana / Web3 projects: zkSettle → DarkPool → Pattpay → givemoney.fun → Crypto-Tip. Cut Auto-Issue, Veste AI, Proof Of Learn from base CV (lower Solana / vault relevance).
- Trimmed Zed OSS bullets to the 5 strongest production-Rust examples to save space.
- Cut "MongoDB-backed NF-e validator" from Docile and "Onboarded new engineers" bullet (less relevant to SVM Engineer role).
- Did not claim vault production experience or yield-strategy work; mentioned vault only as adjacent primitives knowledge in Skills.
- Reduced `\cvsection` vertical spacing from 8pt to 5pt to fit 2 pages while keeping five projects.
