# Open source contributions

Yes, open source is where I do a lot of my systems work.

My biggest effort is the Zed editor (github.com/zed-industries/zed), written in Rust. I have 56 PRs there with 30 merged, across more than 15 subsystems and around 6,800 lines. A few I am proud of: I tracked down a macOS deadlock in the GPUI rendering framework where re-entrant key status changes froze the whole UI (#51035), reworked picker selection logic across 11 files so non-selectable entries stop confirming unintended actions in the command palette (#50705), and fixed semantic tokens not showing up when a buffer is opened from a multibuffer (#53712). I also landed 5 merged PRs on the OCaml extension, adding Dune package management and project root detection.

I contribute to the Rust compiler itself (github.com/rust-lang/rust), 12 PRs with 5 merged, mostly around diagnostics, traits, rustdoc, and the bootstrap build system. One example is suppressing garbled suggestions from strict provenance lints inside macros (#156861), and another fixed a rustdoc internal compiler error on delegated async functions (#157223).

I have also sent PRs to Sway, the smart contract language from Fuel Labs (github.com/FuelLabs/sway), working on compiler internals and the IR backend, including fixing a few internal compiler errors.

You can see everything under github.com/Dnreikronos. Most of it is Rust rather than Go, but the part I care about transfers either way: landing on a large codebase I did not write, finding the actual cause of a concurrency or rendering bug, and getting the fix through review with maintainers I have never met. That is most of what maintaining Auth would be.
