# X34 theorem and evidence index

This lane certifies specified finite polynomial systems in characteristic
zero. No finite-jet calculation constructs an equilibrium or decides the
full nonsymmetric nested-torus problem.

## 1. Completed: eta = +/-1, pure axis modes 3 and 4

**LEMMA (computer-assisted exact proof over Q).** For each n=3,4,
the X30 rational generic ideal with guard x*w*(w-1)!=0 and each of its
w=0,1 boundary ideals with guard x!=0 is the unit ideal. Thus each
has no zero over any characteristic-zero extension field.

Complete statements, proof, source provenance, physical hypotheses and
reproduction commands: [x30/theorem.md](x30/theorem.md).

The generic proof uses exact polynomial identities for first resultants,
rational matrix-kernel identities giving proved bounds on second-resultant
degrees, then degree-preserving modular coprimality. It is an exact
characteristic-zero argument, not an inference from repeated modular
unit ideals. The four boundary proofs are literal rational identities
sum h_i*f_i=1, independently verified by multiplication. Generic verifiers
and all boundary/source audits pass.

With X30's previously accepted pure-torsion result, this excludes every
nonzero pure-mode3 or pure-mode4 first curvature/torsion variation at
eta=+/-1 from extending quadratically in axis amplitude through the
stated finite formal P5 hierarchy. Assumptions include the unit circular
base, stellarator symmetry, real nu!=0, sigma0=0 and the particular beta
branch through radial degree3. Arbitrary retained profile variations and
doubled second-order axis corrections remain free. Additional resonant
homogeneous beta data, mixed Fourier modes, other eta, and field-level
existence/convergence are outside this result.

## 2. X33 two MHS slices: exact reductions, exclusion not yet certified

Targets fix X24's generic rational second jet and k3_1,...,k3_9=0,
except k3_6=a with a=0 or42. They have W=216 or-120 and L=-42 or0.
The prior modular unit ideals do not yet imply a rational exclusion.

**LEMMA (exact preprocessing).** The regenerated rational models reduce
by global polynomial graph substitutions to18eq/7vars for a0 and
21eq/9vars for a42, both degree<=5. All parameter strata are preserved.
An integer unimodular generator change then reduces coefficient heights
from213bits to184/173bits. The exact polynomial equalities and detU=-1
have been independently verified for both cases. Proofs:
[x30/x33_pivot_lemma.md](x30/x33_pivot_lemma.md),
[x29/x33_lll_proof.md](x29/x33_lll_proof.md).

**CLAIM, exact finite-field scope only.** Literal modular Bezout identities
for both reduced ideals were checked at32003. For a0 their support gives
a6398x6386 rational matrix A with a nonzero4594-square minor modulo32003
(determinant19591). This proves rank_Q A>=4594, but does not prove the
constant vector belongs to its image. The corresponding modular left
nullity1804 is not promoted to a characteristic-zero rank statement.

Exact-Q lift jobs and the fully specified rational-dual alternative are
documented in [cluster/X33_README.md](cluster/X33_README.md).
The improved a0 rational lift timed out180.018seconds locally. The first
normalized modular dual basis has1804 vectors and2,113,596 nonzero entries;
its size makes local rational recovery substantially more expensive than
the earlier X29 success. Neither observation decides the rational ideal.

## 3. X29/X27 invariant vacuum slices: not yet newly certified

The seven fixed second-jet fibers, the a=0 parameter line, and optional
umbilic W=-2 fiber retain their previous evidence level pending exact
identities. The already proved a=0,s=3/2 exclusion belongs to X29 and is
not counted as a new X34 theorem.
The ascending-generator a=0 modular liftstd pilot timed out180seconds
without multipliers. Nine rational lift jobs and an optional CRT
continuation have been submitted by the orchestrator; sources, exact
fibers and independent multiplication verifiers are documented in
[cluster/X29_README.md](cluster/X29_README.md).

## 4. M22 B(9): exact cubic-slice theorem and remaining reduction

**LEMMA (computer-assisted exact proof over Q).** At second jet
`(a,h,k,r,t)=(1,1,1,1,-1)`, impose M22's zero-strain-line conditions and
the additional cubic condition `k3v0=13/4`, equivalently W=-30. Every
invariant stage9 vacuum witness jet then has zero quadratic part of u.
This is a finite-jet vanishing theorem, not emptiness of the whole slice.

Complete proof: [m22/theorem.md](m22/theorem.md). Two polynomial changes
using coprime coefficients and exact constant-pivot elimination reduce
the presumed nonzero-alpha branch to an eight-generator bivariate ideal.
Its literal rational Bezout identity has46 terms and passes independent
multiplication; the full source assembly and all reductions also pass.

The complement `4*k3v0-13!=0` reduces to10 equations in4 variables;
a110-second rational lift timed out. Thus the full generic B(9) fiber
remains open. The existing full-fiber cluster lift is not duplicated.
A different Q(k3v0) coefficient-field lift timed out60seconds. Smaller
cluster alternatives retain all denominator roots for later analysis;
see [cluster/m22_README.md](cluster/m22_README.md).
