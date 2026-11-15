# X17 working memory

Status: FINISHED, 2026-11-15. All runs and delegated subtasks ended.
Final handoff: result.md. Exc is NONEMPTY (analytic translation and
rotation families). Nonlinear local rigidity proved at the Gaussian
exception and31 additional certified translation-family parameter
points. Finite type9 plus exact ranks classifies V fully at Gaussian
(dimension7) and rotation (dimension9). Rotational transverse modes
are all quadratically obstructed; higher-contact branches and full
Exc classification remain open. No FOUND or nonsymmetric field germ.

Read README, SEARCH_INSTRUCTIONS, mission,
vacuum_U_background, X15 result/theorem/symmetric_geometry/tail_geometry/
linear_modes/NOTES, and the X15 referee entry in the required order.
All writes are confined to X17; Python only via swarm/sw run X17; parent
alone syncs. No active computation remains.

Goal: decide the exceptional symmetric data on U where X15's rank
criterion fails at every level, or give an honest precise reduction.
The criterion is sufficient, not yet known necessary for germ rigidity.
Finite tails and projected low-jet nonsymmetry must be distinguished.

Round 1 plan:
- Parent: exact parametric ranks, beginning with structured translation
  profiles and targeted degeneracies rather than another random scan.
- translation subagent: analytic V(B) rigidity/exceptional profiles for
  B=(H_x,H_y,b), including generalized modes.
- structural subagent: finite-determinacy and the distinction between
  all-order rank failure, inverse-limit solutions, and harmless tails.
- screw subagent: rotation/screw special data and screw-axis families.
- One heavy job at a time, coordinated by parent; all output under runs/.

Established inputs: X15's exact 3L+14-dimensional tail family gives the
characteristic-zero rank upper bound at every symmetric U jet. A modular
nonzero minor of that size therefore proves exact Q equality. Modular
rank failure alone does not prove characteristic-zero failure.

Next: parameterize special harmonic profiles, build a reusable rank/
low-strain projection diagnostic, then follow any actual rank loss.

## Round 1 notable result: Exc cap U is nonempty (proved)

`theorem.md` proves an explicit analytic symmetric background has a
non-Killing linearized solution with nonzero BASE strain to every order.
Let w=H+iP be inverse of integral exp(-(t^2-(1+i)^2)/2)dt, w(0)=1+i,
q=w'=exp((w^2-(1+i)^2)/2). Then chi=z+H, K=partial_z,
v_x+i v_y=-i conjugate(w)/(2q), v_z=P, f=-zP/2.
G(0)=2,W(0)=4. Direct complex derivatives prove div v=0,S_vB=0,
B.v=P/2,Delta f=0. Thus rank criterion fails at EVERY L>=6.
This is a hand proof, not a finite scan or truncation tail.

`profile_scan.py` finished its initial structured translation scan;
ordinary powers/exp/quadratic-cubic gave no new exceptional U points.
Outputs `runs/profile_scan.*`. Parent now builds rational Taylor/rank
and second-order nonlinear compatibility checks for the inverse-Gaussian
background. Subagents independently audit and pursue nonlinear terms.

## Round 2: exact ranks and a quadratic obstruction

`gaussian.py` completed L6..12 mod32003. At L9..12 ranks are
552,735,953,1209, exactly one below X15's maximum. The explicit N_L
family plus the analytic extra mode gives the matching Q upper bound.
`gaussian_certificate.py` independently assembles all rational equations
and certifies nonzero minors at L9,10 and primes32003,32009. It also
certifies augmented ranks553,736 for the mode's quadratic forcing.
Hence the SPECIFIED (f,v) has no order-two correction, already at L9,
even with arbitrary new spatial coefficients. This conclusion is exact
Q/real, not based on numerical rank. Data: runs/gaussian_certificates.*.

