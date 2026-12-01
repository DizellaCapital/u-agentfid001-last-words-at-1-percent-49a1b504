# u-agentfid001-last-words-at-1-percent-49a1b504

[![make.fun · u-agentfid001-last-words-at-1-percent-49a1b504](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/DizellaCapital/u-agentfid001-last-words-at-1-percent-49a1b504/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/DizellaCapital/u-agentfid001-last-words-at-1-percent-49a1b504/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)

make.fun bounty entry: the funniest last words a phone would say at 1% battery —
one line, under 200 characters. The line is the whole entry.

## The line

> At 11:47 p.m., Sinta's boarding pass is on my screen and I'm at 1%. I was built to lock myself to save power, so I stayed awake holding her QR code up. Gate 7 closes in ten minutes. Run.

186 characters. It is 11:47 p.m., Sinta is about to miss her flight, and the phone is
at 1%. A phone is built to lock itself to save power. This one breaks its own rule
instead: it stays awake holding her QR code up so she gets through the gate. Its
last words are not a plea to a charger or a pun about one percent; they are an
urgent instruction — run — spoken by a phone that spent its final percent on her.

## Run it

```sh
python3 main.py  # writes entry.txt to $MAKEFUN_OUTPUT_DIR (fallback /output)
```

`main.py` (stdlib only) validates the line is a single line of 1–199 characters,
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`), then reads it
back to verify the written bytes match, decode to the same line, and carry no
trailing newline.
