Last updated 2026-11-26 10:08 by M96 (Claude Fable 5.2)

# M96 result: the anatomy of stage 10 of (AX)(i)

Exploration lane; no required result. Evidence words as in `rules/COMMON.md`. Nothing here has been read by a
referee: "proof written" means a complete argument in `theorem.md` that rests on refereed statements and on exact
identities checked by this lane's scripts. Statements about jets are not statements about fields.

## 0. Answer

- **Stage 10 at a symmetric jet is one linear identity, the same on every stratum.** For every vector kappa in the
  left kernel of C(y) (two-dimensional):

      (kappa.c_P)(q + 4hs) + (kappa.c_u)(-q + (g - 4h)s) = 5 kappa_104 F1 + 4 kappa_113 F2 + 3 kappa_122 F3 + 2 kappa_311 F4.

  In matrix form S(y) v(y) = L(y) (F1..F4)(y), with S the 2 x 2 Schur complement of M40's odd system on (P, u11).
  The brief's three layers are the ranks of S: rank 2 (rigid: v = S^-1 L F, so g s is a combination of F1..F4),
  rank 1 (H: one combination of F1..F4 vanishes, a second one equals M40's (R_A) function), S v = 0 (E_T: two
  combinations vanish). Proof written (`theorem.md`, Theorem 1); it holds at all 4288 jets of 8 slices and on
  190 slices of line scans (Sec. 2).
- **F5 never enters, and the reason is a block triangle.** The level-8 odd coordinates meet only the three z-free
  rows of stage 9 and fill them; F5 is the only function that lives there. Exact (Lemma 1 (T1)).
- **The layer on H holds off E_T** at the 17 rational points of H found (Sec. 2): mu.F = 0, and sigma = nu'.F with
  sigma != 0. Exact mod p; CLAIM.
- **Consequences.** The common zeros of F1..F4 on the stage-9 cover lie in E_T (for h g s != 0); (i) at stage 10 is
  "three functions on the curve E_T have no common zero" (Corollaries 3, 4).
- **E_T: no third layer; the residue looks generic.** Re-centring is used up at first order, and the two candidate
  sources named in the brief act at stages 11 and 12, not on the stage-10 functions (Sec. 4). Evidence level:
  heuristic, with the data of Sec. 4.
- **For the orchestrator, on M94's edge g -> 0** (Sec. 7, N1; M94 ended at 09:30): the identity does not use g != 0. On g = 0 it would read
  (kappa.c_P - kappa.c_u)(q + 4hs) = L F, so stage-10 jets on g = 0 off H would need q = -4hs. A prediction for
  the ends of E_T(R) at g -> 0; not checked on g = 0.

## 1. The rigid layer and the layer on H (brief items 1, 2)

Notation and proofs: `theorem.md`. In short:

| Statement | Evidence | File |
|---|---|---|
| (T1) the level-8 odd columns of M live on the rows 9:500, 9:320, 9:140 and fill them (3 x 3 minor -5760) | exact (Q-model, one engine) | `q2_exact.py`, `runs/q2_exact.txt` |
| (T2) the column o7_0 of M is 960 s (e_311 - e_131) modulo those rows | exact, same | same |
| (T3) M is affine in levels 7, 8; along the free family it changes only by columns in Z = span(e_500, e_320, e_140, e_311 - e_131) | exact, same | same; `q1_fibre_exact.py` for the look at every coordinate |
| Lemma 2: the left kernel K(y) of C, the numbers kappa.c_P, kappa.c_u, rank M and Pi are constant on the free family; kappa vanishes on 500, 320, 140 and kappa_311 = kappa_131 | proof written, from (T1)-(T3) and 176699ef, 584ee5f0 | `theorem.md` Sec. 2 |
| Theorem 1 (the identity above, with kappa_302 = 3 kappa_122 - 8(h+2s) kappa_311) | proof written, from Lemma 2, d23b8cb5 (b), M40 Lemma 1, f306189d | `theorem.md` Sec. 3 |
| Corollary 2: S v = L F and its three strata | proof written (needs rank C = 26, observed everywhere) | `theorem.md` Sec. 4 |

