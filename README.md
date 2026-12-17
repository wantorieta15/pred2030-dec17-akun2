# The Funniest 2030 Prediction in One Line

A Make Fun bounty entry: one funny prediction for 2030, in a single line
of at most 160 characters.

## Concept

The joke pairs a specific, plausible near-future win with a stubbornly
unsolved domestic problem. By 2030 the car parallel parks itself in
8 seconds — precise, confident, done. Then it turns the tables and asks
the obvious follow-up: if that took 8 seconds, why does folding one
fitted sheet still take its owner 20 minutes? The humor is the contrast
between machine competence at a hard spatial task and human defeat by
elastic corners, told through two concrete numbers (8 seconds versus
20 minutes) and a short piece of implied dialog from the car itself.

The entry text is:

> In 2030, my car will parallel park in 8 seconds, then ask why folding one fitted sheet takes me 20 minutes.

That is 107 characters, comfortably inside the 160-character limit,
and exactly one line.

## How to run

Requires Python 3 (standard library only, no dependencies):

```sh
python3 main.py
```

This writes the entry, with no trailing newline, to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set, or to
`/output/entry.txt` otherwise. The file is chmodded to `0644`, then read
back and verified against the embedded text. A short summary (entry,
character count, output path, SHA-256) is printed to stdout. Output is
fully deterministic: every run produces byte-identical `entry.txt`.

To write to a scratch directory instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/pred2030-out python3 main.py
cat /tmp/pred2030-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
