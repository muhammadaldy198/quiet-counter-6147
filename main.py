#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Fridge Texts at 3AM".

The line is a 3AM text message FROM a refrigerator TO its owner.

Mechanism, in my own words: the fridge is the only witness in the house at
3AM, so it is the one thing that can expose a small, specific lie. Here the
owner is officially "asleep" (that is what they told whoever is upstairs or on
their phone), yet they are standing in the fridge's light eating frosting
straight from the tub. The humour is the gap between the claimed state and what
the fridge plainly sees. The concrete object (frosting, the tub) lands in the
first two words; the lie is held back as the dry punch at the very end
("Officially, you're asleep"). One image, one scene, no second joke, nothing explained. "By my light" is what marks the
speaker as the fridge, and "3am" anchors the time without wasting words.

Stdlib only. Deterministic: the same LINE is written and printed every run.
"""

import os
from pathlib import Path

# The champion line (see ../candidates.md and ../duel.md for how it was chosen).
LINE = "3am. Frosting, straight from the tub, by my light. Officially, you're asleep."


def output_path() -> Path:
    """Where to write the entry: $ENTRY_OUTPUT if set, else /output/entry.txt."""
    return Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def write_entry(path: Path) -> None:
    """Write LINE + newline as UTF-8, creating the parent directory."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    write_entry(output_path())
    print(LINE)


if __name__ == "__main__":
    main()
