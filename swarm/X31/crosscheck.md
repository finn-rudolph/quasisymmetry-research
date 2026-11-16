# Independent checks of M23 and the new pressure family

## Geometry

`closure_mp.py` independently implements analytic Taylor integration of the
Bishop equations, with no M23 numerical imports. It refines the rounded
M23 parameters for rho=0,1/5,2/5 at60 digits and checks full position,
tangent and Frenet-normal return after three curvature periods. Errors and
step/order comparison are about1e-60 (`runs/closure_mp.json`). This by
itself is high-precision numerical evidence.

`closure_arb.py` adds an explicit analytic truncation bound and interval-Newton
existence/uniqueness proof for each parameter pair. `embedding_arb.py`
then proves injectivity modulo the period. The proof and certificate files
are `closure_proof.md`, `runs/closure_arb.json`, and
`runs/embedding_arb.json`. The third curve required512 cells; a256-cell
attempt had overlapping enclosure balls and was inconclusive. The final
certificates all pass. These are rigorously certified embedded closed
regular nonplanar axes, with positive curvature.

The initially supplied `M23/runs/closed_examples.json` used only10 decimals
for its parameters and therefore had closure errors5e-10..9e-10, not1e-13.
Refinement confirms the intended curves; this is a precision correction,
not a contradiction to M23's construction.

## Full five-equation hierarchy

`p2_crosscheck.py` takes only the coordinate coefficients reconstructed by
M23's `EngineG0`, embeds them into the separately implemented P2 `NAE`
Cartesian Fourier representation, and calls its unmodified `residual_parts`.
For s=g*phi with g=L/(2pi), it multiplies every G and iota coefficient by g;
I and p_psi stay unchanged. It uses the entire closed curve, not just a
local arc, with nfp=1 and Fourier cutoffs16,32,64,96,192,256.

Every retained equation converges spectrally. Sharp fourth coordinate
coefficients need high resolution. Dense floating-point Fourier projection
then reaches a derivative-amplified roundoff floor around1e-9, with modest
growth at the largest cutoff. Raw per-equation/per-order residuals are
retained in `runs/p2_crosscheck.json` and `runs/p2_crosscheck*.txt`.
This numerical floor alone is not used as proof of exact compatibility.

`p2_pointwise_mp.py` resolves that limitation with an independent direct
80-digit assembly of the literal P2 E1-E5 coefficient convolutions in a
local Frenet frame. All angular and arclength derivatives are obtained by
mpmath differentiation of the explicit coordinate functions; no engine
terminal polynomial, differential operator, or residual routine is used.
Only the coordinate-map output is shared with the reconstruction.
At two non-special(s,theta) pairs on each of the three original geometries,
every retained P4 coefficient is smaller than2.6e-79. All five equations
are checked separately through their proper orders, including beta/E5 and
the coordinate determinant. This is a numerical CLAIM at80 digits,
independently corroborating M23's exact symbolic third-order theorem.
Output: `runs/p2_pointwise.json`, `runs/p2_pointwise.txt`.

The same independent check on one new nonzero-quadrupole branch per
geometry passes with errors below1e-49, limited by the stored50-digit
transform roots (`runs/p2_pointwise_new.*`). The family identities and
root/geometry existence are separately proved; this is a cross-check,
not their proof. `pressure_point_audit.py` provides another exact general-jet
specialization audit at rational parameters.

## Higher order

`closure_checks.py` rigorously encloses the original class's fourth-order
obstruction F4 away from zero on the three validated closure boxes:

| rho | F4 (rounded) |
| --- | --- |
| 0 | -8.059994327353 |
| 1/5 | -5.806691975104 |
| 2/5 | -1.917129517067 |

Thus none of these original examples admits P5 (physical fourth order),
and none can admit P6 (fifth order), on the particular beta branch.
The stronger entire-class fifth-order exclusion is `fifth_theorem.md`,
with its exact rational certificate and separate direct E2 degree-six audit.
For the seven new-component branches, the coefficient
-4(nu-2omega)(nu-omega)^2/5 is certified nonzero by
`pressure_closed_arb.py`, excluding fourth order for each.

No discrepancy with M23's third-order identities was found. M23's absence
of closed points on its entire fourth-order locus was only a sampled
observation and is not promoted to a theorem here. Its numerical
fifth-order exclusion is replaced by the exact theorem stated separately.
No convergent exact equilibrium is constructed by these finite expansions.
