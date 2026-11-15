# X1 findings (working record; final status will be in result.md)

## Scope

Weak quasisymmetry (W), in L2's local closed-line-coordinate form, on the branch with a regular magnetic axis and varying B0. The generic-point calculations require sig(0), sig'(0), kap(0), j1 nonzero. The separate curvature-zero implementation has sig'(0)=0, sig''(0)!=0, nu(0)!=0. No Boozer-form equivalence, periodicity of theta, closure of the axis, or global toroidal realization is asserted.

The radial tower S_N means M7's algebraically eliminated equations through X_N plus all retained coefficients of Phi_2,...,Phi_{N+1} that must be independent of theta. K is Taylor degree in theta at one axis point. A high-K S_4 control is not a solution of the whole radial expansion.

The generic-point and curvature-zero controls use separate local data. No
claim is made that they lie on one common analytic or periodic axis.

## Exact modular calculations

`exact_tower.py` ports both M7 towers. It uses exact finite-field Fourier algebra and Taylor arithmetic at primes65537 and786433. Floating storage is only an exact integer carrier under an explicit 2^53 bound (`arithmetic.md`). No floating rank thresholds occur. `rank_mod.py` performs integer Gaussian elimination. Inputs, residuals and Jacobians of the larger witness points are saved as compressed integer arrays.

Calibration and high-degree samples:

| system | K | columns | rows | rank | nullity |
|---|---:|---:|---:|---:|---:|
| general S4, generic point |14|150|67|67|83|
| |18|186|107|107|79|
| |22|222|147|147|75|
| |46|438|387|387|51|
| |50|474|427|423|51|
| |75|699|677|648|51|
| general S4, curvature zero |14|149|56|56|93|
| |18|185|96|96|89|
| |22|221|136|136|85|
| |75|698|666|636|62|
| planar S4 control |14|70|24|24|46|
| |22|102|56|56|46|
| |75|314|268|268|46|
| planar S5 |18|90|52|52|38|
| |22|106|76|76|30|
| |30|138|124|114|24|
| |40|178|184|154|24|
| |60|258|304|234|24|

All high-degree endpoints are checked at both primes, except the redundant planarK60 endpoint. Exact planarS5 nullity30 atK22 corrects M7's float64 value34.

`runs/final_rank_audits.txt` confirms generalK75 rank648 at ten samples (five
per prime), with the transition from full row rank atK46 to row defect1 atK47.
On planar inputs, the FULL general Jacobian instead has rank625/null74 at
both primes; its kernel projects to32 low-jet/constant directions and has42
high-only directions. This matches the proved need for a rank drop, while
showing that the upper bound634 is not sharp at these samples.

At curvature-zeroK75, the654 Phi rows alone already have rank636; appending
the12 point rows adds no rank at either prime. AtK14,18,22 all rows have full
row rank, so those point rows do add12 there. Their high-degree Jacobian
dependence does not prove that their nonlinear values follow from the Phi
equations, and the point constraints must still be imposed.

The full nullity cannot be extrapolated to zero. At the generalK75 sample, 37 columns are exactly zero:34 unused high function coefficients and3 c4 constants. Of all51 kernel directions,42 are supported above degree10. The remaining9 affect ONLY last radial-order data f4,g4,c4,lam4: their projection onto the axis functions, q, all order2/3 data and P3 is zero. Thus the persistent kernel does not represent an unremoved arbitrary axis function. PlanarS4 instead has28 low-jet/constant directions and18 high-only directions.

These are exact ranks at specified finite-field points, and hence rigorous generic-rank lower bounds via nonzero minors. The sampled equalities are not universal rank theorems. Most importantly, these points are not zeros of the nonlinear equations: their Jacobians are not tangent spaces to a solution variety.

## Validation and reusable methods

