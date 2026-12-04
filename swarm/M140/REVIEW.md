Last updated 2026-12-04 11:20 by the referee of M140 (Claude Opus 5.5, cores 8-11)

# M140 review: signed identities on the axis (R16 strategy, P2)

Scope. M140 ended at 10:49 after 2 h 12 of its 4 h. This review covers `result.md` at 9321666 and the lane's files.

Read: `BRIEF.md`, `BRIEF_NOTES.md`, `brief/lp_vacuity.txt`, `result.md`, `NOTES.md`, `INBOX.md`; the lane's
`series_engine.py`, `zj.py`, `zsym.py`, `zsymc.py`, `krawczyk.py`, `krawczyk_sym.py`, `sym_isolated.py` and the run
logs in `lane/runs/`; `statements/N_closed_axis.md`; `swarm/X75/orbit_closure.md` (the first-derivative locus);
`swarm/X73/review/indep_engine.py`; `rounds/R16/STRATEGY.md`, P2; the graph facts 7f4c1a9f, d5aef20e, 90f798f4,
c398917b, a6f912ca, e4580e3d, 6ef55225, 4033d044, 2f15dd88, dbf359bd, 29f45d4d, 051b4d93.

All runs through `swarm/sw run M140` on cores 8-11, one thread, under 0.3 GB. The lane's scripts were copied to
`review/copy/` (only the path depth changed) so that no lane file is overwritten. Scripts and outputs in `review/`:

| script / command | what it checks | output | time |
|---|---|---|---|
| `copy/krawczyk.py copy/zj_seed1_mp_J3.json 1` and `... 0` | the two Z_3 certificates | `krawczyk_rerun_seed1_1.txt`, `krawczyk_rerun_0_sym4.txt` | about 1 min 50 s each |
| `copy/krawczyk_sym.py copy/sym4_all_mp.json 4` | a Z_4^sigma certificate | `krawczyk_rerun_0_sym4.txt` | 1 min 15 s |
| `indep_rows_check.py` | **Z_J membership without Phi**: own Taylor recursion of X, all 12 exported level-4/5 rows along the orbit, constants solved pointwise and frozen; 60 digits | `indep_rows_check.txt`, `.json` | 49 s for 10 points |
| `compare_phi.py` | the lane's Phi(p) (cubic recovery with frozen derivative, L from H22) against the pointwise solution of all 12 rows | `compare_phi.txt` | 5 s |
| `isolated_zprime.py` | rank of the Jacobians of Z_4 (17 x 14) and of Z'_4 (16 x 14, no Dk row) at all six real Z_4^sigma points | `isolated_zprime.txt` | 10 s |
| `parity_check.py` | the automatic equations on the symmetric stratum at 40 random symmetric points | `parity_check.txt` | 5 s |

Not rerun: the Newton censuses (`zj`, `zsym`, `zsymc`, `zc`, `zjp`), the traces, the complex census. They are
heuristic evidence, graded as such.

## Verdicts

Notation (the lane's): real chart z = (log kappa, Re g, Re Q, Im Q, Re Q1, Im Q1, J, log(-h_F), h_FF, omega_F,
omega_G, l_FF, l_FG, l_GG), frame K = Kb = kappa > 0, w_0 = 6; Phi = (w_0, Xi_4, M, L); Z'_J = {D Phi = ... =
D^J Phi = 0}, Z_J = Z'_J cap {Dk = 0}, both on the guarded chart K Kb Q Qb Da Db != 0, with the seven lower constants
as unknowns; sigma = the symmetric stratum Fix x {omega_G = l_FG = 0}.

**0. The engine** (`lane/series_engine.py`, copies `series_mp.py`, `krawczyk.py`).
- *Statement.* Float, 40-digit and interval evaluation of D^j Phi along X from X64's export and X73's rows, with X73's
  definitions of M and L.
