"""One-Line Tech Roast -- make.fun entry.

Writes a single roast of AI to /output/entry.txt. The sealed gate
requires 1-160 characters of UTF-8 text, not only whitespace.
"""

import os

LINE = "Google's AI told me to put glue on my pizza, then cited a Reddit joke as its source."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, must be 1-160"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # The grader collects outputs as another user, so the file must be
    # world-readable; verify the round-trip while we are here.
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
