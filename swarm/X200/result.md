# X200 · Companion 21

## Outcome

**QS.ParticularPlaces is proved except for 13 named lemmas.** No GAP found
in the source, no proposed change to any frozen statement. `QS.ParticularPlaces.proof`
uses the precise algebraic hypothesis at the specified center. It invokes neither
20 nor 22 nor the vacuum theorem. The witness and all frozen modules are unchanged.

`flock swarm/.state/pressure-slot-3.lock swarm/sw lean-pressure X200 check.sh`
passed on the final Lean commit `8f84157` at 02:17 EST. All 9,602 build
jobs passed. The forbidden-construct scan found zero hits. The axiom
report for 21 matches the 13 open lemmas listed below exactly. A passing
package audit allows these named `sorry` lemmas. Two nonblocking linter
warnings about `<;>` remain on line 40 of `ParticularPlaceSpeedValue.lean`.

## What is proved

Start at [the frozen proof](../../lean-pressure/QS/Proofs/ParticularPlaces.lean).
All file suffixes below follow `ParticularPlace` in `lean-pressure/QS/`.
The nonzero-norm branch is packaged as `PressurePlace.Orbit`. The split
at zero norm is by equality of germs. The entire zero-norm case is
proved, including the reality step and the special first integral.

* `Lib/{Limits,Order,Curve,Compact,Power}` give residues, compactness,
  differentiation, and the Euler ratio at every place, with no
  unramified hypothesis. The bridge uses the existing MomentField
  results on the real restriction with i adjoined. `Germ,Motion` apply
  it to the actual eight germs.
* `Rows` in `Q,CWeight,QThree,M,Raw` proves the unrestricted germ
  identities for Q₂, C₃₂, Q₃ and the reduced C and M. These use the
  frozen M190 and M205 certificates after proving the missing-profile
  corrections. The pressure input and C calculations include selective
  ports from the pressure X199 work at 5ebae95, attributed in the files
  and rebuilt here. No generated data was added.
* `Lib/{Scale,Chart,Face,Interval,Three,Substitute,Reduce,SignPoly}`
  turn weighted polynomial identities into identities of complex
  residues. The nominal derivatives are rising factorials. The
  coefficient equalities are kernel checks with explicit no-carry and
  substitution proofs. Signed components may have different orders.
* `Proofs/{Local,N}` gives finite nonzero curvature regularity modulo
  only the N projection. `Proofs/{Growth,Zero}` proves both initial
  growth bounds, the leading alternatives, D §1 and the bilinear
  exclusion in D §3. The two remaining zero statements are below.
* `Proofs/{Bound,Spin,Fast,Options}` handles the local alternatives at
  poles. `Lib/{Shifts,Compare,Types}` compares common profiles.
  `Proofs/{Tilts,Pole}` uses the compact curve for the global exclusions.
  The all-bounded conclusion itself implies the frozen local list.
  The bounded case has γ = 0.

## Remaining exact obligations

These are all in `QS.PressurePlace.Orbit`, in `QS/Proofs/`. Each is a
separate theorem with its whole proof open. The theorem signatures in
the linked files specify the scales, limit data and required profiles.

1. [n_projection](../../lean-pressure/QS/Proofs/ParticularPlaceN.lean).
   Transfer the unrestricted C₄₃ row through the X151 H subtraction.
   `Face.NProjection` specifies 360N modulo a polynomial of finite degree
   ≤4, degree ≤3 at bounded tilt and speed with spin up to linear, and
   total degree ≤6. The two missing high terms are kept explicitly in
   `nLeading`. I checked the degree pattern in scratch with X151's
   `pole7.py`. The unrestricted P5-to-jet bridge at fourth degree still
   needs a Lean proof. This lemma is shared by the finite tests, bounded
   speed selection and several unbounded pole tests.
2. [zero_slow](../../lean-pressure/QS/Proofs/ParticularPlaceZero.lean).
   D §2, b = 1. The triangular changes to the second signed variable
   and the reductions of C and Q₃ have to be certified before taking
   the lower-order limits that bound the norm and shifted tilt.
3. [zero_one_sided](../../lean-pressure/QS/Proofs/ParticularPlaceZero.lean).
   D §3 after one signed component is O(k²). The opposite component may
   still have a smaller pole. The next two signed tests to order four
   and the exceptional C₄₂ coefficient at exponent one remain.
4. [fast_coeff](../../lean-pressure/QS/Proofs/ParticularPlaceFast.lean).
   I through order three. The leading fast limits are proved. The
   first corrections require the resonant lifts of Q, C, M and N.
   The lemma supplies exactly the common spin, two error bounds and
   two complex shift equations used next. Reality is handled afterwards.
