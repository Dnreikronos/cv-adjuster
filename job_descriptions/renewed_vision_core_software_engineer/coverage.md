# Keyword Coverage Matrix - Renewed Vision Core Software Engineer

Verified against `pdftotext` extraction of `joao_soares_curriculum_vitae.pdf` (2 pages).

## Must-Have

| Keyword | Required | Summary | Skills | Experience | OSS/Projects | Count | Notes |
|---|---|---|---|---|---|---|---|
| Rust | yes | yes | yes | no (Go day job) | yes (Zed, rustc, Sway, DarkPool, zkSettle) | 10 | Very strong via OSS + projects |
| modern C++ | yes | no | no | no | no | 0 | **HARD GAP. Candidate has no C++.** JD reads "Rust AND modern C++". Not fabricated. See Honest Gaps. |
| Cross-platform libraries | yes | yes | yes | no | yes (GPUI macOS/Linux/X11, DarkPool WASM+native) | 5 | Strong: GPUI + single Rust codebase to WASM and native CLI |
| Memory safety | yes | yes | yes | yes (mutex, race fix) | yes (Sway ref-mut checks, rustc borrow model) | 3 | "memory-safe" x3 + ownership/borrow work |
| Concurrency | yes | yes | yes | yes (race fix, goroutines, Kafka) | yes (GPUI deadlock) | 6 | Strong |
| High-performance multi-threaded libraries | yes | implied | yes | yes (latency -40%) | yes (GPUI deadlock = multi-threaded rendering lib) | 1+ | "multi-threaded" explicit on GPUI bullet |
| Low-level rendering | yes | yes | yes | no | yes (GPUI, SVG renderer, terminal layout) | 9 | "rendering" x9; SVG/terminal/GPUI |
| async/await | yes | yes | yes | no | yes (rustc async, axum gateway) | 2 | Explicit |
| Message-driven design | yes | yes | yes | yes (Kafka) | yes (Auto-Issue SSE) | 3 | |
| Non-blocking I/O | yes | yes | yes | yes (Kafka consumers) | yes (Auto-Issue) | 2 | |
| Decoupled systems | yes | no | no | no | yes (Auto-Issue decoupled design) | 1 | |
| Refactoring judgment (when to refactor / defer) | yes | no | no | yes (monolith->microservices, goroutine refactor) | yes (Zed picker rework) | 2+ | |
| Attention to detail / timely updates | yes | no | no | yes (98% test coverage, regressions) | yes (rendering correctness fixes) | yes | |
| Willingness to learn / discovery | yes | "picking the language best suited" | no | yes (first AI/RAG feature) | yes | yes | Polyglot + new-domain RAG build |

## Nice-to-Have

| Keyword | Required | Location | Count | Notes |
|---|---|---|---|---|
| C# | nice | - | 0 | GAP. Not in background. Not added (truthfulness). |
| Swift | nice | - | 0 | GAP. Not in background. Not added (truthfulness). |
| Another programming language | nice | Skills (Go, TS, Java, JS, Solidity), Summary | many | Polyglot is genuine; covers the spirit (just not C#/Swift specifically) |
| Exceptional written/verbal communication | nice | Experience (mentoring, 20+ workshops), Languages (English Professional) | yes | Borderless mentor + 5-dev mentoring |
| Ownership / loosely defined specs / drive results | nice | Experience (owned DB strategy, internal platform), Projects | yes | Strong ownership bullets |
| Actor frameworks | nice (ideal) | - | 0 | GAP. Go uses CSP/channels (message-passing), not actor frameworks. Adjacent surfaced as "Message-Passing Concurrency"; actor not claimed. |
| Video and audio frameworks | nice (ideal) | - | 0 | GAP. No video/audio framework experience. Low-level rendering covered; video/audio not claimed. |

## Blockers

- Per CLAUDE.md every Must-Have with Count = 0 is a blocker. **modern C++ = 0 is a genuine, unfixable gap** (no C++ in background). It is intentionally NOT fabricated. Flagged to the candidate as the headline caveat. This is a stretch application on the C++ requirement.
- Every other Must-Have the candidate genuinely possesses appears in Experience or OSS/Projects (not Skills alone).

## Honest Gaps Flagged to Candidate

1. **modern C++ (Must-Have): none.** The JD requires "Rust AND modern C++". The candidate has strong Rust (OSS + projects) but zero C++. Not added. This is the primary risk of applying.
2. **C# / Swift (nice-to-have): none.** Deliberately omitted rather than faked. Polyglot breadth (Go, Rust, TS, Java, Solidity) covers the underlying "language best suited for the job" trait.
3. **Video/audio frameworks (ideal): none.** Low-level rendering is covered via GPUI/SVG/terminal work; video/audio specifically is not claimed.
4. **Actor frameworks (ideal): not claimed.** Go concurrency is CSP/channels (message-passing), surfaced honestly as such; "actor framework" experience is not asserted.
