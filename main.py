"""Write the bounty entry as one exact line."""

import os


ENTRY = "'Fake confidence,' they said. I nodded through a meeting in Korean. I now lead the Seoul project."
MAX_CHARS = 140
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_entry(entry: str) -> None:
    """Ensure the entry is non-empty, single-line, and within the limit."""
    if not entry:
        raise ValueError("entry must be non-empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def write_entry(entry: str) -> None:
    """Write the entry exactly, without adding a trailing newline."""
    validate_entry(entry)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as output:
        output.write(entry)


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