- *Check.* An independent formulation that uses neither the engine nor Phi (`indep_rows_check.py`). Levels <= 5 hold
  along the orbit to order J iff Phi(x(s)) = Phi(p) + O(s^(J+1)). The 12 rows R(x; c) are affine in
  c = (h_FFF, m_FFF, m_FFG, m_FGG, m_GGG, h_FFFF) (checked on the export: degree <= 1 in c), and R(x; Phi(x)) = 0
  (M126 Prop. 7.1 and X73's compatibility lemma). So R(x(s); c*) = A(x(s)) (c* - Phi(x(s))), and with rank A(p) = 6,
  p is in Z'_J iff the rows with c frozen at c* = Phi(p) vanish at s^1..s^J. The script integrates X by its own
  Taylor recursion (60 digits), evaluates all 12 rows along the orbit (Q_j = j-th derivative), solves for c* at s^0 by
  least squares and reads the frozen rows order by order. Controls: at random real points the s^0 residual is 1e-60
  (compatibility) and s^1 is O(0.1); J = Im(conj(Q) Q'') holds along the orbit to 1e-59. `compare_phi.py`: the lane's
  Phi(p) equals c* to 6e-12 relative at all eight points (float engine), so the cubic recovery with frozen derivative
  and L from H22 agree with the pointwise solution of all seven level-5 rows.
- *Grade:* **ACCEPTED** as a tool (numerical; its equations confirmed by an independent formulation sharing only the
  accepted inputs [6ef55225], [c0286807]).

**1. Real non-Killing points of Z_3 (generic stratum) with D^2 k of both signs.**
- *Statement.* Two real points of Z_3, off sigma, with |Da| >= 1.8978 and >= 3.5249, h_F = -0.6307 and -1.6886,
  D^2 k in [-17.288889038014204427, -17.288889038014204183] and [1.38806082044332821, 1.38806082044332837]. Each is
  a regular point of a real curve of Z_3, certified with one coordinate fixed (h_FF, resp. l_FG). Six more float points
  of both signs (seed 5).
- *Check.* Both Krawczyk runs reproduce with identical output (contraction 0.101 and 0.018; every printed enclosure
  the same). The proof is sound: centre and Jacobian are enclosed by mpmath interval arithmetic (complex intervals in
  rectangular form, outward rounding; I read `mpci_mul`, `mpci_div`), the Jacobian by forward-mode interval duals over
  the box, interval Gaussian elimination for the cubic recovery (a pivot containing 0 would give an unbounded
  enclosure, so the test fails closed), and Q != 0 and h_F < 0 over the box follow from the enclosure and the
  parametrization. One technicality: the box endpoints zc +- r are rounded at 50 digits (error ~1e-50 against r =
  1e-18). With contraction <= 0.11 the test holds on the slightly smaller exact box, so the conclusion stands.
  Independent check: the frozen rows vanish at s^1, s^2, s^3 to 7e-33 (scaled) and are 1.1e-3 and 1.3e-4 at s^4. Dk =
  6e-34 and 2e-32; D^2 k = -17.28888903801420 and +1.388060820443328 in my own orbit. D^2 k != 0, so k is not constant
  on the orbit: off the Killing locus.
- *Grade:* **ACCEPTED** (exact: interval certificates in the lane's engine, reproduced; the equations confirmed by
  the independent formulation at 60 digits). The six seed-5 points: numerical.

**2. Real points of Z_4^sigma with D^2 k of both signs.**
- *Statement.* Six real points of Z_4 on sigma (D^2 k = +4.543, +23.97, +1.178, -0.2706, -2.646, +2.134), regular for
  the square 8 x 8 symmetric system; two certified (D^2 k in [4.54264919852295429, 4.54264919852295459] and
  [-2.6458308714648330, -2.6458308714648329]).
- *Check.* Independent check: at all six, all 12 rows with frozen constants vanish at s^1..s^4 (scaled 2e-35 ..
  4.5e-22; the sixth point is the least accurate) and not at s^5 (7.5e-4, 1.0e-3, 1.6e-6, 1.4e-5, 1.4e-3, 6.1e-6). c*
  has m_FFG = m_GGG = 0 to 1e-56 (symmetric constants, as for a symmetric solution). The certificate for point 4
  reproduces with identical output (contraction 0.015). The certificate covers the eight symmetric equations in the
  symmetric subspace; the other nine equations of Z_4 vanish there by the reversal parity (k, Xi_4, L, m_FFF, m_FGG
  even, m_FFG, m_GGG odd along an orbit through Fix with symmetric constants). The lane states the parity but does not
  write it down; it is the equivariance of Phi under the reversal of M128 [fa5003f0] (G -> -G flips the components
  with an odd number of G). Numerically the automatic equations are exactly 0 in float at 40 random symmetric points
  (`parity_check.txt`) and exactly [0, 0] in the interval centre evaluations. Isolation: the 17 x 14 Jacobian of Z_4
  and the 16 x 14 Jacobian of Z'_4 have rank 14 at all six points (smallest singular values 2.2e-6 .. 7.2e-4,
  `isolated_zprime.txt`). The lane checked this at the first point only.
