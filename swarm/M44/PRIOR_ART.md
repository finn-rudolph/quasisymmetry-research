Last updated 2026-11-18 23:56 by the prior-art checker of M44 (Claude Opus 5.5)

# M44 prior-art check: an exact (W)-only equilibrium with nested tori

Checks run here (scratch outside the repository, cores 16-19, each under a minute): (1) a (W) profile test on the
oscillator iota = 2 families from their explicit field-line maps; (2) `qslib.acceptance` on C1's exact (W)-only twisted
pinch; (3) spectral tails of M7's saved periodic iterates. Nothing was written in the repository except this file.

## Closest earlier attempts

**Step 1 of the brief is already done, in (W), for both named fields and every closed-line family in `refs/`:**
- López: round 1 tested (W) for *any* choice of surfaces (collinearity test, `src/test_vacuum_closed_line_qs.py`, removed
  18 Nov, still in git). C7 Lemma 3 (`swarm/C7/harmonic_morphism_class.md`, ACCEPTED by P1): in the whole Weierstrass class
  with compact tori, (W) for any psi (shifts allowed to vary from line to line) gives c grad(phi).
- GLT: no closed form (Nash-Moser; the source carries AUTHOR QUERY notes, l. 546). Its class (a non-degenerate zero-field
  axis with closed poloidal lines) is exactly C1 R4 (`swarm/C1/zero_axis_rigidity.md`, weakest form (W), logic accepted
  by P1). At order 2 (the 3-jet), (W) locks the leading ellipse to the Frenet frame and makes the curvature constant.
  GLT's ellipse turns by alpha_lambda = alpha_0 + delta_*(cos + lambda sin 2.) against the plane of its circular axis
  (l. 609, 671; exact), so GLT is not (W).
- Landreman iota = 2 and Issan et al. (2610.07304) family 1 (iota = 2, tau_0 != 0): the field lines are oscillator orbits.
  Round 1 (`reports/quasisymmetry.tex` l. 172) shows that (W) forces axisymmetry on them; the Euler-form step also holds
  with D varying from line to line. Here: Bmax, Bmin and <B^4> differ by 2-15 % between the lines of one surface (eps =
  0.5, 0.2; tau_0 = 0, 0.5, -0.3; r = 0.05, 0.15); the control eps = 0 agrees to 1e-10. There is also an exact one-line
  reason: their axes have no inflection point while B0 varies, which violates the (W) first-order condition "kappa = 0
  where B0' = 0" (C1 R8, L2 Sec. 3).
- The N-period families of Issan et al. (iota = 0 or +-N, closed lines): the range Bmax-Bmin is not a flux function
  (`reports/quasisymmetric_search.tex` l. 198), and that range is a necessary (W) test.

The round-1 rejections by "|B| not constant on the axis" were Boozer tests; the four above are (W) tests.

**Construction branches:**
- *Zero-field axis* (routes 1 and 2 of the brief). C1 R4 (in (W)) and C2 (refereed; C(p), D(p)): a C^3 field already
  needs constant curvature with the ellipse locked to the Frenet frame, C^6 forces a round circle, and an analytic
  field is axisymmetric, for every eccentricity. Every toroidal twisted pinch has such an axis, whether or not it is
  built as a bending. Degenerate axes: C1 R6 (claim) and Codex A10/A05/A09 (`reports/quasisymmetry.tex` l. 520-528): an
  analytic field with a definite leading pressure term is symmetric; a rank-one pressure Hessian gives a round circle
  with rigid first jets. On a shell, bending the twisted pinch dies at first order in the curvature (L2).
- *Regular axis, B0 constant* (the shift winds, iota = N/M). Here (W) adds only constants per order to the Garren-Boozer
  count (L2 Sec. 2; C3 `closed_line_boozer.md` Sec. 2). Every symmetric closed-line equilibrium lies in this branch.
  Linear (W) deformations of a Solov'ev seed (local jets, C and D varying from line to line) are relabellings only (P1
  `NOTES.md` R15, exact mod p). Leaving the branch by continuation would change the winding of the shift (heuristic).
