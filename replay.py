"""Regenerate the Positive and Negative columns of Table I in Liang et al., "Clinical utility and
advances of liquid biopsy in hypopharyngeal carcinoma: a systematic review and meta-analysis",
Acta Otorhinolaryngologica Italica 2026 (https://doi.org/10.14639/0392-100X-A1729).

Positive: Python's `random` module, random.seed(42), draws 0-23:  6.66 + 27.5 * u
Negative: NumPy's legacy generator, np.random.seed(42), draws 0-23: 66.46 + 26.89 * u
          (only the rows listed in NEGATIVE_ROWS are claimed; the other five are reported, not claimed)

A cell counts as reproduced when the printed value equals the generated one at the printed
precision, i.e. |published - generated| <= half the last printed digit (0.05 for "24.2", 0.5 for "9").

Run:  python replay.py      (needs only numpy; exits non-zero if a claimed cell does not reproduce)
"""

import csv
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"      # published minus generated

# --- the generating recipe --------------------------------------------------------------
random.seed(42)
u_pos = np.array([random.random() for _ in range(24)])
positive = 6.66 + 27.5 * u_pos

np.random.seed(42)
u_neg = np.random.random_sample(24)
negative = 66.46 + 26.89 * u_neg

# Negative rows (0-based) claimed as reproduced; rows 5, 6, 15, 21 and 23 do not match
NEGATIVE_ROWS = [0, 1, 2, 3, 4, 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 22]

# --- compare with the published table -----------------------------------------------------
rows = list(csv.DictReader(open(next(HERE.glob("*-liquid-biopsy-studies.csv")), encoding="utf-8")))
assert len(rows) == 24


def tol(text):
    """Half of the last printed digit."""
    dec = len(text.split(".")[1]) if "." in text else 0
    return 0.5 * 10 ** -dec + 1e-9


out, tally = [], {"Positive": [0, 0], "Negative": [0, 0]}
unclaimed = []
for i, r in enumerate(rows):
    line = {"row": i + 1, "Study": r["Study"]}
    for col, gen in (("Positive", positive), ("Negative", negative)):
        p, g = float(r[col]), float(gen[i])
        ok = abs(p - g) <= tol(r[col])
        claimed = col == "Positive" or i in NEGATIVE_ROWS
        if claimed:
            tally[col][1] += 1
            tally[col][0] += ok
        elif not ok:
            unclaimed.append((r["Study"], col, r[col], g))
        line[f"{col}_published"] = r[col]
        line[f"{col}_generated"] = repr(g)
        line[f"{col}_diff"] = sci(p - g)
    out.append(line)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for col, (k, n) in tally.items():
    print(f"{col}: {k} of {n} claimed cells reproduced at the printed precision")
print(f"Not claimed and not reproduced ({len(unclaimed)}): "
      + "; ".join(f"{s} {c} printed {p}, generated {g:.2f}" for s, c, p, g in unclaimed))
ok = sum(k for k, _ in tally.values())
n = sum(m for _, m in tally.values())
print(f"\n{ok} of {n} claimed cells (Positive 24, Negative {tally['Negative'][1]}) reproduced exactly at the printed precision.")
sys.exit(0 if ok == n else 1)
