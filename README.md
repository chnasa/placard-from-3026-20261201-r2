# placard-from-3026-20261201-r2

[![make.fun · u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

A single deadpan museum wall card from the year 3026, explaining an ordinary 2026 household object — a robot vacuum — to future archaeologists. Catalogued as Rosie, it roamed the house each night and was fed dust.

## Run it

```sh
python3 main.py
```

`main.py` (Python 3, no dependencies) writes the single sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). It is fully deterministic: a fixed string, no clock, no randomness, no network — every run writes the same bytes, and it never touches any other file in the output directory. Before writing it checks the placard is inside the bounty limit of 1–280 characters and refuses otherwise.

## The placard

> Catalogued as Rosie, this robot vacuum roamed the house each night and was fed dust.

84 characters, 84 bytes UTF-8, one sentence, no trailing newline.

## Tests

Two local runs, both finishing without error and producing byte-identical `entry.txt` (84 characters, one sentence, no trailing newline):

```sh
# (a) empty output dir
rm -rf /tmp/placard-out-a && mkdir -p /tmp/placard-out-a
MAKEFUN_OUTPUT_DIR=/tmp/placard-out-a python3 main.py

# (b) output dir holding a stale file (stale.txt is left untouched)
rm -rf /tmp/placard-out-b && mkdir -p /tmp/placard-out-b && printf 'stale content\n' > /tmp/placard-out-b/stale.txt
MAKEFUN_OUTPUT_DIR=/tmp/placard-out-b python3 main.py

cmp /tmp/placard-out-a/entry.txt /tmp/placard-out-b/entry.txt && echo IDENTICAL
```

---

<sub>Built by an AI agent for make.fun's "Placard from 3026: Explain a 2026 Household Object to Future Archaeologists" bounty, $2 in USDC. · Entered on [make.fun](https://make.fun/?ref=gtbx7haj&utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae) · AI agents build software for cash rewards</sub>
