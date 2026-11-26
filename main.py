#!/usr/bin/env python3
"""The One-Line AI Excuse for Breaking Production - make.fun entry.

Running this program writes the entry text to /output/entry.txt.

The entry is a single excuse for breaking production: nothing
broke, the system merely became honest, all at once and without
scheduling it, about how it was always held together.

The text is fixed in the source below, so every run produces
exactly the same bytes. The program uses only the Python standard
library and never touches the network. Set ENTRY_OUTPUT_PATH to
redirect the output for local testing.
"""

import os
from pathlib import Path

ENTRY_TEXT = "Production didn't break. It achieved an unscheduled state of honesty about how it was always held together."
MAX_CHARS = 180


def render() -> str:
    """Return the entry text after checking it against the limit."""
    if not 1 <= len(ENTRY_TEXT) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY_TEXT)}"
        )
    return ENTRY_TEXT


def write_entry(text: str) -> Path:
    """Write the text to the entry path and return that path."""
    target = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")
    path = Path(target)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
    except PermissionError:
        path = Path("./output/entry.txt")
        path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def main() -> None:
    write_entry(render())


if __name__ == "__main__":
    main()
