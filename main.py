"""The Blanket Appeal — a one-sentence excuse for sleeping through an alarm."""

import os

ENTRY = (
    "My alarm went off, but my blanket filed an appeal "
    "and the judge\u2014my pillow\u2014granted a nine-minute stay."
)


def main() -> None:
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
