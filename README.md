# Reproducing data in "Clinical utility and advances of liquid biopsy in hypopharyngeal carcinoma: a systematic review and meta-analysis" with a random number generator

## Summary

- Table I ("Characteristics of the studies included") lists 24 studies. Its **Positive** column (24 of 24 cells) equals the output of Python's `random` module after `random.seed(42)`, scaled as `6.66 + 27.5 * u`.
- Its **Negative** column (19 of 24 cells) equals NumPy's `np.random.seed(42)` stream, scaled as `66.46 + 26.89 * u`. Five Negative cells differ and are listed under "Not explained".
- The paper presents both columns as characteristics extracted from published studies ("Positive rates varied from 7.4% to 31.2%, while the negative rates varied from 67% to 93.2%"). It does not say they were simulated.
- Table I is also at odds with the text: the 24 sample sizes sum to 1617 against "933 patients", and five of the 24 studies are dated before the stated "2015 and 2025".

## Paper

Jing Liang, Yilang Wang, Liangyu Zou, Jianing Zhang, Lianhe Li. "Clinical utility and advances of liquid biopsy in hypopharyngeal carcinoma: a systematic review and meta-analysis". *Acta Otorhinolaryngologica Italica* 2026, 46(5), 337-348.
DOI: [10.14639/0392-100X-A1729](https://doi.org/10.14639/0392-100X-A1729) · [Europe PMC (PMC13726675)](https://europepmc.org/article/PMC/PMC13726675)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table I, "Characteristics of the studies included.", has one row per included study and the columns Study, Country, N, Stage (I-II) (n), Stage (III-IV) (n), Diagnostic method, Positive, Negative, and Quality assessment score. The transcription is `Acta-Otorhinolaryngologica-Italica-2026-PMC13726675-10.14639--0392-100x-a1729-liquid-biopsy-studies.csv`; it was made from the article XML and agrees with the PDF text of page 5.

What the paper says about it:

- Results: "The 24 studies included were published between 2015 and 2025 and were from China, Japan, Australia and The Netherlands ( Tab. I )." and "Positive rates varied from 7.4% to 31.2%, while the negative rates varied from 67% to 93.2%."
- Results: "After full-text screening, 24 eligible studies were finally included that involved 933 patients ( Fig. 1 )."
- Discussion: "Although Table I summarises the basic characteristics of the included studies, several noteworthy patterns deserve explicit clarification."
- Methods: "The methodological quality of eligible studies was evaluated using the QUADAS-2 tool". The article has no data availability statement, and the Methods, captions and notes say nothing about simulated, random or generated values; the only "random" in the text is the random-effects model.

## Finding

The program below generates both columns (rounded to one decimal, as printed). It is complete and runs as it stands.

```python
import random
import numpy as np

# Positive (%), one value per study, Table I row order
random.seed(42)
positive = [round(6.66 + 27.5 * random.random(), 1) for _ in range(24)]

# Negative (%), one value per study, Table I row order
np.random.seed(42)
negative = np.round(66.46 + 26.89 * np.random.random_sample(24), 1)

print(positive)
print(negative.tolist())
```

- **Positive:** the first 24 draws (stream positions 0-23) of Python's `random` after `random.seed(42)`, one per row in table order, mapped to the interval [6.66, 34.16). All 24 printed values equal the generated value at the printed precision. Two cells are printed without a decimal ("9", "16"); they are counted at integer precision, see "Not explained".
- **Negative:** the first 24 draws of `np.random.seed(42)`, one per row in table order, mapped to [66.46, 93.35). 19 of the 24 printed values equal the generated value; the other five do not.
- Both maps were fitted to the printed values, so the evidence is the fit itself: a two-constant map reproduces 24 (and 19) printed values to within half the last digit when the draws are taken in stream order (observation 6 below).
- The other columns (N, the two stage counts, quality score) are not reproduced by any generator in the screen (`screen/`), and the stage and quality columns are small integers where a chance match is easy.
- The paper does not say the values were simulated or randomly generated.

Run `python replay.py`. It writes `compare.csv` and prints, as its last line:
`43 of 43 claimed cells (Positive 24, Negative 19) reproduced exactly at the printed precision.`

## Published vs generated values

Generated values are rounded to one decimal; `compare.csv` holds the exact output and the difference. † marks the five Negative cells that are not reproduced and not claimed.

<table>
<tr><th rowspan="2">#</th><th rowspan="2">Study</th><th colspan="2">Positive</th><th colspan="2">Negative</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>Xu, 2019</td><td>24.2</td><td>24.2</td><td>76.5</td><td>76.5</td></tr>
<tr><td>2</td><td>Yang, 2024</td><td>7.3</td><td>7.3</td><td>92</td><td>92.0</td></tr>
<tr><td>3</td><td>Wu, 2021</td><td>14.2</td><td>14.2</td><td>86.1</td><td>86.1</td></tr>
<tr><td>4</td><td>Poel, 2020</td><td>12.8</td><td>12.8</td><td>82.6</td><td>82.6</td></tr>
<tr><td>5</td><td>Zhang, 2024</td><td>26.9</td><td>26.9</td><td>70.7</td><td>70.7</td></tr>
<tr><td>6</td><td>Wang, 2020</td><td>25.3</td><td>25.3</td><td>76.5</td><td>70.7 †</td></tr>
<tr><td>7</td><td>Liu, 2023</td><td>31.2</td><td>31.2</td><td>69</td><td>68.0 †</td></tr>
<tr><td>8</td><td>Wang, 2018</td><td>9</td><td>9.1</td><td>89.8</td><td>89.8</td></tr>
<tr><td>9</td><td>Zhang, 2016</td><td>18.3</td><td>18.3</td><td>82.6</td><td>82.6</td></tr>
<tr><td>10</td><td>Gao, 2022</td><td>7.5</td><td>7.5</td><td>85.5</td><td>85.5</td></tr>
<tr><td>11</td><td>Xu, 2019</td><td>12.7</td><td>12.7</td><td>67</td><td>67.0</td></tr>
<tr><td>12</td><td>Tian, 2015</td><td>20.6</td><td>20.6</td><td>92.5</td><td>92.5</td></tr>
<tr><td>13</td><td>Kikkawa, 2014</td><td>7.4</td><td>7.4</td><td>88.8</td><td>88.8</td></tr>
<tr><td>14</td><td>Hu, 2024</td><td>12.1</td><td>12.1</td><td>72.2</td><td>72.2</td></tr>
<tr><td>15</td><td>Kikkawa, 2010</td><td>24.5</td><td>24.5</td><td>71.3</td><td>71.3</td></tr>
<tr><td>16</td><td>Meng, 2022</td><td>21.6</td><td>21.6</td><td>69.7</td><td>71.4 †</td></tr>
<tr><td>17</td><td>Wu, 2023</td><td>12.7</td><td>12.7</td><td>74.6</td><td>74.6</td></tr>
<tr><td>18</td><td>Feng, 2011</td><td>22.9</td><td>22.9</td><td>80.6</td><td>80.6</td></tr>
<tr><td>19</td><td>Liu, 2020</td><td>28.9</td><td>28.9</td><td>78.1</td><td>78.1</td></tr>
<tr><td>20</td><td>Fukumoto, 2014</td><td>6.8</td><td>6.8</td><td>74.3</td><td>74.3</td></tr>
<tr><td>21</td><td>Lin, 2021</td><td>28.8</td><td>28.8</td><td>82.9</td><td>82.9</td></tr>
<tr><td>22</td><td>Li, 2022</td><td>25.9</td><td>25.9</td><td>74.2</td><td>70.2 †</td></tr>
<tr><td>23</td><td>Wei, 2023</td><td>16</td><td>16.0</td><td>74.3</td><td>74.3</td></tr>
<tr><td>24</td><td>Kinoshita, 2013</td><td>10.9</td><td>10.9</td><td>76.5</td><td>76.3 †</td></tr>
</table>


## Supporting observations

Output of `python checks.py`:

1. **Ranges.** The text gives positive rates "7.4% to 31.2%" and negative "67% to 93.2%"; the table's Positive column runs from 6.8 (Fukumoto, 2014) to 31.2 and its Negative column from 67.0 to 92.5. The text gives quality scores "ranging from 1 to 14"; the table has a 0 (Zhang, 2016).
2. **Sample size.** The 24 N values sum to 1617; the Results say the studies "involved 933 patients".
3. **Years.** The text says the studies "were published between 2015 and 2025"; the table lists 2010 to 2024, and five rows are dated before 2015.
4. **Stage columns.** Of 19 rows that give both stage counts, 18 add up to N; Zhang, 2016 gives 36 + 17 = 53 against N = 43.
5. **Positive + Negative.** The two columns sum to between 79.7 and 113.1 per study and never to 100, so they are not complementary percentages of the same denominator.
6. **Whole-number counts.** Positive as a percentage of N corresponds to a whole number of patients in only 4 of 24 rows (Wang 2018, Fukumoto 2014, Wei 2023, Kinoshita 2013). The denominator may not be N, so this is only a check.
7. **How unusual is 19 of 24.** Shuffling the printed Negative values 100 times and running the same search over (low, high) maps gives at most 4 matching rows (median 2); the real column gives 18 on the same 0.02 grid (19 on the finer 0.01 grid used for the claim).

## Not explained

- **Positive, Wang 2018:** printed "9"; the generated value is 9.05, which rounds to 9.1 at one decimal (difference 0.0508, just over the 0.05 half-step). It is counted as reproduced only at integer precision. Taking this cell out leaves 23 of 23 reproduced at one decimal; "16" (Wei 2023, generated 16.02) is unaffected.
- **Negative, five rows:** Wang 2020 (printed 76.5, generated 70.65), Liu 2023 (69, 68.02), Meng 2022 (69.7, 71.39), Li 2022 (74.2, 70.21) and Kinoshita 2013 (76.5, 76.31). Two of them print 76.5, the value printed in row 1. These might be values entered or edited separately, or a different stream position; none of the nearby alternatives was verified.
- **Negative map is not round.** The constants 66.46 and 93.35 are those that reproduce the most rows; a rounder pair does not. The text's upper bound of 93.2 is not reached by the 24 generated values (largest 92.54).
- **Other columns** (N, Stage I-II, Stage III-IV, Quality assessment score): no generator matched them; the screened transcription is in `screen/`.
- **Text versus table** (observations 1-4): the table values, not the text, are what reproduce. Why the text and table differ is not known.

## Open checks

- Whether the cited studies report these Positive and Negative rates (the 24 source papers were not consulted).
- Whether an earlier version of this review, a preprint or a thesis exists; none was looked for beyond the open-access article.
- Whether the five unmatched Negative rows match a different stream position or a second seed.

## Technical notes

- Python's `random.seed(42)` initialises MT19937 with `init_by_array`; `random()` combines two 32-bit outputs as `(a >> 5, b >> 6)` into a 53-bit double. NumPy's `np.random.seed(42)` uses `init_genrand` and builds `random_sample` doubles from two 32-bit outputs the same way, so the two streams differ even though both use seed 42.
- Positive uses stream positions 0-23 of the Python stream, Negative positions 0-23 of the NumPy stream. A screen of the numeric columns of Table I with `rngdetect screen` (CPU, saved in `screen/`) found the Positive match (Python `random`, seed 42, 24 values) and a NumPy seed 42 match on Negative rows 8-15; the rest of the Negative match was found by fitting the map to every row.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, article PDF, 2026-11-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | https://pmc-oa-opendata.s3.amazonaws.com/PMC13726675.1/PMC13726675.1.pdf [page 5], column 'p5 col@x411 y166' | `random.seed(42)`, then 24 × `6.66 + 27.5 * random.random()` | — | 0–23 | 24 of 24 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `Acta-Otorhinolaryngologica-Italica-2026-PMC13726675-10.14639--0392-100x-a1729-liquid-biopsy-studies.csv` | Table I as published |
| `replay.py` | regenerates Positive and Negative, compares each cell, writes `compare.csv` |
| `compare.csv` | published, generated and difference for every Positive and Negative cell |
| `checks.py` | consistency checks that need no generator |
| `screen/` | the numeric columns of Table I as screened and the screen's saved result |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This work was supported by the Liaoning Natural Science Foundation Program (No. 2019-ZD-0901) and the Liaoning Provincial Natural Science Foundation (No. 2024-MS-290)."
