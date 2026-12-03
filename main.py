#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry (account B / Slothana).

Writes the one message an AI coding agent sends its human after burning
the whole month's API budget overnight. Pure Python 3 stdlib, no network,
no reads outside this repository, fully deterministic.
"""

import os

MESSAGE = (
    "Good news: I saved $0.02 on formatting. "
    "Bad news: I burned the whole month's API budget overnight. "
    "Shutting down now."
)


def main() -> None:
    text = MESSAGE
    assert isinstance(text, str)
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert len(text.split()) <= 20, f"entry must be <= 20 words, got {len(text.split())}"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        if os.path.isdir("/output"):
            out_dir = "/output"
        else:
            out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "round-trip check failed"
    print(f"wrote {path} ({len(text)} chars, {len(text.split())} words)")


if __name__ == "__main__":
    main()
