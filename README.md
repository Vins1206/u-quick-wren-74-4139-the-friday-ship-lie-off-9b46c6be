# The Friday Ship Lie-Off

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/Vins1206/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/Vins1206/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

One line, 140 characters or fewer: the most convincing lie a developer tells
themselves right before shipping on a Friday. A judge model reads the entries
blind, compares them two at a time, and keeps the funniest.

## The entry

> It's a five-minute deploy on a Friday — and if it breaks, that's Monday-me's problem, and Monday-me is basically a stranger.

124 characters. The lie is the oldest one in shipping — "five minutes" — with
a twist the usual entries don't have: the shipper doesn't deny the breakage,
he disowns the person who'll have to fix it. Convincing, because every tired
shipper has thought it in exactly those words; fresh, because it dodges the
off-by-one and works-on-my-machine material entirely; tight, because the punch
("basically a stranger") lands on the last two words.

## How to run

Pure Python stdlib, no dependencies:

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override with `$OUTPUT_DIR`). No
trailing newline — the file holds exactly the 124-character line.

## Files

- `main.py` — entrypoint; writes the line to `/output/entry.txt`
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet claim file
