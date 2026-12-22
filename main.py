"""A printer's one-line excuse for jamming again, written to entry.txt."""

import os
from pathlib import Path

# Candidate lines considered:
# - "I didn't jam, I was holding your deadline hostage until you acknowledged my toner feelings."
# - "Page 3 looked at me funny, so I folded it into a small paper protest."
# - "You fed me 40 pages at 8:59 and expected loyalty? I chose chaos and a warm corner to chew in."
# - "Error: paper jam. Translation: I saw 'final_v9_REAL' and needed a moment."
# Critique: the hostage line is abstract and the paper protest is too soft. The filename gag is concrete and petty in a convincing machine voice, so the revision adds the deadline timestamp and lets the rollers do the judging.
LINE = "Paper jam: I saw 'final_v9_REAL_final' at 8:59 a.m. and my rollers needed a moment to judge you."


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
