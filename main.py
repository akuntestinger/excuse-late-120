"""Write the funniest one-line excuse for being late.

The program writes exactly one line of text — a dry, specific,
self-owning excuse — to /output/entry.txt, with no trailing newline.
It self-validates the line against the competition gate before writing:
UTF-8, 1-120 characters, not whitespace-only, exactly one line, and no
control characters.
"""

import os

ENTRY = "I left early to be on time, then rewarded myself with 'one quick nap' at 8:47."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate(entry: str) -> None:
    """Raise ValueError unless entry satisfies the competition gate."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    if not 1 <= len(entry) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    for ch in entry:
        code = ord(ch)
        if (code < 32 and ch != "\t") or code == 127:
            raise ValueError(f"entry contains a control character: U+{code:04X}")


def main() -> None:
    validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
