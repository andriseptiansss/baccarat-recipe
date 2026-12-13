#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes a short home-inspired DIY perfume recipe to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

This is an original blend built from the scent's public notes,
not the commercial formula. 40 drops of concentrate is about
2 ml at roughly 20 drops per ml, topped to 10 ml for a roughly
20% eau de parfum. Oakmoss stays at 1 drop of a 10% dilution,
about 0.05% in the finished bottle.
"""

import os
from pathlib import Path

TEXT = (
    "home version inspired by Baccarat Rouge 540, not the actual "
    "formula. makes 10 ml, about 20% strength. get small bottles "
    "from a perfume-supply shop, 10% dilutions where it says 10%. "
    "in a 10 ml amber spray bottle add, in this order: ethyl maltol "
    "10% 3 drops, ambroxan 10% 10 drops, amberwood 10 drops, "
    "oakmoss absolute 10% 1 drop, Virginia cedarwood 4 drops, fir "
    "balsam absolute 3 drops, jasmine absolute 5 drops, saffron "
    "absolute 10% 4 drops. that's 40 drops, about 2 ml. top up to "
    "10 ml with perfumer's alcohol (96% ethanol), about 8 ml, cap it, shake "
    "30 seconds. leave it 4 weeks in a dark cupboard, shake once "
    "a week. patch test 1 spray on your inner arm, wait 24 hours. "
    "wear 1-2 sprays max, it gets loud fast. keep it cool, dark, "
    "away from flames and kids, use within 12 months. never wear "
    "it undiluted or on broken skin, keep it out of your eyes, "
    "stop if it itches or goes red."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 1000


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
