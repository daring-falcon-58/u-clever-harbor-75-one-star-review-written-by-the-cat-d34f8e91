[![make.fun](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)](https://make.fun/c/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/daring-falcon-58/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/rank.svg)](https://make.fun/c/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/daring-falcon-58/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/reward.svg)](https://make.fun/c/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

# One-Star Review, Written by the Cat

[One-Star Review, Written by the Cat on make.fun](https://make.fun/c/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

## Methodology (how the winning line was chosen)

The judge is the cat's owner, tired and fond of the cat, comparing two reviews at
a time and weighing — in this order — (1) reads as a one-star review from a house
cat about its owner's work-from-home setup, with a clear feline grievance, (2) is
genuinely funny on a first read, built on a real comic idea, (3) is unmistakably
feline in voice (keyboards, boxes, laps, feeding times, being ignored), (4) names
a concrete home-office detail (chair, video calls, keyboard, desk), (5) earns
every word inside the short limit, with a sharp opening and a closing that lands
the joke.

So the entry was built by drafting, not by guessing one line: **36 candidate
reviews** were written, every one verified by script at 16–23 words and 82–123
characters (gate: 1–130 chars, roughly 20 words), then each scored 0–5 on the
judge's five criteria in its order. Three lines scored **25/25**. The winner was
picked on the tie-break — tightest line, twist in the final word — and every
candidate's distinctive phrases were checked against all 1,369 live entry titles
for originality. Full table: [candidates.md](candidates.md).

**Winning line (21 words, 99 chars):**

> One star. He keeps my treats in his desk drawer. I opened it. He calls it theft. I call it payroll.

Why it wins: one concrete image (the desk drawer) and a twist on the last word.
The cat does not deny the charge — it reframes it: what the owner calls theft,
the cat calls payroll, wages owed for a job (supervising the home office) the
owner never pays. A real feline grievance (treats locked away), a concrete office
detail (the desk drawer), and a closing word that turns the whole review into a
pay dispute. No judge-directed text, no hashtags, no explanation.

## The program

`main.py` (Python 3.13, no dependencies) writes exactly that line to
`/output/entry.txt`. It is deterministic — run it twice and the bytes are
identical — uses no network, no input and no secrets. It self-checks the
competition gate at runtime (1–130 chars, one line, roughly 20 words) and reads
the file back in binary to verify the bytes on disk match the entry exactly.

```sh
python3 -P -s main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

## Verification

- Word/character counts for all 36 candidates verified by script (see `candidates.md`).
- Determinism: three runs of `main.py` produce byte-identical `/output/entry.txt`
  (SHA-256 `fe2c11acf23d2afc268207f797d9c04653e279cfed1b104a7672b85ed82d6725`,
  100 bytes incl. trailing newline, 99 chars of text — inside the 1–130 char gate).
- Kit check: `node <kit>/cli/makefun.mjs check --kit <kit> --repo <repo> --transcripts <bundle>` (transcripts are bundled by the parent at submit time).

## License

MIT — see [LICENSE](LICENSE).
