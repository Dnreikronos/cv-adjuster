# Keyword Coverage Matrix - Uniswap Labs Backend Engineer

Counts verified via `pdftotext -enc UTF-8 joao_soares_curriculum_vitae.pdf` (Xpdf 4.00).

| Keyword                  | Required | Summary | Skills | Experience | Projects/OSS | Count |
|--------------------------|----------|---------|--------|------------|--------------|-------|
| Go / Golang              | yes      | yes     | yes    | yes (many) | yes          | 22    |
| Rust                     | yes      | yes     | yes    | no         | yes (OSS+proj)| 10   |
| TypeScript               | yes      | yes     | yes    | yes        | no           | 4     |
| AWS                      | yes      | yes     | yes    | no         | no           | 2     | <-- Summary+Skills only (see note)
| Infrastructure           | yes      | yes     | yes    | no         | yes          | 4     |
| Distributed systems      | yes      | yes     | yes    | yes        | no           | 4     |
| High availability        | yes      | yes     | yes    | yes        | no           | 2     |
| Large-scale production   | yes      | yes     | no     | yes (140M+)| no           | 2     |
| 0 to 1 / from the ground up | yes   | yes     | no     | yes        | yes          | 3     |
| Debugging                | yes      | no      | no     | yes        | yes (OSS)    | 3     |
| Algorithms               | yes      | no      | no     | no         | yes (DEX)    | 1     |
| Scalable / reliable systems | yes   | yes     | yes    | yes        | no           | 4     |
| Code review / well tested| yes      | no      | no     | yes (98% cov)| no         | 1     |
| Technical leadership/guidance | yes | no      | no     | yes        | no           | 2     |
| Kubernetes               | nice     | yes     | yes    | yes        | no           | 3     |
| Authentication (OAuth/JWT)| nice    | no      | yes    | no         | yes          | 2     |
| Developer tooling        | nice     | no      | no     | no         | yes (Zed/Auto-Issue)| 2 |
| Blockchain / DeFi        | nice     | yes     | yes    | yes        | yes          | 6+    |
| DEX                      | nice     | yes     | yes    | no         | yes          | 6     |
| Solana / Ethereum        | nice     | yes     | yes    | yes        | yes          | many  |
| CS degree                | nice     | n/a     | n/a    | n/a        | Education    | yes   |
| Pulumi / IaC             | nice     | no      | no     | no         | no           | 0     | <-- no genuine experience, omitted

## Notes

- **All Must-Have keywords have Count >= 1.** No blockers.
- **AWS (Count 2, Summary + Skills only):** This is the one Must-Have not backed by an
  Experience or Projects bullet. The candidate's production cloud operations are on
  Oracle Cloud (OCI) + Kubernetes at RD Saude; AWS (EC2, S3, RDS, Lambda) is a genuine
  skill but not the platform behind the 140M+ system. Not fabricated into a role bullet.
  The transferable signal is large-scale cloud-native production ops; AWS depth is the
  weakest point against this JD's "deep understanding of AWS" ask.
- **Pulumi / IaC (Count 0):** Nice-to-have. No genuine Pulumi/Terraform experience.
  Deliberately omitted rather than fabricated. ArgoCD + CI/CD is the closest adjacent
  experience and is present in Skills/Experience.
- **Algorithms (Count 1):** Surfaced via the DarkPool DEX uniform-price matching
  algorithm (genuine), not keyword-stuffed.
- Section order = proof-of-work (Summary -> Experience -> OSS -> Projects -> Skills):
  Senior IC platform role, substantial Rust OSS (Zed/rustc/Sway), and a directly
  relevant ZK dark-pool DEX project. Artifacts beat a keyword surface for this JD.
