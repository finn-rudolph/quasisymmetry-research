# X17 result: all-order exceptions exist; one exceptional component is locally rigid

Lane finished. All runs and delegated subtasks have ended. No FOUND, no
nonsymmetric vacuum germ, and no theorem near EVERY symmetric point of U.

The mission's alternative (a), Exc cap U empty, is FALSE. Explicit
analytic translation and rotation backgrounds lie in Exc. The
inverse-Gaussian translation exception is nevertheless nonlinearly
rigid in an ambient jet neighborhood. The rotational exception remains
unresolved beyond a strong quadratic obstruction.

## Established results and evidence

**LEMMA, analytic hand proof: a ten-dimensional family in Exc cap U.**
For translation chi=z+H(x,y), use harmonic coordinates w=H+iPsi and
q=dw/d(x+iy). Translation-invariant non-Killing members of V(B) exist
exactly when Re(d_w log q)=P(H)Q(Psi), with P''=kappa P and
Q''=-kappa Q. This gives an embedded ten-parameter family of symmetric
germs carrying all-order nonzero-strain linearized modes. It classifies
the invariant sector, not all translation profiles/modes or all Exc.
Proofs and rational parameterization: `translation.md`.

One explicit seed is the inverse of

    x+i y = integral_(1+i)^w exp(-(t^2-(1+i)^2)/2) dt,
    chi=z+Re w,  K=partial_z.

It has G=2,W=4 and an exact mode with
v_x+i v_y=-i conjugate(w)/(2q), v_z=Im w, f=-z Im w/2.
Its BASE strain is nonzero, so every R_L fails for an actual all-order
reason, rather than a highest-degree tail. See `theorem.md` Section1.

**LEMMA, hand geometry plus exact Q arithmetic: nonlinear rigidity at
this all-order exception.** Near its stage10 jet, Z10=N10: every exact
stage10 zero has symmetric stage8 projection. Hence actual smooth and
formal solution germs in this neighborhood are Euclidean-symmetric.
This goes beyond X15's rank-regular theorem because J10 has rank735,
one below its regular maximum736.

The proof constructs an exact30-dimensional family of singular points
inside N10, then divides the residual by its single normal coordinate.
Exact mixed/pure Hessian ranks749/750 give divided rank15; the
same-dimension IFT closes even higher-contact branches. A square-ideal
identity supplies formal rigidity. Complete proof: `theorem.md`
Theorem3, `tail30.md`, `structural.md` TheoremS5. Independent proof audit:
`translation_audit.md`. Arithmetic: `gaussian_certificate.py`,
`mixed_rational.py`, `runs/gaussian_certificates.json`,
`runs/mixed_rational.json`. All ranks are exact over Q, using analytic
upper bounds and nonzero modular minors or direct fmpq row reductions.

**LEMMA, conditional family theorem and exact Q certificates:** the
same nonlinear rigidity argument holds throughout the explicit
exceptional translation chart when ranks735/750 hold. Thirty-one
specified rational U seeds satisfy both tests, including nonzero kappa
and B=0 profile parameters. One further tested point has exact W=0.
Proof of the characteristic-zero rank implications and every hypothesis:
`family_extension.md`; reproducible generator/scan:
`exceptional_family.py`, `family_scan.py`, `runs/family_scan.json`.
This certifies31 neighborhoods; it does not prove all parameter values.

**LEMMA, hand proof: finite type and justified spectral reduction.**
For harmonic chi, assume W!=0 and nonzero tracefree restriction of
Hess chi to B-perpendicular. Then V(B) is finite type of order9,
dim V(B)<=36, and its germs are determined by witness eight-jets.
Every formal mode converges when the background is analytic. Every
real translation background on U satisfies this extra Hessian condition.
At symmetric backgrounds Lie_K therefore admits a genuine finite
exponential-polynomial decomposition including generalized modes.
Proof: `spectral_limits.md`. This does not universally fix its spectrum.

**LEMMA, hand proof plus exact Q ranks: full mode classifications at
two exceptional germs.** At the inverse-Gaussian seed,
V(B)=six Killing fields plus the one displayed invariant mode (dimension7).
At the rotational seed

    chi=phi+asinh(z/R), K=partial_phi, R>0,z!=0,

