# Characteristic-zero certificate for X28's generic eta=-1 ideal

## Statement and scope

**Proved by the exact certificate below and its independent replay.**
The seven-polynomial ideal exported in
`swarm/X28/runs/circular_parametric_linear_reduced.sing` has no common zero over
any extension of Q. Thus it is the unit ideal over Q. Its guard is precisely
`x*w*(w-1)!=0`; no additional pressure, quadratic-pivot, or h-coefficient guard
is introduced.

This is an algebraic result about X28's formal near-axis reduction. Combining it
with X28's separately proved real exceptional-divisor results excludes every
real nonzero-nu first-variation branch at eta=-1, with the precise hypotheses
listed at the end. It is not an existence or convergence statement about fields.

The certificate uses exact rational polynomial operations, small exact rational
kernel identities, and one finite-field coprimality test with **proved degree
preservation**. Merely observing a modular unit ideal would not be sufficient.
No huge rational Groebner basis or unverified reconstructed basis is used.
The independent audit `audit_resultant_certificate.py` passes in about6seconds;
its exact checks and deterministic modular-polynomial replay are recorded in
`runs/audit_resultant_certificate.json` and `.txt`.

## 1. Necessary bivariate polynomials

Write the first six exported generators as

    F(P,x,w),  A_i(P,x,w)*h+B_i(P,x,w), i=0,...,4.

The seventh generator is `sat*x*w*(w-1)-1`. The polynomial F has P-degree3 and
leading coefficient `9*w^3`. For pairs 01,02,03,12, form

    Eraw_ij=A_i*B_j-A_j*B_i.

Replace this polynomial by its pseudo-remainder in P on division by F. Concretely,
for k descending from its P-degree to3, replace E by

    E <- 9*w^3*E - coefficient_P^k(E)*P^(k-3)*F.

Remove only factors x, w, w-1 and a nonzero rational constant. Call the result Eij.
Every operation preserves necessary vanishing on F=0 and x*w*(w-1)!=0. The
h-coefficient A0 is never inverted, so rank-drop branches remain included.

Set Gij to the primitive integer polynomial obtained from

    Res_P(F,Eij)

by removing only factors x, w, w-1 and a nonzero scalar. Resultants are necessary
conditions for a common finite P-root, including specializations at which other
leading coefficients vanish. Thus every point of the original ideal determines
x,w with x*w*(w-1)!=0 and

    G01=G02=G03=G12=0.

`cert_resultants.py --stage 1 --pairs 01,02,03,12` computes these polynomials over
Q using python-flint. The exact primitive polynomials, reduced Eij and removed
unit powers are saved in `runs/cert_resultant_P_01.json`, `_02.json`, `_03.json`,
and `_12.json`. Their (x,w)-degrees are respectively

    (24,35), (28,39), (30,43), (29,38).

The first-stage calculation takes less than a tenth of a second.

## 2. Three univariate necessary polynomials, defined exactly

Define the integer polynomials

    R1(x)=Res_w(G01,G02),
    R2(x)=Res_w(G01,G03),
    R3(x)=Res_w(G01,G12).

Their enormous rational coefficients need not be materialized. Their Sylvester
matrices over Z[x], which define them without ambiguity, have dimensions74,78,73.
Every common x,w zero above satisfies R1=R2=R3=0.

The certificate establishes the following exact degrees and a known factor:

| Polynomial | Elementary degree upper bound D | Certified cancellation k | Exact degree D-k | Certified x-factor |
|---|---:|---:|---:|---:|
| R1 |1858|14|1844|x^600|
| R2 |2017|8|2009|none needed|
| R3 |1869|12|1857|none needed|

The degrees remain unchanged on reduction modulo32003. Also the exact x-valuation
of R1 is600, unchanged modulo32003. No unproved factor of R2 or R3 is discarded.

### Determinant degree bound and its small kernel certificate

For a Sylvester matrix S(x), choose integer row weights u_i and column weights v_j
such that

    degree_x S_ij <= u_i+v_j

for every nonzero entry. Such weights and a matching attaining
`D=sum_i u_i+sum_j v_j` are explicitly recorded in each
`runs/cert_mod_resultant_01_02_p32003.json`, `_01_03_...`, and `_01_12_...`.
The inequality alone proves deg(det S)<=D. The attaining assignment certifies
that the initial combinatorial bound was computed correctly; it is not needed
as an assumption about generic determinant coefficients.

Put t=1/x and define

    A_ij(t)=t^(u_i+v_j)*S_ij(1/t).

Every A_ij is a polynomial in t, and

    det S(x)=x^D*det A(1/x).

Let A0,A1,A2 be the first three coefficient matrices of A, and form

        [ A0  0   0  ]
    T = [ A1  A0  0  ].
        [ A2  A1  A0 ]

