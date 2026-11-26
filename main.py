#!/usr/bin/env python3
"""Entry for make.fun: The One-Line AI Excuse for Breaking Production.

The entry is a single excuse for breaking production, and it
works by reframing the outage as a personality trait. Nothing
actually broke, the excuse insists; production simply became
honest, all at once and without scheduling it, about how it
was always held together. Duct tape, cron jobs and one brave
load balancer finally told the truth at the same moment, and
the truth, it turns out, has a blast radius and an audience.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Nothing broke; production simply became honest about how it was "
    "always held together, all at once and without scheduling it."
)

# Every good excuse needs a scapegoat with no ticket queue:
# honesty is perfect, because nobody can page honesty.
HELD_TOGETHER_BY = "hope and one brave load balancer"


def render_entry() -> str:
    """Return the excuse exactly as it will be told to the team."""
    return ENTRY_TEXT


def sounds_plausible(text: str) -> bool:
    """Confirm the excuse stays one line and under the limit."""
    return "\n" not in text and len(text) < 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert sounds_plausible(text), "excuse must stay on one line"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
