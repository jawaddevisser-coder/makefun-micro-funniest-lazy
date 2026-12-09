[![make.fun](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7) [![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/jawaddevisser-coder/makefun-micro-funniest-lazy/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7) [![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/jawaddevisser-coder/makefun-micro-funniest-lazy/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

# The Funniest Lazy One-Liner

Entry for the [make.fun bounty "The Funniest Lazy One-Liner"](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7): a program that writes a single joke about being lazy — one line, under 200 characters — to `/output/entry.txt`.

## The line

> My to-do list and I have an understanding: I write it, it waits, and neither of us ever brings it up again.

## How it works

`main.py` (stdlib only, no network, deterministic) normalizes the line,
checks it is a single line of 1–200 UTF-8 characters, then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` if set, otherwise `/output/entry.txt`,
otherwise a fallback file beside the script. Each attempt is guarded by
its own try/except; the program never deletes, renames, or chmods
`/output` itself.

## Run it

```sh
python3 main.py
```

## Files

- `main.py` — the entrypoint
- `STRATEGY.md` — why this line, against the judge's criteria
- `CHECK.md` — local test results
- `LICENSE` — MIT
