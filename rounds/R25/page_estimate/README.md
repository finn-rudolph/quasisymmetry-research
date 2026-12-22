# How long would a written proof of `QS.Rigidity` be?

| Step (as in the paper's overview) | Pages | Range | Machine checks used |
|---|---:|---:|---|
| 1. The axis is a circle | **440** | 330–600 | all of them (below) |
| 2. Axisymmetry near the axis | **60** | 45–90 | none |
| 3. Extension through U | **100** | 75–150 | none |
| Total | **600** | 450–820 | |

A page has 450 words of running text (11 pt `amsart`). Formulas count with the space they take when typeset. In the
paper's own layout (12 pt, A4, `fullpage`) multiply by 0.8, which gives 480 pages. The ranges are my judgment.

**Against the paper (270 pages, step 1: 200).** The difference comes from the method, not from the new ending. The
paper's figure matches [the overview, p. 6](../../R24/Q1_proof_overview/Q1_proof_overview.tex#L417), which typesets the
lane texts as they stand, on denser pages: 12 + 47 + 59 + 82 = 200 for the circle, 46 for the rotation. That it comes
from there is inferred, and so is that the other 24 are the later continuation across surfaces of constant strength. Those texts leave many steps to
the reader and to programs. In my layout the texts needed now have 202 + 32 + 55 pages before any expansion.

**The new ending** changed step 1 by about 0 ± 5 pages. About 19 pages retired (moving part of 23, level six of 25, 26,
29) and about 22 came in (19π, 23F, 23H, 26C, 25F, a third bounded end, 29′). In Lean 4,830 hand-written lines left and
4,995 came in. Only the files that are not shared by both endings shrank: from 158 MB, mostly generated, to 9 MB.

## Statements

"Text" and "Lean" are the two routes below. Shared Lean code counts at its first use, so read rank one and 20–22
together. "Checks" are generated data files / uses of `decide +kernel`.

| Step 1 | Statements (pages) | Text | Lean | Checks |
|---|---|---:|---:|---:|
| Definitions, inner solid, angles, action, ranks | common 4, B1 2, B2 1, B3 1, 01 3, 02 1, 03 3, 04 1, 05 2, 06 4, 07 2, 08 1 | 25 | 19 | – |
| Rank zero | 09 6, 10 13, 11 1 | 20 | 29 | – |
| Rank one | 12 7, 13 34, 14 16, 15 12, 16 1 | 70 | 195 | 139 / 445 |
| Rank two: disk and rows | 17 4, 18 4, 19 8 | 16 | 8 | – |
| Rank two: particular solutions | 20 68, 21 68, 22 3 | 138 | 85 | 11 / 480 |
| Rank two: early and cubic waves | 24 15, 25E and 25C 80, 25F 1, 26C 3, 26′ 3, 27 12, 28 48 | 163 | 138 | 15 / 509 |
| Rank two: new ending | 19π 6, 23F and 23H 8, 23K 3, 29′ 3, 30 2 | 22 | 11 | 35 / 632 |
| **Sum** | | **454** | **486** | 200 / 2,066 |

| Step 2 | Statements (pages) | Text | Lean |
|---|---|---:|---:|
| Formal rotation, ranks one and two, assembly | 36 5, 37 9, 38 7, 40 2 | 22 | 13 |
| Rank zero | 39 48 | 48 | 36 |
| **Sum** | | **70** | **49** |

| Step 3 | Statements (pages) | Text | Lean |
|---|---|---:|---:|
| Regular tori | 31 4, 32 5, 33 5, 34 25, 35 1, 41 2 | 41 | 24 |
| Surfaces of constant strength (B4) | translation, assembly, varying side 9, finite order 15, infinite order 33, join 9 | 67 | 45 |
| Helicity, profile, assembly | 42 and B5 4, B6 1, `Rigidity` 4 | 9 | 1 |
| **Sum** | | **117** | **70** |

Step 2 also uses 31–33 (13 pages). I count them in step 3, where the paper describes them.

**Kinds of checks** ([CALCULATIONS](../../../lean-pressure/CALCULATIONS.md)): the pressure rows equal the output of 19's
recursion; weight bounds, leading forms and series to a fixed order; ranks and pivots; final eliminations (eight Bézout
identities in 21, Sylvester tests in 25E and 25C, four integer certificates in 23F, 23H and 26C); three polynomials with
388, 496 and 90 terms in 19π. The pages include the text that says what is checked and why it suffices.

## Method

**Text.** [estimate.py](estimate.py) lists the source passages of every statement and the share that the present
argument needs, reduced where Lean found a shorter way (13, 14, 20, 28, 34). [measure.py](measure.py) typesets them.
Terse lane text is then multiplied by 2.1 (1.6–2.8), fuller text by 1.7, near-article text by 1.3, step-by-step text by
1.05. The factor 2.1 rests on three passages that I wrote out in full ([calibration.tex](calibration.tex): 2.5, 2.5,
2.75) and on texts that later lanes expanded (2.1 for six passages, 1.7 for B4.5). About 29 pages are direct guesses.

**Lean.** [route2.py](route2.py) counts 370,000 hand-written lines. Statements with a complete text give 530 lines a page
for algebra and 830 for geometry and estimates. Step 1 agrees with the text route (with one common rate it would be
351). Steps 2 and 3 come out 30–40 % lower. One reason is that Lean shares the tests of 34 with the isodynamic joins.
Another is that B4.5 has a complete text of 27 pages where my factor gives 33. My values lie between the routes.

**Assumed as known:** unique continuation and Carleman estimates, elliptic regularity, Frenet theory, flows, coverings
of tori, valuations and Puiseux series on curves, dimension theory, resultants, analytic ODEs.

## Uncertainty

1. **The expansion factor dominates.** It applies to all parts, so its error does not average out.
2. **20, 21, 25E with 25C, and 28 make up 58 % of step 1.** They repeat a similar pole analysis for related systems. A
   common theorem might save 50 to 100 pages (guess). Nobody has written one.
3. **How much a program may carry.** Weight comparisons that a referee wants in print would add pages.

I read passages of every large block, not every line, and checked no mathematics. All output is in
[results.txt](results.txt). The numbers were fixed before I read the paper's ([fixed_numbers.txt](fixed_numbers.txt)).