- `test_port.py`: comparison of values, map coefficients and directional derivatives against M7/JAX in real mode; residual relative errors<=3.3e-13, derivatives<=9.1e-14. Exact modular geometry and harmonic identities also pass.
- `check_cart_mod.py`: independently integrate the Frenet/v frame, transform to Cartesian components, and recompute E,g_theta,z,Jacobian,radial force and the Phi identity. Both primes pass in general, planar and curvature-zero cases, including the predicted point-condition corrections.
- `operator_jacobian.py`: recover the finite-order Frechet differential operator from low monomial probes, then construct all Taylor-Jacobian columns. Entrywise agreement with dense forward AD at both primes throughK75. GeneralK75 evaluation takes about5s instead50s. Derivation: `operator_method.md`.
- `affine_extension.md`: written proof of the high-coefficient affine bound for rational differential expressions. At generic S4,K75 the degree>=43 block has297 columns and rank255, leaving422 equations on402 lower variables; exact affine checks at both primes.
- `cached_extension_proof.md`: written proof that for S4,K>=31, updates in degrees>=K-10 are affine and their Jacobian depends only on fixed input jets throughdegree19. `check_cache.py` verifies all cached entries and random affine perturbations against the full exact Jacobians at both primes.

## Nonlinear positive control

The planar S4 controls were solved in decimal arithmetic, holding sig(0)=sig'(0)=kap(0)=j1=P1=1. Initial float64 Newton stalled;100-digit Newton resolvedK14. Complete-pivot linear solves were needed forK22 because normal equations lost accuracy. K30 was reached by one correction with low data fixed, then refined at300 digits to raw residual1.35e-272.

The proved affine-tail method extends this same control toK75, beyond the degree63 suggested in the brief. Every retained equation is recomputed after each stage. The final saved coefficient strings, `runs/decimal_N4_K75_pl1_extended.json`, were independently evaluated at360 digits in the FULL general tower: all677 residual coefficients have magnitude<=1.10e-237 (`runs/verify_control_75.txt`). The retained degrees of Phi2,3,4,5 are73,70,68,65 respectively. This uses the same conservative validity bookkeeping as M7.

The final K75 control is now VALIDATED by a320-digit Arb contraction certificate (`interval_certificate.md`, `runs/certificate_control_K75.json`): radius1e-150, q<1.8e-115, beta<1.4e-286, strict self-map bound<1.9e-265. This establishes a real zero of all268 planar equations, hence all677 general equations by the proved reflection embedding. It is a computational CLAIM with a written proof argument for referee review. It is not an infinite formal series, an analytic solution, or a toroidal equilibrium. The generic Jacobian exclusion anticipated near degree63 does not exclude this finite reflection-stratum zero.

`control_nondegeneracy.md` proves that these axis/pressure data cannot belong to the identically zero-parallel-current class and cannot have a continuous Euclidean symmetry in an exact realization. Reflection is only a discrete symmetry. The controls do not evade the question by making B0 constant or the axis field zero.

`rank_two_control.md` derives a further invariant check: with F=|B|^2 and
G=B dot grad F, the leading coefficient of dF wedge dG is r H dr wedge
dtheta. On the entire K75 existence box, H(0)=-89.2803416768... +/-2.00e-145
by Arb evaluation (`runs/check_rank_two.txt`), so this is a rank-two finite
jet. The newer swarm rank-one exclusion therefore does not apply. This
weak (W) calculation imposes neither flux-function C nor strong QS.

## Curvature-zero nonlinear control

The regularized tower retains every numerator point equation from division
by s. Its planar reflection embedding is proved in `planar_embedding.md`.
The normalized data sig0=sig2=nu0=j1=P1=1, sig1=0 give a simple curvature
zero and a nondegenerate magnetic critical point. `control_nondegeneracy.md`
proves a corresponding finite-jet Killing exclusion.

At K18, a180-digit solve converged to raw residual1.24423e-136 and passed an
independent240-digit evaluation of all96 GENERAL equations, including all12
point rows (`runs/verify_inflection_K18.txt`). This was the initial numerical
control; the laterK75 result below is interval-certified. `inflection_affine.md`
provides the proved sufficient affine high-coefficient window used in that work.

K26 subsequently converged at320 digits to raw2.34916e-234, with a separate
Decimal recheck (`runs/decimal_inflection_K26_refine.txt`). The independent
Arb/Decimal inclusion check also passed for values and three derivative
directions in the regularized tower. Exact two-prime affine identities pass
throughK75 (`runs/check_inflection_affinity.txt`). An attempted K27 extension
with only degrees>=21 free failed numerical compatibility; exact off-solution
tail ranks show only three extension directions for four new equations at
K27/35, whereas the tested K43/60/75 windows supply four. This motivated
the successful nonlinear continuation toK34/42 before the later affine tail.
The low-degree failure is not an obstruction to other lower coefficients.

