Last updated 2026-11-26 13:08 by the prior-art check of M100 (Claude Opus 5.5)

# M100 prior-art check: why stage 9 is square in both sectors (ledger U38)

Question (`rounds/R11/IDEAS.md` U38): the even core of stage 9 is 5 equations in 5 unknowns and the odd system is
effectively 28 x 28. Is there a structural reason (an index, a variational structure, the T-D syzygy, Garren-Boozer)?
Does it predict other stages, (AX0), (AX_p), (AXG)? Understanding only; nothing in (i) depends on it.

**Short answer.** The squareness is the arithmetic of four known structural counts. With them, the excess of each sector
is an explicit cubic in the stage, both cubics vanish at stage 9, and their difference is (L - 9)/2 at odd L. So the two
squarenesses are one fact at stage 9, as M96 read it, but only arithmetically: on the plane g = 0 they come apart. The
first test reproduced the model's predictions out of sample at stages 10-12 in both sectors and on five strata. No sign
of an index-theoretic or variational mechanism beyond the count. Recommendation: **no lane**. A short referee should
check these findings; after that U38 can be closed.

## 1. Closest earlier attempts

- **M64** (`swarm/M64/result.md` Sec. 6, REVIEW verdict 11, heuristic). The even count in the line model: levels 1 and 3
  determine four line functions, level t >= 5 adds t equations per X-order, 5 free low unknowns. It was tested on four
  strata (even sector only), and it says the equality 5 = 5 and the odd 6 = 6 are "not explained" (Sec. 6.3, Sec. 9).
- **M70** (`swarm/M70/result.md` Sec. 1.3, exact counts, heuristic reading). Per-level kernel counts (n + 5) and per-stage
  odd condition counts (1, 1, 4, 4, 9, 9) at stage 9, and the pivot staircase table for both sectors (levels 3-4 core,
  levels 7-8 free). The h = 0 cores: even 11 x 10, odd 12 x 11 (Sec. 4).
- **bcdabf6c** (M70, exact, ACCEPTED): the four idle odd directions. **176699ef / 584ee5f0 / 75e0c575**: the five free
  even directions and the level-8 block. **M74** (049269e1, CLAIM): odd stage-10 ranks C10 = 33, M10 = 35.
- **M96** (`result.md` Sec. 5 last paragraph, REVIEW verdict 11, heuristic): the odd twin of X0, and the reading
  "5 = 5 and 28 = 28 are one coincidence: the non-symmetric stage-9 jets have dimension 3".
- **Guide** Sec. 4.2 Prop. counts (proved: M16, M18, X12): kernel of level n has dimension n + 5. The genuine conditions
  of level n are the C(n-2, 2) coefficients of Phi_(n-4), and the syzygy div[u,B] = -B.grad div u removes the other
  C(n-1, 2). This is the per-level index, i.e. the Euler characteristic of the level-n symbol with its compatibility
  operator. Guide Sec. 3.4 has the general-point count (Z_L of dimension 28..33, excess 5 at stage 10).
- **S1** Sec. 3.1 (REVIEW verdict 12, heuristic): the general count has Garren-Boozer's slope; the offset was not
  derived. **M95 Lemma K** (36dd3176): 37 generators in 47 line coordinates, the same count in M25's coordinates.
- `knowledge/` K7, K9 (a count that worked, M64); `attempts.md` (AX)(i) leads.

So the count itself is old. What was missing was a closed formula for both sectors at every stage, a test beyond
stage 10, and an account of the link between the sectors.

## 2. The first test (run; about 6 min of CPU, cores 0-3)

