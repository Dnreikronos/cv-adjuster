# ShakaCode, Passionate Rust Software Developer: Application Answers

> Draft answers built from `cv_base.tex`. Lines marked **[CONFIRM]** need your personal input before submitting. Everything else is drawn from your real experience.

---

### How did you hear about this job opportunity?
**[CONFIRM]** Where did you actually find it? (e.g. ShakaCode's GitHub / React on Rails, a job board, a referral, LinkedIn.) A truthful, specific answer reads better than "online".

---

### Where are you located?
Brazil, UTC-3. I work fully remote and keep solid overlap with US and EU hours.

---

### What working hours do you prefer? How flexible are you?
I work async and stay flexible on hours. My usual window overlaps comfortably with US (Eastern and Central) and most of the EU afternoon, and I can shift earlier or later for syncs, reviews, or pairing when a task needs it. UTC-3 puts me one to two hours ahead of US Eastern, so same-day collaboration is easy.

---

### How would you rate your written and spoken English?
Professional. I read, write, and speak English daily at work and in open source. Most of my collaboration happens in writing: PR descriptions, issue threads, and code review on projects like Zed and the Rust compiler, where the maintainers are English-speaking and the bar for clear written communication is high.

---

### How much web or mobile development experience do you have?
5-10 years (6+ years professionally).

---

### Which technologies do you have more than 1 year of professional experience? (checkboxes)
Recommended selections, based on paid professional work:

- **React**: yes. Built React front-ends in TypeScript at Docile and across personal projects.
- **TypeScript or Flow**: yes (TypeScript). Used in production front-ends and several backends.
- **NextJs**: **[CONFIRM]**, used in projects; check only if you consider it more than a year of real use.
- **Rust**: **[CONFIRM, your call]**. My Rust is heavy and sustained but it comes from open source (Zed, rustc, Sway) and personal projects rather than a salaried role. The question asks for "professional experience," so this depends on how you read it. The honest framing: deep, ongoing Rust through open-source contribution, not a paid Rust job. I cover this directly in the next answer.
- Ruby on Rails: no.
- ReScript (ReasonML): no (see note at the bottom).
- Gatsby: no.
- React Native: no.

---

### Please describe your professional experience in the technologies you checked above.
React and TypeScript: I built and shipped internal platforms at Docile using React and Angular with TypeScript, turning design mockups into production screens for the Commercial and Marketing teams. On the backend I have 6+ years in Go, with strong PostgreSQL work, including an Oracle to PostgreSQL migration where I rewrote execution plans and added indexes to cut the slowest queries by over a minute.

On Rust specifically: I want to be upfront that my Rust comes from open source and personal projects rather than a paid Rust role. It is substantial. I have 56 PRs to the Zed editor (30 merged, 6,800+ lines across 15+ subsystems), merged and open PRs to the Rust compiler on diagnostics and type checking, and contributions to Sway, Fuel Labs' smart contract compiler. I have also built ZK systems in Rust (halo2/arkworks circuits, Anchor programs on Solana). I learn fast and care about doing things the right way, which is the bar your posting asks for.

---

### Do you have any open source projects, blog articles, or other previous work you wish to highlight?
Yes. Open source is where I do most of my Rust work:

- **Zed** (github.com/zed-industries/zed, 70k+ stars): 56 PRs, 30 merged, across the GPUI rendering framework, the terminal, pickers, the agent panel, LSP diagnostics, and the OCaml extension. Examples: fixing a macOS re-entrancy deadlock in GPUI (#51035), reworking picker selection logic across 11 files (#50705), fixing semantic tokens on multibuffer open (#53712).
- **Rust compiler** (rust-lang/rust): PRs on diagnostics and type checking, e.g. suppressing garbled strict-provenance suggestions in macros (#156861, merged).
- **Sway** (FuelLabs/sway): compiler-internals and formatter fixes, including an ICE fix for oversized constant pools (#7643).
- **Personal projects**: DarkPool-Exchange (ZK dark-pool DEX, Rust + halo2), zkSettle (Solana ZK compliance layer), and Auto-Issue (an AI coding-agent orchestrator with a Go backend).

All of it is public under github.com/Dnreikronos.

---

### Describe a memorable performance issue that you solved (front end, back end, or both). How you found it, how you determined the fix, and how you fixed it.
Back end. At RD Saúde we migrated the invoicing stack off Oracle to PostgreSQL, and after the cutover a handful of reporting queries were taking over a minute, which was unacceptable for a pipeline handling 140M+ transactions a month.

How I found it: I pulled the slow queries from the logs and ran `EXPLAIN ANALYZE` on each one. The plans showed sequential scans on large tables and a couple of nested-loop joins where the planner had bad row estimates, so it was choosing the wrong join strategy.

How I determined the fix: I worked through the plans one query at a time. Some needed composite indexes that matched the actual filter and join columns rather than the single-column indexes carried over from the Oracle schema. One query needed the predicate rewritten so the index could be used at all (it had a function wrapped around an indexed column). I checked each change against `EXPLAIN ANALYZE` before and after, not just wall-clock time, so I was sure the planner was doing what I expected.

How I fixed it: added the targeted composite indexes, rewrote the sargable predicates, and verified the plans flipped to index scans. The slowest queries dropped by over a minute. I had done the same kind of work earlier at Docile, where indexing and rewrites on a MongoDB aggregation pipeline and 20+ PostgreSQL queries cut times by up to 85%.

---

### What's important and not important when doing a code review?
Important: correctness first, does the change do what it claims and handle the edge cases. After that, clarity for the next reader, naming, and whether the change fits the existing design instead of fighting it. I look hard at the parts that are easy to get wrong: concurrency, error handling, and anything touching data integrity. I also check that the PR is scoped to one thing.

Not important: personal style preferences that a formatter or linter should own. I do not want to argue about brace placement or import order in a review; that is what tooling is for. I also try not to block on hypothetical future requirements that the change does not need yet. The goal is to help the code and the author, not to perform thoroughness.

---

### What makes a good pull request? What makes a bad one?
A good PR does one thing and explains why, not just what. It has a clear description, a reasonable diff size, tests where they matter, and commits that tell a story. It is easy to review because the author already did the work of making it reviewable. If it touches something subtle, the description points the reviewer at it.

A bad PR mixes unrelated changes, so a refactor, a bug fix, and a formatting sweep all land together and you cannot tell which line caused what. It has no context, leaves the reviewer to reverse-engineer the intent, and is large enough that real review degrades into skimming. Silent behavior changes buried in a "cleanup" are the worst kind.

---

### What are your favorite books or blogs on software development and why?
**[CONFIRM / adjust to your real favorites]** A few that have actually shaped how I work:

- *The Pragmatic Programmer*: for the habits: small, reversible steps and owning your tools.
- *Designing Data-Intensive Applications* (Kleppmann): the clearest treatment of the tradeoffs behind databases, replication, and consistency, which maps directly to the backend and PostgreSQL work I do.
- The official Rust Book and the rustc dev guide: practical, and they were how I got deep enough to contribute to the compiler itself.

(Swap in whatever you genuinely read. A specific, honest list beats a famous one you have not opened.)

---

### What are your favorite development tools and why? Are you using AI to help you with development? How so?
My main editor is Zed, which I also contribute to, so I know it down to the rendering framework. I use Neovim and Cursor depending on the task, Git and GitHub for everything, and Foundry/Anchor for smart contract work.

Yes, I use AI daily. Mostly Claude Code, plus OpenAI Codex and Gemini. I use it for the things it is genuinely good at: scaffolding, exploring an unfamiliar codebase, drafting tests, and rubber-ducking a design before I commit to it. I do not let it merge anything I do not understand; I read and verify every change, because on projects like the Rust compiler a plausible-but-wrong patch is worse than no patch. I built a project around this exact workflow, Auto-Issue, which drives an AI agent through a queue of GitHub issues with git-worktree isolation and a human-approval loop, so I have thought carefully about where AI helps and where a human has to stay in the loop.

---

### What type of computer and internet connection do you have? Would you be willing to ensure good equipment (e.g. MacBook Pro with 16GB RAM and fast internet)?
**[CONFIRM, fill in your real setup]** Template:
"I work on a [machine, e.g. MacBook Pro / Linux desktop] with [N]GB RAM and a [CPU] over a [fiber/cable] connection at roughly [X] Mbps down / [Y] Mbps up, with a backup [4G/5G hotspot]. Yes, I am willing to make sure my equipment stays at the level the work needs, including a 16GB+ machine and a fast, reliable connection."

---

### What is your expected monthly salary in $USD? Are you flexible given learning opportunities and equity in HiChee.com?
**[CONFIRM, your number]** Suggested framing once you pick a figure:
"My target is around $[X]/month USD. I am open to discussing it given the learning, the quality of the engineering, and equity in HiChee, especially as we confirm fit on both sides."
(Pick a number you are actually comfortable with for a remote senior backend role; do not anchor low just because they mention equity.)

---

### Any additional comments, questions, or concerns?
A note on the must-haves: my Rust is deep but it comes from open source and personal projects, not a paid Rust role, and my PostgreSQL and backend experience is fully professional. Your posting says you value demonstrated software development excellence and a desire to learn, which is exactly where I sit. I would be glad to do a coding challenge. One question: for this role, is the newer Rust and ReScript work the primary focus, or is there also ongoing React on Rails client work?

---

## Note on ReScript / ReasonML
You have not used ReScript, so do not check that box or claim it. The closest honest adjacency is your Zed OCaml extension work (ReScript descends from the OCaml/ML family), but the extension itself is written in Rust, so it is not OCaml authoring. If asked, the truthful line is: "No ReScript yet, but I have worked in the OCaml/ML ecosystem via my Zed OCaml extension contributions and I pick up new languages quickly."
