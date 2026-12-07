# M145 brief notes

## Closest earlier work

- **X73 REVIEW verdict 0.** `review/indep_engine.py`: real Bishop coordinates, Taylor series in s. It checked C3 and
  the twelve exported rows by an exact identity test at 7 random rational axes. The X78 continuation referee added
  9 more axes, at degree 6 [195cd454]. These were sample points only, so [c0286807] has graph grade none.
- **M126 REVIEW verdict 4** (`review/A_hierarchy/hier.py`). An independent symbolic derivation of levels <= 4 in
  real coordinates, compared term by term.
- **X60 `check_levels.py`.** The tube-operator form at levels 3-4, symbolic, 1.7 s. It imports M126's c and O and
  checks that they kill the pure parts.
- **X88 `proof.md` §1, `raw.py`, `crosscheck.txt`; X88 REVIEW verdict 7 (exact).** A second symbolic derivation of
  the step rows -> (X, Xi_4), from the raw rows. It agrees coefficientwise with X64's `r4_exact.json`. The X88
  referee's `own.py` is a third. S2's map missed this ("single engine" for [7f4c1a9f]); the M147 brief writer pointed
  it out. It does not derive the rows themselves: both X88 engines read `C3.txt` and `res_L45.json`.
- **M132** (verdict 2b and Addendum). Three more level-5 engines, on the helical family only.

## What is new

- **The rows of level 5 from the PDE, symbolically.** Before this test, level 5 was only ever checked at sample
  points.
- **The hierarchy as one text** from the QS germ to the rows, with the genuine-row reduction. This does not exist
  yet. The pieces are spread over M126 §1, §4-5 and §7, X60 §1, and X73 `fibers.md`.

## First test

`swarm/M145/brief/tube5f.py`, run as `swarm/sw run M145 swarm/M145/brief/tube5f.py [--neg hFFGG|laplace|area]`.
- **What it computes.** X60's formulas (2)-(5), written generically:
  - truncated fibre series {(deg Z, deg Zb): a + I b}, with a and b in flint fmpq_mpoly;
  - Laurent in K and Kb by the reduction K u = Kb ub = 1;
  - the level-2 derivation;
  - Laplace solved degree by degree;
  - c_3, c_4, c_5 solved from the pure parts of (W - w)_{n-2};
  - h's Taylor coefficients from (D).
- **Result.** C3 and all 12 rows of `res_L45.json` (L4_W11, L4_H03..H30, L5_W12, L5_W21, L5_H04..H40) agree
  exactly. Their sizes are 126 to 2417 terms. W03 and W30 vanish, and the pivot is -2n(n-1) i Kb^2. Run: 5.3 s,
  94 MB.
- **Negative controls.**
  - h_FFGG + 1 changes exactly the five L5_H rows, with 1-3 terms of difference each, as in X73's control.
  - Dropping -<k, d_v chi> in Laplace breaks C3 and every row.
  - Dropping G_s [chi, F] in W breaks every row of levels 4 and 5.
- **Speed.** A first sympy version (`brief/tube5.py`) agreed at level 3 but was too slow at level 4. The flint version
  is the one to use.
- **Evidence.** Internally checked (CLAIM). A referee reading the engine against X60 (2)-(5) and the definitions,
  and rerunning it, would grade [c0286807] and [64f35a61].

## Likely failure point

It will not fail on computation. The risks are in the text:
1. **The "if and only if" and the conventions.** The statement's level n, its constants (log|w|, w_0 real, h(1,0) = 0)
   and the complexified jets must match the rows exactly. Both engines share these definitions, so only a careful
   text can catch a mismatch there.
2. **Scope creep.**
   - Re-deriving M126 §5 or X88 §1 instead of composing them.
   - Turning the genuine-row reduction into a rewrite of (T). That belongs to S2-5 and S2-6.

## Recommendation

**Launch, reduced.** The setup is in the repository, Opus xhigh, cores 14-15, 1.5 GB, time limit 3 h instead of 4.
- **Cores and memory.** The lane needs no more cores or memory, so it should not wait for X89's cores 0-13 and 6 GB.
- **What the brief changed against the problem as given.**
  - The symbolic comparison is done, by the first test, for all rows and not only the genuine ones. At 5 s, the
    restriction to genuine rows is not needed for certification. It stays in the text, where it says what a formal
    proof must certify.
  - The step rows -> (X, Xi_4) is already doubly derived (X88 verdict 7), so the lane cites it.
  - What remains is the text: the hierarchy from the QS germ to the rows, in tube form, with a checker aligned to it.
- **Alternative if the orchestrator prefers no lane now.** A referee reads and reruns `brief/tube5f.py` (about 30
  min) to grade [c0286807]. The hierarchy text then goes into S2-4 or S2-6.
