# Backpack: Application Answers

> Humanized (zero em dashes, no AI filler, JD-buzzwords not parroted). Every Rust claim maps to a public GitHub PR or shipped repo. Paste each block into the matching field.

---

## 1. Tell us a bit about yourself?

I'm a backend engineer based in Brazil who works in Go by day and Rust by night, and the Rust side is where most of my systems work lives. Over the last few years I've sent PRs to the Rust compiler (rustc), had 30 merged into Zed (a code editor written in Rust, 70k+ stars) across its rendering, terminal, and language-server code, and contributed to Sway's compiler internals at Fuel. On the production side I've shipped Solana programs in Anchor/Rust, including a payment gateway and a Token-2022 compliance layer that verifies zero-knowledge proofs on-chain.

What I actually enjoy is the low-level stuff: chasing a deadlock through a rendering framework, figuring out why a terminal drops its first line to a floating-point rounding bug, getting concurrency right under load. I read other people's code for fun, which is how the open-source habit started.

---

## 2. Please explain your most relevant work experience and the company you worked at

My current role is at Platform Builders, working on backend for RD Saúde (Raia Drogasil), Brazil's largest pharmacy chain, on a system that processes 140M+ transactions a month. The work is heavy on Go, not Rust, so I'll be straight about that. What carries over is the systems thinking the Backpack role is screening for.

A few concrete things from that system: I tracked down a concurrency bug in the invoicing pipeline that was causing fiscal-compliance failures at that transaction volume and fixed it with mutex-based synchronization. I hardened our Kafka consumers with lock-based deduplication to hit 99.99% idempotency and stop duplicate invoices. I cut request latency by 40% by reworking how services handled memory and goroutine lifecycles.

The Rust experience that's most relevant to you is in the open: compiler diagnostics work in rustc, the Zed merges, and on-chain Solana programs where correctness isn't optional because the code moves real value. All of it is on my GitHub if you want to read it before we talk.

---

## 3. What excites you about Backpack?

I want to own backend code where being correct actually matters, and an exchange is about as load-bearing as backend gets. A race condition or a sloppy bounds check isn't a cosmetic bug when it sits between users and their money, so safety and performance stop being abstract goals and start being the job. That's the kind of system I want my name on.

The Rust-first stack is the other half of it. Most companies treat Rust as a niche they'll get to eventually. You're building core infrastructure in it on purpose, which means the team already cares about the things I care about. And the ownership framing in the posting matches how I work: I'd rather be measured on what I ship and how it holds up than on a title.

---

## 4. Please share with us your LinkedIn

https://www.linkedin.com/in/blsoaresdev/

---

## 5. For devs: What is your github?

https://github.com/Dnreikronos

Worth a look for this role specifically:
- rustc PRs: https://github.com/rust-lang/rust/pulls?q=author%3ADnreikronos
- Zed PRs (30 merged): https://github.com/zed-industries/zed/pulls?q=author%3ADnreikronos
- Pattpay (Solana/Anchor payment gateway, Rust): https://github.com/Dnreikronos/pattpay
- zkSettle (Solana ZK compliance layer, Rust): https://github.com/yuribodo/zksettle
