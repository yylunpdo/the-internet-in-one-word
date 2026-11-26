"""The Internet in One Word.

Writes exactly one word to /output/entry.txt: the single word that best
describes the whole internet -- funny, fitting, and surprising.

The word is "doomscrolling": the endless scroll that is the whole internet
in one word. It earns a laugh by itself, fits the entire internet at once
rather than one corner of it, and is not the first obvious word anyone
would reach for -- it makes a reader laugh and then nod.

Pure Python standard library, fully deterministic: the same word on
every run.
"""

import os

WORD = "doomscrolling"


def main():
    # Gate: exactly one word, UTF-8, 1 to 30 characters, not whitespace only.
    assert WORD and len(WORD) <= 30 and WORD.split() == [WORD]
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
