# The Alarm Clock Went on Strike

[![make.fun competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/berkahmuse/makefun-0711b-alarm-b2/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/berkahmuse/makefun-0711b-alarm-b2/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)

Entry for the make.fun bounty [The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496).

## Idea

The alarm clock is not broken; it is a traumatised employee. After hundreds of snooze-button assaults and being thrown into the wall, its union calls a 7 a.m. strike — so it silently witnesses the oversleeping and takes notes for HR. One line, in the alarm clock's own first-person voice.

## Run

```sh
python3 -P -s main.py
```

This deterministically writes the single line (147 characters, plus a trailing newline) to `/output/entry.txt`, falling back to `./entry.txt` when `/output` is not writable. Standard library only, no network, no randomness.
