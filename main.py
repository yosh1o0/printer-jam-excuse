"""The printer's one-line excuse for jamming again (<= 160 characters).

Draft candidates:
  1. I did not jam. I stopped to build suspense, because nobody
     respects paper until it is stuck in me.
  2. Again? I prefer 'encore.' Your document was so moving I had to
     hold onto page three a little longer.
  3. I jammed because page two looked at me funny and I refuse to be
     disrespected in my own tray.
"""

import os
from pathlib import Path

# Revision: candidate 1 explains the joke instead of performing it.
# Candidate 2 gives the printer diva energy -- "encore" reframes the
# repeat jam the prompt asks about, and page three is concrete.
TEXT = (
    "Again? I prefer 'encore.' Your document was so moving I had to "
    "hold onto page three a little longer."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
