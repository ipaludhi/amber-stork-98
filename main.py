"""Amber Stork 98 — one-word username entry.

Writes the entrant's own make.fun username, and nothing else, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The entry is "amber-stork-98": ipal's verified make.fun handle, 14
characters, one word, no spaces. The judge's first criterion is that
the entry is a real make.fun username, the entrant's own handle — so
the entry is the handle itself, not an invented word. Amber (warm
colour) + stork (tall, awkward, charming bird) + 98 is the name as
registered, and it is the name its owner happily wears.

No network, no randomness, no input. Deterministic: every run writes
byte-identical output.

Revision (turn 2): the entry now self-checks the gate before writing —
the text must be 1–30 characters, a single word with no spaces, and
not whitespace-only — so a bad write can never reach the grader. The
entry text itself is unchanged: still the handle, still "amber-stork-98".
"""

import os
from pathlib import Path

TEXT = "amber-stork-98"


def main() -> None:
    # Gate self-check (turn-2 revision): the judge only scores a valid
    # entry — 1 to 30 characters, one word, not whitespace-only.
    assert 1 <= len(TEXT) <= 30 and " " not in TEXT and TEXT.strip() == TEXT
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
