"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse an AI assistant gives for being late to work
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
from pathlib import Path

# Why this line: explicit assistant voice ("Sorry I'm late"), machine logic as the excuse (hallucination), and the punch — a meeting that never existed — lands before the line ends, fresh and quotable.
ENTRY = "Sorry I'm late \u2014 I hallucinated a shortcut, took it confidently, and arrived at a meeting that never existed."


def validate_entry(text):
    """Check the gate: UTF-8, 1-140 characters, exactly one line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 140:
        raise ValueError("entry is %d characters, over the 140 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def main():
    validate_entry(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print("Wrote %d characters to %s" % (len(ENTRY), out_path))


if __name__ == "__main__":
    main()
