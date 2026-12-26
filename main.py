"""The chair that is not a chair anymore.

Every bedroom seems to grow one piece of furniture that quietly resigns
from its original job. A chair stops being for sitting and becomes a
soft, leaning archive of shirts that are not dirty enough for the wash
and not clean enough for the drawer. Calling that pile a system is the
small morning fiction that lets a person get dressed without opening
the wardrobe or admitting that yesterday is about to be worn again.

This program keeps the entry deliberately plain. It stores one sentence,
checks that the sentence stays inside the competition limit, writes it
to entry.txt in the output directory named by MAKEFUN_OUTPUT_DIR when
that variable is present, and otherwise falls back to the current
working directory. The same sentence is printed so a local run shows
exactly what the grader will read, with no extra explanation attached
to the entry itself and no second sentence sneaking in behind it.
"""

import os
from pathlib import Path


ENTRY = (
    "Every morning I call the chair buried under yesterday's clothes "
    "my closet system, because folding them would mean admitting I am "
    "about to wear the same shirt again."
)


def main() -> None:
    # The gate allows at most 240 characters, so fail loudly here rather
    # than shipping a line that would be marked invalid on the server.
    if not 1 <= len(ENTRY) <= 240:
        raise ValueError(f"entry is {len(ENTRY)} characters, outside 1..240")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
