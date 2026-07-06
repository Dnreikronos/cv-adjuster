DomainTools - Senior Distributed Systems Engineer - Application Answers

Voice note for João: read these out loud before pasting and swap any word that isn't how you'd actually say it. The Q4 and Q5 answers are kept inside the sentence counts the form asks for (3-5 and 3). Q5 is honest that you don't write C, which is fine because the requirement is "C, Go, OR Rust" and you cover it with Go and Rust.

---

## Cover letter (Optional)

Hi DomainTools team,

I'm applying for the Senior Distributed Systems Engineer role on the Real-Time Engineering team. The part that pulled me in is the passive DNS database and its in-house storage engine, because most of my day job has the same shape: high-volume, event-driven data moving through systems where correctness and latency both matter.

For the last year I've worked as a Senior Go engineer on the invoicing platform at RD Saúde, Brazil's largest pharmacy chain, where the pipeline processes 140M+ transactions a month over Kafka. I hardened the Kafka consumers to 99.99% idempotency, fixed a concurrency race that was breaking fiscal compliance, and led the storage migration from Oracle to PostgreSQL, rewriting execution plans and indexes to cut over a minute off the worst queries. So the storage-engine and real-time-data side of this role is familiar ground.

On the systems-code requirement: I write Go in production every day and I write Rust in the open. I have merged PRs into the Rust compiler itself and 30 into the Zed editor, across renderers, the trait solver, and diagnostics. Dropping into a large, unfamiliar Rust codebase and shipping a reviewed fix is the thing I'm most confident about.

I'm in Brazil (UTC-3) and already work remote with US and EU overlap, so distributed teams across time zones is just how I operate. I don't have passive-DNS or BGP background yet, but picking up a new core technology fast is most of what my open-source work is. I'd be glad to talk.

João Roberto Lawall Soares

---

## Q1. Willing to present a valid government-issued photo ID via camera at the start of the initial interview?

**YES**

---

## Q2. Public LinkedIn profile URL

https://www.linkedin.com/in/blsoaresdev/

---

## Q3. In 3-5 sentences, describe a project where you had to evaluate and choose between a cloud-native, microservices, or monolithic architecture, and explain the key tradeoffs behind your decision.

At Docile I owned the call to break a Java/JSF monolith into Spring Boot microservices, and it wasn't an automatic yes. The monolith was painful to deploy and one bad change could take down the whole system, but it was simple to run and had no network between modules to reason about. I moved to microservices mainly because the real bottleneck was delivery speed: teams kept blocking each other on a single shared release, and splitting the services let them ship independently. The tradeoff I knowingly took on was operational: more moving parts, network calls that can fail, and eventual-consistency cases the monolith never had. It paid off here (new-feature delivery dropped by about three days per task), but if the team had been small enough that the shared deploy wasn't the actual pain, I would have kept it a monolith.

---

## Q4. In 3 sentences, tell us about your experience writing or reviewing production-level code in C, Go, or Rust.

I've written Go in production for 6+ years, currently on a Kafka-based invoicing platform handling 140M+ transactions a month, and most of my review instinct comes from catching concurrency and data-integrity bugs there before they ship. On the Rust side I work in the open: I have merged PRs into the Rust compiler (diagnostics, a rustdoc ICE, the trait solver) and 30 into the Zed editor, where every change goes through maintainer review, so I'm used to both giving and taking detailed review on large systems codebases. I don't write C, but the concerns are the same ones I deal with daily in Go and Rust: memory and lifetimes, concurrency, and keeping the hot path predictable.

---

### Notes / things to double-check before submitting

- Q3 uses the Docile monolith-to-microservices migration. If you'd rather showcase a cloud-native example, the Auto-Issue Go backend (per-issue worktree isolation, multi-provider orchestration) also works, say the word and I'll rewrite it.
- Q4 says "merged PRs into the Rust compiler" without a number on purpose (5 merged of 12). Add the exact count if the portal gives you room and you want it sharper.
- The cover letter names the passive DNS / storage-engine angle. That's truthful interest, not a claim of DNS expertise. The honest "no passive-DNS or BGP yet" line is deliberate, keep it.
