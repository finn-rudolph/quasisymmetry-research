# M302 result

Lane M302, 20 Dec 2026, 11:07 to 15:07 EST, cores 12-13, 3 GB. Brief: a closed-form QS shell without symmetry.

**Outcome: (N).** I found no (A0) and no (A1). The brief suggested class K (constant pressure, zero shear, closed
lines) with congruent lines X = Z(s,sig) + R(s,sig) Y(s,tau). That class cannot give property 3. Every QS band in it
(property 2) has a nonzero Euclidean Killing field commuting with B on an open set. One non-analytic sub-case is not
finished. For **circle lines** the exclusion is complete, and it does not assume congruence: when I != 0, QS forces
it.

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

**R2. Every circle line reduces to R1.** Evidence: CLAIM, short written proof (`NOTES.md` §1.2), using the brief's
`circle_kernel.txt`. Where beta_sig != 0, the beta_sig identity forces the Möbius law. Then |B| on a circle has one
harmonic, and its mean and amplitude fix (rho, chi). QS on a torus forces rho and chi to be constant on it, so the
circles are congruent after a section change. With I = 0, either d_sig beta_s != 0, which gives the same reduction
and then a contradiction, or lambda = 0. Vacuum with non-congruent circles is left to the brief's item 2
(constant lambda, M289 Theorem V, CLAIM).

**R3. General congruent lines: symmetric except for one sub-case.** Evidence: CLAIM, written proof (`NOTES.md` §2).
The identities it uses are exact, **ALL PASS** (`code/congruent.py`, output `code/congruent.txt`): the bracket of the
out-of-plane algebra, the planar volume formula, the spectrum of ad on se(3), the Legendrian transport identity, and
the volume and Maurer-Cartan expansions. The kernel lemma also has a numerical sanity check (part 6).

Setting: the chart is X = g(s,sig) Y(s,tau). L(xi) = <Y_tau, xi Y>/|Y_tau|^2 maps se(3) to functions of tau, and
ker L is the set of Killing fields normal to the curve.
- **Lemma K:** dim ker L is 0, 1 or 3. It is 3 exactly for planar curves, where ker L is the out-of-plane algebra p.
  When the dimension is 1 and the line is real-analytic, the kernel is spanned by a genuine screw and the curve is
  Legendrian.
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
  - Smooth fields. Analyticity is used only to rule out the gap.
- **Gap (open):** non-planar, non-analytic lines whose kernel is spanned by a pure rotation. Such a curve lies in at
  least two meridian half-planes of one axis and meets the axis with flat contact. The open part is I != 0 with c
  varying in sigma. A flatness estimate gives a = 0, so mu is constant on each arc. The constants may differ between
  arcs, which would let the dihedral angles move with s; I did not finish this case (`NOTES.md` §2, "Gap").
- **Still possible:** non-congruent lines in K. The lines on each torus would share a speed profile up to a phase
  shift, F(s, tau + k(sig)), while their shapes (curvature, torsion) vary with sigma. In addition K(|K|^2) != 0 is
  needed (fact 6628b8e7), and lambda must vary along the tori.

## Unfinished runs, cluster requests

None. Every run finished: circles.py exit 0, congruent.py exit 0. No cluster requests.

## Ideas not pursued, next steps

1. **Close the gap** (about 1-2 h of hand work): carry the per-arc rotation rates mu_j through Xi0, Xi1 in
   span(xi0, eta1), and use L(xi0) = 1 on each arc.
2. **Planar lines of fixed speed profile with varying shape** (about half a day). Take a common speed function
   v(tau + k(sig)) and let the curvature-in-arclength function vary with sigma. Here ker L = p is still 3-dimensional,
   and the conditions are Fourier identities in tau, as in circles.py. Test first whether the volume identity with a
   sigma-dependent shape still pins the out-of-plane rate at the critical points of |Y - p|. Each critical point
   moves with sigma, and that is where R3's argument would break.
3. **Linear analysis** about the rotational congruent bands of R1/R3 (about a day). Inside K, look for first-order
   directions in which the shape varies along the torus. The brief's item 3 says rigidity fails only at zero shear
   with constant rational transform, which is exactly K. Use the M281 transport set-up.

No rule seemed wrong in this lane.