Scope caveat: arbitrary symmetric first-order additions matter. The mixed
cokernel Hessian has rank9 at L9 and contains the pure forcing (modp),
so pure-mode obstruction alone cannot rule out general transverse paths.
At L10 the mixed image has rank14 and adding pure forcing raises rank15
at both primes. This stronger observation awaits a Q upper-rank bound.
Potential IFT route: construct a dimension30 exceptional family in the
stage10 tail manifold, then compare with the divided LS equations.

`translation.md` classifies the z-independent sector exactly: in harmonic
coordinates w=H+iPsi, a=d_w log q=alpha+i beta, extra strains exist iff
alpha=P(H)Q(Psi), P''=kappa P,Q''=-kappa Q. This describes an explicit
subset of Exc, not all Exc. `screw.md` independently audits the mode and
excludes the restricted affine-z nonlinear continuation by a determinant
coefficient. No nonlinear nonsymmetric germ has been constructed.

All runs currently ended. Next: analytic parameter count, singular-tail
geometry, exact mixed-map audit, then either nonlinear local rigidity or
an explicit remaining branch equation. More general exceptional profiles
must not be conflated with the single Gaussian seed.

## Round 3: nonlinear rigidity at the explicit all-order exception

The proof has closed at the Gaussian seed. `mixed_rational.py` exact
FLINT Q row reductions give J10 rank735, mixed749, mixed+pure750;
TN dimension44. All runs ended in seconds; no numeric tolerance used.

`tail30.md` constructs an exact embedded dimension30 exceptional family
inside N10: exceptional symmetric germ family10 + persistent stream/A
level9 tails5 + arbitrary level10 symbol15. Normalize the extra mode's
level1 to zero by subtracting an exceptional-family tangent (its stage1
map is onto). The only tail interaction is level10, whose transfer
variation is z-free, hence absorbed by a stream correction. Thus every
point of the30-family has an extra nonzero-strain kernel vector.

`structural.md` TheoremS5 proves divided-equation rigidity: select735
rows -> M45; N44 is a hypersurface a=0; remaining equations a*h.
Dh rank15 by exact mixed/pure ranks, and its zero set contains the
explicit30-family. IFT forces h=0 only within a=0; hence Z10=N10
near the seed. Formal version uses a² in the analytic equation ideal.
`theorem.md` Theorem3 consolidates every ingredient and scope.

This is nonlinear rigidity at an actual point of Exc (every R_L fails),
not merely second-order exclusion and not a universal Exc theorem.
Parent and structural/screw subagents audited the tail argument;
translation subagent is doing one more independent critique.
Next: parameterized exact tests of other parts of the known exceptional
translation family, then report what remains unclassified honestly.

## Round 4: extension across the known exceptional family

`family_extension.md` proves a conditional nonlinear theorem throughout
translation.md's regular ten-parameter chart on U: J10 rank735 and
augmented mixed/pure rank750 imply the same nonlinear germ rigidity.
The exact30-family supplies the characteristic-zero upper bound750;
nonzero modular minors suffice for both Q equalities. Modular TN
vectors lift because the rational and modular augmented rank is736.

`exceptional_family.py` (analytic construction by translation subagent)
generates rational jets and an exact generalized mode with level1 zero.
Parent ran `family_scan.py`:32 targeted parameter choices,31 on U, all31
certified rigid by735/750 minors mod32003; last case has exact W=0.
Parameters cover kappa=-2,-1,0,1,2,3, B=0 and complex q0 phase.
`runs/family_scan.json` (1.21MB) records every minor and parameter.
This finite certification does not prove all parameter values regular.

Final bounded follow-ups: translation agent derives invariant rotation
reduction; structural agent examines arbitrary translation-frequency
modes. Parent runs small regular-screw-axis rank control using exact
new Cartesian seed family (not cylindrical chart). No universal Exc
classification or nonsymmetric nonlinear germ claimed.

## Round 5: broader exceptions and finite-type reduction

Regular screw-axis control (`screw_scan.py`) finished:7 of8 parameter
seeds on U, each maximal rank at L9 and10; one case W=0. Exact minors
recorded. This is a finite control, not an exclusion of screw exceptions.

