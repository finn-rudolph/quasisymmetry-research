# Completion of the all-eta D2 divisor certificate

**LEMMA, exact characteristic-zero certificate; independently checked.**
`resume_d2_audit.py` passed in 14.37 seconds, printing
`EXACT_D2_CERTIFICATE_PASS` and saving `runs/resume_d2_audit.json` with
`verified: true`. The independent y=1 audit also passes, including a fresh
replay in `runs/resume_d2_y1_audit.txt`.

## Statement and hypotheses

The ideal defined by `runs/scope_exception2_system.ms` is the unit ideal over Q.
Its only saturation is `sat*x*y-1`. In the inherited formal near-axis model this
is the entire divisor `w=2*y-2`, with x=nu^2, y=eta^4 and nonzero nu,eta.
The model retains the circular base, stellarator symmetry, pure mode-2 first
axis variation and particular beta branch described in `scope_audit.md` and
`scope_lower_exceptions.md`. In particular it is a finite formal obstruction,
not a nonexistence theorem for all quasisymmetric fields. No pressure-sign or
profile-pivot hypothesis is added.

The y=1 branch is already proved empty by `audit_exception2_y1.md` and its
independent exact checker. Work henceforth under x*y*(y-1)!=0.

## Source to projected polynomials

The first source equation is F(p,x,y)=0 and the second is H(K,p,x,y)=0.
The other six unsaturated equations are affine in K2,T. For each triple ijk,
let Mijk be the 3-by-3 augmented determinant of these geometry rows.
Every source solution has Mijk=0, including geometry rank-drop points.

For ijk=012,013,014,023 take Res_p(F,Res_K(H,Mijk)), removing only rational
nonzero constants and powers of x,y,y-1. Call the resulting primitive integer
polynomials G012,G013,G014,G023. Also form

    Gpair = primitive_units(Res_p(F,Res_K(M012,M013))).

All five vanish at every source solution. This last condition retains
information at the branch where H vanishes identically in K. No leading
coefficient of H or a geometric row is inverted. The exact source minors,
inner Sylvester/Bareiss determinants, removed factors and outer
Sylvester/Bareiss determinants are independently reconstructed by the audit.
Their stored definitions are the `cert_exception2_minor_*.json.gz` and
`cert_exception2_clean_*.json.gz` files, including `pair012_013`.

Set Ri=Res_y(G012,Gi), for i=013,014,023,pair. These are unambiguously defined
integer polynomials through their Sylvester matrices; their enormous integer
coefficients need not be materialized. All four vanish at the x coordinate
of every source solution.

## Only one projection degree must be preserved

The earlier certificate plan requested four separate degree-preservation
proofs. Only one is needed. The following elementary lemma is the reason.

**Lemma.** Let H1,...,Hr be integer univariate polynomials, and let ell be a
prime. If at least one Hj has its full degree preserved modulo ell, then

    degree gcd_Q(H1,...,Hr) <= degree gcd_Fell(H1 mod ell,...,Hr mod ell).

**Proof.** Choose the Q gcd as a primitive integer polynomial D. By Gauss's
lemma, it divides every Hi in Z[x]. For the degree-preserved Hj, the product
of the leading coefficients of D and Hj/D is its leading coefficient, which
is not divisible by ell. Thus D's degree is also preserved. Reducing the
integer divisibilities shows D mod ell divides every Hi mod ell, proving the
inequality. Other Hi may lose degree. QED.

For R013 the weighted Sylvester upper bound is 1848. Exact rational kernel
certificates lower this to 1848-65=1783. The lower valuation bound is 511;
a second exact kernel increases it to 516. The nonzero modular determinant
has precisely degree 1783 and valuation 516. Consequently

    H1=R013/x^516

is an integer polynomial of degree 1267, with its degree preserved modulo
32003 and with nonzero constant term modulo that prime. Set the remaining
Hi to the *raw* Ri, without removing their x powers. No preservation of their
characteristic-zero degrees is asserted or needed.

For completeness, the determinant-kernel argument is as follows. If a
Sylvester entry Sij(x) has degree <=ui+vj, then
Aij(t)=t^(ui+vj)Sij(1/t) is a polynomial, and
det S(x)=x^D det A(1/x), D=sum ui+sum vj. Invertible operations over Q[[t]]
diagonalize A to powers t^alpha_i times units. Multiplication by A modulo
t^(m+1) has kernel dimension sum min(alpha_i,m+1), at most ord_t det A.
Therefore k independent kernel vectors for its block Toeplitz coefficient
matrix imply deg det S<=D-k. The same construction at x=0, using lower
valuation weights, gives the corresponding increase in determinant valuation.