- *Regular axis, B0 varying* (L2's branch): the lines close after one toroidal turn (iota an integer), kappa = 0 at the
  extrema of B0, and the branch has no symmetric member. Free-function count after Phi_2..Phi_6: 3, 3, 1, -1, -5; on the
  planar stratum 2, 2, 1, 0, -2 (L2; M7's local ranks agree). X1 certified S4 jets at K75 on the planar stratum (rank
  drop); X14 certified planar S5 at K16 and K17 and proved that every K26 zero lies over a singular K25 locus; K30 is
  undecided. M7 already ran the brief's route 3 as a series in r, periodic along the axis. Control (planar S3):
  6e-6 -> 1e-8 (M = 8 -> 12). Planar S4 (count 0): 8.5e-6 -> 1.9e-6, stopped at the iteration limit, unconverged; its
  top-order blocks X4_* keep relative tails of 1.1e-3 -> 1.4e-3 (control: 1e-6). Undecided, leaning to "not smooth".
- *Ansätze at the weakest closed-line level*: field lines of finite trigonometric degree (C5: 0/240), doubly periodic
  Fourier maps with D varying from line to line (C3: Killing only), the central-force and oscillator classes, affine
  stretches (round 1). They gave only symmetric fields or nothing (K13).

## What is new

The target itself (an example rather than a local decision), and a solve of L2 Sec. 1 at finite radius (M7 expanded in
r). Step 1 and routes 1-2 add nothing. Route 4 names no ansatz; its only precedents (Newtonian classes, x'' = grad P)
failed. Not in the brief and untested: the vacuum or force-free version of L2's branch (P1 = 0). X1 and X14 assume
P1 != 0, and X10 lists "weak force-free, u = 0 on the axis, C not a flux function, all nearby lines closed" as open.

## Expected failure mode

The only live branch (B0 varying) is overdetermined like Garren-Boozer, one order later (at Phi_5; at Phi_6 on the
planar stratum). A global or Fourier solver meets the same wall, plus the ill-conditioning M7 met (about 2n nested
derivatives, conditions at the inflection points). It will most likely stall at an undecided floor at truncation level,
as M7 did, and a numerical solution would not be exact anyway. Closed-form ansätze have only produced symmetric fields.
The zero-field routes reduce to C1 R4 within a few lines, because a closed form is analytic. Most likely end: no
example; at best a sharper written obstruction.

## Cheapest decisive first test

Already done here: step 1 above, and the calibration of the acceptance test. On the twisted pinch, `triple` is
4e-17 to 8e-17 on three surfaces, `two_term` = `current` = 0.21, the Killing defect is 0.058, and `evaluate` returns
quasisymmetric = False.

The gate for the main route takes about 1-2 h. Continue M7's uneliminated periodic solver on the planar stratum until
it converges: `swarm/M7/unel_solve.py 4 12 1 U:swarm/M7/u_c_N4_M12_p1.npz <fev>`, then M = 16. Run beside it the
planar S3 control (`u_c_N3_M12_p1.npz`) and a planted control (S4 without Phi_5, count +1). Read |r| and the tails of the
X4 blocks.
- If both decay spectrally like the control, a smooth periodic planar (W) tower exists through order 4 + Phi_5. Go on
  to S5 (count -2), and build a finite-radius solver only after that.
- If |r| floors at the same value for M = 12 and 16 and the X4 tails do not decay, the most favourable stratum dies at
  Phi_5 (numerical evidence, calibrated as K24 asks). Then stop constructing and write the obstruction (branch, order,
  hypotheses).

M7 ran this with SW_MEM_GB=6 (virtual memory), 25 min per 1200 iterations; check that it fits in 3 GB.

## Recommendation

Launch only with the changes below. As briefed, step 1 and routes 1-2 repeat C1, C7 and round 1, and route 3 repeats
M7. If the gate fails, the deliverable is an obstruction note worth a few hours, not a full Fable-max lane.

## Corrections to the brief

1. Step 1: "Earlier screens tested the Boozer form only" is false (see the list above). Replace step 1 by reading those
   results; no rescreening.
2. "A zero-field or degenerate axis (where the near-axis obstructions do not apply)" is false: C1 R4 is a near-axis
   obstruction in (W). For a closed-form (analytic) field only pressure cores of rank <= 1, or flat ones, remain (the
   gaps of K17). Route 1 dies at order 2 for any C^3 field whose twist varies against the Frenet frame.
3. "With a regular axis and closed toroidal lines, (B) dies at first order (kappa = 0)" holds only on the branch where
   B0 varies. With B0 constant, closed-line Boozer equilibria exist (axisymmetric ones, e.g. Landreman eps = 0).
4. Acceptance:
   - `evaluate()` returns quasisymmetric = False and accepted = False for every (W)-only field (`two_term` = (B),
     `current` = (S)). Read `triple` on each surface, plus a profile test.
   - In the profile test, <|B|^2> over a line in field-line time is I/T, the same on every closed-line equilibrium
     surface, so it tests nothing. Use Bmax, Bmin, moments with m >= 2, and Fourier moduli.
   - K13's axis screen (|B| constant on the axis) is a Boozer screen. For (W) the test is: either B0 is constant, or B0
     varies, the lines close after one turn, and kappa = 0 at the extrema of B0.
   - For vacuum or force-free candidates psi is free: test (W) for some foliation (the round-1 collinearity test) or
     use T (K30).
5. Reading list: add K1 with P1 R15, K16, C7 Lemma 3, C1 R4/R6, the open item of X10 (`swarm/ORCH/referee_round3.md`),
   and `reports/quasisymmetric_search.tex` (necessary conditions).
6. Route 3 must say what it adds to M7 (finite radius) and how it gets past Phi_5. Route 4 must name its ansatz and say
   why it is not one of the classes of K13.