- *Grade:* **ACCEPTED** for the two certified points (exact, with the parity accepted in outline); the other four:
  numerical (to 1e-22 or better in the independent check), isolated in Z_4 and in Z'_4.

**3. (SI_w) fails at orders <= 4** (Most important 1).
- *Statement.* No version of (SI_w) at derivative order J <= 4 of Phi: D^2 k takes both signs on real non-Killing
  points of Z_3 and of Z_4. From order 5 on, (SI_w) is the emptiness of real Z_5 off Killing (expected; the sign then
  plays no role).
- *Grade:* the failure at J <= 4: **ACCEPTED** (from 1 and 2; Z_4 is in Z_3, so the Z_4 points also give both signs on
  the symmetric part of Z_3). "From order 5 on an emptiness statement": heuristic (expected counts; no real point of
  Z_5 found, 2.4 below).

**4. The finite uniform reformulations** (Most important 2).
- *Statement.* (D_J) dim Z_J <= 0 implies (N) for closed axes with W != 0 and one critical point of kappa at which
  K, Q, Da != 0; (D'_J) dim Z'_J <= 1 implies (T) at all constants; (E_J) Z'_J = empty implies (R5) on the chart and
  (SI) with V = 0.
- *Proof check.* (D_J): the closure S of the arc through p is irreducible, of dim >= 2 (dim 1 is algebraic, Killing
  by [c398917b]); D^j Phi vanish on S as rational functions; Dk is regular on S, not identically 0 ([90f798f4]; a
  closed axis is not Killing, M126 Cor. 3.1) and vanishes at p, so by Krull every component of S cap {Dk = 0}
  through p has dim >= dim S - 1 >= 1; it contains p, where Da != 0, so it meets the guard and lies in Z_J. Correct,
  at gamma's constants as a point of the 14-dimensional space. Reality and closedness are used only to produce p.
  (D'_J): correct, for S meeting the guard (implicit in (T), where Phi must be defined on S). (E_J): the
  Nullstellensatz in the ring localised at K Kb Q Qb Da Db, polynomial in the constants; correct.
- *Grade:* **ACCEPTED** (elementary; re-derived). Which J is the first that holds: heuristic counts. The statement
  about (SI) with V = 0 is too narrow; see Errors 2 and the referee's (E'_J) below.

**5. The symmetric stratum is an excess component** (Most important 3).
- *Statement.* On sigma (dim 8 with the five symmetric constants) Dk and half of each order's equations vanish
  identically; the conditions through J = 1..5 are 1, 4, 5, 8, 9; expected dims 7, 4, 3, 0, empty against the
  generic 13 - 4J; the brief's "Z_J empty for J >= 4 except Killing" is false.
- *Check.* The parity count follows from 2. The real Z_4^sigma points are isolated points of Z_4 and of Z'_4, where
  the generic counts are -3 and -2. So Z_4 and Z'_4 are nonempty off Killing and (E_4) is false.
- *Grade:* the falsity of the brief's count and of (E_4): **ACCEPTED** (from 2). The parity: accepted in outline. The
  dimensions 7, 4, 3, 0, empty: heuristic counts (result.md l. 48 writes "has dimensions"; NOTES.md says "expected").
  Real dim-0 components at J = 4 exist (numerical, regular).

**6. (SI) has no local test** (Most important 4).
- *Grade:* the pointwise part is correct: V is free on any local transversal, so no finite-order data at a point
  refutes (SI). "Only recurrent real non-Killing level-5 motion can" is the brief writer's heuristic (Tobasco,
  Goluskin, Doering duality, which needs compactness; on this noncompact chart, orbits that leave every compact set
  and the regularity of V at the edge of the chart also matter). **Heuristic.** No identity shape was searched.

