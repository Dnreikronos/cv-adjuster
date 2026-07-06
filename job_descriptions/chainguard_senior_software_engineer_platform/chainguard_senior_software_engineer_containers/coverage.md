# Keyword Coverage Matrix — Chainguard Senior Software Engineer (Containers)

Section order: Summary → Experience → Open Source → Projects → Skills → Education → Languages
(proof-of-work order: OSS promoted above Skills because the "compilers, Makefiles, toolchains"
required qualification is proven ONLY by open-source compiler work — rustc + Sway. OSS is the
evidence for a hard requirement here, not decoration.)

| Keyword                  | Required | Summary | Skills | Experience | OSS / Projects | Count | Notes |
|--------------------------|----------|---------|--------|------------|----------------|-------|-------|
| Go / Golang              | yes      | yes     | yes    | yes        | yes (Auto-Issue) | 11  | 6+ yrs, primary language |
| Docker                   | yes      | yes     | yes    | yes        | no             | 6     | production |
| Kubernetes               | yes      | yes     | yes    | yes        | no             | 7     | production + ArgoCD |
| containers               | yes      | yes     | yes    | yes        | no             | 6     | |
| container registries     | yes      | no      | yes    | no         | no             | 1     | Skills only; no prod registry bullet in base CV |
| compilers                | yes      | yes     | yes    | no         | yes (rustc, Sway) | 13 | proven via OSS, the honest source |
| Makefiles                | yes      | no      | yes    | no         | no             | 1     | Skills only; weakest must-have, see note |
| toolchains               | yes      | yes     | yes    | no         | yes (rustc bootstrap) | 4 | rustc build-system PR #157335 |
| data structures          | yes      | yes     | yes    | no         | implied (compiler work) | 2 | |
| algorithms               | yes      | yes     | yes    | no         | implied        | 2     | |
| 5+ years software dev    | yes      | yes     | n/a    | yes        | yes            | n/a   | 6+ yrs, satisfied |
| Terraform / IaC          | yes      | no      | partial| yes (K8s/ArgoCD as IaC) | no | 0 (Terraform) | **GAP — see below** |
| OSS contributor          | nice     | yes     | n/a    | no         | yes (very strong) | many | exceeds the nice-to-have |

## GAPS / honest notes

- **Terraform = Count 0.** This is a REQUIRED qualification and the candidate has no Terraform
  experience. Per project rules, the word "Terraform" is never written. User chose to position the
  existing ArgoCD + Kubernetes-manifest + GitOps work as the closest honest IaC adjacency (Experience
  bullet: "Defined Kubernetes manifests and ArgoCD declarative deployment configuration as
  version-controlled infrastructure"). The Skills group "Infrastructure as Code" lists what is real
  (K8s manifests, ArgoCD declarative config, CI/CD) and does NOT list Terraform. An ATS keyword-matching
  on the literal string "Terraform" will not match. This is a known, accepted risk, not an oversight.

- **Makefiles = Count 1 (Skills only).** Listed truthfully under Compilers & Toolchains. No production
  Makefile-authoring bullet exists in the base CV. Real exposure comes through compiler/build-system
  contribution. Not fabricated into Experience.

- **container registries = Count 1 (Skills only).** No base-CV bullet describes operating a registry.
  Left in Skills, not forced into Experience.

## Work authorization

JD states "Chainguard cannot provide employment sponsorship." Candidate is Brazil-based (UTC-3).
User elected to proceed without flagging authorization in the document. Header keeps "Brazil (UTC-3)
| Remote | US Time Zone Overlap". This may be filtered by the no-sponsorship requirement; accepted by user.

## Validation

- `pdftotext joao_soares_curriculum_vitae.pdf` → per-keyword grep. All must-haves Count >= 1 EXCEPT
  Terraform (0, documented gap above).
- Contact (email / github / linkedin) extracts cleanly.
- 3 pages. Reading order: Name → Contact → Summary → Experience → OSS → Projects → Skills → Education → Languages.
- Zero em dashes. Scaffolding grep clean (only hit = literal rustc term "placeholder self type").
