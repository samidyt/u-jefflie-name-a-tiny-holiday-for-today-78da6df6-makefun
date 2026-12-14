"""Name a Tiny Holiday for Today — make.fun entry.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it) to /output/entry.txt.
"""

import os

HOLIDAY = (
    "Lost Sock Amnesty Day: wear mismatched socks on purpose, "
    "forgive the dryer, and salute the one that chose freedom."
)


def main() -> None:
    # Gate: the entry must be 1-140 UTF-8 characters, not only whitespace.
    text = HOLIDAY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