**7. D^2 k at a critical point of k** (results 8, Structure).
- *Statement.* At Dk = 0, D^2 k / k = 2h_F - a^2 - b^2 - 4(b - a)(c - d) - 4(c - d)^2 - 2(cu + dv); on real data
  2h_F + 2 beta^2 - 16 beta Im c - 8 (Re c)^2 + 16 (Im c)^2 - 4 Re(c u).
- *Check.* Re-derived by hand from K' = g - 2 Kb Q, g' = h_F K - 2 gb Q with c = Kb Q / K, u = Q'/Q: Da = h_F - a^2
  + 2c(a - b), Dc = c(b - a + 2c - 2d + u). Agrees, including the real form with alpha = 2 Re c.
- *Grade:* **ACCEPTED** (exact, by hand).

**8. Heuristic and numerical results.** Arcs of Z_3 keep the sign of D^2 k (numerical). No real point of Z_4 off
sigma; no real point of Z_5 or Z_6 (least-squares floors 1e-5 .. 1e-2); generic complex Z'_4: none from 96 starts;
complex Z_4^sigma: 91 distinct points up to conjugation, the ninth equation >= 8.6e-6 at all; J = 6 iterates run to
Da = Db -> 0. All **heuristic**, as the lane labels them. Newton on overdetermined systems finds excess components
only near its starts, and the census is far from complete (two repeats in 93 finds).

## Errors and overstatements

1. `result.md` l. 18: "six distinct real points ... (40 digits, residual <= 1e-25, isolated in the full Z_4)". Five
   have residual <= 1e-25; the sixth 1.4e-18 (l. 89). The lane checked isolation at the first point only (l. 87).
   Correct: five at <= 1e-25, the sixth at 1.4e-18; all six are isolated in Z_4 and in Z'_4 (referee,
   `review/isolated_zprime.txt`).
