# Independent audit of the eta = -1 characteristic-zero certificate

**PASS, exact arithmetic.** `audit_resultant_certificate.py` independently
verifies the compact certificate in `certificate.md`. The successful replay
completed in 5.906 seconds; `runs/audit_resultant_certificate.txt` ends in
`EXACT_Q_CERTIFICATE_PASS`, and `runs/audit_resultant_certificate.json` records
`verified: true` together with explicit modular Bezout multipliers. An earlier
replay completed the mathematics but failed JSON serialization of finite-field
coefficients; integer conversion was fixed and the entire audit was rerun.

The proved statement is precise: the ideal in
`swarm/X28/runs/circular_parametric_linear_reduced.sing`, whose guard is
`x*w*(w-1) != 0`, is the unit ideal over Q. No coefficient of an h-linear row is
assumed nonzero. This audit does not itself prove the exceptional real divisors
`w=0,1`, nor any all-eta exclusion. The formal near-axis corollary uses the
separate reductions and exceptional-divisor proofs stated in `certificate.md`.

## Independent computations

The audit imports neither the certificate producer nor its elimination
functions. It reads the original Singular ideal afresh, verifies the literal
saturation, and decomposes the other six polynomials as F and five rows
`A_i*h+B_i`. It checks `degree_P(F)=3` and `lc_P(F)=9*w^3`.

For pairs 01,02,03,12 it independently computes each h-row minor and its
pseudo-remainder in P, retaining and checking the exact identity

    (9*w^3)^r * (A_i*B_j-A_j*B_i) = Q*F + E.

It checks that each exported E differs only by the recorded powers of x, w,
w-1 and a nonzero rational scalar. It then assembles the Sylvester matrix in P
itself and computes its determinant by fraction-free Bareiss elimination over
Q[P,x,w]. The result agrees with each stored G after precisely its recorded
allowed unit factors and scalar are restored. Thus this step does not trust a
black-box resultant result from the producer.

For the three second resultants it rebuilds the exact Sylvester polynomial
matrices from these verified G's. It checks every upper-degree and negative-
valuation dual inequality, the attaining permutation, and the sums of dual
potentials. It reconstructs the truncated Toeplitz matrices from exact integer
coefficients and checks both `T*V=0` over Q and the identity free-coordinate
submatrix of V. Therefore the saved kernel columns are independent, without
relying on the producer's rank number.

| Pair | Sylvester dimension | Basic upper degree D | Independent kernel columns k | Proven upper D-k | Verified modular degree |
|---|---:|---:|---:|---:|---:|
| 01,02 | 74 | 1858 | 14 | 1844 | 1844 |
| 01,03 | 78 | 2017 | 8 | 2009 | 2009 |
| 01,12 | 73 | 1869 | 12 | 1857 | 1857 |

All source w-degrees survive modulo 32003. The audit verifies each stored
modular resultant by evaluating the *fixed-size scalar Sylvester determinant*
at respectively 1845,2010,1858 distinct elements of F_32003. It compares these
exact determinant values to the stored polynomial. Unlike variable-degree
specialized polynomial resultants, fixed-size determinants remain valid even
at grid points where a leading w-coefficient vanishes. Because the number of
points exceeds the proven degree bound and is less than 32003, this proves
equality of the complete polynomials, not a statistical spot check.

The negative-valuation potentials prove `x^600` divides the first integer
resultant. Its verified modular valuation is exactly 600. The final audit
restores the *entire* x-power in the other two resultants, computes extended
Euclidean identities, and checks explicitly

    U1*(R1_bar/x^600) + U2*R2_bar + U3*R3_bar = 1.

The Ui are saved as ascending coefficient arrays in the audit JSON.

## Why the checks prove a rational unit ideal

Every zero of the original ideal satisfies F=0 and all h-row minors vanish.
Pseudo-reduction multiplies only by `9*w^3`, and all discarded factors are
units on the stated guard. Hence G01,G02,G03,G12 vanish at the same (x,w).
Each fixed-size second Sylvester determinant R1,R2,R3 consequently vanishes
at x. No new pivot assumption is introduced in either elimination.

For completeness, the non-obvious degree argument is as follows. Let S(x)
be any of these Sylvester matrices. Dual potentials satisfy
`degree S_ij <= u_i+v_j`. Therefore

    A_ij(t) = t^(u_i+v_j)*S_ij(1/t)

is a polynomial matrix and `det S(x)=x^D*det A(1/x)`, with
`D=sum(u)+sum(v)`. The checked Toeplitz matrix represents multiplication by A
on `(Q[t]/t^3)^N`. If det A is nonzero, Smith reduction over the discrete
valuation ring Q[[t]] gives exponents alpha_i >= 0, so

    dim ker T = sum min(alpha_i,3) <= sum alpha_i = ord_t(det A).

The checked k independent nullvectors imply `degree det S <= D-k`.
If det A is zero identically, that upper bound is automatic; this covers that
case without circularly assuming a nonzero resultant. The verified modular
polynomials reach these upper bounds, proving that each exact integer
resultant has precisely the recorded degree and its leading coefficient
survives reduction modulo 32003.

The valuation dual certificate independently proves every determinant term of
R1 has exponent at least 600, so H1=R1/x^600 belongs to Z[x]. Set H2=R2,H3=R3.
All three degrees survive modulo 32003. If a positive-degree primitive
integer polynomial divided H1,H2,H3 over Q, Gauss's lemma would make it a
divisor in Z[x]; degree preservation forces its leading coefficient to
survive modulo 32003. It would therefore give a positive-degree common
factor of the three verified reductions, contradicting their explicit
Bezout identity. Thus gcd_Q(H1,H2,H3)=1.

At an original zero, x is nonzero, so all three Hi would vanish. Coprime
univariate polynomials have no common zero over any extension of Q. This
contradiction proves the original ideal has no zero over the algebraic
closure; the weak Nullstellensatz gives that it is the unit ideal over Q.
This is an exact finite certificate, not an inference from a modular unit
ideal alone. QED.

## Reproduction

From the repository root:

    SW_TIMEOUT=120 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/audit_resultant_certificate.py > swarm/X30/runs/audit_resultant_certificate.txt 2>&1

The checker reads the original X28 ideal and the four first-resultant JSONs,
three modular-resultant JSONs, and three compressed Toeplitz-kernel JSONs named
in `certificate.md`. It writes only its audit JSON under X30.