Freeing all physical unit parameters, fixing only the two proved local
order4 coordinate gauges, and scaling columns by derivative size resolved
K34: raw1.54624e-163 after a separate Decimal recheck
(`runs/decimal_N4_K34_pl1_s27_infl.json`). K42 then converged to5.36e-221;
the proved cached affine continuation reachedK75 with raw1.53110e-224.
EveryK43..75 step had four extension directions and checked all point rows.

The K75 curvature-zero control is now VALIDATED. An independent380digit
Decimal evaluation checks all666 general equations, including all12 point
conditions, with rawmax1.53111e-224. The320digitArb certificate has
rho1e-120, q<7.10e-86 and selfmap<7.10e-206. All264 nonidentity planar rows
are included; five remaining point rows vanish identically by reflection.
All physical units exclude zero. The entire existence box has
H0=-21.82761799600435... +/-5.07e-117, so this is also a rank-two finite jet.
Files: `runs/decimal_N4_K75_pl1_infl_extended.json`,
`runs/verify_inflection_K75.txt`, `runs/certificate_control_K75_infl.json`,
`runs/rank_two_K75_infl.txt`; complete proof argument in
`interval_certificate.md`. The retained Phi degrees are74/69/66/61.
This is separate local data from the generic-point control, with no claim
of a common axis, infinite radial series, analytic equilibrium or global tori.

`inflection_cache.md` proves two useful accelerations. Tail Jacobians for
K>=43 depend only on background jets through28, and their entries along
each diagonal are polynomials of degree<=14 in the monomial index. The
same polynomial identity reconstructs the full Jacobian from direct
columns0..29 plus constants. Both implementations passed entrywise
two-prime comparison to fresh AD throughK75, including generalK43, and
the full operator passed an independent Arb/Decimal inclusion regression.

## The next radial condition

The control has a large Phi6 residual already in its first Taylor coefficients: about7.02e8 in sin2z and4.05e8 in sin4z. `planar_odd_constants.md` proves that the three new c5 sine constants and j5 do not affect Phi6 at all. The two c4 constants do affect it; their four-coefficient response is recorded in `runs/phi6_c4_probe.txt`. This is a failure of the particular lower control data, not a universal obstruction. A nonlinear decision requires varying the surviving lower constants, or deriving an identity that rules out their common zeros.

Fitting the two first-degree Phi6 harmonics by c4 shifts leaves second-degree residuals4.07e8 and-1.80e8 (`runs/fit_phi6_c4.txt`). The3x3 augmented minor is-3.19e13. `certify_phi6_failure.py` strengthens this to a rigorous Arb exclusion on the entire certified S4 box (`phi6_extension_obstruction.md`): no c4,c5,j5-only extension can satisfy those four Phi6 coefficients. It excludes this particular lower-data box, not other lower data.

Several high-precision nonlinear Phi6 trials did not converge. In particular,
at K22 fixing sig1,kap0,j1,P1 gave rank75 while freeing the first, second and
fourth restored all76 rows (`runs/phi6_defect.txt`). The fixed-unit cokernel is
therefore not a full-system obstruction. A24-step free-unit retry lowered
the weighted merit from0.0655 to0.0324, but had large residual at its limit.
Fresh K14 starts11..13 also did not converge. No resolved positive floor or
universal incompatibility follows. Column-equilibrated searches subsequently
produced a positive low-degree control, as recorded below.

The validated exclusion has also been enlarged to a neighborhood allowing
ALL lower planar free coordinates to vary, including sig1,kap0,j1,P1, with
sig0=1. At raw infinity radius1e-20 around the K75 center's K14 projection,
every c4,c5,j5 extension leaves one of three Phi6 coefficients with absolute
residual>8.18e7 (`phi6_neighborhood.md`,
`runs/certificate_phi6_neighborhood.json`). The prior S4 existence box lies
inside. The1e-16 enclosure failed and establishes nothing at that radius.
This remains a local planar exclusion, not a universal obstruction.

