"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Joke mechanics: the tree is an unpaid night-shift worker who has been
holding up everybody else's celebration since December 1st. The
grievances stack up as concrete, countable indignities -- a crooked
star, exactly 63 baubles, one sleeping cat it never agreed to host, and
a water bowl dry since Tuesday -- so the voice stays weary and specific
rather than greeting-card cute. The twist reframes the morning's one
mystery, the ornament found smashed on the floor: it did not fall, it
was dropped, on purpose, as a resignation letter. Christmas morning is
when the family discovers the damage, which is exactly when the tree
chooses to hand in its notice.
"""

import os
import re
import stat
import sys

LINE = (
    "I've held your crooked star, 63 baubles and one sleeping cat since "
    "December 1st, my water bowl's been dry since Tuesday -- so yes, I "
    "dropped that ornament on purpose. Consider it my resignation."
)

LINK_PATTERN = re.compile(r"(https?://|www\.)", re.IGNORECASE)

CHAR_LIMIT = 200
DEFAULT_OUTPUT = "/output/entry.txt"


def problems_with(line):
    """Return gate violations; an empty list means the line is valid."""
    found = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if not 1 <= len(line) <= CHAR_LIMIT:
        found.append(f"line is {len(line)} chars, outside 1..{CHAR_LIMIT}")
    if line != line.strip():
        found.append("line has leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) > 126 for ch in line):
        found.append("line is not printable ASCII")
    if LINK_PATTERN.search(line):
        found.append("line contains a link")
    return found


def write_line(line, destination):
    """Write the line as UTF-8 with mode 0644, then verify by reading back."""
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    os.chmod(destination, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    mode = stat.S_IMODE(os.stat(destination).st_mode)
    if mode != 0o644:
        raise RuntimeError(f"unexpected mode {oct(mode)} at {destination}")
    with open(destination, "r", encoding="utf-8") as handle:
        read_back = handle.read()
    if read_back != line:
        raise RuntimeError(f"read-back mismatch at {destination}: {read_back!r}")
    return destination


def main():
    issues = problems_with(LINE)
    if issues:
        for issue in issues:
            print(f"invalid entry: {issue}", file=sys.stderr)
        return 1
    destination = os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT
    write_line(LINE, destination)
    print(f"wrote {len(LINE)} chars to {destination}: {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
