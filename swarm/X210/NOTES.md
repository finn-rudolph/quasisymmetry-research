STATUS 01:58 | now: done | since last: all seven claims proved from 19, package check passed | next: combined audit with X198 by ORCH

Working on companion 24 in lean-pressure only, branch X210. Source selection as in
X179 and its review. The center is formal, with no use of a smooth Riccati or
row equation off the center.

Checked modules in QS/Lib/ prefixed ActiveClockField
* Deriv gives a derivative rule on intermediate fields by polynomial induction.
  Coefficients and their derivatives need only lie in the larger field.
* Taylor transfers the individual operations at one center and proves the
  clock transcendental over ℂ. The nonconstant theorem uses this for claim 1
  once claim 2 is available.

Run with SW_MEM_GB=4 swarm/sw lean-pressure X210 lake build QS.Lib.ActiveClockFieldTaylor.
The worktree index is read-only within the sandbox, so named Git commits use
the preapproved Git command outside it. No gaps found in the mathematical source.

Checked through e29afc9, all modules free of proof holes.
* Modes uses the full signed clock powers and conjugation. It also handles the
  all-absent alternative, which does not prescribe any reduced speed.
* State and Finite give claims 6 and 7 from claim 5 alone in the stated setting.
  No active pair is required in these implications.
* Jets uses rank of Mathlib's algebraic matroid and separability at the first
  dependent derivative. Rates obtains claims 3 and 4 from claim 2 and the
  nonzero-norm rate projection. The zero series case follows from reality.
  Algebraicity of A,W suffices because the relative algebraic closure of the
  state is then closed under differentiation.
* Next use Taylor closure of the recurrence for late modes and isolate the
  hard projection arguments in X152. The main proof file is still the stub.
  No INBOX.md. The sync wrapper runs after named Git commits against a scratch
  copy of the verified clean index, as in X179.

Checked in ea74dc8 and the following Differentials module
* Disk through Recovery recover all tested phases over the relative algebraic
  closure of a differential field containing the three geometric variables.
  The only outside proof used is the second conjunct of PressureRows.proof (19).
* Congruence, Replace and Pilot transfer the M190 jets Q₂, C₃₂, Q₃ to the
  stated single-center hypotheses by replacing τ with τ−residual/2, a change
  flat at the center. This avoids an incorrect upgrade to neighborhood identities.
* The frozen conclusion is derived in full from four named open steps in
  QS/Proofs/ActiveClockFieldProjection.lean, using 19 for terminal recovery.
* Differentials checks the cubic coefficient in x and the quadratic coefficient
  in Y of the second x-partial by Cert.checkDeriv_sound. This suggests a single
  tilt argument covering the constant case as well. Next specialize these to the
  Laurent series, then work on D §4 via weighted initial forms and the existing
  MomentField valuation lemmas. No GAP identified. No inbox file.

Through 14f5ff5, the target builds with two named open lemmas in
QS/Proofs/ActiveClockFieldProjection.lean, plus the stated dependency on 19.
* Specialize through Tilt prove algebraic tilt over Fₖ(u) given algebraic
  Y. If x were transcendental over that field, Dk=0 and Y algebraic over Fₖ
  by the specialization checks. Riccati would close the relative algebraic
  closure of Fₖ(x), and terminal recovery would imply u algebraic over Fₖ(x).
  Exchange and the fact that u is transcendental for constant k finish this.
* Place through BoundedDisk prove the entire clock implication X152 D §4,
  using M218 and M222 and the three checked pilot polynomials. One common
  scale with weights 1,5,9 on x and two phases suffices. The kernel checks
  all highest forms. The disk arguments now work in a differential subalgebra
  containing inverse curvature, so transport recovery applies to the bounded
  subalgebra as well as to the field. No Puiseux expansion used here.
* Open X152 D §§1–3 large Y projection, and X152 rates for nonzero G.
  Considering differential ring methods to avoid Puiseux in both steps.
  No gaps spotted and no INBOX.md.

Through bc0cf27, the main proof now depends on radial_chart and
torsion_projection plus the pressure increment statement in 19.
* Packed through Orbit derive the two polar pivots and the M equation from
  the M190 rows. All expanded row calculations are done by kernel checks
  on polynomials derived in Lean. The orbit includes convenient dependent
  slots 44..48 for L=DA+2A², B=DH+4AH, DL, DB and D²L.
