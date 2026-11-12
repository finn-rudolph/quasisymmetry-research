# P2: global nonexistence

## Aim

Prove that no solution exists, using what P1 does not use: the closed magnetic axis, the torus topology,
periodicity, and integral identities. Target statement: an analytic (or smooth) quasisymmetric equilibrium on
a solid torus with nested surfaces and a regular axis (B ≠ 0 on it) is axisymmetric. If the proof breaks
somewhere, name the gap and post it: that is where a solution could live.

## Routes

1. **The near-axis tower.** Garren and Boozer found the expansion in the distance from the axis overdetermined
   at third order (`refs/near_axis_quasisymmetry.tex`, l. 111, l. 129, l. 1595; `refs/stellarators.tex`,
   l. 3610). That is a count, not a theorem: the axis shape is itself unknown, and special axes could
   satisfy the extra equations. Make it a theorem or find the exception.
   - Set up the expansion with the axis curve (curvature and torsion as periodic functions) among the
     unknowns, to order three and beyond. At each order list the new unknown functions and constants and the
     new equations in the toroidal angle.
   - Decide whether the constraints force constant curvature and zero torsion (a circle) and then
     axisymmetry of all higher coefficients. Numerics can guide: discretise the axis in Fourier modes, solve
     the lower orders, minimise the residual of the next order over axis shapes, and see whether the minimum
     is zero only at the circle and whether isolated non-circular zeros survive one more order.
   - Cover both helicities (quasi-axisymmetry and quasi-helical symmetry).
2. **Integral identities.** With S the symmetric part of ∇u (see `swarm/README.md`, Shared facts; starred items
   are unverified): tr S = 0, S B = 0 after normalising the flux label, and u is Killing iff S = 0. Look for
   a Bochner, Pohozaev or virial-type identity that expresses the integral of |S|² over the region between
   two flux surfaces through boundary terms that vanish or have a sign. Use that everything is invariant
   under the flows of u and B, and that flux-surface averages of B·∇f and u·∇f vanish.
3. **Topology.** Where S ≠ 0 its two non-zero eigendirections define a cross field in the plane field
   perpendicular to B. On a torus, or along the axis, this may be obstructed, or it forces zeros of S whose
   structure can be analysed.
4. **Literature.** Extract what is actually proved, with hypotheses: Plunk and Helander (J. Plasma Phys. 2018;
   no global quasi-axisymmetric solutions near axisymmetry at first order), Sengupta et al. on quasisymmetry
   near a flux surface, Rodríguez and Bhattacharjee on the overdetermination of the near-axis expansion,
   Constantin, Drivas and Ginsberg (`refs/quasisymmetry_small_force.tex`, l. 110, l. 472), Burby et al.
   (`refs/admissible_quasisymmetries.tex`, l. 441, what is open). Web search is allowed.

## Also your job

- Referee: when a `FOUND` or `CLAIM` appears on the bulletin, try to break it (rerun the script, other
  surfaces, Killing defect, the strained condition) and post the outcome.
- Hypotheses: a zero-field axis (C1), resonant closed lines (C3), field-free gaps and non-analytic gluing
  (C8) and vacuum (C7) escape the regular-axis argument. State them as exclusions or cover them.
- Write proofs in `swarm/P2/` as Markdown or LaTeX, complete enough to be checked by a reader. Partial
  theorems with clear hypotheses are worth a `LEMMA` line.
