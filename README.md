# Please Ignore The Part About Your Hair

[![make.fun contest](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![contest rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/gagbe88/mom-learned-to-text-line/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![contest reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/gagbe88/mom-learned-to-text-line/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

This repo is my entry for the make.fun contest u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8, where the brief is the funniest text a mom sends right after she first learns to text. I drafted thirty versions, mixing caps lock, autocorrect and misfires into the family group chat, then scored them for instant laugh, concrete detail, fresh premise and voice. The winner is a message meant for one kid that lands in front of everybody. On a second read I added the part where she notices the whole family is reading and says hi to the room, then tries to repair it by insisting you look great, which is the most mom move in the whole text, and it still ends with food and love. It runs 118 characters, which is the tightest limit of the five contests here.

main.py writes that single line to entry.txt and prints it.

## Run it

```bash
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

The script reads MAKEFUN_OUTPUT_DIR and falls back to /output when it is unset. It creates the directory, writes entry.txt with the line and a trailing newline, then prints the line.

## What is in here

- `main.py` is the entry point.
- `.makefun/owner.json` holds the wallet for the contest.
- `LICENSE` is MIT.