* Layers through Angular prove all pole bounds and close the W-dominant
  chart, including p≠0 there. Slots 40,41,42,43 are A,W,H,1/(24G).
  Principal transports the leading equations through the triangular frame.
  Thus a joint pole of A or W now requires A dominant.
* Control develops a subring of bounded elements with bounded iterated
  derivatives for the next part. Plan to use its quotient by e=1/A with
  derivative eD, then use a determinant on (1) of X152 rates and the
  two corrected equations. No mathematical GAP identified. No inbox.

Through 5e63735, all seven conclusions follow from the one named local hole
torsion_projection for X152 D §§1–3, and the increments from companion 19.
* X152 rates now proved. LayerExpansion through Normalize give a local
  subring of elements with bounded iterates under eD, e=1/A. All the scaled
  inputs belong to it. Euler through Axis eliminate the signed direction
  by a 3-column determinant modulo e (the quotient need not be a field).
  The determinant implies y^14=0 there. Locality and the coefficient of y
  in the direction equation force y=0.
* SignRules through RadialEnd check (1) and both first corrections modulo
  e² by direct kernel evaluation. Grouping divisible monomials before a
  single product let the biggest check (CorrectionCheck) fit within 4 GB.
  The derivative of the angular correction gives a contradiction by 24JB.
* Plan to reuse the rates conclusion that DY is algebraic over K(x,Y)
  and the MomentField order results, aiming to avoid Puiseux and the
  resultant. No GAP and no INBOX.md.

Main target builds with two smaller local holes in ActiveClockFieldTorsion
and the same dependency on the second part of 19. No GAP, no inbox.
* EulerOrder through LogEstimate derive the exact leading multiplier in
  the differential estimate at infinity from M222, via the Euler derivative
  of a denominator-cleared unit. OverX shows that Y over the curvature
  field with x adjoined already suffices in the constant case by exchange.
* Unscaled through TorsionLeading check the Q₂ solve and the three
  initial forms of C by kernel calculations. Plane through PlaneSmall
  use them to force U,V toward the same square root of -1.
* Reality handles both conjugation and constant k after the resonance
  identities. Plan to derive those with E=U−j+PH, F=V−j+2(P+jN)H
  to order two, using the reduced M in place of the unreduced Q₃.
* Y_over_x asks for Y algebraic over a differential base containing k
  and the first pair, with x adjoined. To remove the second pair use
  D²+4n² on the unscaled C, which contains only a constant multiple of d.
  At an independent place take H→0 with x−Y in the base, U→1.
* First package check timed out after 900 s in unrelated modules under
  high shared memory pressure. Retrying with 3600 s and one thread.

Checked through 81e4683. No mathematical GAP. Read the 01:15 INBOX and
using flock swarm/.state/pressure-slot-3.lock before all new Lean runs.
The package check passed at the two-hole milestone e3c6e3f in the previous
update. Next run it again on the completed proof.
* Translated through Compatibility prove both signed identities from the
  tame signed place and its Euler estimates for E and F. TruncateM discards
  terms whose total order already exceeds two before changing coordinates.
  All three jet row checks passed, M taking 44 s.
* LimitRing gives a quotient by the ideal of elements high under all
  iterates. SurfaceRows through SurfaceFlow prove that b=768e³H⁵d and
  g=12288ne⁴H⁶c are controlled under 8eHD. In the quotient Indicial
  excludes a pole of V directly, and bounded V by Bézout after three
  differentiations and subsequent specialization to U=1.
* Drafts of the remaining specializations in SignedActual, SurfaceLift,
  SurfaceEnd, Dependence replace the two named holes. Currently checking
  numeral coercions in the subring and the sign of j². Main theorem
  factors through of_increments so the audit can isolate 19.

Final proof commit 5eea77f, package check PASS. No mathematical GAP.
All local steps are closed. The axiom audit for of_increments lists only
the three standard axioms. The only unfinished dependency of the frozen
target in this checkout is QS.PressureRows.proof, completed separately by
X198. See result.md for the proof route and verification.