V(B)=six Killing fields plus three explicit invariant modes (dimension9).
Two modes are indexed by the two solutions of the degree2 Legendre ODE;
the third contains log R. The rotational seed belongs to a six-parameter
exceptional symmetric family and fails every R_L. Proofs:
`rotation_invariant.md`, `rotation_spectrum.md`, `spectral_limits.md`.
Exact stage11 ranks are951 (rotation) and953 (Gaussian), with evidence in
`runs/rotation_quadratic_L11.json` and
`runs/gaussian_certificates_L11.json`.

**LEMMA, exact Q: all transverse first-order branches at the rotation
seed are obstructed at order two.** At stage10, J has rank733 and
ker J=T N10 plus the three normal modes. Modulo J and ALL mixed
Hessian terms with T N10, the six quadratic normal monomials
a^2,ab,ac,b^2,bc,c^2 are independent. Thus any nonzero normal first
variation fails second order, even allowing arbitrary symmetric
first-order corrections. Stage11 gives the same six obstructions.
Proof/scope: `rotation_nonlinear.md`. Exact rational reproducer:
`rotation_quadratic.py`, outputs `runs/rotation_quadratic_L10.json`
and `_L11.json`. This does NOT exclude higher-contact nonlinear branches.

**Restricted negative results and finite controls.** `screw.md` excludes
affine-z continuations of the Gaussian mode, permitting arbitrary higher
planar harmonic corrections. `structural.md` excludes a smaller affine
witness ansatz. The regular screw-axis family in `screw_axis.py` has
seven tested U seeds satisfying X15's regular rank criterion at9 and10;
one tested seed is outside U. The ordinary translation-profile scan
finds21 regular points and two outside U. These finite controls are not
universal exclusions. No numerical solution or tolerance-based rank is
used in any theorem above.

## What remains open and why this lane stops

The full Exc set is not classified. The translation separation theorem
covers only invariant modes; the full spectral theorem supplies a finite
reduction, not a universal eigenvalue classification for every profile.
Other rotational profiles and screws can still have exceptional data.
Even within the explicit ten-parameter translation family, the finite
rank tests have not been proved at every real parameter value.

At the new rotational seed, three genuine all-order modes survive every
spatial prolongation, so increasing L does not restore X15's R_L. The
complete mode classification and exact stage10/11 quadratic calculations
have exhausted the linear and transverse-quadratic routes. A nonlinear
decision now requires a higher-contact analysis in three normal
variables, or a suitable singular-family/division theorem. The existing
one-normal-variable Gaussian proof cannot be transplanted by a dimension
count. No complete higher-contact argument or candidate branch is known
here; additional broad rank sampling would not supply it. This is the
specific impasse, not a numerical precision limit or a nonexistence claim.

Best next step: study the three-normal divided equations at the explicit
rotational seed, using the exact rational generators and obstruction
matrices saved here. Independently, the finite-type scalar reduction
could turn classification of exceptional symmetric profiles into a
finite differential-algebraic problem. These are proposed new steps,
not results already proved.

## Reproduction and final checks

Run from repository root, always using X17's wrapper:

    swarm/sw run X17 swarm/X17/gaussian_certificate.py
    swarm/sw run X17 swarm/X17/mixed_rational.py
    swarm/sw run X17 swarm/X17/family_scan.py
    swarm/sw run X17 swarm/X17/gaussian_certificate.py --levels 11 --out gaussian_certificates_L11
    swarm/sw run X17 swarm/X17/rotation_quadratic.py --level 10
    swarm/sw run X17 swarm/X17/rotation_quadratic.py --level 11
    swarm/sw run X17 swarm/X17/audit.py

For long runs set SW_TIMEOUT and redirect into X17/runs as protocol
requires. The recorded runs completed in seconds to under one minute.
The final artifact audit passes; all files are under2MB, all scripts
compile, and all recorded rank/certificate dimensions are consistent.
`NOTES.md` records decisions, intermediate caveats, and the stopping point.
Finite jets are not fields; no compact toroidal solution was constructed.
