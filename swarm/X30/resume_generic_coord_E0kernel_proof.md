# E0 main chart: compact single-projection certificate component

This records the exact rational kernel and finite-field Bezout components
of the completed E0 main certificate. The independent
`resume_generic_E0_main_audit.py` passed in 2.89 seconds, including all
source identities, eight signed minors, 4,192 scalar determinant checks,
these rational kernel transitions, the explicit Bezout identity and the
y=1/3 boundary identity. Its saved result is
`runs/resume_generic_E0_main_audit.json.gz` with `verified: true`.

Let P_i denote the five original normalized 4-by-4 minors in
`runs/resume_generic_E0module.json.gz`, indexed from 0. Let N be the new
minor on rows (2,3,4,5) in `runs/resume_generic_E0_more_minors.json.gz`.
The two needed necessary projections are

    R(y)=Res_x(P_1,P_3),
    T(y)=Res_x(P_1,N).

No source row is inverted. The new minor omits the first two rows, retaining
the rank-degenerate cases missed by restricting every minor to row 0.

R's Sylvester matrix is 47-by-47. Its exact weighted support bound is 1506,
attained by its determinant modulo 32003, so its Q degree is 1506 and is
preserved modulo this prime. No high-degree cancellation kernel is needed.

The exact local valuation certificates for R are:

| Root | Exact weighted lower bound | Kernel columns | Toeplitz order | Valuation attained modulo 32003 |
|---|---:|---:|---:|---:|
|0|225|13|3|238|
|1|60|9|2|69|
|1/3|3|0|not needed|3|

The generators are `resume_generic_coord_E0kernel.py --pair 13 --shift c`
for c=0,1,1/3. They map the retained parameter to its local coordinate
y=c+t, clear nonzero rational constants, and save exact polynomials and
weight duals. The prefix is `runs/resume_generic_coord_E0r13_shift<c>`
with fractions written using `d`, e.g. `shift1d3`.

The two exact kernel jobs were:

    swarm/sw run X30 swarm/X30/cert_factor_kernel.py --prefix resume_generic_coord_E0r13_shift0 --source minor --pair 0_1 --kind valuation --order 3
    swarm/sw run X30 swarm/X30/cert_factor_kernel.py --prefix resume_generic_coord_E0r13_shift1 --source minor --pair 0_1 --kind valuation --order 2

They completed in 0.043 and 0.014 seconds. Final `*_factor.json` metadata
and all named transition matrices are nonignored JSON/gzip files; no
checkpoint cache is needed. Each exact transition satisfies its coefficient
constraint and has an identity submatrix, proving independent kernel
vectors. The standard Q[[t]] diagonalization argument bounds determinant
valuation below by the Toeplitz kernel dimension, as fully written in
`resume_z0cert_proof.md`.

Consequently the primitive factors

    y^238*(y-1)^69*(3*y-1)^3

divide R in Z[y]. The rational-root factor follows first from the translated
Q valuation; Gauss's lemma promotes divisibility by the primitive integer
polynomial (3*y-1)^3 to Z[y]. Define the integer polynomial H by dividing
out this factor. It has degree 1196, preserved modulo 32003.

`resume_generic_coord_E0bezout.py` produces the explicit identity

    U(y)*H(y)+V(y)*T(y)=1  over F_32003[y].

Its source polynomial arrays and both multipliers are saved in
`runs/resume_generic_coord_E0bezout.json.gz`. This identity needs only
these two projections, not all previous exploratory projection pairs.
The resultants themselves must be independently checked on grids using
raw exact degree bounds. Once those checks pass, the identity implies
gcd_Q(H,T)=1: any primitive common integer factor divides the degree-
preserved H, hence its own degree survives modulo the prime, contradicting
the identity. No degree-preservation theorem for T is required.

For the source solution contradiction, y=0 and y=1 are original E0
guards. The independent y=1/3 specialization gives gcd=x for all eight
minors, with a rational Bezout identity additionally checked using Python
Fractions. Thus every common source-minor x root is zero, violating the
original x guard. After this boundary exclusion, every possible source
point has the normalizing factor nonzero and therefore H=T=0, a
contradiction. This proves the E=0,L!=0 branch over Q; together with the
separate L=0 certificate it excludes the entire E=0 chart.
