"""The Internet in One Word.

Writes exactly one word to /output/entry.txt: the single word that best
describes the whole internet -- funny, fitting, and surprising.

Pure Python standard library, fully deterministic: the same word on
every run.
"""

import os

WORD = "doomscrolling"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