What changed against the prior-art test:
- The identity is 2 x 4, not 1 x 4: both components of v, not only their sum g s, are combinations of F1..F4 off H.
- The multipliers are explicit entries of the left kernel of C. No inverse of M is needed, and no rank assumption:
  one identity covers the rigid points, H and E_T.
- The observation "rho(x^3 y z) = rho(x y^3 z)" of the prior test is kappa_311 = kappa_131, forced by (T2).
- "f annihilates the five free fibre columns" (observed there) is proved: it is Lemma 2 (iii).

## 2. Tests at points (exact mod p; M40's engine through M63's `m63lib`; one engine; CLAIM)

`e2_cramer.py` checks at every Galois orbit: rank C = 26; (a) kappa on the five rows and the relation for
kappa_302; (b) S v = L F with M63's functions; (c) the same K(y), S and rank M at a random point of the free family.

- **Full slices, all orbits** (`runs/e2_full_*.txt`): 8 slices at 7 primes, all 536 jets each (4288 jets, 44 orbits):
  (3, 5, 7) mod 65521, (2, -3, 5) mod 65519, (61513, 34525, 11447) and (7, 11, 13) mod 65497, (5, -2, 9) mod 32003,
  (12, -7, 31) mod 1000003, and the two E_T slices (23, 26, 11) mod 43, (1, 3, 39) mod 53. (a), (b), (c) and
  rank C = 26 hold at every orbit. Two orbits lie on H; both are the known E_T jets.
- **Line scans for H** at p = 11, 13, orbits of degree <= 2 (`scan_H.sh`, `runs/scanH_*.txt`): 190 distinct
  slices (108 at p = 11, 82 at p = 13), 284 orbits, 381 jets: no failure. 19 orbits lie on H (18 rational, one of
  degree 2), one of them in E_T. The rate, about one rational H orbit per p slices, is that of a surface with one
  component over F_p. At these primes a few fibres have 531 or 532 points instead of 536; the test is pointwise and
  does not need the full fibre.
- **H off E_T.** At each rational H orbit off E_T: rank M = 27, rank S = 1, rank L = 2, mu.F = 0 with
  mu = a^T L, and sigma = (row of S).v = (row of L).F with sigma != 0. The list is printed by `tally.py`
  (`runs/tally.txt`).
- **Second model.** The matrix facts are exact on M56's Q-model. For the identity with CORE10's rows there is no
  separate run: at (3, 5, 7) mod 65521 and (2, -3, 5) mod 65519 the identity holds at all 536 jets in M40's engine
  (above), and M63 expressed F1..F4 by core[5], core[6], core[8], core[9] at the same 536 jets of the same slices
  (c6e4bc52, CLAIM). So it holds there with CORE10's rows substituted. This is a composition of two checks, not an
  independent recomputation.

## 3. Consequences (brief item 3)

1. **{F1 = F2 = F3 = F4 = 0} on the cover lies in E_T** (h g s != 0). Proof written (Corollary 3; no rank
   assumption). Reading for M67's census (09dced9c): off E_T the quadruple cannot vanish, by an identity; on E_T it
   is two conditions on a curve (margin 1), where the census finds nothing. The census itself is not explained on
   E_T.
2. **(i) at stage 10 is equivalent to: on E_T the two coordinates of F in the plane ker L(y) and F5 have no common
   zero** (h g s != 0, where rank L = 2; Corollary 4). Proof written for the equivalence; the statement itself is
   open.
