# Tenki / Luxor - Application Answers

Source posting: https://jobs.ashbyhq.com/luxor/b2b27de6-07ce-4832-abaf-e00d83b2dc93?src=LinkedIn

---

## 1. After reading about Tenki and the role, what do you find most interesting?

What stands out is the framing of compute as a tradable commodity instead of a fixed product. Most cloud companies sell capacity per-account; Tenki is trying to make the underlying unit liquid by pairing producers with consumers, then layering financial instruments on top. That's a market-structure problem dressed up as an infrastructure problem, which is what makes it actually hard.

Picking GitHub Actions as the first consumer surface also says a lot. CI is one of the few places developers will tolerate workload portability because the cost-to-pain ratio is obvious and the job is stateless enough to migrate cleanly. It's the right wedge.

The role's mix is rare too: a gRPC fabric, an Ory-based identity layer, immutable infra, and DDoS thinking, all owned by one team. Most companies split those across three orgs and you only ever see your slice.

---

## 2. In 100 words or less, what exceptional work have you done?

Single best chunk of work: at Platform Builders I own concurrency on the invoicing pipeline that processes 140M+ monthly transactions for RD Saúde. I tracked down a race condition that was breaking fiscal compliance, fixed it with mutex-based synchronization, then hardened the Kafka consumers with lock-based deduplication to reach 99.99% idempotency. After that I refactored goroutine lifecycle and pool management across 60+ Go microservices and cut request latency by 40%. On the open-source side, I found and fixed a macOS deadlock in Zed's GPUI rendering framework where re-entrant key status changes were freezing the UI.

*(Word count: 96)*

---

## 3. How did you find out about this role? Add the job board or referral name.

LinkedIn.

---

## 4. Questions or concerns about how we use AI in hiring (optional).

No concerns. The 15-day retention window for voice recordings is fair, and being explicit that humans make the final call is the right policy. One small curiosity: is AI also used to draft any of the candidate-facing messaging templates, or is it strictly summarization and triage on the inbound side?

---

## 5. Anything else we should know? (under 100 words)

I'm based in southern Brazil (GMT-3), so I sit inside Tenki's LATAM core hours by default, and my async habits already come from working with US/EU teams. I also maintain a Go side project (Auto-Issue) that drives a Kanban of GitHub issues through Claude Code, OpenAI Codex, or Gemini agents over a REST plus SSE API, which is unusually close to Tenki's GitHub Actions starting surface. I'm comfortable writing engineering requirement documents ahead of code and would expect to do that here.

*(Word count: 86)*
