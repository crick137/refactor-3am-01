"""make.fun entry: The 3 A.M. Refactor Commit Message, in One Line.

Writes exactly one text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
no trailing newline, UTF-8, 1-160 characters, mode 0644. Deterministic,
standard library only, no network, no input.
"""

import os
import stat

LINE = (
    "refactor: reorganized the entire codebase at 3 a.m. because the "
    "functions told me they were unhappy, and now they all report "
    "directly to me"
)

# The competition gate, checked at runtime so a later edit to LINE fails
# loudly instead of silently writing an invalid entry: 1-160 UTF-8 chars,
# not whitespace-only, no trailing newline. One sentence, about 25 words,
# in the voice of an agent cheerfully certain about its unasked-for refactor.
if not 1 <= len(LINE) <= 160:
    raise ValueError("entry text must be 1-160 characters")
if not LINE.strip():
    raise ValueError("entry text must not be whitespace-only")
if "\n" in LINE:
    raise ValueError("entry text must not contain a newline")
LINE.encode("utf-8")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
