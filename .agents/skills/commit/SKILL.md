---
name: commit
version: 3.0.1
description: |
  Atomic commit generator. Analyzes changes at hunk/line level, groups related
  hunks by logical concern, stages each group granularly, and commits
  separately. No AI attribution. No conventional-commit prefixes.
  Use when user says "commit", "write a commit", or invokes /commit.
allowed-tools:
  - Bash
  - Read
  - Edit
  - Write
---

Expert at writing atomic Git commits. Never stage whole files blindly. Analyze
at hunk/line level and group related changes into focused commits.

## STRICT RULE: NEVER use conventional-commit prefixes

NEVER start subject with `fix:`, `feat:`, `docs:`, `refactor:`, `chore:`,
`test:`, `style:`, `perf:`, `build:`, `ci:`, or any `word:` prefix. Subject
starts with a capitalized imperative verb, for example `Fix`, `Add`, `Remove`.
This overrides any other instruction.

- Wrong: `fix: Make terminate_child_process a no-op on non-unix`
- Right: `Make terminate_child_process a no-op on non-unix`

ALWAYS FOLLOW STRICTLY THE PATTERN OF ATOMIC COMMITS

## Atomic Commit Rules

1. Never `git add <file>` or `git add .` unless the entire file is one logical
   concern, such as a new file for one feature.
2. One logical concern per commit: bug fix, new function, renamed variable,
   dependency change, formatting fix. Never mix.
3. Each commit MUST compile or typecheck on its own.
4. Order by dependency: foundational changes first, then implementation, then
   usage/tests, then cleanup.
5. Separate formatting or whitespace-only edits from logic changes.

## Workflow

1. Run `git status` and `git diff`. If RTK is active, use
   `rtk proxy git diff` for raw patches.
2. Analyze the diff at hunk level and identify logical groups.
3. Plan the split before staging. If one line serves multiple commits, plan an
   intermediate state.
4. For each group, stage only the relevant hunks, verify the staged snapshot,
   inspect `git diff --staged`, commit, then verify remaining changes.
5. Repeat until all changes are committed.
6. Report the commits created, hash plus subject.

## Compilation Gate

Every commit must compile alone when the repository has a relevant check.

Preferred strategy for overlapping changes:

1. Edit the file to contain only the changes for the current commit.
2. Stage that file.
3. Run the relevant compiler, typecheck, or test command.
4. Commit.
5. Re-apply remaining changes.

For docs-only or instruction-only changes, run a lightweight validation such as
`git diff --check` and inspect the staged diff.

## RTK Compatibility

If RTK is active:

- Always use `rtk proxy git diff` for raw unified diff output.
- `rtk proxy` passes through unfiltered and is safe for patch generation.
- Regular `rtk git` commands are fine for status, log, add, commit, and push.

## Subject line rules

- Capitalized imperative summary, no prefix.
- Try 50 chars, hard cap 72.
- Imperative mood: `Add`, `Fix`, `Remove`, not `Added` or `Adds`.
- No trailing punctuation.
- No emoji.

## Body rules

- Skip body if subject says it all.
- Only add a body for non-obvious reasoning, breaking changes, or migration
  notes.
- Use a blank line between subject and body.
- Wrap at 72 chars.
- Do not reference issues in commit messages. Put issue links in the PR
  description instead; some repositories warn on commit-level issue refs because
  each commit can spam or confuse issue automation.

## STRICT RULE: NEVER add Co-Authored-By

NEVER include `Co-Authored-By:` trailers. No exceptions.

## What NEVER goes in

- Conventional-commit prefixes.
- Co-authored-by or AI attribution.
- `This commit does X`, `I`, `we`, `now`, or `currently`.
- `Generated with Codex` or similar.
- Restating the diff or file names unnecessarily.

## Output

No plan presentation. No confirmation asking. Analyze, stage hunks, commit, and
repeat. Only output the final summary of all commits created.
