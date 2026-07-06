# Keyword Coverage Matrix: Photoroom, Senior Rust Software Engineer

Counts from `pdftotext` extraction of the generated CV (`joao_soares_curriculum_vitae.pdf`, 3 pages).

| Keyword                          | Required | Summary | Skills | Experience | Projects/OSS | Count | Status |
|----------------------------------|----------|---------|--------|------------|--------------|-------|--------|
| Rust                             | yes      | yes     | yes    | yes (OSS)  | yes          | 27    | strong |
| WebAssembly                      | yes      | yes     | yes    | no         | yes          | 6     | strong |
| Wasm                             | yes      | yes     | yes    | no         | yes          | 3     | ok     |
| Cross-platform client-side code  | yes      | yes     | yes    | no         | yes (DarkPool)| 6    | strong |
| Higher-level lang (TypeScript)   | yes      | no      | yes    | yes        | yes          | 3     | ok     |
| Higher-level lang (JavaScript)   | yes      | no      | yes    | no         | yes          | 1     | ok     |
| Ownership / owns end to end      | yes      | yes     | no     | yes (built/mentored) | no  | 1+demo | ok |
| Spec -> implementation -> integration | yes | yes    | no     | no         | no           | 1     | ok     |
| Fluent English                   | yes      | no      | no     | no         | no (Languages section) | 1 | ok |
| Concurrency                      | adj      | no      | yes    | yes        | no           | 4     | strong |
| GPU rendering (wgpu/Metal adj.)  | nice     | yes     | yes    | no         | yes (Zed GPUI)| 7    | strong |
| Collaboration platform (Figma-like) | role  | yes (Zed collab) | no | no    | no           | 1     | ok     |
| Solana (Rust)                    | adj      | yes     | yes    | yes        | yes          | 8     | strong |
| Go (Golang)                      | base     | no      | yes    | yes        | yes          | 3     | ok     |

## Honest Gaps: NOT claimed (Accuracy-First)

The base CV shows **no commercial/professional employment in Rust** and **no native mobile work**. These were deliberately **not** fabricated.

| JD Requirement / Nice-to-have    | In CV? | Why / nearest genuine adjacent experience |
|----------------------------------|--------|-------------------------------------------|
| Commercial (paid) Rust employment | no    | Paid roles (Platform Builders, Docile) are Go/Java. Rust is OSS (Zed, rustc, Sway) + shipped personal/hackathon projects (DarkPool, zkSettle, Solana programs). Framed honestly, not as a Rust job. |
| wgpu                             | no     | Worked in Zed's GPUI GPU renderer (Metal on macOS, Vulkan/Blade on Linux), not wgpu directly. Surfaced as "GPU-Accelerated Rendering (GPUI)", not claimed as wgpu. |
| Metal / OpenGL / WebGPU          | no     | Same: GPU rendering adjacency via GPUI bug fixes, but did not author Metal/OpenGL/WebGPU code. Not listed as skills. |
| iOS / Android native dev         | no     | No Swift/Kotlin/native mobile. Cross-platform experience is Rust-core (WASM + native CLI/desktop), which maps to the shared-library role but is not native app dev. |
| Elixir / Erlang                  | no     | None. Not claimed. |
| C / C++                          | no     | None in base CV. "Appreciated" not "required"; not added. |
| Live collaboration engineering   | partial| Contributes to Zed, which is a real-time collaborative editor, but did not build the collab/CRDT layer specifically. Framed as "collaborative code editor" contributor only. |
| Fast-growing startup             | weak   | Paid roles are large enterprises (RD Saude ~R$12B, Docile ~R$1B). Borderless Coding is startup-scale. Not inflated. |

### Reframing applied (truthful adjacents)
- "Proven Rust experience" -> rustc (5 merged PRs incl. trait-solver + closure-capture internals) + Zed (30 merged PRs) + Sway, plus DarkPool/zkSettle/Solana shipped projects.
- "WebAssembly" -> DarkPool client-side proving (Rust -> Wasm + native CLI) and zkSettle (Noir + WASM in browser).
- "Cross-platform client-side code with simple interfaces over complex tasks" -> DarkPool client-side proof generation (one call hides ZK proving), zkSettle browser proving.
- "wgpu / graphics" -> Zed GPUI rendering fixes (deadlock, SVG renderer, terminal layout, font fallback) on macOS + Linux/X11.
- "Higher-level language" -> TypeScript/JavaScript across React/Angular/Next projects.

## Location / Visa Risk (read before applying)

**This is the main blocker.** The role hires only residents of FR/DE/IE/IT/PT/ES/UK and sponsors visas **only for France-based positions**. The candidate is based in **Brazil (UTC-3)**. Per the user's instruction, the CV stays truthful (Brazil, remote, EU/US overlap); location was not faked. Unless the candidate holds EU/UK right-to-work or is targeting France relocation, ATS/recruiter location filtering will likely screen this out regardless of CV strength.

## Assessment

**Strong match on the Rust-ability, WebAssembly, and graphics-adjacent dimensions** through high-quality open-source work (rustc, Zed/GPUI) and shipped Rust+WASM projects (DarkPool, zkSettle). The cross-platform-core angle (Rust compiled to WASM + native) maps well to the shared-library role. **Two honest weaknesses:** (1) no commercial Rust employment, day-job is Go, which the application answer addresses head-on; (2) the hard location/visa gate. Recommend applying only if the location constraint can be cleared. The Rust foundation itself is genuinely there and not papered over.
