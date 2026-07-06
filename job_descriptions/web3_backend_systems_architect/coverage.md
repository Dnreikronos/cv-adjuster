# Keyword Coverage Matrix — Backend Systems Architect (Web3)

Counts verified from `pdftotext -enc UTF-8` extraction of the final PDF (Xpdf 4.00).

| Keyword | Required | Summary | Skills | Experience | Projects | Count | Status |
|---------|----------|---------|--------|------------|----------|-------|--------|
| Golang / Go | yes | yes | yes | yes (Platform Builders, Docile, many) | yes (givemoney, Crypto-Tip) | 11 | strong |
| Kafka | yes | yes | yes | yes (Kafka consumer hardening) | no | 4 | strong |
| MongoDB | yes | yes | yes | yes (Docile NF-e validation, indexing) | no | 4 | strong |
| Microservices | yes | yes | yes | yes (60+ services, Spring Boot migration) | no | 7 | strong |
| Concurrency / Goroutines / Channels | yes | yes | yes | yes (race fix, goroutine pools, throughput) | no | 9 | strong |
| Distributed Systems | yes | yes | yes | yes (architecture) | yes (DEX, settlement) | 4 | strong |
| Real-Time Event Streaming | yes | yes | yes | yes (Kafka real-time pipeline) | yes (givemoney WebSocket) | 4 | strong |
| Service Reliability / Monitoring | yes | implied | yes (Datadog, Prometheus, Grafana) | yes (Datadog instrumentation, 98% test cov) | no | 5 | strong |
| Database Design / Indexing / Caching | yes | yes | yes | yes (Oracle->PG indexes, Mongo indexing) | no | 6 | strong |
| Web3 / digital assets | yes | yes | yes | yes (Borderless mentor, Ethereum/Solana) | yes (DEX, zkSettle, Pattpay, Crypto-Tip) | 7 | strong |
| REST API | yes | yes | yes | yes (both roles' stacks) | yes | 4 | strong |
| Node.js | yes | yes | yes | partial (NestJS in Docile stack; Express.js in Skills) | partial (Fastify in Pattpay) | 2 literal | OK, see note 1 |
| GraphQL | yes | yes (light) | yes | NO | NO | 2 | GAP, see note 2 |
| Redis | yes | yes (light) | yes (Databases + Pub/Sub) | NO | NO | 3 | GAP, see note 2 |

## Notes

**Note 1 — Node.js.** Literal token "Node.js" appears in Summary and Skills (count 2). Production evidence is genuine but framework-named, not literal: NestJS (Docile tech stack) and Express.js (Skills) are Node.js frameworks; Pattpay's backend uses Fastify (Node.js). This is truthful Node.js exposure but not the "elite event-loop-optimization" depth the JD asks for. Not inflated beyond what the base CV supports.

**Note 2 — GraphQL and Redis are the two honest gaps.** Both are declared skills in `cv_base.tex` (the source of truth) but have NO supporting experience bullet or project. Per the Accuracy-First rule, I did NOT fabricate an experience bullet for either. They appear in Summary (light) and Skills only. If asked in an interview, the candidate should frame these as working/skills-level familiarity, not production mastery.

## Must-Have blocker check
- Every Must-Have keyword has Count >= 1. No Count = 0 blockers.
- Two Must-Haves (GraphQL, Redis) appear in Skills/Summary only, not Experience/Projects. These are genuine background limits, not formatting gaps. Surfaced to the user; not papered over.

## Section order chosen
Summary -> Professional Experience -> Skills -> Projects -> Open Source -> Education -> Languages.

Rationale: the JD is a heavy required-tech checklist (ATS-driven), so Skills stays high (position 3) for keyword density near the top. But the role is Web3 and explicitly values "ability to ship" and "potential over pedigree," so the directly-relevant Web3 **Projects** (DEX, Solana stablecoin compliance, Solana payment gateway) are promoted above Open Source. The OSS work (Zed, rustc, Sway) is Rust tooling/compiler depth: strong credibility signal for "clean concurrent code" and "structural integrity," but less domain-relevant than the Web3 projects, so it sits just below.

## Notable tailoring decisions
- Dropped from base CV for focus/length: the RAG/AI feature bullet, Python RPA bullet, engineer-onboarding bullet (Docile), and the Auto-Issue / Veste AI / Proof of Learn projects (AI tools, not Web3 backend infra).
- Reordered Platform Builders bullets to lead with Kafka + concurrency + goroutines (top JD priorities).
- Reordered Docile bullets to lead with the MongoDB indexing/aggregation work (sole strong MongoDB evidence).
- Header descriptor line changed to "Backend Systems Engineer | Distributed Systems & Concurrency | Golang & Web3" to mirror JD language. Role headers themselves unchanged (titles remain truthful).
- Toolchain fix: switched font stack to fontspec + Latin Modern (Ligatures=NoCommon) because tectonic runs XeTeX, where the `\pdfgentounicode` ATS-extraction safeguard no-ops and fi/ff/fl ligatures were leaking into extracted text. Now extraction is ligature-clean.