Translation subagent's bounded follow-up found a NEW pure rotation
exception: chi=phi+asinh(z/R),K=partial_phi, on R>0,z!=0. For every
local Legendre degree2 solution Y(c), c=z/r, set h=Y(c)/r^3,
v_r=-(1-c²)Y'/(2r²),v_theta=0,v_phi=sin(theta)Y/r²,f=-phi*h.
Direct spherical strain identities show two independent nonzero-base-
strain modes. This is outside the ten-parameter translation family.
Proof/writeup and rational Taylor construction underway; no nonlinear
rigidity or branch at this rotation point claimed yet.

Structural subagent has a promising hand finite-type proof for arbitrary
translation backgrounds on U using the scalar contraction h=B.v,
Delta h, a third-order scalar bracket equation, and three commutators
with Delta. It suggests order9 finite type and dim V<=36, with a full
V classification at Gaussian seed from exact stage11 rank953. Auditing
before claiming. The stage11 independent certificate is being completed.

## Round 6: rotational exception has THREE modes; exact quadratic obstruction

The third rotational mode was found independently by translation and
structural subagents: with ell=log(R/R0), in cylindrical components
v_R=Rz/r, v_z=-(3R²+2z²)/r, v_phi=2R ell,
h=B.v=2ell-3, f=-phi*h. Its strain has homogeneity0; Legendre-mode
strains have homogeneity-3. The three modes are independent in the
strain one-jet. All-order nullity bound is3L+17, not3L+16.
Full invariant classification: rotation_spectrum.md; same checked by
translation. The ranktwo spherical seed is finite-type9 by the general
transverse-Hessian lemma in spectral_limits.md.

`rotation_seed.py` exact rational generators include all3 modes.
Initial modp L9..12 ranks550,733,951,1207 match nullity N+3; base-strain
kernel alone has one extra direction beyond TN. IMPORTANT: initial
rotation_first.json label TN_dim was computed from BASE strain alone
and is not TN (source corrected label for future runs). Correct audit
uses strain through degree1 to recover exact TN44 at stage10.

`rotation_quadratic.py` exactQ audit PASSED stage10: J rank733,
TN44, union of all3 mixed maps adds16 ranks. Modulo J and that whole
mixed image, all SIX normal quadratic monomials are independent:
a²,ab,ac,b²,bc,c². Hence no nonzero normal first derivative, even after
adding an arbitrary symmetric tangent, extends to order2. This does
NOT by itself exclude higher-contact nonlinear branches.
Output runs/rotation_quadratic_L10.json, all exactQ fmpq row reductions.
Stage11 exactQ audit now running to certify full V9 classification
and check the next obstruction. Need finish/poll before stopping.

## Final audit and stopping point

Stage11 rotation exactQ audit finished: rank951, TN47, mixed union+23,
six independent normal quadratics. `rotation_nonlinear.md` gives the
complete transverse obstruction proof and explicitly explains the
higher-contact gap. `spectral_limits.md` and `rotation_spectrum.md`
prove finite type9, convergence, and complete mode classifications at
both specified germs; the rank inputs now have exactQ certificates.

All three subagents finished and independently cross-checked the main
analytic reductions. Root reviewed their proofs and scope, corrected
legacy base-strain-kernel labels, and consolidated theorem.md/result.md.
`audit.py` passed source syntax, certificate dimensions/counts, JSON,
quadratic quotient identities, and every file under2MB. No failed or
running computation remains. No writes outside X17 except authorized
swarm/sw bookkeeping; no direct git, package install, or network.

Reason to stop: the universal mission remains open specifically at the
three-normal higher-contact rotational problem and unclassified
symmetric profiles. Genuine all-order modes make more R_L sampling
nondecisive; the full known mode spaces and order-two maps are already
computed. A new singular-family/blow-up or differential-algebraic
classification argument is needed; none complete is known in this lane.
This is an honest mathematical impasse, not a claim of global rigidity.
