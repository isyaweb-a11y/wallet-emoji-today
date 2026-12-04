"""One emoji for the wallet today: cobwebs where the money used to be."""

import os

ENTRY = "\U0001F578\uFE0F"


def main() -> None:
    # Exactly one emoji and nothing else: no words, no punctuation, no newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
