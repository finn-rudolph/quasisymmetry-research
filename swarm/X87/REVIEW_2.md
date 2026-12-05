# X87 review, session 2 (continuation: curvature poles with pressure)

Referee: Claude Opus 5.5, 5 Dec 14:15-15:00, cores 8-11, 4 GB. Read: `BRIEF.md` (Continuation), `result.md`,
`NOTES.md`, `bounded.md`, `other_poles.md`, `REVIEW_1.md`, `poles.md`; the scripts `bounded_residues.py`,
`bounded_six.py`, `bounded_one.py`, `pole_series.py`, `jet_precision.py`, `half_m23.py`, `half_control.py`,
`g0_local.py`, `reduced_m23.py`, `reduced_pole_faces.py` (in full), `scaled.py`, `fast_indicial.py`, `spin_edge.py`
(in part); graph facts [c398917b], [1c5c866f], [58f63063]. Session 1 is reviewed in `REVIEW_1.md`; the level-6
matrix and exporter accepted there are used below.

**Reruns.** All twelve session-2 scripts were rerun on a clean copy of the committed files (`git archive HEAD` into
`/tmp`, `review/s2/rerun.sh`). All transcripts are identical to the lane's, including the SHA-256 of the regenerated
degree-7 fast-pole table. Every run took 29 s or less (`review/s2/timings.txt`).

**Second engine.** X87's local calculations run in its own scaled exporter (`scaled.py`, a rescaling of `boozer.py`).
For the decisive claims I used M23's engine lineage instead (`engine.py`, `engine_p.py` unchanged, the level-6
sources of `engine_g0.py` and `engine_g0_5.py` through session 1's `review/m23_laurent_compare.py`). I ran it on a
Laurent chart at the pole, `review/s2/m23_pole.py`:
- T = 1/kappa;
- x = -sigma = J + sum x_i T^i and l = kappa'/(nu kappa) = J r + sum l_i T^i, with odd powers allowed;
- J^2 = -1;
- torsion from the exact Riccati equation; boundedness of z = (tau - I2)/nu is imposed as an equation.

I solved the lower equations myself, by unit pivots in Q(J), without X87's pivot list.

A fully symbolic run does not fit 3 GB at level 6 (killed; no result). So I used two passes (`review/s2/m23_pole2.py`):
- **Pass A.** All germ coefficients through T^7 stay symbolic, with an exact jet-weight cut. x_i and l_i weigh i, and
  every operation of the recurrence keeps or raises the weight. All Q2, C32 and Q3 coefficients at scaled orders 0..6
  (or 7) are solved there.
- **Pass B.** The free coefficients get random rationals, and the rows through level 6 are computed exactly.

Pass A also checks regularity of the scaled form. At every scaled order j <= 6, the coefficient has jet weight <= j,
which is what makes the truncation exact.

## Verdicts

**1. No half-speed bounded pole at level 6** (`bounded.md`, "Local level-six unit"; `result.md`, first line).

Setting: X28's hierarchy with pressure and current (Theorem B, phi-independent particular beta branch, I0 = 0),
B0 = eta = 1, nu != 0, complex data allowed. Take a solution of levels <= 6 whose lower orbit is algebraic. Suppose
kappa has a pole at a place of the compact normalization where x, l, z are bounded, with J = lim x and l/x -> -1/2.

Claim: on the lower equations, the kappa^4 coefficients of the level-6 rows are nu^3 D/12, J nu^3 (D - 1)/18,
-nu^3 (D - 2)/72 and -nu^4 (4D + 5)/18, where D = J b11 + 6 nu I2 + 2 b20 + 12 nu^2 Z + pp and Z = z(0). Hence
12[kappa^4]C52 + 18J[kappa^4]C53 = nu^3 != 0, for either sign of J and every choice of the level-6 constants.

**ACCEPTED** (exact).

Evidence:
- The lane's symbolic certificate reruns identically (`bounded_six.py`).
- In M23's engine, at five random exact points, all four kappa^4 coefficients equal the lane's formulas and the unit
  holds (`review/s2/m23_pole2_seed1.txt`, `_unit_s2.txt`, `_unit_s3.txt`, `_unit_s4.txt`, `_unit_s5_upper.txt`). The
  points have:
  - nu = 3/2, -2/7, 5, 11/3, -9/4;
  - all 17 lower profile constants random or solved, the pivots complex;
  - odd and even germ coefficients through T^7, with x5, x6, x7, l5, l6, l7 left random.

  The lower equations were solved independently and all of them hold at each point. Q3 at scaled order 6 is
  satisfied by solving for c03. The level-6 rows vanish at scaled orders 0..5.
