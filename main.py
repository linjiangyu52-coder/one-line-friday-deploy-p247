"""One Line, Real Pain: Deploying on a Friday.

Entry for the make.fun competition of the same name. The program
writes one original, funny line about deploying code on a Friday to
/output/entry.txt. The competition gate requires UTF-8 text of
1 to 140 characters that is not only white space, so the line is
checked against that gate before anything is written: a bad line
fails loudly here instead of silently scoring zero.
"""

import os
import sys

# The joke: every deploy plan brags about the rollback button, but
# the one thing a rollback can never take back is the mail that
# already left the building -- especially 40,000 cheerful
# "welcome back" emails landing at midnight on a Friday night.
LINE = (
    "Friday's deploy was fully reversible, except for the 40,000 "
    "'welcome back' emails it sent customers at midnight."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 140


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(line)} characters; gate allows "
            f"1-{MAX_CHARACTERS}"
        )
    line.encode("utf-8")  # raises if it cannot be UTF-8 text
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated line to the harness output path."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)


def main(argv: list[str] | None = None) -> int:
    # An optional argument overrides the output path, which makes
    # local testing possible without touching /output.
    args = sys.argv[1:] if argv is None else argv
    path = args[0] if args else OUTPUT_PATH
    write_entry(validate(LINE), path)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