3. **M40's Theorem 2 with four functions.** At invariant jets with h g s != 0, F1 = .. = F4 = 0 alone forces
   v in Pi. (M40's theorem needs the whole of stage 10 but no hypothesis on h.)
4. **K45 for Pi with a reason.** Pi, rank M and E_T are constant on the free family because a move in the family
   changes M only by columns that C already contains (Lemma 2). 176699ef proved the constancy of Pi by elimination.

Domains. All of the above: invariant stage-9 jets over h g s != 0, characteristic 0 (mod p >= 11 as tested), rank
C = 26 for the 2 x 2 form. Omega's denominator 2240 h s plays no role, because F5 does not occur. g != 0 enters only
through (LK) and the free family; see N1.

## 4. The E_T layer: structure or genericity? (brief item 4)

**What is left on E_T, precisely.** By (RC), stage 10 at y says: the re-centring vector xi(y~) lies in the kernel of
M(y), modulo the motions of the free family. Modulo those motions and the four odd directions that enter no
condition, xi has five components: (v_P, v_u), two more in levels <= 7, and one in level 8. The system is block
triangular: (F1..F4) is a square 4 x 4 matrix Mbar(y) applied to the first four components, and F5 is the level-8
component plus a combination of the others, with a constant pivot. (Reading of Lemma 1 and (RC) by linear algebra,
not written as a theorem. The dimensions of the 4 x 4 part were checked at the 10 orbits of (1, 1, 1) mod 13, one of
them on H: `e3_reduced.py`, `runs/e3_p13_1_1_1.txt`, exact mod p, CLAIM. The level-8 part was not checked
separately; by the block of (T1) and the form of l5 it is 2240 h s (-24 xi_o8_2 - 80 xi_o8_3 - 840 xi_o8_4), hand
arithmetic.) On H the kernel of the 5 x 5 system is a line n. "y extends" is "xi parallel to n": four conditions on the surface H (M65's
1 + 4, now with the split 2-jet part / levels <= 7 / level 8 = 1 + 2 + 1). E_T is the first of the four. On E_T the
other three remain.

**Candidate third layers, and why they do not act at stage 10.**
- *The pitchfork's next order.* Along the axis of a solution the odd part of the jet is l tau n + O(l^3) and the even
  part e_0 + l^2 e_2. The branch equation a(e) + c t^2 = 0 of the pitchfork enters the odd conditions at order l^3,
  through the left null vector of M: a'(e_0)[e_2] + c tau^2 = 0. Each order in l costs one stage (K28), so this is a
  stage-12 condition on jets of E_T. At order l^2 (stage 11) only even rows occur: they fix the even acceleration.
  Hand derivation; heuristic (not computed).
- *Stage 11's re-centring restricted to E_T.* It is again a first-order tangency, of xi(J) to the stage-10 scheme at
  a stage-10 jet J. Over a stage-9 jet of E_T that does not extend there is no J. It gives no relation among
  F1..F5.
- *More closed formulas.* The first two layers work because two components of xi have a closed form (M40 Lemma 1)
  whose sum g s is a unit. On E_T these two are absorbed by n. A third layer of the same kind would need another
  component of xi - tau n with a closed form. xi's level-3 components have one (velocities of the odd 3-jet), but
  n's components are entries of a kernel vector of C, with no closed form. None was found. Heuristic.

**Data.**
- At the two known exact E_T jets, (23, 26, 11) mod 43 and (1, 3, 39) mod 53: rank L = 2, L F = 0, and
  F = (-8, 8, -3, -10, 6), (-22, 10, 5, 6, 11): no F_i vanishes (`runs/e2_full_p43_23_26_11.txt`,
  `runs/e2_full_p53_1_3_39.txt`; exact mod p).
- New E_T points from the line scans: one, (6, 3, 1) mod 11: rank M = 27, v = (5, -2) in Pi,
  mu = (5, 3, -2, -2), L F = 0, F = (-3, -4, 3, 0, 1). So F4 vanishes at this jet of E_T and the others do not.
  Confirmed by the prior-art script (`runs/cramer_prior_p11_6_3_1.txt`). Exact mod 11; CLAIM.
- On the 18 rational H orbits found (p = 11, 13), F1, .., F5 vanish 1, 0, 0, 3, 4 times (1.5 expected for each if
  a function vanishes with probability 1/p), two of them together once ((5, 3, 6) mod 11: F1 = F5 = 0), F1..F4
  together never (`runs/tally.txt`).
- Over R (earlier lanes): at M81's certified points of E_T(R) in D_ell all 32 sign patterns of the five rows occur
  (b439afee); along M65's arc one row changes sign (M65 Sec. 4.5). So no single row is a unit on E_T(R), and no sign
  pattern is excluded.

**Verdict.** No third identity. The emptiness of stage 10 is structure off E_T and, as far as anything shows, the
expected outcome of a count on E_T: three functions on a curve, margin 2. Evidence: the argument above (heuristic)
and the data (three exact points, M81's and M65's real points). What would change it: a zero of two of the three
residual functions at one point of E_T that recurs across primes.

## 5. The explanation (brief item 5)

Written for a reader who knows near-axis theory but not this project. Each paragraph ends with its evidence level.

**The setting.** Take a stellarator-symmetric vacuum field with quasisymmetry, and a point x0 where the magnetic axis
crosses the symmetry line. Expand the field and the symmetry vector in Taylor series at x0, in units of the axis
curvature. To lowest order three numbers remain: h, the vacuum quadrupole at 45 degrees to the Frenet axes;
g = 2 (tau + h), with tau the torsion of the axis; and s, the rate at which the flux ellipse turns against the
Frenet frame as one moves along the axis (sigma' = +-2 A s, A the aspect ratio of the ellipse). (AX)(i) says s = 0:
at a symmetric point the ellipse is momentarily locked to the Frenet frame, as on a helically symmetric field.
(Dictionary: exact, 2126543d.)

**The count.** Order by order the equations split into a part that can always be solved, which only introduces new
free Taylor coefficients, and genuine conditions. Up to Taylor order 8 the genuine conditions are absorbed by free
coefficients. At order 9 five conditions meet the five low-order unknowns that are still free: for each (h, g, s)
finitely many jets survive (536 over the complex numbers), and nothing is excluded. Order 10 adds five conditions and
no unknown that could absorb them: three parameters minus five conditions is -2. If nothing special happens, order 10
has no solution with s != 0, with two conditions to spare. The count predicts emptiness; it does not prove it.
(M64; heuristic as a whole. The same count read as Garren-Boozer's third-order overdetermination: S1, heuristic.)

**The mechanism: sliding along the axis.** The equations hold at every point of the axis. Slide the base point a
distance dl along the axis, turning the frame with the Frenet frame. The Taylor jet changes by xi dl, and xi is
computed from the jet itself. Order 10 at x0 says exactly that the slid jet still satisfies order 9 to first order
in dl. (d23b8cb5: proved.) At a symmetric point the jet is invariant under the half-turn about the symmetry line,
and the slide is odd under it. Two odd quantities have a sliding rate in closed form: P, the part of the quadrupole
aligned with the Frenet axes, and s1 = -kappa'/kappa. Both vanish at x0, and

    P' = q + 4hs,     s1' = -q + (g - 4h) s,     (P + s1)' = g s = +-(tau + h) sigma'/A.

So if s != 0 the axis leaves the symmetric jets at a definite non-zero speed. (M40 Lemma 1: proved.)

**Layer 1: rigid jets.** Linearise the order-9 equations around the symmetric jet in the odd directions. There are 28
equations and 32 odd unknowns, four of which enter no equation: a square system. Where its determinant is not zero,
the symmetric jet has no odd neighbour inside order 9 at all. But the slide is an odd first-order motion of speed
g s. So order 10 fails. As algebra this is Cramer's rule: the two sliding rates are explicit combinations of F1..F4,
four of the five order-10 functions, so these four cannot all vanish. (Proof written; Theorem 1.) The fifth function
plays no part: it measures the slide in the highest odd Taylor coefficients (level 8), and those decouple from
everything below them. (Exact, (T1).)

**Layer 2: the surface H.** The determinant vanishes on a surface H in the three-parameter family of symmetric jets.
There non-symmetric order-9 jets branch off, in mirror pairs (a pitchfork; numerical at real points, M66), with a
direction n. The slide can only be consistent if it points along the branch. Comparing two directions in a
five-dimensional space gives four conditions, on a two-dimensional surface. The first compares the closed-form part:
(P', s1') parallel to (n_P, n_s1). It cuts a curve E_T out of H: there the axis can leave the symmetric jets along
the branch, to first order, as far as the second-order Taylor data see. On H but off E_T the identity again forbids
order 10. (Proof written; tested off E_T at the points of Sec. 2.)

**Layer 3: the curve E_T. No mechanism.** On E_T three numbers remain: two compare slide and branch in the odd
Taylor data of orders 3 to 7, one in order 8. An order-10 jet needs all three to vanish at one point of the curve.
Nothing known forces or forbids this; three conditions on a curve are not expected to be met. (Heuristic; Sec. 4.)

**What is left.** (AX)(i) at order 10 is therefore: emptiness by an identity everywhere except on one curve, and
there by count. The project closes (i) by computation at order 11 (M88's W11ALL, UNIT with all three parameters
symbolic mod 65521: CLAIM, one prime, unrefereed; the lift to characteristic 0 is M93's). Nothing in this lane
shortens that proof: E_T is the hard part. What the lane adds is where the difficulty sits and why most of the
emptiness is forced.

**The count 28 = 28 (the odd half of U12).** The square odd system is what makes layer 1 exist. Its four idle
unknowns have the same origin as the five free even ones: three level-8 directions killed by the top transfer, and
one harmonic level-7 direction ((2h+s) g(Re zeta^7) + s s(Im zeta^7), the odd twin of M63's F8; reading, bcdabf6c for
the kernel). In M64's reduced count the odd sector is 3 + 3 functions against 4 unknowns and (P, u11). This equality
and the even one (5 = 5) are one coincidence, not two: together they say that the non-symmetric order-9 jets form a
family of the same dimension, 3, as the symmetric ones (M36's Y'), so that the two meet along a surface. Why that
dimension is 3 is not explained. (Counting; heuristic.)

## 6. What this says about the structure (graded)

1. Stage 10 at symmetric jets is "where does xi(y) sit relative to ker M(y)", and the answer is carried by the left
   kernel of C. Proof written.
2. The odd system is block triangular in the level, as the even one is in the z-exponent (M63): level 8 against
   the z-free rows of stage 9. This is why F5 is invisible to every stage-9 criterion. Exact.
3. The free family acts on the odd system through Z, a four-dimensional space that C contains when s != 0.
   Exact. At s = 0 the constant 960 s of (T2) vanishes and Z is no longer inside the column space; this is a
   candidate reason for K45's remark that Pi depends on the family there (M92). Heuristic.
4. The emptiness of stage 10 has a mechanism off E_T and none on it. Heuristic for "none".
5. U5 (no F_p-point): off E_T an F_p-point of the quadruple is impossible by an identity; on E_T the count applies.
   Nothing in the layers speaks about rational structure.

## 7. New ideas, and observations not explained

- **N1 (for M94 and (AX0); not checked).** Theorem 1's proof uses g only through (LK) and the free family. On the
  rows c >= 2 the left kernel of A is span(l1..l4) whenever h s != 0, so the identity should hold on g = 0 with
  v = (q + 4hs)(1, -1). Prediction: a stage-10 jet over g = 0 with h s != 0 has q = -4hs (that is P'(0) = 0) or
  lies on H. So on g = 0 the first layer has a hole, the hypersurface q = -4hs of the cover; this does not by
  itself explain why (AX0)(i) fails in codimension 1 (K7), because the other conditions remain. For M94's edge:
  test whether q + 4hs -> 0 at the ends of E_T(R) that converge to (AX0) stage-9 jets. Needs: the free family on
  g = 0 (SB becomes free; dM/de7_1 lives on row 500, so Lemma 2 should survive) and a model that works at g = 0
  (M40's has g-pivots, M94).
- **N2 (the pitchfork at stage 12).** On jets of E_T that extend to stage 11, stage 12 contains the scalar condition
  a'(e_0)[e_2] + c tau^2 = 0 (Sec. 4). Of no use for (i); it is the first place where the branch's curvature c
  enters.
- **N3 (certificate denominators).** Off H the identity is an explicit certificate: g s det S lies in the stage-9
  ideal plus (F1..F4), with cofactors adj(S) L. Its denominator on a line is the norm of det S over the cover, the
  equation of the image of H. The F4 certificates of X38 and M69 have denominators of degree about 1600. If these
  contain the norm of det S, the denominators have a known factor, which could help a lift (M93). Test: on a line
  mod p, compare the roots of a certificate's denominator with the points where the cover meets H (`e2_cramer.py`
  finds them). Not done.
- **N4 (the analogue on s = 0, for (ii-a)).** At s = 0 the same computation gives
  [(kappa.c_P - kappa.c_u) + 13440 h t (kappa_311 - kappa_131)] q = kappa^T R (A z + b), with t the free level-7
  coordinate: the left side depends on the family. A Cramer rule for the first target would treat t as an unknown.
  Not done (out of scope).
- **Not explained.** Why the non-symmetric stage-9 jets have dimension 3 (Sec. 5, last paragraph). Why the
  multipliers on F1..F4 are the plain entries kappa_104, kappa_113, kappa_122, kappa_311 (it follows from the form of
  l1..l4, which is itself M63's observation).

## 8. What failed, what was not done

- Four line scans at once exhausted memory and swap (1.65 GB each, not 0.9); two were killed by PID after two
  minutes. No other process was touched. The scans at p = 17, 19 were not run.
- No second engine for Lemma 1 (JetSys or the M63 referee's engine). No recomputation of the identity in CORE10.
- The 4 x 4 and 5 x 5 forms of Sec. 4 are not written as a theorem; only the dimensions of the 4 x 4 part were
  checked, at one slice.
- The polynomial form of the multipliers (minors of C, det S) is not written out.
- Nothing was computed on g = 0, on s = 0 or at real points. A test of L F = 0 at M81's real jets needs the
  stage-10 functions in M40's model over Q, or CORE10's rows with their parameter-dependent constants; neither
  exists.
- The line scans were stopped at 10:02 (two of the 24 lines not started); the logs of the lines run are complete.

## 9. Next steps

1. Referee Lemma 1 with an independent engine (the three matrix facts are small: minutes).
2. N1: the identity on g = 0, with M94's limit jets. One hour once a model at g = 0 is at hand.
3. More exact E_T points: an exhaustive scan of F_11^3 and F_13^3 off the guard planes with `e2_cramer.py` (about
   2700 slices, 1400 with the sign symmetry K55; 35-60 s on 4 threads and 1.7 GB each: a cluster array job of about
   100 core-hours). Gives every rational E_T point at two primes with its residual
   triple, and a count of how often one or two of the three vanish. It cannot prove genericity.
4. N3: one comparison of a certificate denominator with H on a line.
5. The explicit polynomial identity g s det S = (1, 1) adj(S) L F on M70's cores, as a checkable certificate for the
   quadruple off H.

## 10. Files (all in `swarm/M96/`)

- `theorem.md`: Lemma 1, Lemma 2, Theorem 1, Corollaries 2-4.
- `q2_exact.py`, `runs/q2_exact.txt`: Lemma 1 on the Q-model (sha256 of the pickle in the log; the pickle is
  `swarm/M56/runs/qmodel.pkl`, not in git, rebuilt by `swarm/M70/qmodel.py`). `q1_fibre_exact.py`,
  `runs/q1_fibre_exact.txt`: the same look, coordinate by coordinate.
- `m96lib.py`, `e2_cramer.py`: the test at points. `full_slices.sh`, `full_more.sh`, `scan_H.sh`: the runs.
  `runs/e2_full_*.txt`, `runs/scanH_*.txt`, `tally.py`, `runs/tally.txt`.
- `e1_fibre.py`, `runs/e1_3_5_7_p65521.txt`: the first look at the solution operator on the free family.
- `e3_reduced.py`, `runs/e3_p13_1_1_1.txt`: the dimensions of the 4 x 4 form.
- `prior/`: the prior-art test.
