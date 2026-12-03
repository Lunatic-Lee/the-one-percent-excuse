# The One Percent Excuse

[![make.fun · u-pad1221-the-one-percent-excuse-81abf91a](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/Lunatic-Lee/the-one-percent-excuse/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/Lunatic-Lee/the-one-percent-excuse/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)

## The entry

The excuse a laptop gives as it dies at one percent battery — the laptop itself speaking, one line, 91 characters:

> I held on at one percent longer than your New Year's resolutions ever did — you're welcome.

## How it works

`main.py` holds the line in an `ENTRY` constant, checks it against the bounty gate (non-empty, not only whitespace, no leading/trailing whitespace, single line, at most 200 characters, exactly 91 characters), writes it as UTF-8 to `/output/entry.txt`, sets the file mode to `0644`, then reads it back and verifies it is byte-for-byte identical with mode `0644`.

## Run it

```bash
python3 main.py
```