The high kernel has 65 independent columns at order 14. Its initial order-12
kernel has 63 columns; the two exact transitions increase this to 64 and 65.
Each transition has an identity submatrix, is injective, and satisfies the
next coefficient constraint exactly. The low kernel has 5 columns at order 2.
The independent audit reconstructs all coefficient matrices, verifies every
initial kernel product and each transition product, and verifies independence
through the recorded identity rows. Published kernel data are
`runs/resume_d2_high_initial.json` and its `.json.gz` chunks,
`runs/resume_d2_degree_kernel.json` and
`runs/resume_d2_valuation_kernel.json`; their transition paths are explicit.

The four modular resultants are verified on complete deterministic evaluation
grids of sizes 1849,1993,1885,3601, respectively. These sizes use the *raw*
assignment bounds 1848,1992,1884,3600, even for projections whose Q degree is
not preserved. Each value is an independently assembled finite-field Sylvester
determinant. Hence equality on these grids certifies the full modular
polynomial identities without any observed-degree assumption.

## The common gcd is exactly a known boundary polynomial

The explicit modular Bezout combination in `runs/resume_d2_audit.json` gives
the monic gcd

    gcd_F32003(H1,H2,H3,H4) = monic((3x-8)^2*B(x)),
    B(x)=22257x^3-60112x^2+64864x+17664.

The lemma bounds the Q gcd degree by 5. The following exact facts identify
a degree-5 divisor of that gcd, so there can be no other Q factor.

First, every Gi(x,0) is divisible by B. Its reduction modulo 32003 is
irreducible of degree 3, with unchanged leading coefficient, so B is
irreducible and squarefree over Q. Each root of B thus gives a common y=0
root of every resultant pair, implying B divides all Ri.

At c=8/3, the y-valuations of
G012(c,y),G013(c,y),G014(c,y),G023(c,y),Gpair(c,y)
are respectively 2,2,2,1,3. For i=013,014,pair the specialized Sylvester
matrix has nullity at least 2, and multilinearity shows (x-c)^2 divides Ri.
For i=023, the formal implicit function theorem gives a root y(t)=O(t) of
G023(c+t,y), since its y=0 root is simple. Exact divisibility checks give

    G012(x,0) divisible by (3x-8)^2,
    coefficient_y(G012) divisible by 3x-8.

Thus G012(c+t,y(t))=O(t^2). Factoring the monic linear term y-y(t) from
G023 and using multiplicativity of the Sylvester resultant proves the same
squared factor for R023. Neither c nor a root of B is zero; the factors
remain divisors of H1 after dividing by x^516.

It follows that the Q gcd of the four Hi is proportional to (3x-8)^2*B.
Every possible source solution therefore has either x=8/3 or B(x)=0.

## Both boundary alternatives force the forbidden y=0

The independent audit checks `cert_exception2_boundary_certificate.json.gz`.
At x=8/3, divide G012(c,y),G013(c,y) by their exact y^2 factors and clear
nonzero rational content. Their two remaining integer polynomials retain
their degrees modulo 32003 and have a stored modular Bezout identity equal
to 1. They are therefore coprime over Q. Their only common root before
division was y=0.

At B(x)=0, work in E=Q[x]/(B). Reduce G012,G013 modulo B and remove their
exact y factors of powers 1 and 2. The resulting E[y] polynomials have
degrees 35 and 36. Reduction modulo 32003 maps their coefficient ring to
F_32003[x]/(B), a field since B remains irreducible. All rational
denominators in the remainders are units there, and both y degrees survive.
The stored Bezout identity is 1 over this finite field. Hence the fixed-size
Sylvester determinant has nonzero reduction and is nonzero over E. The two
polynomials are coprime over E and its algebraic closure. Their only common
root before removal was again y=0.

Both alternatives contradict the source guard y!=0. This proves emptiness
on x*y*(y-1)!=0. Combining with the independently proved y=1 slice proves
the entire source ideal is (1) over Q by the weak Nullstellensatz. QED.

## Reproduction

From the repository root, without regenerating any giant rational resultant:

    PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=90 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/resume_d2_audit.py
    PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=10 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/audit_exception2_y1.py

The original unfinished certificate plan in `cert_exception2_proof.md` is
superseded by the single-preserved-projection argument here and its completed
independent exact checks.