The files `runs/cert_degree_toeplitz_01_02.json.gz`, `_01_03.json.gz`, and
`_01_12.json.gz` give explicit rational nullspace matrices V with respectively
14,8,12 columns. Direct exact multiplication verifies T*V=0. The recorded free
coordinates of V form an identity matrix, proving these columns independent.
These T matrices have dimensions222,234,219; no numerical rank decision occurs.

Here is the determinant-valuation justification. Since the modular resultants
below are nonzero, det A is not identically zero. Over Q[[t]], invertible row and
column operations put A into diagonal form with diagonal entries t^alpha_i times
units. This follows by repeatedly choosing an entry of least t-valuation,
moving it to the upper left, dividing by its unit, and eliminating its row and
column; the chosen power of t divides every remaining entry. Induction gives
nonnegative alpha_i and det valuation sum alpha_i. These invertible operations
remain invertible modulo t^3. Multiplication by t^alpha on Q[t]/(t^3) has kernel
dimension min(alpha,3). Therefore

    dim_Q ker T = sum_i min(alpha_i,3) <= sum_i alpha_i
                                                = ord_t det A.

The displayed independent nullvectors consequently prove ord_t det A>=k, hence
`deg R<=D-k` for k=14,8,12 respectively. This argument only needs the supplied
kernel identities and independence, not trust in a computed exact-rank number.

### The x^600 factor of R1

The same matching construction applied to the negative x-valuations of the
nonzero entries gives integer potentials proving that every determinant term
has x-valuation at least600. Thus x^600 divides R1 in Z[x]. The stored modular
resultant has valuation exactly600, so the characteristic-zero valuation is
also600. This uses the lower-bound certificate, not an inference from modular
vanishing alone.

## 3. One small-prime coprimality test completes the Q proof

Reduce the exact integer Gij modulo p=32003 and compute their w-resultants in
Fp[x]. Their w-degrees are preserved, so these results are exactly the reductions
of R1,R2,R3 as defined by their integer Sylvester determinants. The obtained raw
x-degrees are1844,2009,1857. Since these attain the proved upper bounds, the exact
Q degrees equal those numbers and all three leading coefficients are nonzero
modulo p. The reduced R1 has x-valuation600.

Exact finite-field Euclidean computation gives

    gcd(R1_bar/x^600, R2_bar, R3_bar) = 1.

The script stores each resultant with its full modular x-power removed for
compactness. This is only a storage/computation convention: the proof restores
those x-powers for R2 and R3. Since R1_bar/x^600 has nonzero constant term,
restoring them does not alter the gcd. The successive normalized gcd degrees
are1244,59,0, and the final gcd is the constant1.

Define H1=R1/x^600, H2=R2, H3=R3 in Z[x]. Suppose they had a common nonconstant
factor over Q. By Gauss's lemma, choose that factor H primitive in Z[x]; it
divides each Hi in Z[x]. The proved nonvanishing of all leading coefficients
modulo p implies that the leading coefficient of H is nonzero modulo p as well.
Thus H reduces to a positive-degree common factor of the three reductions,
contradicting their computed gcd1. Therefore gcd_Q(H1,H2,H3)=1.

At a putative point of the original ideal, x!=0 and R1=R2=R3=0; hence H1=H2=H3=0.
Three coprime univariate polynomials over Q have no common root in any extension
field. This contradiction proves the stated emptiness. The weak Nullstellensatz
then identifies the original rational ideal as the unit ideal. QED.

## 4. Formal near-axis corollary and its limits

The algebraic inputs are X28's reversible generic-branch reduction with

    eta=-1, g=1, circular base kappa=1,tau=0,sigma0=0,
    nu!=0, P=p_psi(0) arbitrary real,
    kappa=1+epsilon*cos(2phi)+epsilon^2*k2*cos(4phi)+...,
    tau=epsilon*z*cos(2phi)+epsilon^2*t2*cos(4phi)+... .

The nonzero first curvature amplitude is normalized to1, and the first variation
has only the pure n=2 axis mode (besides harmless scalar/base variations that do
not enter its doubled quadratic harmonic). Stellarator symmetry is imposed.
Second-order doubled axis corrections k2,t2 are arbitrary; actual axis closure
would only impose further restrictions. All otherwise free higher scalar
profiles allowed in X28's reduction are retained.

The beta branch is the phi-independent particular branch through radial degree3.
It is forced when m*nu is not an integer for m=1,2,3. Additional homogeneous beta
data at resonant transforms are outside this corollary. The formal hierarchy
requires nu and eta nonzero and nonvanishing axis curvature.

For z!=0,nu, the theorem above excludes a quadratic extension through physical
near-axis order4 (formal P5 completion). X28's written and audited exceptional
proofs separately exclude z=0 and z=nu for every real nu!=0 on the same beta
branch. Thus **every such eta=-1 first-variation branch is obstructed at second
order in epsilon**. No claim is made here for other
|eta|, other first-variation modes, mixed modes, asymmetric bases, resonant beta
branches, the nu=0 limit, or convergence of formal series to a magnetic field.
