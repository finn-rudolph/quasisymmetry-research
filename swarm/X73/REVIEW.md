Last updated 2026-12-02 by the referee of X73 (Claude Opus 5.5)

# X73 review: (R5), level 5 at all constants

Read: `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `NOTES.md` and the six proof files (`fibers.md`, `one_slope.md`,
`constant_curvature.md`, `curvature_ends.md`, `small_curvature.md`, `zero_quadrupole.md`). Scripts read:
`one_slope.py`, `constant_curvature.py`, `constant_curvature_certificate.py`, `curvature_ends_certificate.py` (the
elliptic part), `first_derivative.py`, `compatibility_check.py`, `fiber_rank.py` (head), `pole_symbols.py`,
`brief/export_L5.py`. Also M126 `lane/result.md` Sec. 1, 2 (Prop. 2.2), 4.1-4.2; M132 `REVIEW.md` addendum; X64
`REVIEW.md` verdicts 1-5; M128 `REVIEW.md` open question 2; `rounds/R14/critic.md`; graph facts da2ce361, 2f15dd88,
7f470209, 5c076437, 999338b7.

All runs on cores 0-3 through `swarm/sw run X73` (2 GB). Scripts and logs in `review/`:

| script | what it does | output | time |
|---|---|---|---|
| `indep_engine.py` | **independent near-axis engine**, written from the definitions: real Bishop coordinates (s, y1, y2), metric h^2 ds^2 + dy1^2 + dy2^2, harmonic chi to degree 5, F, G, H, W, c_3, c_4, c_5 from the pure W rows, level 2 by integrating (L2), h's Taylor coefficients derived from (D); exact over Q. Compares with X64's `C3.txt` and all 12 rows of `brief/res_L45.json` at the same jets | `indep_engine.txt` | 2-4 s per seed |
| `cc_indep.py` | own re-derivation of the constant-curvature theorem: algebraicity resultant; every place over x = infinity with own face bookkeeping (exponents affine in the order, dominance checked on each open interval) | `cc_indep.txt` | 3 s |
| `zq_indep.py` | own check of `zero_quadrupole.md` (conic reduction; reducible case; level-5 H04) | `zq_indep.txt` | 1 s |
| `os_indep.py` | own check of `one_slope.md`: Dn from C3, top parts and resultant, bounded-speed equations | `os_indep.txt` | 4 s |
| reruns | all 13 lane checks on a clean copy (`git archive HEAD swarm/X73`, symlinks to X64, M126, M132) | `rerun/` | 0-8 s each |

## Verdicts

**0. The input equations (new, referee).** X64's level-3 row C3 and all twelve exported rows (L4_W11, L4_H03..H30,
L5_W12, L5_W21, L5_H04..H40) agree **exactly** with the independent engine at seven random rational points with
non-helical, non-symmetric axes (Taylor orders 12-15 in s; the coefficients of c_3, c_4, c_5 come out as -12i, -24i,
-40i times conj(K)^2, M126 Lemma 4.2). Negative control: perturbing one order-4 Taylor coefficient of h (h_FFGG) changes
exactly the five L5_H rows. Before this, the level-5 rows had a second engine only on the helical family (M132
REVIEW, addendum). Every result below rests on these rows; they are now confirmed from the equations on. Evidence:
sample-point identity test (exact over Q at 7 points), the standard for an exporter.

**1. Cubic recovery and the compatibility lemma** (`fibers.md`, Lemma 1 and "Why one scalar H equation suffices").
Statement: on M126's chart K Kbar Q Qbar w_0 != 0, with a = g/K, b = gbar/Kbar, at a state of X with h_FFF := Xi_4,
the seven level-5 rows in the five new constants have coefficient rank 3 + 1_{Da != 0} + 1_{Db != 0}; where
Da Db != 0 they are consistent with the unique solution (M, L), M = the recovered third derivatives of log w, L =
h_FFFF from H_22; along an X-orbit in that set, levels <= 5 <=> Phi = (w_0, Xi_4, M, L) constant.
- I re-derived the identity {F, R} = B(E) - h_G E + w_G R from M126 Prop. 2.2 and (D) (the defect is
  -h_G w + w_F G + w_G h = 0 by (D)), and the degree-3 bookkeeping: with E_{<=2} = R_{<=2} = 0 along the arc,
  R_3 = 0 at the point, h_G(axis) = 0 and E_3 = 0 at the point, the degree-3 part is
  det(grad F_1, grad R_4, B_0) = B_0 D E_3; the same identity applied to differences of upper constants gives the
  rank formula off the guard. Lemma 1's derivative formulas DP, DT re-derived by hand.
- `compatibility_check.py` reproduces ranks 3, 4, 4, 5 on the four strata.
- **ACCEPTED** (proof read line by line; inputs confirmed by verdict 0). This also proves the brief writer's
  measured pointwise rank 5 and consistency.

**2. Stationary slope** (`one_slope.md`). Real case (b = conj(a)): elementary, **ACCEPTED**. Complex case: own
recomputation (`os_indep.py`) reproduces the coefficient -2k^2 of Dn in C3, the top parts -8(n+7)(n+9) and
-(25n^2+109n-1278)/3, the resultant 1357824 and the three bounded-speed equations. The unbounded-speed cases (l ~ L
k^d, and l ~ -k with the m-table) are reproduced only by the lane's certificate. **Accepted in outline.** Missing for
ACCEPTED: an own recomputation of the d > 0 faces and of the l ~ -k table.

**3. Theorem 2** (`fibers.md`): every moving orbit on the guard lies in E_7 = {rank d(Phi, D Phi) <= 7}; an orbit
meeting the complement of E_6 has an algebraic curve as Zariski closure; transcendental orbits lie in E_6; E_7 is a
proper subset of each guarded fixed-w_0 chart for every lower constant vector, and of the symmetric section.
- Logic correct: the implicit-function bound on the fibre of (Phi, D Phi) and irreducibility of the Zariski closure;
  the scaling S_T makes the highest parts constant-free and a nonzero highest-part minor gives a nonzero minor at
  S_T(x_0) for large T at every specialisation; the amplitude scaling moves w_0. Mod-p determinants by good
  reduction are valid.
- The three determinants (2575051, 55513663 mod 67108837; P*: 35282989 mod 67108709) reproduce identically.
- **Accepted in outline** (logic read; certificates rerun, not re-implemented). Missing for ACCEPTED: an
  independent computation of one rank-8 minor (for instance from `review/indep_engine.py` plus a Taylor solve of
  levels 3-4, as X64's referee did).
- Its significance is smaller than the headline suggests: see Errors 1.

**4. Proposition 3** (`fibers.md`): at every lower constant vector and w_0 != 0, {D Xi_4 = 0} is an irreducible
hypersurface of the 7-dimensional fixed-w_0 quotient, {D Xi_4 = D^2 Xi_4 = 0} has dimension <= 5, and the closure of
the upper values (h_FFF, m, h_FFFF) supporting a moving solution has dimension <= 4 (<= 3 for transcendental orbits).
- The argument is sound: A is affine in u with unit coefficient (irreducible); A_top does not divide B_top
  (A_top vanishes at u = 56/3 on the test line, B_top = -632661000 there), so the quadratic is primitive; a squarefree
  degree-6 restriction of the top discriminant excludes a square; leading parts multiply in the graded Laurent ring;
  then fibre-dimension stratification. It uses X64's universal generator, whose input is ACCEPTED (X64 REVIEW
  verdict 1).
- `first_derivative.py` reproduces. **Accepted in outline**, as X64's universal computation was (verdict 5). Missing
  for ACCEPTED: an own computation of the top parts.

**5. Constant curvature** (`constant_curvature.md`): every solution of levels <= 5 with w_0 != 0 and K Kbar constant
!= 0 is Killing, at all constants, over C with independent bars and on real arcs; torsion arbitrary; c, d or u = 0
allowed. Own re-derivation (`cc_indep.py`), from the equations of verdict 0, in the section K = 1, (a - b)/2 = 1:
- level 2 re-derived: Dx = h_F - 1 - x^2 + 2u, i tau = 1 - u, Dk = 0 checked;
- the coefficient of Dv in C3 is -4ku; the top parts of W_11/i and H_03 at (x, u, v) = (T, 2T, T^2 V) are
  2(3V^3+26V^2+8V+152) and -(V^4-57V^3-1362V^2-52V+552)/(24k^2), full degree 3 and 4, resultant 398856092112:
  u is algebraic over C(x) whenever x moves and u != 0;
- every place over x = infinity, with the unreduced rows and u = U x^e: e in (1,2): C3 face coefficient
  -2U^2 k (e-1)(4e+1); e > 2: -16U^4 e k (3e-1); e = 2 (C = 2U-1): C3 gives (C+1)^2(40C^2+23C+1), W_11 gives
  (C+1)^3(40C^2-8C+1), no common root with U != 0 (the lane's pair is the same modulo the acceleration); e < 1:
  W_12 has face x^7 with coefficient 2880/k (W_12/i in this section; u-independent, so it also covers the helical
  case u = 0); e = 1: W_11/i face x^5 coefficient -72 z0 (z0-1)(z0+1);
- z0 = +1 and z0 = -1 computed separately (no exchange used): small component V x^t, t in (-1,1): C3 coefficient
  4Vk(t-1)(2t+3) != 0; t < -1 (and a vanishing component): W_11 and W_12 give 8 omega_G +- 1 = 0 and
  1112 omega_G +- 55 = 0; t = -1: three linear rows, augmented determinant 1774080 != 0 (the lane's -167650560 is the
  same up to row factors).
- The case split covers every place (u's leading order e > 1, = 1, < 1; then the small component's order). The face
  bookkeeping checks strict dominance of one exponent on each open interval, so arbitrary Puiseux denominators are
  covered. **ACCEPTED** (exact; independent re-derivation from independently confirmed equations).

**6. Both quadrupoles zero** (`zero_quadrupole.md`): Q = Qbar = 0 identically, w_0 != 0: real data are Killing at
level 4 for every sign of h_F; over C the only moving level-4 family (h_F = 0, g = 0, gbar != 0, omega_F = 17/4,
h_FF = h_FFF = 0, l_FF = -73/16, l_FG = -11 omega_G/4) fails level 5 (H_04 = (28 delta^3 omega_G - 35 delta^2 k -
64 h_FFFF k^3)/(1536 k^3)). Own check (`zq_indep.py`): conic reduction of C3/k, of the trace and of H_03, the
reducible case, the vanishing of C3 and all L4 rows on the control, and H_04 reproduce exactly. **ACCEPTED**. It
extends M126 Theorem 6 [5c076437] (elliptic, level 4) to all signs of h_F.

**7. Places over infinite curvature** (`curvature_ends.md`) and **zeros of curvature** (`small_curvature.md`), on an
algebraic orbit with nonconstant k: the table of `result.md`, the bound of six h_FFF values, and the real elliptic
corollary (alternative 1 forces 81 h_F l_FG + 23 (h_F omega_F + h_FF) omega_G = 0, even at a nonreal place).
- Case structure read; coverage complete (x unbounded / bounded with l bounded / bounded with l unbounded; at zeros:
  p > 1 excluded, then d <= 1, then the normalized system). The reality argument of the corollary is right: the
  certificate substitutes Y from the h_FF formula before taking the odd part in a_0, so both parts are real.
- Spot checks of my own: the residue polynomial factors as 16(T+9)(5T-583) at S = 0 and -45T(3711T+57904)/64 at
  S = (64-29T)/16; the quartic of the tie resultant has positive coefficients in s+1; s^2+4s-3 has no root in
  (-1,0); resultant 81684.
- Certificates rerun identically. **Accepted in outline.** Missing for ACCEPTED: an own recomputation of the
  leading faces (the `cc_indep.py` bookkeeping extends directly).

**8. Diagnostics** (`height_three.py`, `isotropic_quadrupole.py`): the three-resultant height argument does not lift
uniformly; a 3-variable flow on the one-sided complex divisor Q = 0. **CLAIM** (incidental, not used).

**9. The brief writer's first test.** Pointwise rank 5 and consistency: proved by verdict 1. Generic rank 7 of
d Phi: implied at every lower constant by verdict 3. The parity explanation of rank 6 on the symmetric fixed set:
an argument consistent with the symmetric test point (rank 6 undifferentiated), not proved; CLAIM.

## Errors and overstatements

No mathematical error found.

1. `result.md` l. 3 and l. 19, and the orchestrator's commit 3a96989 ("(R5) confined to an explicit proper algebraic
   locus"): true, but weaker than it reads. Every moving orbit already lies in the hypersurface {D Xi_4 = 0}, which
   is explicit and proper at every constant (the lane's own Proposition 3 makes it irreducible and nonzero). E_7 is
   not described (no dimension, no components). The substantive confinement is: constant curvature is impossible
   (verdict 5); orbits off E_6 are algebraic; the upper values lie in a set of dimension <= 4; algebraic orbits obey
   the boundary table. Correct statement: "every non-Killing solution of levels <= 5 has nonconstant curvature; it is
   algebraic unless it lies in E_6; if algebraic, the zeros and poles of its curvature obey the table".
2. `constant_curvature.md`: "the coefficient of W_12 at order x^7 is 2880i/k_0" is normalization-dependent (2880/k
   for W_12/i in the section K = 1, Kbar = k). Harmless: only nonvanishing is used.

## Relation to the graph

M132's results (P*, the helical level-5 statement) are not yet in the graph; X73 builds on them.

- **New, ACCEPTED: (R5) for constant curvature.** Proposed text: "Every solution of levels <= 5 (vacuum, W != 0 on
  the axis) whose axis has constant curvature on an arc is Killing, at all constants, over C (independent bars) and
  for real data; torsion arbitrary. Hence (R5) <=> every solution of levels <= 5 has constant curvature (Killing
  germs have helical axes, M126 Cor. 3.1). It contains M132's helical-family statement." [exact | ACCEPTED] X73
  `constant_curvature.md`, certificate `constant_curvature_certificate.py`; referee `review/cc_indep.py` (own code),
  inputs confirmed by `review/indep_engine.py`. Level 5 is needed: P* is a constant-curvature level-4 solution.
- **New, ACCEPTED: a new part of (N) [2f15dd88] and (N_sigma) [7f470209].** "No pair as in (N) with W != 0 on Gamma
  has an axis of constant curvature on an arc." Proof: verdict 5 makes the data constant on the arc, so S = 0 there;
  M126 Cor. 3.1 gives a circular helix with tau = Omega cosh d != 0, analytic continuation along the closed axis
  gives a closed circular helix with tau != 0, which does not exist. (Without ellipticity: a closed constant-curvature
  axis with W != 0 is a circle with constant axis data and h_F = omega_0^2 |z|^2 > 0, M126 Cor. 3.1.) This is the
  referee's corollary; the lane did not state it.
- **New, ACCEPTED: level 5 as rational first integrals.** "On M126's chart K Kbar Q Qbar w_0 != 0 with
  D(g/K) D(gbar/Kbar) != 0, the five level-5 constants are rational functions M (third derivatives of log w) and L
  (h_FFFF) of the state of X; the seven level-5 rows have coefficient rank 3 + 1_{Da != 0} + 1_{Db != 0} and are
  consistent on that set; along an X-orbit there, levels <= 5 hold iff Xi_4, M, L are constant. Every moving real
  orbit has a subarc in that set (complex: X73 one_slope.md, accepted in outline)." [proved | ACCEPTED] X73
  `fibers.md`; `compatibility_check.py`. Uses 7f4c1a9f, 64f35a61. It refines 7f4c1a9f.
- **New, accepted in outline: algebraicity and dimension at level 5 (X73 Theorem 2, Proposition 3).** Text as in
  verdicts 3 and 4, all lower constants, w_0 != 0, on the chart K Kbar Q Qbar != 0. This answers M128 REVIEW open
  question 2 at level 5 off E_6 (see What it answers). Related: X64's codimension-3 result at generic constants
  (X64 REVIEW verdict 5).
- **New, ACCEPTED: quadrupole-free axes at all h_F.** "Q = 0 on an arc (vacuum, W != 0): real germs are Killing at
  level 4 for every sign of h_F; over C one moving level-4 family exists (h_F = 0, g = 0) and fails level 5."
  [exact | ACCEPTED] X73 `zero_quadrupole.md`; referee `review/zq_indep.py`. Extends 5c076437 (elliptic) and
  999338b7.
- **New, accepted in outline: boundary conditions of algebraic level-5 orbits** (zeros and poles of K Kbar; the
  real elliptic corollary). Text: the table of `result.md` with its hypotheses (algebraic orbit, nonconstant k,
  K Kbar != 0 on the germ).
- **Engines:** "The level-5 rows of `swarm/X73/brief/res_L45.json` (M126's engine with the quintupole) and X64's C3
  agree with an independent engine at random general axes" [exact | referee's check, 7 points] (add to 64f35a61 or
  as an engine fact; `review/indep_engine.py`).
- No accepted fact is contradicted.

## Open questions

1. Does E_6 (rank d(Phi, D Phi) <= 6 on the 8-dimensional quotient) contain a moving X-orbit? A count suggests it is
   empty: the expected codimension of rank <= 6 for a 14 x 8 matrix is (14-6)(8-6) = 16 > 8. For E_7 it is 7, so E_7
   is expected to be a curve at fixed constants; and Z = {D Phi = 0} (6 equations on the 7-dimensional fixed-w_0
   quotient) is expected to be a curve, in which case every level-5 orbit is a component of Z, hence algebraic. Is
   dim Z = 1 at all constants?
2. Alternative 2 (k -> infinity with (Dk)^2/k^3 -> -1, bounded x and tau): does level 5 exclude it? For real elliptic
   constants off {81 h_F l_FG + 23(h_F omega_F + h_FF) omega_G = 0} and off the three alternative-3 lower loci, it is
   the only pole type left.
3. The zeros of k: which of the branches A^2 = 1, (B - A)^2 = 1 survive at the next order?
4. The complex strata outside the rank classification: K Kbar = 0 identically, and one-sided Q = 0.
5. On the compact normalization of an algebraic orbit, D is a meromorphic vector field with sum of orders 2 - 2g.
   From the table: at a pole of k of alternative 1 its order is +1; of alternative 2 or 3 (pole order N) 1 - N/2; at a
   zero of k with B != 0 (zero order N) -(N - 1); equilibria (Killing points) add positive orders. Is the total
   compatible with 2 - 2g, and what do the places where k has a finite nonzero limit (x, Q or Qbar leaving the chart)
   contribute? The lane did not need them.

## What it answers

- **Premise.** The brief asked the right question: (R5) is sufficient for (N) and (N_sigma) at W != 0, level 4 is
  not rigid (P*), and the brief kept all constants and W free. It also asked for M128's excess-component question at
  level 5.
- **(R5) is not settled.** What the lane settles at all constants: constant curvature is rigid (so (R5) <=>
  "curvature is constant along every level-5 solution"); level 5 is six rational first integrals; orbits are
  algebraic off E_6; the upper values have dimension <= 4; Q = 0 is rigid.
- **The critic's test.** If everything holds as stated, a counterexample to (R5) can live only (a) as a
  transcendental orbit inside E_6, with upper values in a set of dimension <= 3, or (b) as an algebraic orbit with
  nonconstant curvature whose zeros and poles satisfy the table; for real elliptic constants off an explicit
  hypersurface and three lower loci, every pole of k is nonreal-type ((Dk)^2/k^3 -> -1), so a real germ would see
  its curvature blow up only at nonreal places; or (c) on complex strata that real data avoid. These places are
  explicit and defined by the equations; (a) is expected empty by the count of open question 1. This is a precise
  answer to the test, much better than a generic-constant result.
- **M128's question at level 5.** Yes off E_6: the equations force an algebraic relation along every orbit that meets
  the complement of E_6 (seven first integrals of rank 7). At constant curvature, level 4 alone forces it (the
  resultant 398856092112).
- **For the equilibrium problem.** A new class of (N), (N_sigma): closed axes of constant curvature on an arc
  (W != 0). Nothing changes for pressure, W = 0 on the axis, or Theorem 1's inputs.

## Tools and techniques

- **The vacuum identity as a reduction** ({F, R} = B(E) - h_G E + w_G R). At transverse degree n - 2 it makes the
  H rows complementary to F_1^{n-1} consequences of the mixed W rows and their first derivatives. The same argument
  should make the new constants of every level n >= 5 rational functions on the state space of X, recovered from the
  mixed W rows and derivatives where the slopes move. So each level adds first integrals of X, which explains M126's
  Remark 5.2 structurally. Worth stating and proving for general n.
- **Constant-free highest parts.** A state scaling whose highest parts contain no lower constant turns a single
  nonvanishing (a minor, a resultant, a non-divisibility) into a statement at all constants. This is the answer to the
  critic's objection about exceptional constants, and should be the default for any further "all constants" claim.
- **Places at infinity with intrinsic variables** (D = l k d/dk on the function field, faces checked on weight
  intervals). With algebraicity it decides ansatz-free classes: constant curvature was decided this way.
- **The referee's independent engine** (`review/indep_engine.py`, about 300 lines, exact over Q, any axis, levels
  <= 5 in 2-4 s per point). It is the second engine for level-5 claims on general axes. Raising its transverse
  degree to 6 (chi_6, the order-5 Taylor coefficients of h from (D)) gives a level-6 checker.

## Important

1. **Verdict 5 ACCEPTED:** every level-<=5 solution of constant curvature is Killing, at all constants. Hence (R5) is
   equivalent to "constant curvature along every level-5 solution", and (N), (N_sigma) hold for closed axes of
   constant curvature on an arc (W != 0), a new part of (N) for the graph.
2. **The level-5 rows used by M132's referees and by X73 are confirmed** by an independent engine on general axes
   (verdict 0).
3. The headline "confined to an explicit proper algebraic locus" (`result.md` l. 3, commit 3a96989) overstates:
   that confinement is already given by {D Xi_4 = 0}. The graph merge should use the statements of verdicts 1, 4, 5,
   7 instead (Errors 1).
4. No accepted fact is contradicted.

## Next steps

1. **Lane: the remaining ends at level 5** (the lane's first idea; 4 h, workstation). Alternative-2 poles with
   t = k^{-1/2} (D t -> +-i/2, bounded x, tau; one scalar H equation by verdict 1), and the zeros of k on the branches
   A^2 = 1, (B - A)^2 = 1. If both close for real elliptic constants off the hypersurface of verdict 7 and the three
   lower loci, every algebraic counterexample is excluded there and (R5) is reduced to E_6 and those loci. Brief it
   with the critic's test answered as above, and require constant-free leading parts.
2. **Measurement, 1 h: dim Z, Z = {D Phi = 0} at fixed w_0**, at one random constant point mod p (and its
   constant-free top-part version). If dim Z = 1, every level-5 orbit at those constants is algebraic, and the
   top-part version may make it uniform, as in Proposition 3. If too heavy: a cluster request.
3. **Theory, 1 h: the degree count of open question 5.** Cheap now that the order of D at each place type is known.
4. **Level 6 as a filter.** If level 5 leaves exceptional loci, test them at level 6 with the independent engine
   (raised to degree 6) or M126's engine extended by c_6; each level adds first integrals (Tools, first item).
5. Graph merge: the proposed texts above; M132's facts first, since X73's statements cite them.

## Addendum 2026-12-05: verdict 2, complex case (`one_slope.md`): accepted in outline -> ACCEPTED

Late referee (Opus, API credits), cores 4-7, 1 GB. Requested as an input of X84's surface exclusion (X84 `REVIEW.md`
verdict 1, Inputs; X84 `REVIEW_3.md` Addendum 3). Own script `review/late/os_faces.py`, transcript `os_faces.txt`,
`RUN.sh`. It uses the rows of verdict 0 (X64 C3, `brief/res_L45.json`) and the row evaluator of `review/cc_indep.py`
(copied); no lane code. The graph is unchanged.

**What was missing** (verdict 2): an own recomputation of the d > 0 faces and of the l ~ -k table.

**Route.** Not the lane's term lists. The unreduced rows are evaluated exactly on a model curve with a symbolic
exponent, and with a correction symbol:
- part A: l = L k^d (1 + E k^-s);
- part B: v = 2 Qbar_0 = V k^m (1 + E k^-s), i.e. l = U/k + 2a - k - v/k;
- with D k = k l, D k^d = d l k^d, D k^-s = -s l k^-s.

The E-free part gives the leading coefficient on each exponent range; all breakpoints of the exponent lines are
checked. On every range, no term containing E has exponent (at s = 0) above that leading exponent. So each leading
coefficient holds for every Puiseux series with the given leading term, including the case where a nominal jet
coefficient vanishes.

**Results** (`os_faces.txt`, 1 s):
- **Part A, unreduced C3, l ~ L k^d.** C3 = -2k^2 (Dn - P), so these are the lane's faces times -2k^2:
  - 0 < d < 1: leading coefficient -4L^2(d + 1) at k^(3+2d);
  - d = 1: -8L^2(L + 1);
  - d > 1: -4L^3 d(d + 1) at k^(2+3d).

  So only d = 1, L = -1 remains, as in `one_slope.md`.
- **Part B, l ~ -k.**
  - m < 1: C3 has 1/2 at k^4.
  - m = 1: C3 has (4V + 1)/2; L4_W11/i has -2(20V - 1). They have no common root.
  - 1 < m < 2: C3 has 2V m^2 at k^(3+m).

  This is the lane's table exactly. W11 at 1 < m < 2 (4V(m^3 + m^2 - 4m - 8), no root there) is not needed.
- **Bounded l, a cross-check by the same route** (l = L + E k^-s). The leading coefficients of unreduced C3, W11/i and
  H03 are the lane's three equations, up to factors:
  - 4U + 3a^2 - 11aL - 4L^2;
  - 4(a^2 - 2aL + 4L^2);
  - -(6U + 7a^2 - 62aL - 80L^2)/6.

  With U inverted, the lex Groebner basis is [1].
- **The section from level two.** The section is K = 1, Q_0 = 1/2, Qbar_0 = (U + k(2a - k - l))/2, twist 2(a - k). It
  is derived from the level-two equations of `review/indep_engine.py` (D K = g - 2 Kbar Q, D g = h_F K - 2 gbar Q and
  the barred pair), written in invariants:
  - D K/K = a - 2kq and D Kbar/Kbar = b - 2 qbar/k;
  - D a = h_F - a^2 - 2kq(b - a) and D b = h_F - b^2 - 2(qbar/k)(a - b);
  - here b = a + U/k and q = Q/K^2, qbar = Qbar K^2.

  D a = 0 gives q = 1/2. l = D K/K + D Kbar/Kbar gives qbar. The barred g equation then holds identically. The four
  residuals are 0. delta = K gbar - Kbar g is constant on solutions (direct computation), so the dilation to
  delta/U = 1 is legitimate.
- **The bar exchange** (K <-> Kbar, g <-> gbar, u <-> ubar, Q_j <-> Qbar_j, i -> -i, constants fixed) maps each of the
  13 raw rows to its partner with sign +: C3 and W11 to themselves, H_pq to H_qp, W12 to W21. This is the step "exchanging the barred
  variables" for gbar/Kbar constant.

**Logic, read again.**
- The algebraicity step (resultant 1357824) and the bounded equations were already re-derived by `os_indep.py`.
- In the bounded case the n-terms are of lower order: the weights (k, l, n) = (1, 1, 2) bound the k-power of every
  n-term by the leading k-power, and the cross-check above confirms it.
- Places over k = infinity exist in the function field C(k, l, n), and D = k l d/dk acts termwise. The three cases
  (bounded l; l ~ L k^d with d > 0; l ~ -k with v = o(k^2), m < 2) cover every place.

**Grade.** Verdict 2, complex case: accepted in outline -> **ACCEPTED**. Every step now has an own check: the
algebraicity resultant, the bounded case, the d > 0 faces, the l ~ -k table, the section and the exchange.

**Relation to the graph.** [d5aef20e] note: replace "The complex case of the stationary slope is accepted in outline
(verdict 2; missing: an own recomputation of the d > 0 faces and of the l ~ -k table)" by "The complex case of the
stationary slope is ACCEPTED (X73 REVIEW verdict 2 and its 2026-12-05 addendum: own exact model-curve faces,
`review/late/os_faces.txt`)". In the verdict text, "Real case ... ACCEPTED (verdict 2)" becomes "Real and complex
case ACCEPTED (verdict 2, addendum 2026-12-05)". Add `swarm/X73/review/late/os_faces.txt` to its files.

**Effect.** This is one of the two inputs of X84's surface exclusion (X84 `REVIEW.md` verdict 1); see the X84
`REVIEW_3.md` addendum of this date.

**Reproduction.** `bash swarm/X73/review/late/RUN.sh` (1 s, 90 MB). A rerun gives an identical transcript (times
excepted).
