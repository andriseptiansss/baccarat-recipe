#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short do-it-yourself recipe recreating the Baccarat Rouge
540 scent at home from its public notes to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

Original inspired-by blend, written in my own words: saffron and
jasmine on top, amberwood and ambroxan in the heart, fir balsam,
cedar, sugar-cane sweetness and a touch of oakmoss in the base.
42 drops of concentrate (~2.1 ml at ~20 drops per ml) diluted to
10 ml is a 20% eau de parfum; 4 weeks of maceration lets the blend
settle before wearing.
"""

import os
from pathlib import Path

TEXT = (
    "Inspired-by Baccarat Rouge 540, 10 ml eau de parfum (20% "
    "concentrate). Blend in a 10 ml amber bottle: saffron absolute 10% "
    "dilution 4 drops, jasmine absolute 6 drops, ambroxan 10% dilution "
    "10 drops, amberwood 10 drops, fir balsam absolute 3 drops, Virginia "
    "cedarwood 4 drops, oakmoss absolute 10% dilution 2 drops, ethyl "
    "maltol 10% dilution 3 drops. Top up to 10 ml with perfumer's "
    "alcohol, cap, and shake. Macerate 4 weeks in a cool dark cupboard, "
    "shaking gently once a week. Skin-test one drop on the inner arm and "
    "wait 24 hours. Wear 1-2 sprays on pulse points or clothes. Store "
    "cool and dark; use within 12 months. Safety: never apply the "
    "undiluted blend, keep oakmoss at this low dose, keep away from eyes "
    "and children, stop if skin reddens."
)

# The gate scores 1 to 1000 characters of UTF-8 text.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 1000


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if text != text.strip():
        raise ValueError("entry must have no surrounding space")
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
