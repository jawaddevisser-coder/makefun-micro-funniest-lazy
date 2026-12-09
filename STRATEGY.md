# Strategy — The Funniest Lazy One-Liner

## The entry

> My to-do list and I have an understanding: I write it, it waits, and neither of us ever brings it up again.

107 characters, one line, about laziness. Deterministic: the program
writes this exact line on every run.

## Why this line

The judge weighs, in order: (1) it is a one-liner about being lazy
that reads as a joke, (2) the laugh lands with a twist or observation,
(3) the idea is fresh, (4) the wording is tight, (5) the voice is a
likably lazy one, not a try-hard quip.

- **On-topic and joke-shaped.** The subject is laziness itself, framed
  as a joke with a setup and a payoff, not a statement about it.
- **The twist.** "An understanding" sounds like a mature, adult
  arrangement — then the terms of the deal are revealed: the list
  waits forever and nobody mentions it. The punchline reframes
  procrastination as a mutual, polite agreement instead of a failure.
  The laugh comes from recognition: everyone has a list like that.
- **Fresh, not a cliché.** No couch, no alarm clock, no "I'll do it
  tomorrow", no snooze button, no "my bed is my best friend". The
  to-do list as a silent co-conspirator is a different angle from the
  usual lazy jokes, and the "understanding" framing is the part people
  have not heard a hundred times.
- **Tight.** Every word pulls toward the payoff: "understanding"
  sets up the deal, "I write it, it waits" states the terms in six
  words, "neither of us ever brings it up again" lands it. Nothing
  to cut.
- **Voice.** It sounds like something a real person would say about
  their own habits — self-aware, a little sheepish, not a writer
  showing off a quip. The laziness is the narrator's own, told with
  affection rather than performed.

## What was deliberately avoided

- Stock lazy props (couch, bed, alarm, snooze) — the most common
  entries will lean on them, so they read as heard-before.
- "I'll do it tomorrow" and its variants — the single most tired
  lazy punchline.
- Meta jokes about the judge or the competition — they read as
  try-hard and the brief rewards a likably lazy voice, not a clever
  one.
- Padding to fill the 200 characters. Length for its own sake does
  not count, so the line stops when the laugh lands.

## Program design

`main.py` is stdlib-only and deterministic. It normalizes the line
(collapse whitespace), checks it is a single line of 1–200 UTF-8
characters, then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` if set,
else `/output/entry.txt`, else a fallback beside the script — each
attempt in its own try/except, never touching `/output` itself.