A stronger validated exclusion now permits ALL fourth/fifth-order data
g4,c4,P3,lam4,c5,j5 to vary arbitrarily. With the51 lower axis/order1/2/3
coordinates in raw radius1e-25 around the originalS4 center, at least one
of ten Phi5/Phi6 coefficients has magnitude>6.93e5. The proof uses joint
affinity and two genuine local coordinate gauges, leaving nine effective
order4 unknowns and a nonzero10x10 augmented minor. See
`all_order4_exclusion.md`, `order4_affinity.md`, and
`runs/certificate_all_order4_failure.json`. This neighborhood contains the
originalS4 certified lower-data box. It does not exclude other lower data.

Separately, a column-equilibrated180-digit solve produced an S5K14 zero
with sig1~.98038,kap0~.99454,j1=1,P1~-.65992. All77 general residuals were
independently checked at260 digits: rawmax3.96139e-111. The240-digit Arb
certificate (`runs/certificate_control_N5_K14.json`) establishes a real
zero of all28 planar equations, hence all77 general equations, in radius
1e-60 with q<5.1e-37 and selfmap<5.2e-97. All physical units stay nonzero.
The entire existence box has rank-two invariant coefficient
H(0)=-81.814127348584... +/-8.59e-55. This is validated finite-jet existence,
with Phi6 retained through degree2; it is not the requestedK30 decision.
Continuation toK18 lowered merit substantially but did not converge in36
steps. The improved gauge/free-unit continuation then produced the K15
certificate described below.

A subsequent one-degree, all-unit-free search with affine order4 refitting
solved S5K15 to raw1.21372e-163. An independent260digit check confirms all92
GENERAL equations (`runs/verify_phi6_K15.txt`). Its parameters are
sig1~.99374,kap0~.96445,j1~.40815,P1~2.18103; thus positive pressure
coefficient is possible at this higher finite degree too.

This control is now VALIDATED: `runs/certificate_control_N5_K15.json` has
rho1e-80, q<9.1e-58 and selfmap<9.1e-138, using all34 planar equations.
The entire existence box has H0=-19.1729536683799756... +/-5.45e-75,
excluding zero (`runs/rank_two_N5_K15.txt`). Phi6 is retained throughdegree3.

K16 remains unresolved. A separable Newton variant eliminates affine
columns before minimizing lower-data motion (`separable_search.md`). Its
28-step run ended with weighted1.63041e-5 but raw1.57388e7, allunitsstrict,
so it supplies neither a zero nor a resolved floor. A conditional test
holding the certified K15 values of j1,P1 ended after24 steps with raw
residual2.06201e8. A gradual residual homotopy reached an auxiliary point
at tau=0.99920654296875 with independently checked objective3.60e-105,
but physical residual2.68913e8. That point is not an S5 K16 zero.
`homotopy_search.md` explains the saved targets, segment lineage and
refinements. The drivers were checkpointed cleanly. A separate full
projected-Jacobian derivative validation passed three actual tower
directions below4e-62. Eight full projected Newton corrections ended at
weighted3.05e-4,raw1.30e9, independently checked in all107 general rows.
Eight proper trust-region corrections reduced the same weighted merit
to3.99e-8, raw3.30e5. Forty cheaper steps with the same objective gradient
then reached weighted2.13e-8, raw3.63e5. Both bounded runs ended without a
zero. Forty further steps with nonlinear trial-error correction ended at
weighted1.29e-8,raw8.03e5. A final40-step bounded test used the proved local
normalization g2(0)=lam2=g4(0)=lam4=0 (`order2_gauge.md`). Its exact
map/Phi covariance tests passed K16/K30 at both primes, and its transformed
K15 source retains all92 general residuals below1.22e-163. The normalized
search ended at weighted1.06315e-8 (new weights) and raw1.04408e6. A
260-digit audit recomputed all four trust endpoints; independent general
evaluation confirms all107 rows of the last nonzero checkpoint. All runs
have ended. No K16 zero is established, and the higher-S5 question remains
undecided. The methods and proofs are in
`separable_search.md` and `projected_trust.md`. No failed search is a
universal obstruction.

`planar_rank_drop.md` gives a proved upper bound634 for the full general K75 Jacobian on EVERY reflection-planar input point. This follows from reflection blocks and19 identically unused high f2/f3/f4 coefficients. Thus the off-stratum witness rank648 cannot persist on that stratum, independently of the remaining nonlinear equations.
