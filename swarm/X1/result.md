# X1: local weak-QS tower — finite S4 existence, higher S5 undecided

Final lane report. All computation runs have ended. Evidence levels and
the limits of the finite-jet conclusions are stated below.

## Scope and decision

The finite S4 system has real zeros at Taylor degree K=75, both at a
generic axis point and at a simple curvature zero. These are validated
computer-assisted existence **CLAIMs**, not merely small floating residuals.
They lie in a reflection-planar stratum and therefore also solve the full
general equations. The anticipated degree-63/66 inconsistency does not
exclude the whole finite S4 branch. Existence on a nonplanar stratum remains
open.

The next radial system S5 has a validated planar zero at K=15. The requested
decision near K=30 is unresolved. A specific neighborhood of the S4 lower
data is rigorously excluded from planar S5 extension, but other lower data
are not excluded.

Here **(W)** means the weak triple-product condition
`(grad p cross grad |B|) dot grad(B dot grad |B|)=0`, in L2's local
closed-line coordinate equations. The branch has a regular magnetic axis,
nonconstant axis strength B0, and nonzero leading transverse pressure
coefficient. No flux-function C, strong-QS condition, or Boozer equivalence
is imposed. S_N means the eliminated map through radial order N, together
with all retained Phi2,...,Phi(N+1) conditions. K is Taylor degree along
the axis; the conservative valid degrees of the residuals are smaller.

## Validated finite zeros

All entries have an independent high-precision evaluation of the **general**
equations, followed by an Arb contraction certificate retaining every
nonidentity planar equation. The written implication is in
[interval_certificate.md](interval_certificate.md); the exact embedding is
proved in [planar_embedding.md](planar_embedding.md).

| Local system | K | Planar equations certified | General equations | Independent raw residual | Contraction bound q |
|---|---:|---:|---:|---:|---:|
| S4, generic point | 75 | 268 | 677 | <1.10e-237 | <1.8e-115 |
| S4, simple curvature zero | 75 | 264 | 666 | <1.54e-224 | <7.10e-86 |
| S5, generic point | 15 | 34 | 92 | <1.22e-163 | <9.1e-58 |

The scaled existence-box radii are respectively 1e-150, 1e-120 and 1e-80.
Their strict self-map bounds are below 1.9e-265, 7.10e-206 and 9.1e-138.
At the curvature zero, five additional planar point rows vanish identically
by reflection; all other numerator point constraints are included. No row
was omitted merely because its numerical Jacobian looked dependent.

The retained Phi2/3/4/5 degrees for the generic S4 control are 73/70/68/65;
for the curvature-zero control they are 74/69/66/61. The S5 K15 control
retains Phi2/3/4/5/6 through degrees 13/10/8/5/3.

Primary artifacts:

- Generic S4: [center](runs/decimal_N4_K75_pl1_extended.json),
  [general check](runs/verify_control_75.txt),
  [certificate](runs/certificate_control_K75.json).
- Curvature-zero S4: [center](runs/decimal_N4_K75_pl1_infl_extended.json),
  [general check](runs/verify_inflection_K75.txt),
  [certificate](runs/certificate_control_K75_infl.json).
- S5 K15: [center](runs/decimal_N5_K15_pl1_s43.json),
  [general check](runs/verify_phi6_K15.txt),
  [certificate](runs/certificate_control_N5_K15.json).

The generic S4 control fixes sig0=sig1=kap0=j1=P1=1. The curvature-zero
control fixes sig0=1, sig1=0, with sig2,nu0,j1,P1 all nonzero; its signed
curvature is `kap=-sig' nu/sig^3`, so the zero is simple. The S5 K15 center
has sig1 about 0.994, kap0 about 0.964, j1 about 0.408 and P1 about +2.181.
All relevant units exclude zero over their entire certified boxes. An
earlier [S5 K14 certificate](runs/certificate_control_N5_K14.json) has
P1 about -0.660, so the searches support no pressure-sign exclusion.

These are **different local data**, not points on a common axis. The
certificates establish retained finite jets, not an infinite formal series,
an analytic equilibrium, closed field lines on an actual periodic axis,
or compact nested tori.

## Nondegeneracy and exact structural results

[control_nondegeneracy.md](control_nondegeneracy.md) proves finite-jet
Killing exclusions under the stated axis and pressure hypotheses, with a
separate argument at a simple curvature zero. It also proves that this
varying-strength, nonzero-pressure branch cannot have identically zero
parallel current. Reflection is a discrete symmetry.

For F=|B|^2 and G=B dot grad F,
[rank_two_control.md](rank_two_control.md) derives the leading coefficient
H in `dF wedge dG = r H dr wedge dtheta + ...`. Arb bounds over the entire
three existence boxes exclude zero: H(0) is approximately -89.2803,
-21.8276 and -19.1730, respectively. These are validated rank-two finite
jets; rank-one exclusions do not dispose of them.

Exact modular Gaussian elimination at primes 65537 and 786433 reproduces
M7's generic S4 nullities 83,79,75 at K=14,18,22. At K75, ten generic-point
samples have rank 648 of 677 rows and 699 columns (nullity 51). The separate
curvature-zero samples have rank 636 of 666 rows and 698 columns (nullity 62).
Planar S4 has rank 268 of 268 rows and 314 columns (nullity 46). Planar S5
has rank 114 of 124 rows and 138 columns at K30 (nullity 24); K22 nullity 30
corrects M7's float64 value 34.

