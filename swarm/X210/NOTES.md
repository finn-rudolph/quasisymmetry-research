STATUS 23:38 | now: large torsion and rate projections | since last: tilt and full clock-infinity projection proved | next: differential order bounds, symbolic cancellations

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
