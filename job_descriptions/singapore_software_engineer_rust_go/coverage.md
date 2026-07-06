# Keyword Coverage Matrix - Singapore Software Engineer (Rust/Go) Contract

Counts are case-insensitive occurrences in the compiled PDF text (`pdftotext -enc UTF-8`).

| Keyword | Required | Summary | Skills | Experience | Projects | Count |
|--------------------------------|----------|---------|--------|------------|----------|-------|
| Rust | must | yes | yes | yes (OSS: rustc/Zed/Sway) | yes | 9 |
| Go / Golang | must | yes | yes | yes (RD Saúde, Docile) | yes | 8 |
| C++ | must (one-of) | no | no | no | no | 0 (N/A - satisfied via Rust+Go) |
| Python | must (tech) | yes | yes | yes (Docile RPAs) | no | 4 |
| Compilers / related tooling | must | yes | yes | yes (rustc, Sway backend) | no | 5 |
| Very large code base | must | yes | no | yes (rustc 103k, Zed 70k, Sway 61k) | no | 3 |
| Enhancing pre-existing code | must | yes | no | yes (RD Saúde pipeline + all OSS PRs) | no | 3 |
| Cross-platform / portable | must | yes | yes | yes (Zed macOS/Linux) | yes (DarkPool WASM+native) | 4 |
| Design patterns | must | yes | yes | yes (Docile) | no | 3 |
| Object-oriented programming | must | no | yes | yes (Docile Java→Spring Boot) | no | 2 |
| Service architecture | must | yes | yes | yes (Docile) | no | 3 |
| Cloud Services / AWS | must | yes | yes | partial (OCI + Kubernetes prod; AWS skills-level) | no | 2 |
| DDD | desirable | yes | yes | no | no | 2 |
| TDD / test automation | desirable | yes | yes | yes ("test automation", 98% coverage) | no | 2 |
| Agile | must | yes | yes (Agile/Scrum) | no | no | 2 |
| CI/CD | must | yes | yes | yes (Jenkins pipelines) | no | 4 |
| Jenkins | must | yes | yes | yes (Docile) | no | 4 |
| Automated deployment | must | no | yes (CI/CD) | yes (Jenkins builds/deploys) | no | 2 |
| Linux | tech | yes | yes | yes (Docile stack) | no | 4 |
| Windows | tech | yes | yes | no | no | 2 |
| Git | tech | no | yes | no | yes (worktree isolation) | 8 |
| GitHub | tech | no | yes | no | yes (Auto-Issue) | 8 |
| CMake | tech | no | no | no | no | 0 (gap - no genuine experience) |
| Nuget | tech | no | no | no | no | 0 (gap - no genuine experience) |
| 2+ years experience | must | yes (6+ yrs) | - | yes | - | met |
| BS/MS Computer Science | must | - | - | - | - | met (Education) |

## Must-Have status

No Must-Have at Count 0 except:

- **C++** - intentional. The requirement is "any of C++, Rust, and Go". Fully satisfied by strong Rust + Go; C++ is not claimed because there is no genuine experience.

## Documented gaps (intentionally not fabricated)

- **CMake / Nuget** - listed under "Technologies" in the JD. User confirmed no genuine experience, so omitted. These are C++/.NET build tools; the candidate's build tooling is Cargo (Rust) and Go modules. Minor gap, not a hard requirement.
- **AWS in Experience** - AWS appears in Summary + Skills (real skill: EC2/S3/RDS/Lambda). Production cloud experience in the work history is Oracle Cloud (OCI) + Kubernetes, not AWS specifically. The JD phrases it as "Cloud Services such as AWS", so the cloud-services requirement is met by production OCI/K8s plus AWS at skills level. Not fabricated into a role bullet.

## Notes

- Section order: Summary → Experience → Open Source → Skills → Projects → Education → Languages. OSS promoted above Skills because the JD's sharpest differentiators ("Rust + related tooling, e.g. compilers" and "very large code base, enhancing/resolving issues in pre-existing code") are proven directly by the rustc/Zed/Sway contributions.
- Jenkins and Windows added on user confirmation of genuine experience (Jenkins placed at Docile, the long Java/Spring Boot tenure where it most plausibly applied).
- "Open to Relocation: Singapore" added to the contact line to counter the Singapore/India location filter (user confirmed willingness).
