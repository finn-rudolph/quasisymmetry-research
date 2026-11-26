Last updated 2026-11-26 09:30 by M94 (Claude Fable 5.2)

# M94 result: the edge g -> 0 of E_T(R)

Exploration lane (26 Nov, 08:40-09:35, cores 8-11). Nothing here has been read by a referee. Evidence words as in
`rules/COMMON.md`; "exact" = read off M56's Q-model of M40's stage-9 model or exact linear algebra on it;
"numerical" = float64 unless "arb" (midpoints at 300 bits, not intervals) is said. Proofs and exact statements:
`theorem.md`. All statements are about jets, on the half-arcs of M81/ARCS whose kernel-form point stays bounded at
g -> 0 (the prior-art check's 70).

## 0. Answer in brief

1. **What escapes.** Along every resolved half-arc chi's jet converges and so do all coordinates of levels 3-5. What
   escapes is a shear of u: the Taylor coefficients of u_y along the symmetry line (M63's SB directions s(x^n), M64's
   ni_n, the jets of the line function a), at levels 6 and 7, with the stream compensations they drag along
   (numerical, 50 half-arcs).
2. **Why.** These coordinates enter the model through one row each, with coefficient n(n-1) g (exact; hand
   derivation: g = W(0)/2 is the coefficient with which the witness system sees a shear phi(x) e_y). At g = 0 the
   last one (e7_1) is invisible and the one before (e6_2) is seen only in e7_1's row. So with bounded low jet the
   stage-9 system has one singular value of order g^2 and the pole order is at most 2 (`theorem.md` Sec. 1-3).
3. **The two classes are: the limit is an (AX0) stage-9 jet (pole 1), or it is not (pole 2).** The limits of the
   low jet satisfy 14 of the 15 solvability conditions of (AX0) at stage 9 (Lemma L, proved). On 23 half-arcs the
   15th holds in the limit: E_T(R) ends at a real (AX0) stage-9 jet with s != 0, reached with e7_1 ~ c'/g. On 27 it
   does not, and e6_2 ~ a/g, e7_1 ~ C/g^2. One half-arc has a pole of order 3 (e5_1 ~ 1/g). (numerical)
   One such (AX0) jet is Krawczyk-certified (exact on the Q-model; `ax0cert_52560m.txt`): (AX0)(i) fails at stage 9
   at a real point, (h, s) = (0.52680615, -0.11303949).
4. **F1..F4 = O(g) is CORE10's normalisation.** CORE10's five rows are g times a monomial in (h, s) times M63's jet
   functionals (numerical fit on 30 arb points: core[8] = c h^4 g s^3 F1, core[5] = c' h^5 g s^4 F2, exponent of g
   0.98-1.005 for all five). In the jet model F1..F4 tend to finite non-zero limits on both classes; F5 has a simple
   pole on class 2 and a finite limit on class 1 (arb, 4 arcs). So in the jet model nothing vanishes at this edge.
5. **Near-failures.** With the factor g removed, a near-failure of (i) can concentrate at the edge (with bounded
   low jet) only at an (AX0) stage-9 jet at which F1 = F2 = F3 = F4 = 0 (heuristic reduction from the numerical
   structure). At the 17 class-1 ends evaluated the four are non-zero.
6. **Near-axis reading.** g -> 0 at fixed v is etabar -> 0 with iota - N/M ~ etabar^2 (algebra of 5cedd853). The
   pole is not the expansion's 1/etabar: the jet is regular in g through level 5 or 6, and the pole is the failure
   of u = N/W to be smooth where the zero of W on the symmetry line meets the axis point.

## 1. The limit objects (question 1)

**1.1 What converges and what escapes** (`jetorders.py`, `jetorders_7.txt`; numerical). Slopes of log|y_i| against
log|g| of the 28 even coordinates of M40's stage-9 model on seven half-arcs, 3e-6 < |g| < 3e-3:

| class | half-arcs | e5_1 | e6_2 | e7_1 | others that escape | all the rest |
|---|---|---|---|---|---|---|
| 2 | 75293-, 63876-, 38791+ | 0 | -1 | -2 | e7_2: -1, e8_4: -1, e8_3: -2 | bounded (slopes within 0.05) |
| 1 | 61748+, 29225+, 52560- | 0 | 0 | -1 | e8_3: -1 | bounded |
| 3 | 36387- | -1 | -2 | -3 | e6_3, e7_3, e8_1: -1; e7_2, e8_4: -2; e8_3: -3 | bounded |

e5_1, e6_2, e7_1 are the only eliminated coordinates with a g in their pivot (g, g^2, g^3; `elimpivots.txt`). All
escaping coordinates are stream functions s(psi) (pure u). The coordinates that carry chi (the harmonic f and k of
M63's kernel) stay bounded: chi's jet converges through level 8.

**1.2 The mechanism** (`theorem.md` Sec. 1-3). The 28 conditions are affine in the levels >= 6, F = F_0 + A y_hi
(Fact 1, exact). The shear phi(x) e_y, phi = x^n, changes u.grad F by x^n (2 Lq y + g z) at leading order, so its
coordinate enters stage n + 3 in the rows x^(n-2) y and x^(n-2) z only, with coefficients n(n-1) 2 Lq and n(n-1) g
(Fact 2: exact for n = 4, 5, 6; hand derivation). Here g = d_y d_z |B|^2 (0) + 2h and Lq = d_y^2 |B|^2 (0) / 2: a
reading of M63's unexplained Lq. At g = 0, for every low jet, e7_1 with its level-8 compensation is a new kernel
vector of A, and e6_2 with a compensation maps to kappa_6 times the unit vector of e7_1's row (Fact 3: exact at 15
random rational points). Hence one singular value of A is O(g^2) and, under a non-degeneracy assumption, the jet
has a pole of order at most 2, of order at most 1 exactly when the limit is an (AX0) stage-9 jet (Proposition P).
Leading coefficients: class 2: e7_1 ~ C/g^2, e6_2 ~ -(30 C / kappa_6)/g; class 1: e7_1 ~ c'/g.

**1.3 The limit set.** By Lemma L (proved) the limit y_lo* of a bounded low jet satisfies 14 linear conditions on
F_0(y_lo*; h*, 0, s*), a codimension-1 subspace of the 15 conditions that say "y_lo* is the low part of a bounded
invariant stage-9 jet over (h*, 0, s*)", i.e. of an (AX0) stage-9 jet in (AX)'s normal form at g = 0 (M34 Sec. 0).
Call the set of such limits S0 (finite over a generic (h*, s*), a count) and Gamma_1 the part where the 15th holds
(over M48's exceptional curve of (AX0)(i) at stage 9, 6aa2ca0d). Generic (h*, s*) carry no (AX0) stage-9 jet: that
is the count 15 > 14, which is M34's "(AX0) decides one stage earlier" in this model.

**1.4 The collision picture** (heuristic reading, consistent with Fact 2 and M34 Lemma 1 (a)). On the symmetry line
u.grad G = 0 reads a G_perp = -G_par with G_perp = g b^3. The shear chain is the Taylor expansion of this identity at
x0: g0 a_n + g1 a_(n-1) + ... = -(G_par)_n. As g0 -> 0 the zero X* ~ -g0/g1 of W on the line runs into the axis point
x0. chi converges, and a = -G_par/G_perp converges away from a layer of width |g0/g1| around x0 to a regular
function a_out; its Taylor coefficients at x0 converge to those of a_out only up to some order J, and the next one
grows like the jump times g1/g0. Class 2: a_4 jumps (e6_2 = a_5 ~ 1/g). Class 1: a_5 jumps (e7_1 = a_6 ~ 1/g); then
chi* with u = N*/W* is a jet through stage 9. Class 3: a_3 jumps. So the limit objects are regular chi-jets with
W(0) = 0 (points of the line model in M34's sense) for which u = N/W is smooth at x0 to an order below what stage 9
asks; this is M34's remark "what (L13) forgets at a zero of g", with the order made explicit.

**1.5 Why bounded (AX0) jets are not the limits** (the brief's fourth bullet). They are, on class 1, in the low
jet; but the full jet still escapes there, because the arc reaches the (AX0) jet y0 with g e7_1 -> c' != 0. In
coordinates that resolve the escape the boundary of the cover at g = 0 has two pieces of dimension 2: D2 = S0 \
Gamma_1 (class 2) and D1 = {(y0, c'): y0 an (AX0) stage-9 jet, c' in R} (class 1). E_T's two conditions cut
isolated points on each, which is why class 1 is as common as class 2 (23 against 27) although Gamma_1 is only a
curve in S0 (heuristic count). Check (numerical, `ax0_odd.py`, `ax0_odd.txt`): at the arc points of 52560- and 29225+
M56's Schur complement S has rank 1 and S v = 0 (E_T); at the (AX0) jets at their ends, for every value of e7_1 from
0 to 1e6, S has rank 2 and v is not in Pi. So the odd data depend on the limit through c', as D1 says.

**1.6 The near-axis reading** (the orchestrator's question; heuristic except the algebra).
- With nu etabar^2 = -g/2, nu/etabar^2 = -v/2 (M32, 5cedd853) and v -> v* != 0 at the ends (v* = -0.40, -1.08, -0.53,
  -5.14 on four arcs): etabar^4 = g/v -> 0 and nu^2 = g v/4 -> 0. So yes: infinitely elongated first-order ellipses
  (flux Hessian degenerate in the binormal direction, M34), iota(0) -> N/M like etabar^2. This is algebra on the
  2-jet; the reading of mu as a rotational transform holds for fields with Boozer coordinates regular at the axis
  (5cedd853), and for those g v = 0 forces g = v = 0, so the limit points are jets only.
- The jet's pole is not the near-axis expansion's dependence on 1/etabar. The second jet is regular in the limit in
  the witness normalisation (Hess psi ~ (nu/etabar^2, nu etabar^2)), and so are levels 3-5 (class 2) or 3-6 (class
  1). The pole first appears at level 6 or 7 and only in the shear coordinates. In (r, theta) the expansion carries
  Y_n ~ etabar^-n, which the substitution r ~ etabar Y absorbs; what is left is one equation per order, n(n-1) g a_n
  + ... = known, with g = -2 nu etabar^2 in front of the unknown. So "orders 1 and 2 in g = 2 and 4 in 1/etabar^2"
  is the right translation of the orders, but the mechanism is the regularity of u at the nearby zero of W, not the
  expansion's coordinates.
- The dichotomy has no near-axis meaning beyond: class 1 = the limit is a smooth jet through stage 9 (an (AX0)
  jet), class 2 = it is not.

## 2. The 70 half-arcs (`classify2.py`, `classify2_70.txt`; numerical)

delta = the least-squares defect of the (AX0) stage-9 system in y_hi at the arc point's y_lo (0 iff y_lo is the
low part of an (AX0) stage-9 jet). On the final approach, 2e-6 < |g| < 2e-3:

| class | half-arcs | slopes of (e5_1, e6_2, e7_1) | slope of delta |
|---|---|---|---|
| 1: (AX0) end | 23 | (0, 0, -1) within 0.2; on four e7_1 is not yet asymptotic (slope above -0.7) | 0.99 - 1.04 |
| 2 | 27 | (0, -1, -2) within 0.2 | -0.04 - 0.10 |
| 3 | 1 (36387-) | (-1.00, -2.01, -3.01) | 0.00 |
| e5_1 slope below -0.5, not clean | 5 | levels 3-4 up to 1.6e2 | 0.6 - 1.1 |
| unresolved (not asymptotic in the window) | 5 | | |
| no polished points in the window | 8 | | |

- Class 1 and delta ~ |g| coincide on all 23, class 2 and delta -> const on all 27: no exception.
- Cross-check by a second route on six arcs (`ax0test.py`): Newton on the (AX0) system (s free at fixed h) from the
  arc points converges on the three class-1 arcs to a zero at distance proportional to |g| (29225+: 2.8e-1 ... 2.8e-3
  for |g| = 1e-3 ... 1e-5), and finds no zero nearby on the three class-2 arcs. `classify.py`, `classify_70.txt`
  apply that Newton to all 70; it fails from far starts and is superseded by the defect.
- The prior-art check's tally (31 pole 2, 16 pole 1, 23 unresolved) used the largest coordinate; with the three
  shear coordinates fitted separately 51 of the 70 resolve.
- **A certified (AX0) jet** (`ax0cert.py`, `ax0cert_52560m.txt`). At the end of 52560-: Krawczyk PASS (arb, 600
  bits, box 2^-150, margin 3e-38) for the 28 conditions at h = 0.5268061470913551 (a dyadic rational), g = 0,
  e7_1 = 0, unknowns the 27 other coordinates and s: exactly one zero, s = -0.1130394912681795433...; exact
  (interval certificate) relative to M56's Q-model. At the midpoint all 765 equations of qslib's JetSys(9), written
  from the definition, vanish to 1e-173 with second jet (0, h, 1, 0; 0, h, 2s - h) (numerical, 600 bits). From
  the Taylor jet W(0) = 0 and g'(x0) = d_x W(0)/2 = 0.2073: a simple zero of g, so (h, s, g_1) = (0.52681, -0.11304,
  0.20732) in M34's parameters. It lies 7.5e-5 from the arc point at |g| = 3.0e-5 (levels 3-5).

## 3. Stage 10 at the edge (questions 2 and 3)

`jetF.py` computes M63's F_i = l_i(Phi_6(y)) from the definition: the Taylor jet from M40's map X0, level 9 by a
linear solve in JetSys(9), Phi_6 = [Delta(u.grad|grad chi|^2)]_6 by polynomial arithmetic (M18 Lemma 1), all in arb
midpoints at 300 bits on points polished at fixed (h, g, s). Checks per point: level-9 residual below 1e-73; F_i
unchanged to 1e-80 under another normalisation of the level-9 kernel; the CORE10 point matches (nr2, ni2) to 1e-76.

**3.1 The jet functionals along the arcs** (`jetF_*.txt`; log10 |F_i| at |g| = 1e-2 ... 1e-5):

| half-arc (class) | F1 | F2 | F3 | F4 | F5 |
|---|---|---|---|---|---|
| 75293- (2) | -1.95 | -0.90 | 0.23 | 0.96 | 5.52, 5.94, 6.51, 7.02, 7.50: slope -1 |
| 63876- (2) | -3.05 | -2.13 | -1.21 | -0.06 | 4.01, 4.47, 4.83, 5.30: slope -1 |
| 29225+ (1) | -1.99 | 0.22 | 1.76 | 2.11 | 6.32 |
| 52560- (1) | -3.45 | -2.38 | -1.21 | -0.75 | 2.70 |
| 36387- (3; three points) | -0.75 | -0.76 | 1.65 | 1.91 | 5.74, 6.64, 7.23 |

F1..F4 converge to finite non-zero values on all five; F5 has a simple pole on classes 2 and 3 (g F5 -> 290 on
75293-) and converges on class 1.

**3.2 CORE10's rows are g times the jet functionals** (`fitmono.py`, `jetF_fit.txt`; 30 points on five arcs).
log10 |row_j / F_j| fitted by const + a log h + b log|g| + c log|s|:

| row / functional | a | b | c | 10^const | max deviation |
|---|---|---|---|---|---|
| core[8] / F1 | 4.001 | 0.999 | 3.003 | 30780 | 0.006 |
| core[5] / F2 | 4.999 | 1.000 | 3.998 | 24568 | 0.006 |
| core[9] / F3 | 5.03 | 1.005 | 3.88 | | 0.04 |
| core[6] / F4 | 7.03 | 0.981 | 4.95 | | 0.24 |
| core[17] / F5 | 6.4 | 0.999 | 3.98 | | 0.22 |

So core[8] = c h^4 g s^3 F1 and core[5] = c' h^5 g s^4 F2 (c near 30720 = 2^11 15, c' near 24576 = 2^13 3; the
integers are guesses), which refines c6e4bc52 ("constant multiples") by the constants' dependence on (h, g, s);
core[9], core[6], core[17] are g times mixtures (c6e4bc52). Every row carries exactly one power of g: M64's W0 in
T = W0 d_z E.

**3.3 Answers.**
- *Why F1..F4 = O(g).* Because the rows are g F_j and F1..F4 are regular at the edge. They are regular although
  the jet has a pole of order up to 3: l1..l4 do not see the escaping directions to the orders that occur
  (numerical: the limits are finite on five arcs). A partial reason is M63's triangularity in the z-exponent
  (584ee5f0): a direction of generation k at stage 10 reaches z-exponents at most k (M63's table: K reaches 2, X0
  reaches 3), and the shears of levels 7, 6, 5 have generations 3, 4, 5, while l1, l2 live on z^5, z^4. That covers
  F1 on classes 1 and 2 and F2 on class 1 (heuristic). For F2 on class 2, for F3 and F4, and for class 3, no hand
  reason was found. The leads of the brief: the factor W^2 of M64 (1) is the right one, as one power of W0 in the
  rows; M63's minor and the reading of F_i as axis derivatives were not needed.
- *Is it true on the whole cover?* The mechanism (Lemma L, the chain) does not use E_T, and the referee's three
  cover branches are class 2 in the rows. The ideal-level statement "F1..F4 in (I : g^inf) + (g)" is the statement
  that the stripped rows vanish on the bounded limits; with rows = g x monomial x F_j on the cover and F_j regular
  on bounded branches it holds. Not run at the ideal level (the saturation of the check stays unfinished).
- *Why F5 survives on class 2, in CORE10's rows.* core[17] = g F5 x monomial and F5 has a simple pole exactly when
  the limit is not an (AX0) stage-9 jet. Reading (heuristic): F5 is the one stage-10 functional that sees the chain
  vector k(g) at first order, so its residue is a non-zero multiple of the 15th (AX0) condition delta. M65 Sec.
  4.4's vanishing combination is not the reason: by M96's identity (bulletin, 26 Nov 09:09) E_T's conditions
  involve F1..F4 only.
- *Is the pole order a property of the limit point, with a parameter-level description?* Yes for the low jet: class
  1 iff y_lo* is the low part of an (AX0) stage-9 jet, so (h*, s*) lies on the stage-9 exceptional curve of
  (AX0)(i). Not a condition on (h*, s*) alone off that curve, and v -> 0 plays no role.

## 4. The rescaled system and near-failures (question 4)

In the jet normalisation (rows divided by g and by the monomial in (h, s)):
- at a class-2 or class-3 end: (F1, F2, F3, F4) -> finite values, F5 -> infinity;
- at a class-1 end (y0, c'): F1..F4 -> F_i(y0), the values at the (AX0) jet, and F5 -> a finite value that depends
  on c'. Check (arb): at the end of 52560- the arc values (3.5809e-4, -4.2129e-3, -6.1484e-2, 0.17942, +505.5) against
  the (AX0) jet's (3.5772e-4, -4.2088e-3, -6.1412e-2, 0.17927, -164.1) at |g| = 1.7e-5: F1..F4 agree to 1e-3, F5
  does not. At the (AX0) jet all five F_i are unchanged to 1e-87 when e7_1 goes from 0 to 1.

**Reduction (heuristic; each step is a numerical observation above).** Let y_n be invariant stage-10 jets with
g_n -> 0, h s -> h* s* != 0 and bounded levels 3-5. F5 = 0 along the sequence excludes a pole of F5, so the limit is
of class 1: the low jet tends to an (AX0) stage-9 jet y0. F1..F4 are continuous there, so F1(y0) = ... = F4(y0) = 0.
Hence: **if F1..F4 have no common zero on the (AX0) stage-9 jets with s != 0 (the set Z_0), no failure or
near-failure of (i) concentrates at the edge g -> 0 with bounded low jet.** Z_0 is four conditions on a curve.
(AX0)(i) at stage 10 is weaker than Z_0 = empty: it has F5 as well.
- Evidence for Z_0 = empty (sample): at the 17 class-1 half-arc ends evaluated (`jetF_class1.txt`, arb, at
  |g| = 2e-5 .. 2e-4, where F1..F4 equal their limits to about 1e-3) all four are non-zero at every end, with
  log10 |F_i| between -3.4 and 8.3. There is no natural scale for "small" here; the smallest set is 52560-'s
  (3.6e-4, 4.2e-3, 6.2e-2, 0.18), at the smallest jet (levels 3-5 below 0.25). Two of the 17 (50437+ from g < 0,
  53478+ from g > 0) are the two sides of one crossing of the wall by E_T(R), at (h*, s*) = (1.2453, -0.7483).
- What this does not say: nothing about the 28 stretches on which the kernel-form point itself grows, and nothing
  about ends where kappa_6 = 0 (a double zero of W, (AX0_2)).
- **Is the edge a degeneration like Fable's field at h = k = 0?** No in the jet normalisation: the five functions
  do not vanish together at the edge; four are regular and one blows up or is regular. The small values of M81's N
  near g = 0 are the factor g (and s^3..s^5, h^4..h^7) of CORE10's rows over a term scale f_abs that does not share
  it.
- **For Route B:** near the wall use F_j = row_j / (g x monomial); then max_j |F_j| is bounded below near every end
  examined, and on class 2 it tends to infinity.

## 5. Side questions

5. *The bulk trend.* One power of g in U28's "g^2" is the factor of Sec. 3.2. The rows also carry h^4..h^7 and
   s^3..s^5, which f_abs does not, so cross-sectional exponents in |h|, |s| mix these with the jet's own size. Not a
   law; the second power of g in the bulk was not examined.
6. *The edge s -> 0.* Not done. The same method should apply with the harmonic direction g(Im zeta^n) in place of
   the shear: its second-generation coefficient is 8 s (M63 Sec. 4: 2688 s Re zeta^5), M70's other pivots are powers
   of s, and M64 identifies the invisible direction at s = 0 with the free function a(X) of the symmetric family.
   Expected: orders 0 or 1 of CORE10's rows = their factor s^3..s^5 against poles of the F_j; bounded E_A ends =
   the analogue of class 1. M56's model holds e7_4 = 0 and is singular on s = 0 (K45), so the tools here need the
   chart with e7_0.

## 6. What failed, limits

- First guesses for the class criterion (v(y) -> 0; Lq -> 0) were wrong (NOTES, Dead ends).
- No ideal-level check mod p was run: the natural one (the SB coordinates as unknowns, the flat limit at g = 0)
  needs a re-elimination of M70's even core that keeps e5_1, e6_2, e7_1; not done.
- Fact 3 is exact at random points only; (N) of Proposition P is assumed; kappa_6 was not identified with g'(x0).
- The stage-10 statements (Sec. 3-4) are numerical: no exact engine for Phi_6 at g -> 0 was used, and F3, F4's
  blindness to the chain has no hand reason.
- jetF.py on 36387- (class 3) gives three good points; below |g| = 3e-4 the float64 start is too poor to polish.
- 13 of the 70 half-arcs are not classified (5 not asymptotic, 8 without points in the window).

## 7. Unfinished runs, cluster requests

None pending. The prior check's Singular saturation (`prior/g0_limit.py`) stays unfinished and is no longer needed
for the explanation.

## 8. Next steps (what I would do next)

1. **Z_0 at the ideal level** (a day; cluster for the symbolic part). M48's stage-9 core of (AX0) with (h, s, g_1)
   plus M63's F1..F4 at g = 0 (M40's engine has no division by g): the census of M48 (27,924 points, p = 101-113)
   repeated at stage 9 with the four functionals evaluated at each exceptional point; then the curve itself. A
   `[1]` would be "(i) holds near g = 0 for bounded low jets" mod p.
2. **Fact 3 and kappa_6 symbolically** (hours, workstation): the 28 x 19 matrix over Q[e3, e4, h, s]; with it
   Proposition P needs only (N).
3. **The chain as coordinates** (hours): E6 = g e6_2, E7 = g^2 e7_1 (and E5 = g e5_1): re-eliminate M70's even core
   keeping the three; expected regular at g = 0, with the boundary pieces D1, D2 as its fibre. This is the chart at
   the g0-edge that M93's boundary list asks for (its "order 3" at g0 -> 0 should be the chain's three links).
4. **The edge s -> 0** by the same method (side question 6), in a chart with e7_0.
5. **F3, F4:** the columns of the compensated shears on the z^2, z^3 rows of stage 10 (M63's `e7_indep.py` extended
   by one generation): why Delta_2 kills them.
6. Certify the other 22 class-1 ends (`ax0cert.py`, a minute each) and follow the real (AX0) stage-9 curve between
   them (Newton in h), with F1..F4 along it.

## 9. What this says about the structure (graded)

- (exact + hand derivation) g is not only W(0)/2: it is the symbol with which the equations see the shear
  phi(x) e_y of u. The edge g -> 0 is where that shear decouples. This is the same statement as u = N/W on the
  symmetry line.
- (numerical, 50 half-arcs) The closure of the stage-9 cover at g = 0, in low coordinates, is the set S0 of jets
  that satisfy (AX0)'s stage-9 system minus one condition; (AX0)'s jets are the codimension-1 part. So (AX) at
  g -> 0 and (AX0) are linked by one missing condition, and (AX0)'s "one stage earlier" is that condition.
- (numerical) (AX)'s five stage-10 functionals extend to the wall: four continuously, the fifth with a simple pole
  whose residue vanishes on (AX0)'s jets. Stage 10 of (AX) near the wall is governed by four functions on (AX0)'s
  stage-9 curve.
- (heuristic) The pole orders 1, 2, 3 count the links of the chain that fail; at stage L the chain has L - 6
  links, so the order of the g0-edge grows with the stage.
- (numerical) E_T(R) does not accumulate at near-failures at this edge; it leaves D_ell through the wall g = 0 at
  isolated points of two kinds, and what looked like closeness to failure was CORE10's factor g.

## 10. New ideas and unexplained observations

Ideas:
- I-a. Z_0: "F1..F4 have no common zero on the stage-9 jets of (AX0) with s != 0" as the finite statement that
  closes the edge g -> 0 of (i) for bounded low jets (Next steps 1).
- I-b. Normalise CORE10's rows by g h^a s^b before any bound or statistic (Route B, U28).
- I-c. Chain coordinates (g^k e_n) as the chart at the g0-edge for M93's lifting route (Next steps 3).
- I-d. The same analysis at s -> 0 with the harmonic direction and at h -> 0 with K (pivot 1680 h): each parameter of
  the 2-jet is the symbol of one kernel direction (s: g(f); 2h + s: s(Re zeta^n); g: s(x^n); h: kk), so each edge of
  the parameter space has its own chain and its own (AX0)-like limit problem.
- I-e. Lq = d_y^2 |B|^2 (0)/2 (M63's unexplained quantity).
Unexplained:
- U-a. Why l3, l4 are blind to the shear chain at stage 10 (F3, F4 regular on classes 2 and 3).
- U-b. F5's pole is simple also on class 3 (pole 3 of the jet): l5 kills two orders of the chain there.
- U-c. On some class-2 ends v(y) -> 0 linearly in g (75293-, 53478-), on others not (63876-, 38791+).
- U-d. kappa_6 against g'(x0); the constants 30720, 24576.

## 11. Files (all in `swarm/M94/`)

- `theorem.md`: Facts 1-3, Lemma L, Proposition P. `NOTES.md`.
- Exact: `sbrows.py` -> `sbrows.txt` (the shear rows); `elimpivots.py` -> `elimpivots.txt` (pivots of M70's
  back-substitution); `sbchain.py` -> `sbchain.txt` (rank and kernel at g = 0, 12 random rational points).
- Numerical: `jetorders.py` -> `jetorders_7.txt`; `classify2.py` -> `classify2_70.txt`; `ax0test.py`;
  `classify.py` -> `classify_70.txt` (superseded); `ax0_odd.py` -> `ax0_odd.txt`; `jetF.py` -> `jetF_<arc>.txt`
  (five arcs), `jetF_class1.txt`, `jetF_pts_<arc>.txt` ((g, h, s) of the points); `fitmono.py` -> `jetF_fit.txt`.
- Certificate: `ax0cert.py` -> `ax0cert_52560m.txt`.
- Commands: every script is run as `swarm/sw run M94 swarm/M94/<script> <args>`; the arguments are in each output's
  header or in NOTES.md. Inputs read: `swarm/M56/runs/qmodel.pkl`, `swarm/M79/scratch/tmp/evencore_q.pkl`,
  `swarm/M65/work/x0_Q.pkl` (git-ignored, regenerable by M65's s12), M81's `starts.json`, `arcs.py`, `c10.py`.

## 12. Candidate entries (for the orchestrator and the referee)

- Fact (exact, one point): a real invariant stage-9 jet over (h, 0, s), s != 0: (AX0)(i) fails at stage 9 at a real
  point (evidence for 6aa2ca0d, now CLAIM by census).
- Fact (exact): the shear rows, Fact 2 of `theorem.md`.
- c6e4bc52: core[8] = c h^4 g s^3 F1, core[5] = c' h^5 g s^4 F2 (numerical fit).
- U28: rewritten: the edge order 1 is the factor g of the rows; in the jet model no row vanishes at g -> 0.
- Knowledge: K-new "At g -> 0 only the shear coordinates escape; classes = (AX0) stage-9 jet or not; normalise rows
  by g".