- With the eight level-6 constants symbolic (`_unit_s5_upper.txt`), the kappa^4 coefficients are pure numbers. They do
  not involve B5, j4 or I6, as the accepted matrix predicts (REVIEW_1 verdict 1).
- Insensitivity to the random seventh-order coefficients confirms the lane's truncation argument (`jet_precision.py`).

This is a probabilistic identity test in an engine independent from the equations on, backing an exact symbolic
certificate. It is the same standard as REVIEW_1 verdict 1. Missing: nothing.

**2. Level 5 at a bounded pole: J^2 = -1 and r = lim l/J is -1 or -1/2** (`bounded.md`, "The first independent
residues"). Same setting, levels <= 5, x, l, z bounded at the pole.
- J^2 = -1 follows from Riccati alone: x' -> 0 by the Puiseux expansion.
- Then Q2 is solved for l' and C32 for z'' as power series in h = kappa^-2. The rows R_m (m = 3, 4, 5) vanish modulo
  h^2 identically. So the h^2 residues depend on the boundary state (J, Jr, Z) only.
- After C32 and Q3 fix c30 and j2 (determinant 6 nu^2), the residue is [h^2]C42 = -(4/5) nu^3 (r+1)^2 (2r+1). All
  other rows carry the same factor.

**ACCEPTED** (exact).

Evidence:
- `bounded_residues.py` reruns identically.
- In M23's engine, the h^2 residues of all seven rows C42, C43, Q4, C52, C53, C54, Q5 equal the lane's seven formulas
  at r = 2/3, -3, 1/5, -7/4, 3/2, -1/3, -1, -1/2, with random nu and profile constants (`review/s2/m23_pole2_res_r*.txt`).
  The rows vanish at scaled orders 0..3.
- The M23 check uses integer-exponent germs. That suffices: by the frozen-state argument, the residue does not depend
  on the germ. The argument holds for Puiseux germs, because R_m = h^2 S_m(state) + O(h^3) and the state tends to
  its boundary value.

Missing: nothing.

**3. Integrality and evenness** (`bounded.md`, "Ramification and integer resonances").
- The boundary Jacobian of the lower flow in (x, l, z, z') is block lower triangular. The x-row is (2J, 0, 0, 0). The
  l-row has no z-dependence (asserted in `bounded_residues.py`) and diagonal 3J. The spin block is
  ((0, 1), (-4(2r+1)(r+1), J(1+2r))).
- So the indicial polynomials are d(d+1)(d-2)(d-3) at r = -1 and d^2(d-4)(d-6) at r = -1/2. Hence integer exponents,
  and evenness except for l3 at r = -1.
- At r = -1, Z = 0 and 5[t^7]C42 + 4 nu [t^7]Q3 = -6 J nu^3 l3, so l3 = 0 through level 5 and the series are even.

**ACCEPTED**. I checked the argument line by line, including the triangularity.

Evidence in M23's engine:
- the odd coefficients x1, l1, x3, l3 are forced to 0 at r = -1/2;
- the coefficients that stay free at the order where they would otherwise be solved are exactly the predicted
  resonances: x4 and l6 at r = -1/2, l3 at r = -1, l1 at r = -3 (d = -3/r = 1);
- Z = 0 at r = -1 comes out automatically;
- the l3 identity holds at a random point with nu = 7/3 (`review/s2/m23_pole2_rminus1_s21.txt`).

Remark: there, the level-4 row Q3 at t^7 is already a nonzero multiple of l3, (-5915/144 J - 49/3) l3, with a
coefficient that depends on the profile data. The lane's level-5 combination makes l3 = 0 unconditional.

**4. Both controls at individual places** (`result.md`, "Both controls"; `bounded.md`, last two sections).
- **X31's point.** Its poles are half-speed bounded poles (r = -omega/nu = -1/2, by `poles.md`). The general formula
  gives [kappa^4]C54 in an interval of radius 4.6e-31 about 8.50937528007211219776659e-5, matching X31's certified
  coefficient. **ACCEPTED** (rerun identical).

  By verdict 1, X31's point now fails level 6 by an exact local unit at each pole. That no longer depends on the
  sign of an interval.
- **M23's class.** Real A > 1, F4 = D4 = 0, r = -1 (l = -x, z = -h). At one place, the kappa^4, kappa^2, 1, kappa^-2
  and kappa^-4 coefficients of the four level-6 rows:
  - force b = 2g41 - g23 = 0 and d = g23 - 2g05 = 0 (the kappa^-2 coefficient of kappa w is -J nu (1 - A^2)/2 != 0);
  - kill the w-part of C53;
  - reproduce X31's seven affine rows, two left-kernel compatibilities and two Q5 numerators.

  X31's rational Bezout identity then gives 1. I read the derivation, and `g0_local.py` reruns identically.
  **ACCEPTED** as a localization of X31's Theorem F. It still uses X31's Bezout identity (ACCEPTED in [1c5c866f],
  rechecked in REVIEW_1). Minimality of the five powers is not claimed.

  Both controls pass level 5 at their poles and fail at level 6, as the brief required.

**5. Fast speed: the arclength lemma** (`other_poles.md`, first section). Bounded tilt and spin with
t l -> J/(2 nu), J^2 = -1, levels <= 4. Claim: x, z and l/kappa are integer Laurent series in t, the place is
unramified, and kappa = 2J/(s - s0) + O(1).
- **Accepted in outline.** The argument is short and correct given the two first-variation rows: Riccati gives X_d,
  Q2 gives (0, -J nu (d-2)(d-1)/3, 0), and C_r gives a Z_d entry -J d(d-3)(d-2)/(128 nu^2). These are nonzero at
  nonintegral d.
  - Evidence: rerun identical (`fast_indicial.py`). The signed row C_r agrees with M23's recurrence (`reduced_m23.py`,
    verdict 7).
  - Missing for ACCEPTED: a second-engine recomputation of the two variation rows.
- The resonant quadratic relation at the first speed resonance, and the degree-7 jet table (hash reproduced): **CLAIM**.

**6. Divergent spin: the regular speed equation** (`other_poles.md`, second section). In w = 1/(z+h),
U = (z+h)/kappa, the coefficient of l' in 3hQ2/(2nu^2) is 1 + 2nu^2 U^4 w^3 {1 + w^2 (x+l)^2}, a unit. Its boundary
value recovers the earlier edge relation. **CLAIM** (rerun identical, not rederived). It excludes nothing by itself.

**7. Unbounded tilt and the second recurrence on the signed chart** (`other_poles.md`, last section).
- **Row comparison: ACCEPTED.** M23's recurrence rebuilt Q2, C32, Q3 on X87's signed chart. The derived Xi, W_p and H,
  and both converted rows C_r, C_i, are identical to X87's (`reduced_m23.py`; I read the code, which runs
  `EngineP.level` unchanged on the lane's ring). This supplies the second engine missing in REVIEW_1 verdict 6 for the
  reduced and converted rows.
- **The a > 2 exclusion at level 4: accepted in outline** (upgraded from CLAIM). The augmented determinant of the
  faces of Q2, C32, W_p in (K, U, 1) is (J/2) a^4 (a+1)^2 (a+2)(185a^3 + 378a^2 + 216a + 32), nonzero for a > 2. It was
  computed on the M23 rows by a face evaluator separate from `zero_table.Region` (`reduced_pole_faces.py`). I read
  the gradings and amplitudes: R_j ~ j! a^j Y^j r0 k^((j+1)a), F_j ~ f0 Y^j prod_{i<j}(2 + ia) k^(2+ja). They are
  right.
  - Missing for ACCEPTED: a referee recomputation of the determinant, for instance at integer a in an independent
    chart.
- **The 1 < a < 2 profile relation and the a = 1 split** (theta = 2 or K = 169/4): **CLAIM**. They are necessary
  conditions only.

## Errors and overstatements

No mathematical error found. Minor points:
- `result.md`, table row 1, "At level 5, J^2 = -1 and r ...": J^2 = -1 comes from Riccati alone (as `bounded.md` and
  the paragraph below the table say). Only the r-split needs level 5.
- `bounded.md`, "This excludes the branch from a single place, without a global curve": correct, but the place must
  exist. The argument needs an algebraic lower orbit (a Puiseux pole). It says nothing on transcendental orbits.
- `result.md`, "The universal bounded-spin assertions are new exact calculations ... awaiting referee grading": now
  graded. Verdicts 1-3 are ACCEPTED.

## Relation to the graph

X87 session 1's proposed facts (level-6 matrix, exporter, zeros; `REVIEW_1.md`) are not merged yet. Nothing below
contradicts a fact.

**New: half-speed bounded curvature poles are excluded at level 6.** It is the pressure analogue of the bounded-spin
part of [c398917b] (X75 alternative 1, h_F != 0). Proposed fact:
- Title: "Pressure, level 6: no half-speed bounded curvature pole on an algebraic lower orbit; level 5 leaves the
  residues -1 and -1/2 (X87)". Kind theorem; status proved. Group it with the pressure near-axis facts, after X87
  session 1's level-6 fact.
- Statement. Take X28's hierarchy with pressure and current (Theorem B, phi-independent particular beta branch,
  I0 = 0), B0 = eta = 1, arclength s, nu != 0, over C. Let a solution of levels <= 5 have an algebraic lower orbit, and
  let kappa have a pole at a place of the compact normalization where x = -sigma, l = kappa'/(nu kappa) and
  z = (tau - I2)/nu are bounded. Then:
  - J = lim x satisfies J^2 = -1.
  - r = lim l/J is -1 or -1/2. Equivalently, M23's variables P = nu(l + x) and T = nu(z + kappa^-2) tend to (0, 0)
    (r = -1, then z -> 0) or P -> nu J/2 (r = -1/2).
  - In both cases x, l, z are convergent power series in kappa^-2. At r = -1 this uses level 5 (the odd coefficient
    l3 vanishes).
  - At r = -1/2, every solution of levels <= 6 fails. On the lower equations,
    12[kappa^4]C52 + 18J[kappa^4]C53 = nu^3, whatever the level-6 constants.
  - Both poles of X31's physical level-5 point (nu = 2 omega) are of this kind. So that point fails level 6 by an
    exact local unit, and [kappa^4]C54 there reproduces X31's 8.5094e-5.
  - M23's zero-quadrupole class has its poles at r = -1. At one pole, the kappa^4..kappa^-4 coefficients of the
    level-6 rows imply X31's rational unit.
