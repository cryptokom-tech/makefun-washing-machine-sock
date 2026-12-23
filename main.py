"""The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock.

Writes one original line (133 characters, under the 160 limit) in which a
washing machine explains, in its own first-person voice, why it kept one
sock — to /output/entry.txt.

The line: the machine kept the left sock as rent, because its owner crams
it past MAX every Sunday, runs it on hot, and never once cleaned its
filter — so one sock is cheap. The grudge is specific (the left sock, the
MAX line, the Sunday hot wash, the uncleaned filter), the voice is a petty
machine settling a score, and the punchline lands in the final clause.
It was picked from 8 candidates scored against the judge brief (see
candidates.md beside this repository): it had the most concrete detail,
the clearest machine voice, and the latest punchline of the eight.

Output contract: exactly one line of 133 characters, written as UTF-8
plus a trailing newline to /output/entry.txt. The line itself is fixed —
any change to it would change the entry, so the validations in main()
guard the format (length, single line, no surrounding whitespace, no
control characters) without ever altering the text.
"""

import hashlib
import os
import sys

LINE = (
    "I kept the left sock as rent. You cram me past MAX every Sunday, "
    "run me on hot, and never once cleaned my filter — one sock is cheap."
)


def main() -> int:
    if not (1 <= len(LINE) <= 160):
        print(f"invalid line length: {len(LINE)}", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("line must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1
    if any(ord(c) < 32 or ord(c) == 127 for c in LINE):
        print("line must not contain control characters", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    # Round-trip self-check: re-read and compare bytes.
    with open("/output/entry.txt", "rb") as f:
        back = f.read()
    if back != data:
        print("round-trip mismatch", file=sys.stderr)
        return 1
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
