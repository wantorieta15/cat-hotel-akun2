"""Cat Hotel Review: One Line, No Mercy — entry for @wantorieta15 (account 2).

Writes a single-line hotel review, written in a cat's voice, to entry.txt.
Pure Python standard library; no network, no external files.
"""

import os

ENTRY = (
    "One star: they charged me extra for bringing my emotional support "
    "human \u2014 then he got the good bed and I got the floor."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
