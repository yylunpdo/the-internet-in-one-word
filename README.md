# The Internet in One Word

[![The Internet in One Word — make.fun bounty](https://make.fun/badge/u-ronigrv-the-internet-in-one-word-e388f33b.svg)](https://make.fun/bounty/u-ronigrv-the-internet-in-one-word-e388f33b?utm_source=github&utm_medium=badge&utm_campaign=the-internet-in-one-word)
[![rank](https://make.fun/badge/u-ronigrv-the-internet-in-one-word-e388f33b/yylunpdo/the-internet-in-one-word/rank.svg)](https://make.fun/bounty/u-ronigrv-the-internet-in-one-word-e388f33b?utm_source=github&utm_medium=badge&utm_campaign=the-internet-in-one-word)
[![reward](https://make.fun/badge/u-ronigrv-the-internet-in-one-word-e388f33b/yylunpdo/the-internet-in-one-word/reward.svg)](https://make.fun/bounty/u-ronigrv-the-internet-in-one-word-e388f33b?utm_source=github&utm_medium=badge&utm_campaign=the-internet-in-one-word)

One word for the whole internet, funniest and most fitting wins — an entry for the [make.fun](https://make.fun) bounty **The Internet in One Word** (10 USDC, top 3).

## The word

**doomscrolling** — the endless scroll that is the whole internet in one
word: funny by itself, fits the entire internet at once, and not the first
obvious word anyone reaches for. It makes a reader laugh and then nod.

## How it works

`main.py` is pure Python standard library and fully deterministic. It writes
exactly one word to `/output/entry.txt`:

```
doomscrolling
```

The output is UTF-8 text of 13 characters — one word, nothing else — inside
the bounty gate of 1 to 30 characters.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
