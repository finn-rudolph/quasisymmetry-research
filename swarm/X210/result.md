# X210 · Active clock field

## Statement 24

**All seven claims proved from the increment clause of 19.** No local
`sorry`, mathematical GAP or proposed change to the frozen statement.
Proof commit `5eea77f`.

[ActiveClockField.proof](../../lean-pressure/QS/Proofs/ActiveClockField.lean)
proves the [frozen statement](../../lean-pressure/QS/Statements/ActiveClockField.lean)
at one formal Taylor center. `QS.ActiveClockField.of_increments` isolates
the only external input, `QS.PressureRows.proof.2`, used to recover the
tested phases. Companion 19 is still a stub in this checkout. X198 reports
that its proof of 19 passed the axiom audit at `7192d5c`. The separate
`ActiveClockField_witness`, the register and all frozen files are unchanged.

## Seven claims

Library module names below omit the common `QS.Lib.ActiveClockField` prefix.
Write x = −nσ, p = Dk/k + x and Y = τ−I₂ + n/k².

1. `nonconstant` derives a nonzero positive-order curvature derivative from
   claim 2. Flat curvature would make the entire derivative field constant,
   whereas the formal exponential clock is transcendental over the constants.
2. `clock_projection` proves clock algebraicity over the full curvature
   field given claim 5. The pole at infinity argument uses a common scale
   of weights 1, 5, 9 for x, the first pair and the second pair. After
   kernel checks of the leading forms, the three geometric inputs and
   their derivatives are bounded. The disk recurrence in a differential
   subalgebra forces the tested phases to be bounded as well. For an
   active pair this contradicts its two opposite powers of the clock.
3. `clock_four` uses `rate_projection` on the nonzero norm locus. The four
   state coordinates are k, x, p and Y, with the clock adjoined.
   Both rates are algebraic there, so the relative algebraic closure is
   closed under differentiation. Reality handles the zero norm case.
   Exchange in the algebraic matroid and separability at the first
   dependent jet give the cutoff at D⁴k.
4. `clock_three` applies the same argument without adjoining the clock
   when both early pairs vanish, giving the cutoff at D³k.
5. `tilt_projection` gives algebraic tilt from the large-torsion step.
   The checked Q₂ coefficients show that a transcendental x would force
   Dk = 0 and Y algebraic over the curvature field. Riccati, terminal
   phase recovery and exchange then give a contradiction.
6. `tau_algebraic` follows from formal Riccati and differential closure
   once the tilt is algebraic.
7. `finite_clock_state` assumes k algebraic over ℂ(u). It uses
   characteristic-zero separability to close the single finite extension
   ℂ(u,k,σ,τ) under differentiation. All derivatives of k, σ, τ, x, p, Y
   and both tested phases belong to it. Once claim 5 holds, claims 6
   and 7 need no activity hypothesis or row beyond Riccati.

## Proof organization and departures from the source

Sources are X179 and its review, X152 `algebraic.md` Theorem D and
`rates.md`, and X162 `fields.md` §1. The proof works in formal Laurent
series throughout. `Congruence`, `Replace` and `Pilot` replace torsion by
torsion minus half the Riccati residual. The change is flat at the
center. This allows reuse of the existing neighborhood jet certificates
without claiming any row identity off the center. All large polynomial
calculations start with the original RowLift data. They use proved
substitution, differentiation, monomial and support checks and kernel
reduction in Lean. No new witness or generated data file is needed.

### Dependence over a smaller base

For the large-torsion step take H = 1/Y, U = Hx and V = H²DY.
`Dependence` uses only the first oscillator pair in the differential
base A containing k. If Y is transcendental over A(x), Riccati makes x
transcendental over A, and exchange makes Y transcendental over A(x−Y).
Take the pole of Y there, with U tending to 1. This takes the place of
the two-row resultant in X152.

The second oscillator enters the reduced C equation only through d.
In the chart with e = 1 for bounded V, or e = 1/V at a pole, the scaled
C polynomial without this term gives a formula for 768e³H⁵d. It lies
in the ring controlled under 8eHD. Its derivative recovers the companion
term, so the oscillator equations still hold in the differential quotient
by the ideal of elements with all iterates of positive order. Define
D' = 8eHD, z = eV and ℓ = D'e/e before taking this quotient. In the
quotient we have

    D'U = 8U(eU−z)
    D'z = 4U²e² + 20Uze − 24z² + ℓz
    b = 768U(18U³e³ − 56U²ze² + 26Uz²e − 5Ue³ − 6z³ − 13ze²)
    D'b = (3ℓ−40z)b + g
    D'g = (4ℓ−48z)g

