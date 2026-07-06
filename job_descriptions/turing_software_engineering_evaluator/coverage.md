# Keyword Coverage Matrix - Turing Software Engineering Evaluator

Generated 2026-06-08 against `cv_output.tex`. "OSS/Proj" covers Open Source Contributions + Projects sections.

## Required Skills (Must-Have)

| Keyword | Required | Summary | Skills | Experience | OSS/Proj | Count |
|------------------------------------|----------|---------|--------|------------|----------|-------|
| 3+ years SWE experience            | yes      | yes (6+)| -      | yes        | -        | 2     |
| Full-stack applications            | yes      | yes     | yes    | yes (title)| yes      | 4     |
| Scalable, production-grade software| yes      | yes     | -      | yes (140M+)| -        | 2     |
| Software architecture              | yes      | yes     | yes    | yes        | -        | 3     |
| Software design / API design       | yes      | -       | yes    | yes        | yes      | 3     |
| Development                        | yes      | yes     | yes    | yes        | yes      | many  |
| Debugging                          | yes      | yes     | yes    | yes (1x)   | yes (3x) | 6     |
| Code quality / review assessment   | yes      | yes     | yes    | yes (3x)   | yes      | 6     |
| Oral & written communication       | yes      | -       | -      | yes (2x)   | -        | 2     |

## Role Languages (work is performed across these)

| Keyword | Required | Summary | Skills | Experience | OSS/Proj | Count |
|------------------------------------|----------|---------|--------|------------|----------|-------|
| Go                                 | yes      | yes     | yes    | yes (both) | yes      | 6+    |
| Rust                               | yes      | yes     | yes    | -          | yes (4x) | 6+    |
| Java                               | yes      | yes     | yes    | yes (2x)   | -        | 4     |
| JavaScript / ReactJS               | yes      | yes     | yes    | yes (stack)| yes (2x) | 5     |
| Python                             | yes      | yes     | yes    | yes (RPA)  | -        | 3     |
| C/C++                              | yes      | NO      | NO     | NO         | NO       | 0  <-- GAP |

## Role Activities (LLM code-evaluation)

| Keyword | Required | Summary | Skills | Experience | OSS/Proj | Count |
|------------------------------------|----------|---------|--------|------------|----------|-------|
| Large language models (LLMs)       | yes      | yes     | yes    | yes (RAG)  | yes      | 4     |
| Evaluate/refine AI-generated code  | yes      | yes     | yes    | -          | yes (Auto-Issue) | 3 |
| Agents that verify code quality    | yes      | yes     | yes    | -          | yes (Auto-Issue) | 3 |
| Design verification mechanisms     | yes      | yes     | -      | -          | yes (Auto-Issue) | 2 |
| Cross-functional teams             | nice     | -       | -      | yes (Docile, PB) | -  | 2     |
| Industry performance benchmarks    | nice     | -       | -      | partial (perf metrics) | - | 0* |

## Blockers & Notes

- **C/C++ (Count = 0): genuine gap, NOT a fixable keyword omission.** Candidate has no
  professional or serious C/C++ experience in `cv_base.tex`. Accuracy First (CLAUDE.md)
  overrides keyword coverage: fabricating C/C++ is forbidden. Left absent by design.
  5 of the 6 role languages (Go, Rust, Java, JS/ReactJS, Python) are covered; Go and Rust
  are top strengths with deep OSS proof. Flagged to candidate.
- **"Industry performance benchmarks" (0*):** no truthful direct hook. Adjacent performance
  work exists (40% latency cut, 50% throughput, 85% query reduction) but the exact phrase
  is not claimed to avoid keyword stuffing. Soft "nice-to-have" from the Typical Day list,
  not a Required Skill.
- **LOCATION BLOCKER (outside CV control):** JD requires residency in US, Canada, or WEU.
  Candidate is in Brazil (UTC-3). This is an eligibility filter, not a keyword gap. PST/EST
  overlap is truthful and stated, but does not satisfy the residency requirement.

## Section Order Rationale

Proof-of-work order used (Summary -> Experience -> Open Source -> Projects -> Skills ->
Education -> Languages). The role evaluates demonstrated code-quality, debugging, and
multi-language assessment ability. The candidate's strongest, most JD-relevant evidence is
the OSS work (rustc diagnostics, Zed bug fixes, Sway compiler internals = literal code
review / error-pattern / debugging artifacts) and the Auto-Issue project (AI agent with a
self-review + human-approval verification loop). These are promoted above Skills, which
serves as the keyword surface lower down.
