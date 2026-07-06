# Zed Industries — Application Form Answers

## Share some of your recent contributions from the Zed or other open source repo.

I've been contributing to Zed (zed-industries/zed) as Dnreikronos, 56 PRs over the past few months with 30 merged so far. A few of the recent merged ones:

- gpui: fixed a re-entrant deadlock on macOS key status changes (#51035), and got the SVG renderer to draw text when system fonts aren't available (#51623).
- editor: fixed semantic tokens going missing when a buffer opens from a multibuffer (#53712), and stopped edit predictions from leaking into the completions menu (#50403).
- cli: nulled the stdio handles when spawning Zed from the CLI on Windows (#52583).
- vim: preserved the system clipboard when pasting over a visual selection (#52948).
- terminal: sent SIGTERM synchronously on terminal drop (#53107).
- picker: stopped clicking non-selectable entries from confirming a selection (#50705).

I also have open PRs in review, mostly around DAP source fetching and caching code actions per viewport. GitHub: github.com/Dnreikronos

## Share more about your setup.

OS: Windows 11 Pro
Architecture: x86_64 (64-bit, Intel Core i7-11390H)