5. [spin_fine](../../lean-pressure/QS/Proofs/ParticularPlaceSpin.lean).
   J at higher order. The three leading ratios are proved modulo N.
   One still needs the first-correction constraints and the A₄₂ test
   rejecting −7/16. The common real shifts follow in Lean.
6. [tilt_both](../../lean-pressure/QS/Proofs/ParticularPlaceOptions.lean).
   K at simultaneous linear tilt and spin. The precise two squared
   leading coefficients are supplied. The third-order incompatibility
   needs the residuals from C₄₂ and Q₄ and real-profile separation.
7. [linear_coeff](../../lean-pressure/QS/Proofs/ParticularPlaceOptions.lean).
   I, linear tilt with bounded spin. The first and second corrections
   must force b₁₁ = 0 and the common constants in `Tilt.Lift`. This
   includes ruling out intervening fractional exponents. The proof
   uses those corrections for both the profile comparison and compactness.
8. [double_test](../../lean-pressure/QS/Proofs/ParticularPlaceTilts.lean).
   I for affine coefficient two. Lean gives p = 2x and the affine
   spin and norm. Differentiation fixes x² globally.
   The even-part Laurent elimination and its two resultant
   calculations have not been certified.
9. [linear_test](../../lean-pressure/QS/Proofs/ParticularPlaceTilts.lean).
   L for y = 5/583. Lean gives the real parameters and scalar Riccati
   constraints below. The change to normalized L2 variables, the jet
   substitution and the scalar elimination are still needed.
10. [spin_lift](../../lean-pressure/QS/Proofs/ParticularPlacePole.lean).
    J before J1. The common first corrections controlling the two
    remainders at all spin poles require another local expansion.
    Compactness then gives the two exact global identities.
11. [spin_test](../../lean-pressure/QS/Proofs/ParticularPlacePole.lean).
    J from J1. The final algebraic branches and their differential
    consistency tests on the resulting curve are still missing.
12. [half_residual](../../lean-pressure/QS/Proofs/ParticularPlacePole.lean).
    P at a bounded half-speed pole coexisting with a fast or linear
    pole. The three (d,H,W) possibilities are explicit. The resonant
    bounded recurrence through order four or five and the
    resultant checks at those values remain.
13. [finite_mixture](../../lean-pressure/QS/Proofs/ParticularPlacePole.lean).
    K for coexisting fast and bounded-spin linear poles. One needs to allow
    separate spin limits and compare higher coefficients using the
    Q₄ residual. The leading shifts alone do not give a contradiction.

## Departures and reuse

* At a bounded pole, differentiate K(x − Jn) directly. Its equation
  and the logarithmic derivative bound force regularity and Y → 0
  at full speed without an integer-power expansion.
* At finite curvature the Q and C indicial tests suffice for the
  resonance, and the leading 360N coefficient −138240 suffices in
  the regular-norm case where X151 uses Q₄. D §1 needs Q₃ only
  at loss six. The two signed equations in Q and C suffice for
  the bilinear exclusion. At infinity using the reciprocal norm in
  Q gives the growth bound directly. At sublinear tilt the same
  leading combination works even if Y/k has zero residue.
* [Fast.exclude](../../lean-pressure/QS/Lib/ParticularPlaceFast.lean)
  is a separate shortcut once the expansion of I is given. It
  needs no finite-place regularity of Dp, assumption b ≠ 0, or
  continuation along a real arc. For K = k², N = n², W = p − bx,
  U = Kx and z = K(x²/N + 1/2) + 1/K − N, the four constants are
  z² − 2NK, U − (2bN − z)W, 4W² + K − 2(1 − b)z, 4G + K − 2z.
  Comparing coefficients after the quartic nonsquare test gives
  the contradiction. The linear branch also reaches L1 without
  the finite Dp detour.
* In L1 write K(x − z) = ez + f. The cubic coefficient of the
  scaled norm gives bf = 0, and the degree-four coefficient of the
  Riccati quintic gives (b − 5)f = 0. Thus f = 0 without invoking
  reality. At just one curvature zero we obtain e²c = n². The other
  top Riccati coefficients give c + (b − 4)ey = n² and
  2nt = 4ec − be²y. The X151 L numerator uses ye in place of e.
  Conjugating coefficients of the Taylor germs identifies the real
  constants. Taking constant coefficients of a sum of real squares
  then rules out y = −1/9 directly.
* A useful next dependency to close is `n_projection`. The weighted
  tests use just that projection, so a full polynomial identity
  through every lower degree is unnecessary. Beyond these tests a
  reusable way to lift the first few normalized coefficients on
  ramified curves would serve several of the remaining lemmas.