- Open: general r = -1 poles, divergent spin (z unbounded, z = O(kappa)), fast speed (l ~ J kappa/(2nu)), and
  unbounded tilt with 0 < a <= 2.
- Evidence: [exact | ACCEPTED] (X87 REVIEW, verdicts 1-4).
  - Lane: symbolic certificates in its scaled exporter.
  - Referee, second engine (M23's lineage, lower equations solved independently):
    - the four kappa^4 formulas and the unit at five random exact points, with all profile constants, odd and even
      germ coefficients through kappa^-7, and symbolic level-6 constants at one point;
    - the seven h^2 residue formulas at eight values of r;
    - the l3 identity at r = -1.
  - Files: `swarm/X87/bounded.md`, `swarm/X87/bounded_residues.txt`, `swarm/X87/bounded_six.txt`,
    `swarm/X87/bounded_one.txt`, `swarm/X87/jet_precision.txt`, `swarm/X87/half_control.txt`, `swarm/X87/g0_local.txt`,
    `swarm/X87/half_m23.txt`.

**Note to [1c5c866f]** (evidence, no change of status). X31's physical point also fails level 6 ("fifth order") by an
exact local unit at each of its curvature poles: 12[kappa^4]C52 + 18J[kappa^4]C53 = nu^3. This uses only that its
poles are half-speed bounded poles. M23's class fails at one pole, using five powers of kappa, given X31's Bezout
identity. (X87 REVIEW, verdict 4.)

**Session 1's pole table (REVIEW_1 verdict 6, CLAIM).** The reduced and converted rows now have a second engine
(verdict 7), and the a > 2 exclusion is accepted in outline. The rest of that table stays CLAIM. Do not enter it as a
fact. Record it under the open (R6_p)-algebraic question.

## Open questions

1. **r = -1 bounded poles at level 6.** These are the poles where (P, T) -> (0, 0), the values of M23's G = 0 class.
   - At a random generic point in M23's engine, on the lower equations through scaled order 6, all four level-6 rows
     vanish through kappa^4 (`review/s2/m23_pole2_rminus1_level6_s22.txt`). So an obstruction must come from kappa^2
     or below, where the seven upper coordinates of the accepted level-6 matrix enter.
   - Does eliminating them over the powers kappa^2 .. kappa^-4 give a unit at every r = -1 pole? On M23's class it
     does (verdict 4).
2. **Divergent spin** (z ~ kappa^theta, 0 < theta <= 1, at bounded tilt and speed). Do levels 5-6 exclude it?
3. **Fast speed** (l ~ J kappa/(2nu)). The arclength chart is available (verdict 5). Is there a level-5 or level-6
   unit, as for X75's alternative 2 in vacuum (six rational units at level 5)?
4. **Unbounded tilt with 0 < a <= 2.** The open sectors are a < 1, a = 2, the two a = 1 cases and the guarded interval
   1 < a < 2 (REVIEW_1 open question 3).

## What it answers

The continuation brief asked to exclude each of the three pole types at levels 5-6, starting with bounded tilt and
bounded speed, with the two controls passing level 5 there and failing level 6. Here is what was done:
- **Bounded tilt, speed and spin: half answered.**
  - Level 5 leaves exactly two residues. Level 6 excludes r = -1/2 universally.
  - r = -1 is open; M23's class lives there and is excluded by a local test that uses its class structure.
- **Controls: met.** Both pass level 5 at their poles and fail at level 6 by local coefficients.
- **Divergent spin, fast speed, unbounded tilt: not excluded.** There are partial lower-level restrictions and
  regular charts. The a > 2 exclusion now has a second engine.

**Premise check.** The brief is the right one. The X75 route needs only poles. By (CC_p) a non-Killing algebraic
lower orbit has nonconstant kappa, hence a pole. Every pole type must fail at level 5 or 6.
- The bounded-spin case is where both known level-5 algebraic orbits have their poles, so it was the right start.
- For real data, real places have unbounded tilt (`poles.md`). The bounded types occur at complex places of the
  compact normalization, which an algebraic argument must also exclude.

**For the equilibrium problem.** Take a non-Killing germ of levels <= 6 with pressure on the particular branch whose
lower orbit is algebraic. Every curvature pole of its lower orbit is now in one of these cases:
- a bounded pole with r = -1, where P and T tend to 0;
- divergent spin;
- fast speed;
- unbounded tilt with 0 < a <= 2.

The places left open by session 1 stay open: transcendental orbits, the complex stationary-slope stratum, and off the
branch.

## Tools and techniques

1. **Frozen boundary state** (X87, `bounded.md`). At a pole with bounded state, solve Q2 for l' and C32 for z'' as
   power series in h. The leading residues of all higher rows are then functions of the boundary state alone, which
   gives the whole residue classification as one polynomial in r. The boundary Jacobian is block triangular, so
   integrality and parity follow from explicit indicial polynomials. The method should carry over to the r = -1
   problem and to the divergent-spin chart (with w, U).
2. **Two-pass second engine at a pole** (referee, `review/s2/m23_pole2.py`).
   - A symbolic germ with an exact jet-weight cut solves the lower equations. The cut is exact because the weight is a
     grading that the recurrence never lowers.
   - An exact numeric germ then gives the level-6 rows.

   This makes M23's general recurrence usable at level 6 at a pole, in 1-2 min within 3 GB, where the fully symbolic
   run exceeds 3 GB. A future pole-type lane gets a cheap independent check of every local unit.
3. **Degree-filtered products** (X87, `scaled.py`, `FilteredRing`). Multiplying series by degree blocks avoided the
   memory failure of full symbolic products. Use it for the deeper r = -1 expansion.

## Important

- Verdicts 1-3 are **ACCEPTED** with a second engine, independent from the equations on. The proposed fact above can
  enter the graph: half-speed bounded poles are excluded at level 6, and level 5 leaves r = -1, -1/2.
- [1c5c866f]: X31's physical point also fails level 6 by an exact local unit. Add this as evidence; the status is
  unchanged.
- No accepted fact is wrong or incomplete because of this lane. Nothing URGENT.

## Next steps

1. **Lane: r = -1 bounded poles at level 6** (open question 1). About 3-4 h, Astra or Opus, workstation 4 GB.
   - Continue the even series to scaled order 14 (kappa^-4), as on M23's class.
   - At each power, eliminate the seven upper coordinates with the accepted rank-7 matrix and keep the lower
     resonant data symbolic.
   - Work in M23's (P, T) variables, where the pole is P, T -> 0 and M23's class is P = T = 0. The local problem is
     then a deformation of the class, and the class's five-power unit is the control.
   - Tools: X87's `pole_series.py` (mult 1, `FilteredRing`), with `review/s2/m23_pole2.py` as the second engine.
2. **Lane: fast speed at levels 5-6** (open question 3). Start from X87's degree-7 table (`fast_pole.py`) and
   eliminate the resonant jets before adding the level-6 rows. In vacuum this type died at level 5 by six units
   ([c398917b]); test level 5 first.
3. **Then divergent spin and unbounded tilt** (a = 2 and a < 1 first). After that, the assembly of (R6_p) for
   algebraic orbits.
4. **My idea.** At an r = -1 pole, P = nu(l + x) and T = nu(z + kappa^-2) are O(kappa^-2), while M23's class has
   P = T = 0 exactly. Expand the general r = -1 pole in powers of h around the class. Do the corrections from
   P, T = O(h) reach the kappa^4..kappa^-4 coefficients that carry the class's local unit, and in which combinations?
   - If they stay off a combination that is a unit on the class, that combination stays a unit for every r = -1 pole.
   - Counting first the orders at which P and T can enter the four level-6 rows is cheap, and tells the lane of Next
     step 1 how deep it must go.