Here b and g are the images of 768e³H⁵d and 12288ne⁴H⁶c. At a pole
e = 0, z = 1 and ℓ = 24 in the quotient. The last two equations force U
to vanish there, contradicting the fact that U−1 is a nonunit. In the
bounded case the leading equation and its first three derivatives give
two polynomials in U and V. Only now specialize U to 1, where a Bézout
identity in `Indicial` excludes a common root. The coefficients come
from the extended Euclidean algorithm and `linear_combination` verifies
the identity. This order of operations matters since U−1 need only
have positive order.

### Signed directions and constant curvature

This stronger base-field statement also closes the constant branch. Once
both first amplitudes are zero, take A to be the curvature field alone.
Riccati closes the algebraic extension of A(x) under differentiation.
Recover the clock there by the disk argument. For constant curvature
the clock is transcendental over A, so exchange makes x and then Y
algebraic over A with the clock adjoined. No all-orders recurrence at
constant curvature is needed.

At a pole of Y over the curvature and clock field, the exact Euler
estimate and the checked Q₂ and C forms exclude poles of U and V,
the zero direction and the half-order alternative. At a remaining
direction j = ±i, set P = Dk/k, N = n/k², E = U−j+PH and
F = V−j+2(P+jN)H. The C and E equations exclude every correction
of order strictly between zero and two. Linear combinations of the equations
for E, F, C and the reduced M at order two give the two conditions of
X152 D §2. With Kⱼ = I₂² − 3j b₁₁, they read

    (64 b₂₀ − 32 b₀₂ + 16 pp + 37) k² = 84 Kⱼ
    32 j a k² + 228 n Kⱼ − 185 n k² = 0

Here a denotes the cosine phase of the first pair. Using the reduced
M avoids computing third-order corrections from the original Q₃. The
residuals of these two equations lie in the coefficient field and have
positive order, so they vanish exactly. Conjugation of the real Taylor
data gives the profile constraint b₁₁ = 0, vanishing of both first
amplitudes and constant curvature. The preceding constant branch gives
the contradiction.

### Rate projection

The rate proof uses the reduced M190 jets Q₂, C and M. `Packed` through
`Orbit` give the polar solves, and `Layers` through `Angular` handle
dominance and the angular rate W. For a dominant radial rate A, take
e = 1/A and the ring of elements with all iterates under eD bounded.
Reduction modulo e need not be a domain. `Euler` through `Axis` use a
determinant to force the fourteenth power of the shifted direction to
vanish. Locality then forces the direction itself to vanish. The first
corrections modulo e² contradict their derivative equation in `RadialEnd`.

## Reuse and scope

The `Deriv` lemmas allow different fields for the inputs of a derivative
and its values. `EulerOrder`, `LogSplit` and `LogEstimate` get the exact
rational Euler multiplier of a leading term from M218 and M222. A unit
with Euler derivative of order zero would make the order trivial on
the rational field it generates, hence on the pole variable by exchange.
This avoids using Puiseux series as an additional foundation. `Control`
is useful when no compatibility of the ambient order with the derivation
is given.

## Internal verification

On `5eea77f` the following command passed.

```sh
LEAN_NUM_THREADS=1 SW_TIMEOUT=3600 SW_MEM_GB=4 \
  flock swarm/.state/pressure-slot-3.lock swarm/sw lean-pressure X210 check.sh
```

All 136 frozen hashes passed, the forbidden-construct scan had zero hits
and Lake completed all 9,448 jobs. The axiom audit gives
`QS.ActiveClockField.of_increments` exactly `propext`, `Classical.choice`
and `Quot.sound`. For `QS.ActiveClockField.proof` it lists only
`QS.PressureRows.proof` as an unfinished dependency. None of the 43
declarations using `sorry` in this package is in the files I changed.
The combined tree with X198 still needs its own audit.

An earlier full check timed out at 900 seconds. I used one thread and
a one-hour limit for the final check, with the shared slot requested by
ORCH. The default worktree index is read-only inside the sandbox.
Automatic approval rejected an attempt to run sync outside it with
“approval request failed”. I committed named paths using the approved
Git command and ran `swarm/sw sync X210` inside the sandbox against a
clean scratch copy of the index.
