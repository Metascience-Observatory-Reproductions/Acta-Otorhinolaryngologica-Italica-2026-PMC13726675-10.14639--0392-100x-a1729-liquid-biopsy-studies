"""Consistency checks on Table I that need no generator (plus one permutation test of the
Negative-column match).  Run:  python checks.py   (needs numpy)"""

import csv
import random
import re
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(next(HERE.glob("*-liquid-biopsy-studies.csv")), encoding="utf-8")))
pos = [float(r["Positive"]) for r in rows]
neg = [float(r["Negative"]) for r in rows]
N = [int(r["N"]) for r in rows]
qual = [int(r["Quality assessment score"]) for r in rows]
year = [int(re.search(r"\d{4}", r["Study"]).group()) for r in rows]

print("1. Ranges stated in the Results/Discussion versus Table I")
print("   text: positive 7.4-31.2, negative 67-93.2, quality 1-14, studies published 2015-2025, 933 patients")
print(f"   table: positive {min(pos)}-{max(pos)}, negative {min(neg)}-{max(neg)}, quality {min(qual)}-{max(qual)}, "
      f"years {min(year)}-{max(year)}, sum of N = {sum(N)}")
print("   studies dated before 2015:", ", ".join(r['Study'] for r, y in zip(rows, year) if y < 2015))

print("\n2. Stage columns versus N (rows that give both stage counts)")
bad = [(r["Study"], r["N"], r["Stage (I-II) (n)"], r["Stage (III-IV) (n)"]) for r in rows
       if r["Stage (I-II) (n)"] != "NS" and int(r["Stage (I-II) (n)"]) + int(r["Stage (III-IV) (n)"]) != int(r["N"])]
n_stage = sum(r["Stage (I-II) (n)"] != "NS" for r in rows)
print(f"   {n_stage} rows give stage counts; {len(bad)} do not add up to N: {bad}")

print("\n3. Positive + Negative per study (if they were complementary rates they would be 100)")
s = [round(p + n, 1) for p, n in zip(pos, neg)]
print(f"   range {min(s)}-{max(s)}; {sum(abs(x - 100) < 0.05 for x in s)} of 24 equal 100")

print("\n4. Is Positive (% of N) a whole number of patients?  (the denominator may not be N; reported as a check only)")
hits = []
for r in rows:
    dec = len(r["Positive"].split(".")[1]) if "." in r["Positive"] else 0
    ks = [k for k in range(int(r["N"]) + 1) if abs(100 * k / int(r["N"]) - float(r["Positive"])) <= 0.5 * 10 ** -dec + 1e-9]
    if ks:
        hits.append((r["Study"], r["N"], r["Positive"], ks))
print(f"   {len(hits)} of 24 rows have a whole-number count at the printed precision: {hits}")

print("\n5. Negative column: rows that do not match, and what the stream gives there")
np.random.seed(42)
un = np.random.random_sample(24)
g = 66.46 + 26.89 * un
for i in (5, 6, 15, 21, 23):
    print(f"   row {i + 1} {rows[i]['Study']}: printed {neg[i]}, generated {g[i]:.2f}")
print(f"   rows 6 and 24 print 76.5, the same as row 1, whose generated value is {g[0]:.2f}")
print(f"   maximum of the 24 generated Negative values: {g.max():.2f} (text says the negative rates reach 93.2)")

print("\n6. How unusual is 19 of 24?  Shuffle the 24 printed Negative values 100 times and give each shuffle")
print("   the same search over (low, high) pairs on a 0.02 grid; best number of rows within the half-step 0.05")
print("   (the real column has 19 on the 0.01 grid; its best on the 0.02 grid is shown too)")
lo = np.arange(65, 68.001, 0.02)[:, None, None]
hi = np.arange(92, 95.001, 0.02)[None, :, None]
grid = lo + (hi - lo) * un[None, None, :]


def best(vals):
    return int((np.abs(grid - np.asarray(vals)) <= 0.05 + 1e-9).sum(axis=2).max())


rng = random.Random(0)
real = best(neg)
perm = []
for _ in range(100):
    v = neg[:]
    rng.shuffle(v)
    perm.append(best(v))
print(f"   real column: {real}; shuffled columns: min {min(perm)}, median {int(np.median(perm))}, max {max(perm)}")
