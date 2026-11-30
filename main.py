#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes one line of text (<=120 chars) to /output/entry.txt.
The line is the entry itself; nothing else runs.
"""

LINE = "My toddler flushed the only copy down the toilet, waved goodbye, and asked when it's coming back."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 120, f"entry must be 1-120 chars, got {len(text)}"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
