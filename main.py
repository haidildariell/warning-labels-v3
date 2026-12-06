"""Machine-written warning label, one line.

Writes a single warning-label sentence to /output/entry.txt.
Standard library only. Deterministic: the same text on every run.
"""

import os

# The label is assembled from its clauses so each beat stays readable
# on its own; the joined result is the exact entry text.
LABEL_PARTS = [
    "WARNING: Photographing your avocado toast for forty-seven minutes",
    "while it cools trains the toaster to burn your portrait onto every",
    "bagel until breakfast looks like a crime scene.",
]

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"

# Gate from the competition rules: entry must be 1-200 UTF-8 characters.
MIN_CHARS = 1
MAX_CHARS = 200


def build_label():
    """Join the label clauses into the single entry sentence."""
    return " ".join(LABEL_PARTS)


def validate_label(text):
    """Check the entry against the competition gate before writing."""
    if not isinstance(text, str):
        raise TypeError("label must be text")
    stripped = text.strip()
    if not stripped:
        raise ValueError("label must not be blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("label must be 1-200 characters")
    return text


def entry_path():
    """Full path of the file the program writes."""
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def write_entry():
    """Build, validate, then write the label to /output/entry.txt."""
    text = validate_label(build_label())
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(entry_path(), "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


def main():
    write_entry()


if __name__ == "__main__":
    main()