`prior/counts.py p LTOP h g s [params]` builds M40's model (pinned engine, `qslib.lanes.load`). For each level it counts
the even and odd kernel coordinates, and for each stage the even and odd conditions. For every stage L' <= LTOP it takes
one random point of the coordinate space and computes the rank of the even Jacobian (with the parameters fixed, and
again with the stratum's parameters added) and the ranks of C and M = [C | c_P | c_u]. It compares these with the
closed formulas below. All results are exact mod p at random points, from one engine: **CLAIM**.

**Formulas** (at an axis-type point over a symmetric-type 2-jet; sigma the half-turn):
- kernel of level n: K_e(n) = floor(n/2) + 3, K_o(n) = floor((n+1)/2) + 2 (n + 5 in all; the n + 1 stream monomials split
  by parity, the four extra directions 2 + 2);
- conditions of stage L: C_e(L) = k(k+1) with k = floor((L-3)/2), C_o(L) = m^2 with m = floor((L-2)/2) (the
  coefficients of Phi_(L-4) at x^a y^b z^c with b + c odd / even). Cumulatively the two are equal at every odd L: the
  signed monomial count has generating function 1/(1-t^2)^2, which has only even powers;
- free (idle) directions at every stage: **5 even, 4 odd**. In each sector the top level L-1 meets only the z-free rows
  of stage L, through a constant block (the first-generation transfer has no z), which leaves 4 even and 3 odd
  directions. One dependent harmonic direction of level L-2 per sector adds the fifth and fourth (F and its odd twin).

**Measured** (`prior/counts_L12_generic.txt`, slice (3, 5, 7) mod 65521; stages 4-12 in one build):

| stage | even coords / rows / rank (pred.) | odd coords / rows / rank C (pred.) / rank M (pred.) |
|---|---|---|
| 8 | 26 / 16 / 16 (16) | 24 / 19 / 19 (19) / 19 (19) |
| 9 | 33 / 28 / 28 (28) | 30 / 28 / 26 (26) / 28 (28) |
| 10 | 40 / 40 / 35 (35) | 37 / 44 / 33 (33) / 35 (35) |
| 11 | 48 / 60 / 43 (43) | 44 / 60 / 40 (40) / 42 (42) |
| 12 | 56 / 80 / 51 (51) | 52 / 85 / 48 (48) / 50 (50) |

The kernel and condition counts match the formulas at every level 3-11 and every stage 4-12. All ranks match. Stages 11
and 12 in both sectors, and the even sector at stage 10, had not been measured before; M74 had the odd stage 10. So the
5 + 4 free directions persist at every stage measured.

**Strata** (stage 9; `prior/counts_L10_*.txt` mod 65521, repeated for g0, h0 and generic mod 32003 in
`prior/counts_L9_*_p32003.txt`). Here "excess" means unknowns minus equations after the free directions are removed;
for the even sector the parameters are held fixed.

| stratum | even: rank (coords) / with params, free | odd: rank C, rank M, free | even excess / odd excess |
|---|---|---|---|
| generic | 28 / -, 5 | 26, 28, 4 | 0 / 0 |
| g = 0 ((AX0)) | 27 / 28, 6 | 26, 28, 4 | **-1 / 0** |
| h = 0 | 27 / 28, 6 | 25, 27, 5 | -1 / -1 |
| s = 0, 2h + s = 0, h = s | 28 / 28, 5 | 26, 28, 4 | 0 / 0 |

On g = 0 the even set lies over a curve of the (h, s)-plane, which is (AX0)(i)'s stage-9 exceptional curve (6aa2ca0d).
The reason: SB's pivot is g, while the odd core's pivots carry no g (M70). On h = 0 both sectors lose a pivot (M70's
cores). The degree changes on h = s and 2h + s = 0 (535, 534; X40) are not count changes.

## 3. What the test says (the explanation, graded)

1. **The excess per sector is a cubic in the stage** (arithmetic from the formulas; the inputs are proved: guide Prop.
   counts, bcdabf6c, 176699ef/584ee5f0; the free count is measured at stages 9-12, CLAIM). Per stage the even sector
   gains k + 4 coordinates. Of these, k fill the z-free rows and 4 are pivots of the four line functions. It receives
   k(k+1) rows, so its excess changes by Delta_e = 4 - k^2. The odd sector changes by Delta_o = 3 + m - m^2. At odd
   L = 2j + 3:

       eps_e = -(j - 3)(2j^2 + 6j - 5)/3,     eps_o = -(j - 3)(2j^2 + 6j - 2)/3,

   giving (eps_e, eps_o) = (5, 3) at stage 8, (0, 0) at stage 9, (-5, -9) at 10, (-17, -18) at 11 and (-29, -35) at 12.
   In line language (M64): levels 1 and 3 have 1 + 3 = 4 rows for 4 line functions, a determined ODE, so Delta_e = 0 at
   k = 2. Stages 5 and 6 leave 3 + 3 surplus, and the dependent direction F uses one: 5 initial data. Level 5 has
   3^2 - 4 = 5 rows. So "5 = 5" is 2(4 - 1) - 1 = 3^2 - 4. The odd sector has 3 line functions against 0 + 2 rows, one
   surplus per X-order, until level 4 overdetermines by 3 per stage: "6 = 3 + 3".
2. **M96's "one fact" is exact as arithmetic, generically at stage 9 only.** eps_e - eps_o = (L - 9)/2 at odd L and L - 6
   at even L. This is the number of even levels, minus the 2 odd parameters (P, u11), minus the parity mismatch 1 of
   the free directions. Hence, given the even 5 = 5, the odd system is square at stage 9 and at no other stage. Then
   "dimension 3" means that both excesses vanish, so invariant and general axis-type stage-9 jets both have the
   dimension of (h, g, s). The general count 3 + eps_e + eps_o is 3 at stage 9 and -11 at stage 10, which agrees with
   M36 (numerical) and M64's I16 bookkeeping. **On g = 0 the two facts come apart** (even -1, odd 0, measured), so the
   link is a count, not a mechanism. Heuristic reading, with measured counts.
3. **Candidates of the question.**
   - Index or Euler characteristic: yes, in the sense above. The per-level Euler characteristic of the symbol complex
     (guide Prop. counts) split by sigma, together with the transfer structure, gives every number. It is not an
     elliptic or Fredholm index (the symbol has the real characteristics B0.xi = 0; guide Sec. 4.1), and nothing in it
     explains why the cubic's integer root is 9 rather than a nearby value.
   - Variational or self-adjoint structure: no support. The vacuum system is overdetermined at the PDE level (guide
     Sec. 3.4 item 4: not variational when u is not Killing). Squareness occurs at one stage only (excess at 10, 11 and
     12 in both sectors), and it fails in one sector on g = 0. A self-adjoint linearisation would be square at every
     stage and on every stratum.
   - T-D syzygy (d3987f71, 36dd3176): it is the line-model form of the same count. It explains why raw labels overcount
     by a factor 2, and why 47 - 37 = 10 is the dimension of Sigma. It is not a separate reason.
   - Garren-Boozer (S1): the general-point count at a moving base point, with periodicity. The closed formulas here
     make the offset at the crossing explicit; comparing it with near-axis orders would need the near-axis count with
     periodicity, a different object. No decision depends on it. Not pursued.
4. **Predictions for other cases.** Stages 10-12: confirmed (CLAIM, one point per slice). (AX0) (g = 0): even
   overdetermined by one (a curve). This is consistent with 6aa2ca0d, where the curve is a census CLAIM and two real
   points are exact. h = 0: agrees with M70. (AXG): 3 at stage 9 and -11 at stage 10, consistent with the record. **(AX_p) not
   tested.** M40's engine is vacuum-only, and the pressure exporters (`qslib.engines.axis`, vac=False) give the even line
   system only. K7's record (chart B fails at almost every point of a line at stage 9) suggests a square or
   underdetermined stage 9 there too (heuristic).

## 4. What is new here

The closed formulas for both sectors at every stage. The generic ranks at stages 11-12 (both sectors) and 10 (even),
which match them. Odd-sector counts on g = 0, s = 0, 2h + s = 0 and h = s. The identity eps_e - eps_o = (L - 9)/2 at odd
L, which turns M96's reading into arithmetic. The g = 0 stratum, which separates the two squarenesses.

## 5. Expected failure mode (if a lane were launched anyway)

A lane looking for a structure deeper than the count would most likely find nothing. Squareness holds at one stage,
fails one-sidedly on g = 0, and is the integer root of an explicit cubic. There is no invariant to which an index
theorem or a variational principle could attach. A lane that only writes the count as a lemma for all stages would
succeed (X39's (CF) gives the transfer at every L >= 9; eaaacfba), but it would only restate what is here with proofs.

## 6. Required reading (for the referee, or for a lane if the user wants one)

`swarm/M100/prior/counts.py` and its logs; `swarm/M64/result.md` Sec. 6, `swarm/M64/REVIEW.md` verdict 11;
`swarm/M70/result.md` Sec. 1.3, 4; `swarm/M96/result.md` Sec. 5 (last paragraph), `swarm/M96/REVIEW.md` verdict 11;
`reports/guide.tex` Prop. counts (Sec. 4.2) and Sec. 3.4; facts bcdabf6c, 176699ef, 584ee5f0, 75e0c575, 049269e1,
eaaacfba, 6aa2ca0d; `knowledge/mathematics.md` K7, K9.

## 7. Recommendation

**Do not launch a lane.** The first test answers U38 as far as it can be answered. Squareness in both sectors is the
arithmetic of the per-level index split by the half-turn, plus the 5 + 4 free directions. The two equalities are tied
by an arithmetic identity that holds at stage 9 only and breaks on g = 0. No structural mechanism beyond that is
suggested, and none would change a decision. Send these findings to a short referee: reproduce `counts.py` at a second
slice and prime, check the formulas and the identity by hand, and grade item 3.2. U38 can then be closed with "explained
as a count; not to be carried over".

Against the question, the brief had to give up two things. (AX_p) is untested: it needs a pressure engine with both
sectors, which does not exist. The free-direction count for all L is measured only at stages 9-12, not proved. Both are
small and optional. If the user wants them anyway, `MISSION.md` gives a minimal fallback brief.
