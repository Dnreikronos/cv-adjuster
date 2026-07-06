#!/usr/bin/env python3
"""
commit_per_line.py - commit the not-yet-committed changes of a file, one commit
per changed line, each with the message "1".

Usage:
    python  commit_per_line.py <file>      (Windows)
    python3 commit_per_line.py <file>      (Linux / macOS)

Cross-platform: needs only Python 3 and git on PATH. The file's committed state
(at HEAD) is compared to the working copy and the diff is replayed one line at a
time: every added line and every removed line becomes its own commit. An edited
line = one removal commit + one addition commit. Changes anywhere in the file
work - beginning, middle, or end. After the run, HEAD matches the working copy.
Re-running after more edits picks up only what isn't committed yet.
"""
import difflib
import os
import subprocess
import sys


def main():
    if len(sys.argv) != 2:
        sys.exit(f"Usage: {os.path.basename(sys.argv[0])} <file>")

    path = os.path.abspath(sys.argv[1])
    if not os.path.isfile(path):
        sys.exit(f"Error: '{sys.argv[1]}' is not a file")

    inside = subprocess.run(
        ["git", "rev-parse", "--is-inside-work-tree"],
        capture_output=True,
    )
    if inside.returncode != 0:
        sys.exit("Error: not inside a git repository")

    # Repo-root-relative POSIX path so git pathspecs work regardless of the
    # current directory or Windows backslashes.
    root = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True, text=True,
    ).stdout.strip()
    rel = os.path.relpath(path, root).replace(os.sep, "/")

    # Working-copy bytes -> lines, remembering the trailing newline and the
    # file's line-ending style so the final committed state matches the working
    # copy byte for byte.
    with open(path, "rb") as fh:
        raw = fh.read()
    work_trailing_nl = raw.endswith(b"\n") or raw == b""
    nl = "\r\n" if b"\r\n" in raw else "\n"
    work = raw.decode("utf-8").splitlines()

    # Committed (HEAD) version of the file; empty list if it is new at HEAD.
    head_proc = subprocess.run(["git", "show", f"HEAD:{rel}"], capture_output=True)
    head = (
        head_proc.stdout.decode("utf-8").splitlines()
        if head_proc.returncode == 0
        else []
    )

    def write(lines):
        text = nl.join(lines)
        if lines and work_trailing_nl:
            text += nl
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)

    def git(*args):
        # Quiet wrapper. git's routine chatter on add/commit -- notably the
        # "LF will be replaced by CRLF" notice that core.autocrlf prints once
        # per add -- is captured and dropped. A real failure still prints its
        # message and stops the run.
        proc = subprocess.run(
            ["git", *args],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
        )
        if proc.returncode != 0:
            sys.stderr.write(proc.stderr.decode("utf-8", "replace"))
            sys.exit(proc.returncode)

    def commit():
        git("add", "--", rel)
        git("commit", "-m", "1", "--", rel)

    # Replay HEAD -> working one line at a time, committing after each single
    # insertion or deletion.
    cur = list(head)
    p = 0  # position in `cur` aligned with the already-reconciled prefix
    count = 0
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(a=head, b=work).get_opcodes():
        if tag == "equal":
            p += i2 - i1
            continue
        # 'replace' and 'delete' both remove old lines first.
        if tag in ("delete", "replace"):
            for _ in range(i2 - i1):
                del cur[p]
                write(cur)
                commit()
                count += 1
        # 'replace' and 'insert' both add new lines.
        if tag in ("insert", "replace"):
            for j in range(j1, j2):
                cur.insert(p, work[j])
                p += 1
                write(cur)
                commit()
                count += 1

    if count == 0:
        print("Nothing to commit: working copy matches HEAD")
    else:
        print(f"Created {count} commit(s) for changed lines in {rel}")


if __name__ == "__main__":
    main()
