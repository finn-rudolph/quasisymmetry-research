Last updated 2026-11-19 15:08 by M57 (Claude Opus 5.5)

# M57 result: (AX)(ii-a), second target, exact over Q for all (h0, g0) with g0 != 0 (stage 10)

Brief: `MISSION.md` (re-targeted by `PRIOR_ART.md`). Statements and proofs: `theorem.md`. Lab notebook: `NOTES.md`.

## Status

TBD

## Results

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | **Theorem 2** (`theorem.md`): for every complex (h0, g0) with g0 != 0, every invariant vacuum stage-10 jet (k0 = 1, s0 = 0) with nr2 = 0 has ni2 = 0: the second target of (AX)(ii-a) for all parameters | **exact**, unrefereed: three bivariate certificates D_k(h0, g0) = sum N x^m F_i in Z[h0, g0, x] (orders degasc, nat, degasc_rev), each checked by flint and by an independent Singular checker, faults caught; Lemma C (no common zero of the three D'_k with g0 != 0) from exact local intersection bounds (origin, the four roots of 32 h^4 - 16 h^2 - 3 on g0 = 0, [0:1:0]) and one exact modular computation at 2^31 - 1; h0 = 0 by X37, 16 h0 + g0 = 0 by the stage-5 row. Before: CLAIM mod two primes (X37); exact on h0 = 0 (X37) and g0 = 6 (M53) | `theorem.md` Sec. 1-3, `runs/` |
| 2 | **Theorem 1**: chart B is empty wherever h0 g0 (16 h0 + g0) D'_1(h0, g0) != 0, D'_1 explicit, irreducible over Q, total degree 161 | exact (certificate degasc) | `theorem.md` Sec. 2 |
| 3 | Tool: two-parameter fixed-support certificates (series on vertical lines, Pade, one horizontal line for the scale, interpolation in h0 with spare lines; canonical normalisation; CRT with a common denominator) | tool; content hashes stable under fewer primes; 17-60 s per prime | `biv_cert.py`, `recon_biv.py`, `verify_flint.py`, `verify_sing.py` |
| 4 | Closure method: an exact two-parameter emptiness statement from "no common zero mod p" by exact LOWER bounds of local intersection numbers at the shared points (multiplicities, weighted orders, Newton polygons with one refinement) matched to the mod-p resultant's order and degree | method (Lemma C), no cluster job | `exact_geom.py`, `origin_exact.py`, `closure_check.py` |
| 5 | Controls: K57 (M50's e50 vs M31's export at two random points, nr2 = 0: equal ideals at stage <= 9, <= 10; statement at the points); K64 TBD | CLAIM-level controls (mod p) | `control/` |

## Measured

| order | D = h^a g^b D': D' degree (deg_g), terms | numerators | max bits | primes used | s/prime (4 workers) |
|---|---|---|---|---|---|
| degasc | h^4 g^9; 161 (122), 5473 | 55 unknowns, 273,613 | 538 | 64 (40 suffice) | 32 |
| nat | h^4 g^10; 223 (167), 10102 | 69 unknowns, 647,576 | 745 | 80 (55 suffice) | 32-54 |
| degasc_rev | TBD | TBD | TBD | TBD | 41-73 |

Lemma C numbers: origin MV 2407 + 2 (common face root g/h^3 = 64/3) = 2409; q4 points 4 x 4; [0:1:0] 78 x 112 / 2 =
4368; mod 2^31 - 1: deg Res_h = 31535 = 161 x 223 - 4368, ord_g = 2425 = 2409 + 16, gcd with Res_h(A', C') = g^2389.

## What failed or was corrected

- A first mod-p reading of the shared points was wrong: `closure_modp.py` compared the dehomogenised tangent cones at
  the origin and missed their common line g0 = 0, which made the F_p^2 pair of q4 look like an intersection of 154
  (NOTES, "Closure, mod p"). Resolved by the Res_g orders (4 at every q4 point) and the Newton polygons.
- K57 first run: Singular std of the raw stage-10 ideal at a point with nr2 free did not finish in 8 min; with nr2 = 0
  (the second target's domain) 0.8 s.

## Open ends

TBD

## Suggested STATUS change (for the referee)

`rounds/R8/STATUS.md`, row (AX)(ii-a), column "Exact over Q": replace the chart-B items (h0 = 0 by X37, line g0 = 6 by
M53) by "second target: nr2 = 0 => ni2 = 0 for ALL complex (h0, g0) with g0 != 0, stage 10 (M57 Theorem 2: three
bivariate certificates over Q[h0, g0] + Lemma C (exact local intersection bounds, one prime); h0 = 0 by X37)"; column
"Missing": drop "over Q for h0 != 0 (second target: ...)"; the first target stays.
