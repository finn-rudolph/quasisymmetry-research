# M302 result

Lane M302, 20 Dec 2026, 11:07 to 15:07 EST, cores 12-13, 3 GB. Brief: a closed-form QS shell without symmetry.

**Outcome: (N).** I found no (A0) and no (A1). The brief suggested class K (constant pressure, zero shear, closed
lines) with congruent lines X = Z(s,sig) + R(s,sig) Y(s,tau). That class cannot give property 3. Every QS band in it
(property 2) has a nonzero Euclidean Killing field commuting with B on an open set. No analyticity is assumed. The
open set is a subshell (whole tori over an s-interval), and the field is a rotation, so by fact 22ddbfcd (the
brief's item 1) it fills the connected shell. For **circle lines** the exclusion does not assume congruence, because QS
forces it.

## Results

**R1. Congruent circles (the brief's first test): a rotation.** Evidence: exact sympy algebra, **ALL PASS**
(`code/circles.py`, output `code/circles.txt`). The case logic (open sets, periodicity) is written out and is a
CLAIM, internally checked (`NOTES.md` §1.1).
Lines: Y = rho(s)(cos th, sin th, 0) with the Möbius speed law th_tau = Lam(cosh chi - sinh chi sin th).
- I != 0: the band condition (1.1) and the tau-independence of omega fix the body velocity xi^sig up to one tilt rate,
  Om2. The Maurer-Cartan w2 row, together with an exact elimination identity [4b], forces Om2 = 0. Then
  d_sig beta_s = 0, and the frame generator zeta = Ad_g xi^sig is one fixed Killing field with [zeta, B] = 0.
- I = 0: beta = 0, so the field is vacuum. It is also symmetric, by the planar case A argument of R3.
- chi = 0 on an interval makes |B| constant on those tori. Property 2 forbids that, so nothing more is needed.

**R2. Every circle line reduces to R1.** Evidence: CLAIM, short written proof (`NOTES.md` §1.2). Take the section in
which the speed v = |X_tau| depends on (s, tau) only (QS). The beta_sig identity makes th_sig an explicit first
harmonic in th. The compatibility d_sig th_tau = d_tau th_sig then forces d_sig rho = 0, in both cases (I = 0
and I != 0). So th_tau = v/rho does not depend on sigma, and the circles on each torus are congruent as parametrized
curves. R1 and R3 apply: **every circle-line QS band in K is symmetric.**

**R3. General congruent lines: always symmetric.** Evidence: CLAIM, written proof (`proof.md`, the clean version
for a referee; working notes in `NOTES.md` §2).
The identities it uses are exact, **ALL PASS** (`code/congruent.py`, output `code/congruent.txt`): the bracket of the
out-of-plane algebra, the planar volume formula, the spectrum of ad on se(3), the Legendrian transport identity, and
the volume and Maurer-Cartan expansions. The kernel lemma also has a numerical sanity check (part 6).

Setting: the chart is X = g(s,sig) Y(s,tau). L(xi) = <Y_tau, xi Y>/|Y_tau|^2 maps se(3) to functions of tau, and
ker L is the set of Killing fields normal to the curve.
- **Lemma K:** dim ker L is 0, 1 or 3. It is 3 exactly for planar curves, where ker L is the out-of-plane algebra p.
  When the dimension is 1, the kernel is spanned by a genuine screw (the curve is Legendrian), or by a pure rotation.
  The pure rotation occurs only for non-analytic curves: they lie in meridian half-planes of the axis and meet it.
- **ker L = 0:** xi^sig = I xi0(s). Then d_sig^2 beta_s = 0, so d_sig beta_s = 0, and the band is symmetric. This
  case does not use the volume identity.
- **Planar, I != 0:** at the critical points of |Y - p| the volume identity fixes the out-of-plane rate. Either eta
  depends on s only, or the free coefficient c solves an autonomous scalar ODE in sigma, which forces c to be
  constant. The remaining sub-case contradicts the volume identity at those critical points. Result: symmetric.
- **Planar, I = 0:** the volume identity rules out d_sig beta_s != 0, so the field is vacuum. It is still symmetric:
  the out-of-plane generator has a fixed direction in space.
- **Non-planar, kernel a screw:** I = 0 is degenerate (X_sig vanishes somewhere). For I != 0 with c constant in
  sigma, the band is symmetric. For I != 0 with c varying:
  1. The volume identity puts Y_s in the form (rho + mu eta1) Y + nu Y_tau.
  2. The transport identity [congruent.txt 4] gives mu_tau = 0, so the line shape is fixed.
  3. se(3) has no non-abelian 2-dimensional subalgebra [3a], so the frame lies in the abelian algebra of the screw
     axis.
  Result: vacuum, and the band is invariant under the rotation about that axis.
- **Non-planar, kernel a pure rotation:** I = 0 is degenerate. For I != 0 with c varying, steps 1 and 2 hold off
  the axis. A limit at the arc endpoints (or at accumulation points of axis crossings) gives a = 0, so mu is constant
  on each arc. Then the volume identity (A0 - I mu) D01 = Om G fails at an axis point, where D01 = 0 and Om G != 0.
  So c is constant in sigma, and the band is symmetric.

**R4. What the obstruction is.** CLAIM, from R3. For congruent lines the frame-integrability condition forces
d_sig beta_s = 0. So lambda = I'/Om is constant on each torus, which means h = <lambda> - lambda = 0 in the brief's
item 4, and the QS generator is a rotation. The brief's item 4 says a rotation needs h = 0, so lambda must vary along
the shell tori; congruent lines cannot meet that. In one line: **(1.1) and the tau-independence of beta_sig fix
xi^sig modulo ker L, and the Maurer-Cartan equation then forces d_sig beta_s = 0.**

## What this says about the structure (heuristic)

Congruent lines make the QS condition automatic, because F depends on (s, tau) only. The price is that the shape is
rigid along the torus, and frame integrability then forces the symmetry. The heuristic count (four tau-independence
and QS conditions for three unknown functions of three variables) leaves one function of three variables
overdetermined. Congruence uses that freedom up entirely. An asymmetric shell in K needs lines whose shape varies
along each torus while their |B| profile stays the same up to a phase shift. Circles cannot do that (R2).

## What failed, with scope

- **Construction:** none attempted beyond the congruent class. I abandoned self-similar fields (spiral similarities)
  early: the orbits of a similarity enter and leave every solid torus, so they cannot give nested bands (heuristic,
  `NOTES.md` §3).
- **Scope of the exclusion:**
  - Class K only.
  - Lines congruent on each torus up to a rigid motion and a section change; discrete line symmetries are allowed.
  - Band tori with b_s nonconstant (property 2).
  - Smooth fields; no analyticity assumed.
  - The conclusion is a symmetry on an open subshell: an open s-interval on which the type of the line (dim ker L,
    planarity, kernel type) is constant. Extending it to the whole shell uses fact 22ddbfcd, not this lane.
  - Not covered: lines whose shape varies along the torus (`NOTES.md` §4). The sliding sub-class, where the shape is
    fixed and the speed profile slides along it, is covered for planar shapes, except case B with turning
    number 0.
- **Still possible:** non-congruent lines in K. The lines on each torus would share a speed profile up to a phase
  shift, F(s, tau + k(sig)), while their shapes (curvature, torsion) vary with sigma. In addition K(|K|^2) != 0 is
  needed (fact 6628b8e7), and lambda must vary along the tori.

## Unfinished runs, cluster requests

The evidence runs all finished: circles.py exit 0 (ALL PASS) and congruent.py exit 0 (ALL PASS). The numerical
probes shapeflow.py, shapevol.py, shapevol2.py and shapevol4.py also completed.
One probe is partly unfinished. shapevol3.py was stopped by its 900 s limit before its last mode (ellipse
1 x 0.6, nu ~ 3.53). That mode is not resolved in N (its frequency moves by ~0.2 between N = 128, 160 and 224), so
I did not rerun it. Earlier, larger versions of shapevol3 and shapevol4 were stopped by limits with no output; I
reran them smaller. No cluster requests.

## Ideas not pursued, next steps

1. **Planar lines of fixed speed profile with varying shape** (about half a day). The reduction is written as a
   hand-off in `NOTES.md` §4. In the gauge where xi^sig has no in-plane part, speed preservation fixes the normal
   velocities, and the shape must flow by th_sig = I [th_tau + (1/h) d_tau(h_tau/th_tau)]. The volume identity
   becomes Om h th_tau = -h_s l1(Y) + h_tau m(Y) with l1, m affine. Open question: does a sigma-periodic,
   non-rigid shape flow keep h th_tau in the 6-dimensional space h_s Aff(Y) + h_tau Aff(Y), and satisfy the
   Maurer-Cartan equations? At the speed critical points the argument of R3 no longer closes, because the curve
   point moves with sigma.
   **Numerical probe** (`code/shapeflow.py`, output `code/shapeflow.txt`; float64, rigidity residual ~1e-5; a probe,
   not a result): I linearized the shape flow about rigid ellipse profiles. Its low spectrum is purely imaginary
   (the flow is reversible), so the shape flow alone allows sigma-periodic non-rigid shape changes. The first
   frequency, (a^2 + b^2)/(2ab) (2 pi/T0), is exactly omega0 (hand derivation, `NOTES.md` §4; checked in
   `code/shapevol2.txt`). The closure map C_n(phi) = int h n phi intertwines the linearized flow with -omega0 J, so
   +-i omega0 is always in the spectrum. Its eigenvectors do not close the line, and every other mode closes
   automatically. For the ellipse, T0 = pi (a^2 + b^2)/(ab).
   Whether the volume condition and Maurer-Cartan leave anything is the real test.
   **Single-torus linear volume test** (`code/shapevol*.py`, outputs `.txt`; numerical probe, not a result). The
   base data (l1_0, m_0 affine, Om) were left free rather than taken from an actual congruent band, so this is a
   necessary test on a larger family. Random base data give relative residuals of 0.57 to 1 for every closed mode.
   Optimizing over the base data brings the residual down only as the line {l1_0 = 0} approaches tangency to the
   profile, where h_s becomes singular: every Nelder-Mead minimizer sits on the guard against that. With
   l1_0 >= 0.1 max|l1_0| the best is 1.8e-2. With l1_0 crossing zero and h_s kept smooth the best is 0.13. So no
   mode passed at regular base data. The searches are local and coarse, and only the lowest closed mode is well
   resolved in N (the others move by 3e-3 to 1e-2 in frequency between N = 128 and 224). So this does **not**
   exclude varying shape.
   The next task is to use an actual congruent base band with its s-dependence, and then add Maurer-Cartan.
2. **Sliding lines** (same shape, speed profile sliding along it; outside the brief's ansatz). For planar shapes,
   the beta_sig identity alone reduces this to circles, in case B for turning number +-1 and always in case A (CLAIM,
   sketch, `NOTES.md` §4). Next: the turning-number-0 planar case and non-planar shapes, where
   span{<T0, zeta Y0>} has dimension 6.
3. **Linear analysis** about the rotational congruent bands of R1/R3 (about a day). Inside K, look for first-order
   directions in which the shape varies along the torus. The brief's item 3 says rigidity fails only at zero shear
   with constant rational transform, which is exactly K. Use the M281 transport set-up.

No rule seemed wrong in this lane.
