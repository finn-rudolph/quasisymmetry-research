Last updated 2026-11-19 15:29 by M57 (Claude Opus 5.5)

# M57 result: (AX)(ii-a), second target, exact over Q for all (h0, g0) with g0 != 0 (stage 10)

Brief: `MISSION.md` (re-targeted by `PRIOR_ART.md`). Statements and proofs: `theorem.md`. Lab notebook: `NOTES.md`.

## Status

Done. The brief's goal is reached: the second target of (AX)(ii-a) (chart B: nr2 = 0 forces ni2 = 0) is exact over Q
at stage 10 for ALL complex (h0, g0) with g0 != 0 (`theorem.md` Theorem 2; unrefereed). Exact validity off the
explicit irreducible curve D'_1 = 0 (Theorem 1) came on the way. The closure (Lemma C) was done locally by exact
local intersection bounds; no cluster request was made, none is pending. Everything reruns from `rerun.sh`.

## Results

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | **Theorem 2**: for every complex (h0, g0) with g0 != 0, every invariant vacuum stage-10 jet (k0 = 1, s0 = 0) with nr2 = 0 has ni2 = 0 | **exact**, unrefereed: three bivariate certificates D_k(h0, g0) = sum N x^m F_i in Z[h0, g0, x] (orders degasc, nat, degasc_rev), each verified by flint and by an independently written Singular checker, faults caught in both; Lemma C (the three D'_k have no common zero with g0 != 0) from exact lower bounds of local intersection numbers, attained by one exact modular resultant computation (same numbers at three primes); h0 = 0 by X37's certificate, 16 h0 + g0 = 0 by the stage-5 row. Before: CLAIM mod two primes (X37); exact only on h0 = 0 (X37) and g0 = 6 (M53) | `theorem.md` Sec. 1-4, `runs/` |
| 2 | **Theorem 1**: chart B is empty wherever h0 g0 (16 h0 + g0) D'_1(h0, g0) != 0; D'_1 explicit (certificate degasc), irreducible over Q, total degree 161 | exact | `theorem.md` Sec. 2 |
| 3 | Tool: two-parameter fixed-support certificates (series on vertical lines, Pade, one horizontal line fixing the scale, interpolation in h0 with spare lines, canonical normalisation; CRT with a common denominator; two exact checkers) | tool; deterministic (rerun of a prime: identical arrays); content hashes stable under 30-40 % fewer primes | `biv_cert.py`, `recon_biv.py`, `verify_flint.py`, `verify_sing.py` |
| 4 | Closure method: "no common zero off the boundary mod p" lifted to Q by exact LOWER bounds of the local intersection numbers at the shared points (multiplicities; weighted orders at [0:1:0]; Newton polygons plus one toric refinement at a common rational face root), matched to the order and degree of ONE resultant mod p | method with proof (Lemma C, `theorem.md` 3.1-3.4); exact bounds equal the mod-p values for all three pairs; exact data confirmed by a second checker; Singular's resultant agrees at random points | `exact_geom.py`, `origin_exact.py`, `lemma_c_check2.py`, `closure_check.py`, `control/res_xcheck.py` |
| 5 | K57: M50's exporter e50 and M31's export agree as ideals on nr2 = 0 at stage <= 9 and <= 10 at two random points (two primes); e50 alone gives ni2 = 0 there; planted fault detected | CLAIM-level control (mod p, two points) | `control/k57_point.py`, `control/k57_point_*.txt` |
| 6 | K64: the same pipeline on the stage-9 chart-B plane gives D9 divisible by the stage-9 eliminant on g0 = 6 (degree 336 = M40's points); the stage-10 D's are prime to it | positive control (mod 2147483587) | `control/k64_check.txt` |

## Measured

| order | D = h^a g^b D': D' degree (deg_g), terms | numerators | max bits | primes used / sufficient | s per prime |
|---|---|---|---|---|---|
| degasc | h^4 g^9; 161 (122), 5473 | 55 unknowns, 273,613 | 538 | 64 / 40 | 17 alone, 32 with 4 workers |
| nat | h^4 g^10; 223 (167), 10102 | 69 unknowns, 647,576 | 745 | 80 / 55 | 31 alone, 32-54 |
| degasc_rev | h^4 g^8; 217 (163), 9581 | 102 unknowns, 916,374 | 732 | 90 / 60 | 41-73 |

Total compute about 3.5 core-hours; recon 10-57 s; flint checks 6-14 s; Singular checks 10-18 s (< 0.8 GB).
Lemma C numbers (pair degasc / nat): origin: Newton MV 2407 + 2 at the common face root g/h^3 = 64/3 = 2409; the four
roots of q4 = 32 h^4 - 16 h^2 - 3 on g0 = 0: 4 each; [0:1:0]: weighted orders 78, 112 -> 4368. Mod 2^31 - 1 (and
2147483587, 536870909): deg Res_h(A', B') = 31535 = 161 * 223 - 4368, ord_g = 2425 = 2409 + 16, gcd with
Res_h(A', C') = g^2389. Factor patterns mod p: D'_degasc irreducible; D'_nat 215 + 8; D'_degasc_rev 214 + 1 + 1 + 1.

## What failed or was corrected

- A first mod-p reading of the shared points was wrong: `closure_modp.py` compared the dehomogenised tangent cones at
  the origin and so missed their common line g0 = 0; it made the F_p^2 pair of q4 look like an intersection of 154.
  Resolved by the orders of Res_g (4 at every q4 point) and by the Newton polygons (NOTES, "Closure, mod p").
  Lesson: compare tangent cones as binary forms (or check the factor g separately).
- K57, first run: Singular std of the raw stage-10 ideal at a point with nr2 free did not finish in 8 min; on nr2 = 0
  (the domain of the second target) it takes 0.8 s.
- Route (b) of the brief (exact resultants over Z on the cluster, ~40 core-h) was not needed.

## Open ends

- Referee: Theorems 1, 2 and Lemma C (`theorem.md`). The certificates (37-162 MB) are not in git; `rerun.sh`
  regenerates them (deterministic; content hashes in `runs/manifest.json`), or the referee can use `work/` while it
  exists. The classical inputs of Lemma C are (F1), (F2) (proved in 3.1), (M) (Fulton), (W) (proved), (N) (branch
  formula; proof sketch in 3.1).
- The FIRST target of (ii-a) (no jet with nr2 != 0) is untouched (brief step 7 was conditional): M52's system is not
  decided mod p on the plane (cluster IIA10 pending); its chart AN does not fit locally, so its D was not measured.
- Possible simplification for the write-up: degasc and nat do not use the guard row (D_1, D_2 lie in the ideal of the
  21 chart rows alone).

## Suggested STATUS change (for the referee)

`rounds/R8/STATUS.md`, row (AX)(ii-a), column "Exact over Q": replace the line-g0 = 6 item by "second target: nr2 = 0
=> ni2 = 0 for ALL complex (h0, g0) with g0 != 0, stage 10 (M57 Theorem 2: three bivariate chart-B certificates over
Q[h0, g0], flint + Singular; Lemma C: exact local intersection bounds attained mod p; h0 = 0 by X37)"; column
"Missing": drop "(second target: only on the line g0 = 6 (M53); the plane needs a structural idea first, M53
PRIOR_ART)"; keep the first target.

## Proposed KNOWLEDGE entry

    ### K67. Two-parameter statements over Q: bivariate certificates and an exact closure by local intersection bounds
    - Lesson: a two-parameter statement that is [1] mod p lifts to Q as D(h0, g0) = sum N x^m F_i (fixed support and
      pivots from a line; series on vertical lines, Pade, one horizontal line for the scale, interpolation in h0 with
      spare lines; 40-90 primes; 0.3-0.9e6 coefficients of <= 750 bits; 17-60 s per prime; exact checks in seconds).
      One certificate leaves a curve D' = 0; three orders with no common zero off the boundary mod p close the plane
      WITHOUT exact resultants: bound the local intersection numbers at the shared points from below exactly
      (multiplicities, weighted orders at infinity, Newton polygons + one toric refinement at a common rational face
      root) and compare with the order and degree of one resultant mod p (`swarm/M57/theorem.md` Lemma C).
      - Pitfall: tangent cones compared after dehomogenising miss a common tangent along an axis.
      - The stage-(L-1) positive control (K64) works for the bivariate pipeline: D9 contains the stage-9 curve.
    - Scope: (AX)(ii-a) chart B, stage 10 (210 x 210 pivot system, 6 jet unknowns). The shared points were the
      origin (degenerate pair: common face root 64/3), four algebraic points on g0 = 0, and [0:1:0].
    - Evidence: exact (M57 Theorems 1, 2; unrefereed). Source: `swarm/M57/theorem.md`, `result.md`.