These are **exact ranks at specified off-solution points**, hence
generic-rank lower bounds via nonzero minors. They are not universal rank
equalities or tangent dimensions at zeros. Unused high coefficients and
last-order freedom invalidate extrapolating total nullity to zero.
[planar_rank_drop.md](planar_rank_drop.md) proves the full general S4 K75
Jacobian has rank at most 634 on every reflection-planar input; sampled
rank there is 625 (not a computation at the certified center). Thus the
rank 648 witnesses cannot persist on that stratum.
See [arithmetic.md](arithmetic.md), [findings.md](findings.md), and
[the final rank audit](runs/final_rank_audits.txt).

[order2_gauge.md](order2_gauge.md) proves two further local coordinate
normalizations, g2(0)=lam2=0, together with the existing g4(0)=lam4=0.
The axis data and P1,j1 are unchanged. Exact map/Phi covariance checks
passed at K16/K30 in both primes, and the transformed K15 control retains
all92 general residuals below1.22e-163. This is a local coordinate freedom,
not a periodic reparametrization claim.

Complete proofs also cover high-tail affinity and Jacobian caching
([affine_extension.md](affine_extension.md),
[cached_extension_proof.md](cached_extension_proof.md),
[inflection_affine.md](inflection_affine.md),
[inflection_cache.md](inflection_cache.md)). Exact two-prime comparisons
checked the accelerated Jacobians entrywise against direct AD through K75;
an independent Cartesian reconstruction checks the tower's geometry.

## Validated exclusion for specific lower data

In planar generic S5 at K14, fix sig0=1 and put the 51 axis/order1/2/3
coordinates in raw absolute radius 1e-25 of the K14 projection of the
generic S4 K75 center. Permit **all** g4,c4,P3,lam4,c5,j5 data to vary
arbitrarily. At least one of ten specified Phi5/Phi6 residuals exceeds
6.93e5 in absolute value. If Phi5 vanishes, the bound occurs in Phi6.
The prior certified S4 lower-data box is contained in this neighborhood.

This is a validated computational **CLAIM**. Joint affinity and two proved
local coordinate gauges reduce the fourth-order block to nine unknowns.
A 10-by-10 augmented determinant is bounded away from zero throughout
the lower-data box; its cofactors give the stated uniform residual bound.
Proof and hypotheses: [all_order4_exclusion.md](all_order4_exclusion.md),
[order4_affinity.md](order4_affinity.md),
[planar_odd_constants.md](planar_odd_constants.md).
Artifact: [certificate_all_order4_failure.json](runs/certificate_all_order4_failure.json).
The attempted radius 1e-20 enclosure failed and establishes nothing there.
This result excludes neither other lower data nor nonplanar extensions.

## Search status and remaining problem

Direct continuation, column equilibration, genuine coordinate gauges,
affine order4 projection, a separable lower-data step, free physical
parameters, and conditional fixed-j1/P1 paths have not produced a K16
zero. Representative terminated K16 raw residuals were 2.72e8, 1.57e7
and 2.06e8. There is no certified stationary point or resolved positive
floor. Fixing all four physical parameters at K22 caused a rank defect
removed by freeing parameters; that defect was not a full-system
obstruction.

The residual homotopy reached an auxiliary point at tau=0.99920654296875
with objective3.60e-105 but physical residual2.68913e8. Its auxiliary
targets scale the computed seed residual, so tau<1 points are not physical
zeros. The original and resumed drivers have ended cleanly. A separate
full projected-Jacobian validation passed three actual tower directions
below4e-62. Eight physical Newton corrections reduced weighted merit only
from3.34e-4 to3.05e-4 and increased the raw residual to1.30e9; an independent
general check confirms that failure. Eight proper trust-region corrections
on identical row weights reached weighted3.99e-8, raw3.30e5. Forty cheaper
steps using a model with the same objective gradient reached weighted
2.13e-8, raw3.63e5. Forty further steps with a bounded nonlinear trial-error
correction reached weighted1.29e-8, raw8.03e5. Those runs ended cleanly
and produced no zero. Forty steps in the newly normalized coordinates
also ended without a zero: its own weighted merit fell from1.24597e-8
to1.06315e-8, while raw residual rose from8.09e5 to1.04408e6. Its weights
differ from those in the preceding runs, so those weighted values are
not directly comparable. Every physical guard remained inactive.

The [260-digit endpoint audit](runs/projected_search_audit.json) recomputed
all four trust endpoints and checked their saved weights, logs, units and
coordinate conditions. The [final general check](runs/verify_final_K16_nonzero.txt)
evaluated all107 K16 rows and confirms raw1.04408e6. No physical K16 zero
has been obtained. See
[projected_trust.md](projected_trust.md),
[homotopy_search.md](homotopy_search.md),
[the refined point](runs/homotopy_N5_K16_s200.json), and
[the preserved segment summary](runs/homotopy_K16_segment3_summary.json).

Open: the S5 decision near K30; existence on a nonplanar stratum;
compatibility through all radial orders; analytic convergence; a common
periodic closed axis; and global toroidal realization. The optional
periodic solver was not pursued. The lane ends with higher S5 undecided:
the tested continuation, projection, trust and coordinate-normalization
routes have not supplied a successful next step. Their checkpoints are
preserved, but none resolves a positive floor or excludes other branches.
No FOUND or universal no-go is claimed.

[REPRODUCE.md](REPRODUCE.md) gives the main validation commands.
[NOTES.md](NOTES.md) records chronological choices and negative results.
The [final artifact audit](runs/artifact_audit.json) passed JSON integrity,
report-link checks, primary certificate/source consistency, contraction
and self-map inequalities, and nonzero-unit bounds. All run files are
below the protocol size limit, and no stop flag or active run remains.
