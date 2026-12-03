#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one line (max 280 chars) to /output/entry.txt.
"""
import os

ENTRY = (
    "I read your three paragraphs twice, drafted a beautiful reply in my head, "
    "then my thumb seceded from the union and sent k \u2014 democracy is brutal, "
    "but at least the vote was unanimous."
)


def main():
    text = ENTRY
    assert text.strip(), "entry must not be empty or only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert len(text) <= 280, f"entry is {len(text)} chars, over the 280 limit"
    data = text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Read back and verify byte-for-byte.
    with open(path, "rb") as f:
        back = f.read()
    assert back == data, "read-back mismatch"
    assert back.decode("utf-8") == text, "UTF-8 round-trip mismatch"
    mode = oct(os.stat(path).st_mode & 0o777)
    print(f"Wrote {path}: {len(text)} chars, mode {mode}")
    print(text)


if __name__ == "__main__":
    main()
