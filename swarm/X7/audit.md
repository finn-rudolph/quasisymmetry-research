# Saved-search audit: magnetic symmetry, not witness strain alone

Evidence level throughout: **numerical CLAIM**, float64 finite Taylor jets.
No limiting trajectory, minimum or nonexistence conclusion is inferred.

## Test and normalization

The six columns are [K,B] for three translations and three rotations.
Their common kernel detects a Euclidean symmetry of the retained magnetic
jet. X5's chart-weighted version is reproduced, and a physical Cartesian
Taylor version is added in audit_mhs.py. The latter differentiates the
chart expressions with the physical operators partial_x, using the full
inverse Jacobian, so its columns are actual Cartesian derivatives.

At degree d, a multi-index m is weighted by
ell^d/sqrt(d! m!), applied to the derivative rather than the Taylor
coefficient. This is the Euclidean norm of the symmetric derivative tensor
divided by d!, and is rotation invariant. Translation generators have
length ell; rotation generators have unit angular speed about the base
point. MHS uses ell=1/|u0| and |B0|=1; vacuum uses
ell=|B0|/||grad B0|| after normalizing |B0|=||grad B0||=1.
These choices remove physical similarity scaling. They do not make a
singular-value ratio a distance to the nonlinear solution variety.

The reported K4 is sigma_min/sigma_max for columns through degree four.
Absolute singular values and degrees 1-4 are saved in JSON. Control MHS
jets from X4/X5 give K4=4.8e-16 to 1.8e-15. The exact cylindrical
vacuum control gives K4=1.1e-16 and the expected two-dimensional Killing
kernel. Its directly assembled truncated residual is at floating-point
cancellation scale; the field identities are proved and checked symbolically
in theorem.md and check_vacuum.py.

The necessary transverse-S_b diagnostic is

    E=ell^3 |grad b cross grad G|,  G=B(b).

In the chart G=beta(p,b), so beta_p=0 is equivalent to E=0. A transverse
MHS magnetic symmetry also requires C'=D'=0 (Lemma 1). These low-order
conditions are especially cheap and do not require a Killing SVD.

## MHS saved valleys

All 23 available relevant checkpoint files are listed in
runs/mhs_audit.json. Saved branch endpoints, not unavailable intermediate
iterations, were evaluated. The input layouts and rho values come from
M15's queue scripts; fixed C0,|u0| are handled before conversion to the
free chart. Only magnetic derivatives determined by the available low
coefficients are used.

| Branch, saved segment | K4 start -> end | E start -> end |
|---|---:|---:|
| M15 A, N10 -> Af2 | .00906 -> .01598 | .651 -> 1.924 |
| M15 B, N10 -> Bf | .00263 -> .00242 | .01856 -> .01945 |
| M15 C, N10 -> Cf | .03936 -> .04199 | .581 -> .372 |
| M15 b2, N10 -> b2f | .06746 -> .05395 | .1119 -> .6272 |
| M15 M2, cgn_M2a -> M2f | .08541 -> .08696 | .1113 -> .0873 |
| b1, M9 N10 -> M15 nt_b1 | .08708 -> .08195 | 2.259 -> 2.988 |
| X5 b1 continuation | .08195 -> .04854 | 2.988 -> 3.554 |
| X5 pinned amplitude .05, endpoint only | .00534 | .00562 |
| X5 exact negative-v seed | ~1e-15 | ~0 |

The b1 sequence is not monotone in K4: intermediate saved values are
.0519,.0630,.0775,.0820 before X5 reaches .0485. There is no evidence
in these finite segments that their falling equation residual was caused
by reaching the exact S_b locus. Its necessary invariant-cross condition
remains well away from zero on most branches; C',D' are also nonzero.
B is the closest original branch by the magnetic test, but its strain
modulo flux scaling (.0505 -> .0438) and E change only modestly.
An eventual drift, a different symmetric component or degeneration in a
longer continuation is not excluded.

The pinned endpoint was deliberately near the exact seed. It remains
magnetically nonsymmetric at finite degree and fails the exact chart
equations; a small residual and a small Killing defect do not give a new
solution. X4 owns deformation tests of that family; X7 did not duplicate them.

## Vacuum saved searches

| Branch, source -> endpoint | K4 | smallest absolute singular value | E | strain |
|---|---:|---:|---:|---:|
| d27 -> free27 | .02853 -> .000567 | .7945 -> .01266 | .1654 -> .04133 | .5053 -> .3832 |
| b3 -> freeb3 | .000851 -> .000172 | .04919 -> .00964 | .6972 -> .6638 | .003835 -> .000959 |
| s0 -> frees0 | .00589 -> .00342 | 4.255 -> 1.525 | 1.705 -> 1.908 | .1531 -> .03827 |

The degree-two test shows the same direction of change, so this is not
solely growth of highest-degree coefficients. The d27 branch moves much
closer to magnetic symmetry while reducing E to its imposed guard. The
b3 branch already has small witness strain and loses another factor four,
consistent with attraction towards a Killing-witness stratum. The s0
endpoint remains comparatively far from symmetry and poorly converged.

All finite endpoints retain E!=0 numerically. Therefore none is an exact
transverse vacuum S_b example. Lemma 2 proves that an exact strong-QS
solution with E!=0 and a magnetic Killing symmetry has a Killing witness.
The endpoint residuals and positive guards prevent identifying a limiting
locus from these saved runs. The newly classified rank-one vacuum families
show that the unguarded vacuum problem DOES have an S_b coincidence locus;
they do not invalidate X3's certified rank-two, nonsymmetric stage-9 jet.

## Deflation and limits

A direct magnetic Killing singular-value guard can be used in either
existing optimizer. E plus a strain guard already excludes symmetric
solutions on the chosen rank-two stratum, but E also excludes potentially
nonsymmetric rank-one solutions (see rank_one_witnesses.md). It must not
be presented as an exhaustive removal of S_b alone.

Task 4's new search was conditional on finishing the complete classification
and jet-locus dimension. Those tasks remain incomplete for weak MHS,
rotation/screw branches and nonzero constant Beltrami fields. No new
deflated optimization was launched; the retrospective audit is complete.

Reproduce from the repository root:

    SW_TIMEOUT=900 swarm/sw run X7 swarm/X7/audit_mhs.py > swarm/X7/runs/mhs_audit.txt 2>&1
    SW_TIMEOUT=900 swarm/sw run X7 swarm/X7/audit_vacuum.py > swarm/X7/runs/vacuum_audit.txt 2>&1

All source checkpoints are read-only. MHS numpy files are ignored by git
in their original lanes; the generated audit JSON records their names and
results, while X5 also provides committed decimal versions of its jets.