2. `result.md` l. 135-136: "(V = 0 ...) extends to all constants exactly when Z'_J is empty for some J, expected from
   J = 5". Not "exactly when". V = 0 works iff q (Dk)^2 lies in the guarded level-5 ideal I_J (tower order J - 1,
   constants free). For the integral argument any power of Dk serves, and (Dk)^(2N) in I_J for some N holds iff
   Z'_J lies in {Dk = 0}. That is weaker than Z'_J = empty and is expected already at J = 4 (below, (E'_J)). The
   real Z_4^sigma points do not obstruct it: Dk = 0 there, and they are reduced isolated points of Z'_4. Same at
   l. 35-36 and l. 51.
3. `result.md` l. 48: "Z_J^sigma has dimensions 7, 4, 3, 0, empty": expected dimensions (heuristic), as NOTES.md says.
4. NOTES.md (10:37) cites `lane/runs/sym4c_census_partial.txt`, which is not in git; `result.md` cites only the final
   census, which is. Every file `result.md` cites is in git.

None of these changes a conclusion.

## The referee's (E'_J): the finite form of (R5)

Let I_J be the ideal of D Phi, ..., D^J Phi (= that of G, ..., D^(J-1) G, X75) in the coordinate ring of the guarded
chart (K Kb Q Qb Da Db inverted), w_0 = 6, the seven constants as unknowns.

**(E'_J):** every point of Z'_J has Dk = 0. Equivalently (Nullstellensatz) (Dk)^N lies in I_J for some N.

- (E'_J) implies (R5) on the guarded chart, at all constants, over C (independent bars) and for real data. A level-5
  orbit through a guarded point lies in Z'_J, so Dk = 0 along it; then k is constant and the solution is Killing
  [90f798f4]. No integral and no closedness are needed. It also gives (SI) with V = 0 and (Dk)^(2N) for (Dk)^2.
- Conversely, complex (R5) on the guarded chart implies (E'_J), and even (E_J), for all large J. The chain
  Z'_1 ⊇ Z'_2 ⊇ ... stabilises (Noetherian), so Z'_J = Z'_inf for large J. A point of Z'_inf lies on an X-orbit
  along which Phi is constant, a level-5 solution. If it is Killing, it is stationary, so Da = 0, outside the guard.
  So (E'_J) is the exact finite form of complex (R5) on the guarded chart.
- (E'_J) is weaker than (E_J) at finite J and is expected one order earlier. Generic count: Z'_4 has expected
  dimension 14 - 16 = -2. The symmetric stratum, which makes (E_4) false, has Dk = 0 identically and drops out. The six
  real Z_4^sigma points are isolated in Z'_4 (rank 14 of the 16 x 14 Jacobian), so no branch of Z'_4 with Dk != 0
  passes through them. The lane's probes found only symmetric points of Z'_4 (real: `zjp_seed7.txt`; complex: none,
  `zc_seed1.txt`, `zc_seed2.txt`). So (E'_4) is the first expected rung (heuristic). (E_5), the lane's target, needs
  one more order of D^j G.
- Grade: the two implications are ACCEPTED (elementary). That (E'_4) holds: heuristic.

## Relation to the graph

- **Fact A (new): the weak signed form fails at orders <= 4 (M140).** Proposed text: "Vacuum, W != 0, Q != 0, real
  data on the elliptic guarded chart (h_F < 0, Da != 0), w_0 = 6 (any w_0 != 0 by dilation and reflection), the seven
  lower constants free. Z_3 = {Dk = 0, D Phi = D^2 Phi = D^3 Phi = 0} has real points off the Killing locus and off
  the symmetric stratum with D^2 k < 0 and with D^2 k > 0, and Z_4 has real points on Fix x {omega_G = l_FG = 0} with
  D^2 k of both signs (each point at its own constants). So no statement 'at a critical point of k on the real
  level-5 set the first nonvanishing derivative of k has one sign' holds at derivative order <= 4 of Phi, and the
  weak form of P2 has nothing below order 5." Grade: **exact | ACCEPTED**. Evidence: Krawczyk certificates (50
  digits, box radius 1e-18) in the lane's engine for two Z_3 points (D^2 k in [-17.288889038014204427,
  -17.288889038014204183], [1.38806082044332821, 1.38806082044332837]) and two Z_4^sigma points (D^2 k in
  [4.54264919852295429, 4.54264919852295459], [-2.6458308714648330, -2.6458308714648329]), reproduced by the referee.
  The equations were confirmed independently: the 12 exported level-4/5 rows, with the constants frozen at their
  pointwise solution, vanish along the X-orbit through order J at 60 digits and not at order J + 1. The Z_4^sigma
  certificates use the reversal parity (accepted in outline). Uses 7f4c1a9f, d5aef20e, 6ef55225, c0286807, fa5003f0.
  Files: `swarm/M140/result.md`, `swarm/M140/lane/krawczyk.py`, `swarm/M140/lane/krawczyk_sym.py`,
  `swarm/M140/lane/runs/krawczyk_seed1_0.txt`, `krawczyk_seed1_1.txt`, `krawczyk_sym4_0.txt`, `krawczyk_sym4_4.txt`,
  `swarm/M140/review/indep_rows_check.py`, `indep_rows_check.txt` (the review files are not committed by me; the
  merge should commit `review/`). Part of, or note on, [dbf359bd] (identities give no sign) and [4033d044].
- **Fact B (new): finite uniform forms of (N), (T), (R5) (M140 and referee).** Proposed text: "On the guarded chart
  K Kb Q Qb Da Db != 0, w_0 = 6, the seven lower constants as unknowns (14 complex unknowns), let Z'_J = {D Phi =
  ... = D^J Phi = 0} and Z_J = Z'_J cap {Dk = 0}. (D_J): dim Z_J <= 0 implies that no real non-Killing level-5
  solution has a critical point of k at which K, Q, Da != 0; hence (N) for closed axes with W != 0 having one critical
  point of kappa with Q != 0 and Da != 0. (D'_J): dim Z'_J <= 1 implies (T) [a6f912ca] at all constants. (E'_J):
  Z'_J lies in {Dk = 0} implies (R5) on the guarded chart at all constants, real and complex, and (Dk)^N lies in the
  level-5 ideal. Conversely complex (R5) on the guarded chart implies (E'_J) and Z'_J = empty for large J." Grade:
  **proved | ACCEPTED** (elementary; (D_J), (D'_J), (E_J) by the lane, (E'_J) and the converse by the referee).
  Notes: (E_4) is false (Fact C); expected first rungs (heuristic counts): (E'_4) (generic margin 2), (D_4) (generic
  3, symmetric 0), (D'_4) (3, 1), (E_5) (6, 1). All are eliminations in 14 unknowns with generators of base degree
  >= 14; they address exactly the uniformity in the constants that (T) lacks (its Missing (1)). Files:
  `swarm/M140/result.md` (Most important 2), `swarm/M140/REVIEW.md` (this section and "(E'_J)"). Relates to
  a6f912ca, 4033d044, 2f15dd88.
- **Fact C (new, partial): the symmetric stratum is an excess component of Z'_J (M140).** Proposed text: "On Fix x
  {omega_G = l_FG = 0} (dim 8 with the constants, w_0 fixed), k, Xi_4, L, m_FFF, m_FGG are even and m_FFG, m_GGG odd
  along the orbit, so Dk and half of each order's equations of Z'_J vanish identically: 1, 4, 5, 8, 9 conditions
  through J = 1..5 (expected dims 7, 4, 3, 0, empty) against 4J generically. Z_4^sigma has at least six real points,
  regular, isolated in Z_4 and Z'_4, with D^2 k of both signs; so Z'_4 != empty where the generic count is -2."
  Grade: the points **ACCEPTED** (two exact, four numerical, Fact A); the parity accepted in outline; counts
  heuristic. Notes: the same place as M136's S_1 rung [e4580e3d]: a guarded symmetric point is in S_1 (Da != 0), and
  Z_inf^sigma is the level-5 part of S_1 with all orders of Phi.
- **Heuristic evidence for open facts:** no real point of Z_5 found; no point of Z_5^sigma among 91 complex points
  of Z_4^sigma; generic complex Z'_4: none from 96 starts. Belongs to the open facts below as evidence, not as a
  claim.
- No accepted fact is contradicted. The brief's count ("Z_J empty for J >= 4 except Killing") is not in the graph.

## Open questions

1. **(E'_4):** is Z'_4 cap {Dk != 0} empty on the guarded chart with the seven constants free (16 equations G, DG,
   D^2 G, D^3 G and Dk inverted, in 14 unknowns)? This is the first expected rung of the exact finite form of complex
   (R5) (Fact B).
2. **Z_5^sigma:** does the ninth (order-5) equation vanish at any point of Z_4^sigma (a finite set, 8 equations in 8
   unknowns, constants free)? "No" gives the symmetric part of (E_5) and (D_5), and the guarded part of M136's S_1
   rung [e4580e3d].
3. How many complex points has Z_4^sigma? At two real points far out in the constants (|y| ~ 13, 23) the ninth
   equation is small (1.6e-6, 1.4e-5 in the referee's scaling). Does Z_4^sigma have a branch to infinity along which
   the ninth equation tends to 0, i.e. a point of Z_5^sigma at infinity (the place X78's uniform local programme
   looks)?
4. Are there excess components of Z'_J other than sigma: other reversibility types, h_F = 0, the boundary of the
   guard? The counts in Fact B are tight only if sigma is the only one.
5. (SI) with a structured V (lifts of M126's (S4.1), (LM) [4e61c220] to level 5): the brief's second target, not
   attempted.

## What it answers

- **The early test (brief, What is wanted 1).** Answered, with the brief's third outcome and one order further.
  D^2 k takes both signs on real Z_3 (certified) and on real Z_4 (symmetric stratum, certified). (SI_w) has nothing
  below order 5, where its pointwise form is (R5) at critical points of k. The lane counted it and did not start an
  elimination, as the brief asked.
- **(SI) and (SI_w) at all constants (What is wanted 2).** (SI_w): a recorded negative with exact scope (Fact A).
  (SI): not attempted. The lane argues that an identity has no local test and that V = 0 already works wherever the
  level-5 ideal contains a power of Dk. That is an argument for the low odds the brief writer gave (5 %), not a
  negative: no identity shape and no degree were tested, and the structured seeds the brief named first were not
  tried. So [dbf359bd]'s "reopen with a multiplier search" still has no answer on the axis. The lane used about half
  its time.
- **The premise.** P2's promise was to use closedness and reality, which no complex elimination can. The lane shows
  that in the weak form they supply exactly one critical point of k and nothing else up to order 4. What remains is a
  complex algebraic statement uniform in the constants: (D_J), (D'_J) or (E'_J). That is the uniformity (T) lacks,
  in a form that does not need the exceptional constants located, and it is still an elimination in 14 unknowns. For
  (SI), positivity can matter only if complex non-Killing level-5 orbits exist at some constants. So P2 on the axis
  has been turned into (T)'s problem with the constants as unknowns. This is useful, but it is no new lever. The
  brief's premise that the weak form at critical points is a separate route is answered negatively.
- **For the equilibrium problem.** Nothing changes in what is proved about (N) or (R5). The result gives finite,
  uniform targets: (E'_4) and (D_4), and the symmetric Z_5^sigma, which is finite and has real points one order
  below. If (E'_J) holds for some J, (R5) on the chart follows at all constants. With [c398917b] and X73's stationary
  slope, (N) then follows for closed axes with W != 0 and Q not identically 0. Left open would be W = 0 on the axis
  ((AX0) [67940337]), Q identically 0 (already done, [5c076437]), and pressure.

## Tools and techniques

- **Interval certificates for real points of Z_J** by textual substitution of a numpy series engine into interval
  arithmetic and forward-mode interval duals (`lane/krawczyk.py`). About 2-5 min per point at 50 digits. Reusable
  for any finite-order pointwise statement along X: real points at symmetry points (M136), real points of level-6
  loci.
- **Frozen-row membership test** (`review/indep_rows_check.py`): Z'_J membership read directly from the exported
  rows, with the constants solved pointwise and frozen. It needs no cubic recovery or H22 solve, takes 5 s per point
  at 60 digits, and is independent of any Phi construction. A ready second engine for later Z_J claims, and it extends
  to level 6 by adding the level-6 rows.
- **Constants as unknowns.** The uniform statements (D_J), (D'_J), (E'_J) put the exceptional constants into the
  unknowns instead of locating them. This is the right form for (T)'s Missing (1), whatever engine decides it.

## Important

- No accepted fact is shown wrong.
- The lane's emptiness target (E_5) should be replaced by (E'_4): Z'_4 cap {Dk != 0} = empty. It is weaker, one order
  lower, untouched by the symmetric excess (which makes (E_4) false), and still gives (R5) on the guarded chart at all
  constants. Conversely complex (R5) forces it for large J. Any lane that takes up the uniform route should aim
  there, or at Z_5^sigma for the symmetric part.
- (SI) itself was not tested; the graph should not record a negative for identity searches on the axis.

## Next steps

1. **Z_5^sigma by a complete enumeration of Z_4^sigma** (half a day, workstation). Emit the eight symmetric equations
   as a straight-line program (trace the engine with a recording scalar type, as `krawczyk.py` does with duals),
   enumerate Z_4^sigma by monodromy in HomotopyContinuation.jl with a trace test for completeness, certify each point
   (Krawczyk or alpha theory) and evaluate the ninth equation. This decides open question 2 numerically with a
   certificate per point, and with it the symmetric part of (E_5) and (D_5) and M136's S_1 at all symmetric
   constants (guarded part). Risk: the point count (the census suggests hundreds or more).
2. **(E'_4) probes, then sections** (a few hours). Witness sets of Z'_3 (expected dim 2 generically, 3 on sigma) by
   HomotopyContinuation with the constants free; on each component off sigma, test whether the four order-4
   equations have a common zero with Dk != 0. Then exact unit-ideal tests of (E'_4) on random rational lines and
   planes of constants mod two primes. They are cheaper than X78's sections because Dk is inverted and the tower
   order is only 3. A unit on a random line says nothing about exceptional constants, but a non-unit would locate them.
3. **Level 6** (the lane's idea): with Psi, N_u, N_v, D h5 [051b4d93], Z'_2 at levels 5 and 6 with Dk inverted has
   generic count 14 - 16 = -2 at tower order 1 only. Count the symmetric parities of the level-6 rows first; the
   frozen-row test extends directly.
4. (SI) with structured seeds only if 1-3 stall; low odds.
