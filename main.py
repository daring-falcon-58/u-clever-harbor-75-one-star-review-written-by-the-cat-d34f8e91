# One-Star Review, Written by the Cat — make.fun entry (program/v1, python3.13).
# Writes exactly one line of plain text to /output/entry.txt:
# a one-star review, in the voice of a house cat, of its owner's
# work-from-home setup. Deterministic: same bytes on every run.
# No network, no input, no secrets.
#
# Picked line (see candidates.md for the 36-candidate score table):
#   "One star. He keeps my treats in his desk drawer. I opened it.
#    He calls it theft. I call it payroll."
# 99 chars, 21 words — inside the sealed gate (1-130 chars, ~20 words).
# The twist lands on the last word, "payroll": the cat reframes its
# treat-theft as wages owed. One concrete image (desk drawer), feline
# grievance (treats locked away), concrete office detail (desk drawer).
import os
import sys

LINE = "One star. He keeps my treats in his desk drawer. I opened it. He calls it theft. I call it payroll."

# Competition gate (see competition.yaml / RULES.txt): 1-130 chars, one line.
if not 1 <= len(LINE) <= 130:
    raise SystemExit(f"entry length {len(LINE)} outside gate 1-130 chars")
# The sealed gate counts characters of the UTF-8 text, so check the encoded
# bytes too (identical here — the line is ASCII — but the check must hold
# for the bytes the judge actually reads, not just the str length).
if not 1 <= len(LINE.encode("utf-8")) <= 130:
    raise SystemExit("entry bytes outside gate 1-130")
if "\r" in LINE or "\n" in LINE:
    raise SystemExit("entry must be exactly one line")
WORD_COUNT = len(LINE.split())
# Brief says "roughly 20 words"; 21 is inside that band.
if not 15 <= WORD_COUNT <= 25:
    raise SystemExit(f"entry has {WORD_COUNT} words, outside the ~20-word band")

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(OUT_DIR, exist_ok=True)
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")
with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
os.chmod(OUT_PATH, 0o644)

# Write-back verification: the bytes on disk must be exactly the entry.
with open(OUT_PATH, "rb") as f:
    written = f.read()
if written != (LINE + "\n").encode("utf-8"):
    raise SystemExit("entry.txt on disk does not match the entry exactly")
