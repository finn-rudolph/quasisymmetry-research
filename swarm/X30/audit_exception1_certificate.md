# Independent audit of the all-eta lower divisor D1=0

Status: **PASS, exact arithmetic.** The complete independent replay passed in
9.829 seconds, exit0. `runs/audit_exception1_certificate.json` records
`verified: true`; the log ends in `EXACT_EXCEPTION1_CERTIFICATE_PASS`.
The full1200-by75 rational kernel product and free-coordinate identity passed,
certifying the x^597 factor, as did every source, first-resultant, high-degree,
modular-grid, gcd and boundary check. An earlier9.145-second partial replay
deliberately skipped the low kernel and saved `verified: false`; it is superseded
by this full successful verification.

The proof to audit is `cert_exception1_proof.md`. It claims the eight-polynomial
source ideal in `runs/scope_exception1_system.ms` is the unit ideal over Q, with
the sole guard `x*y != 0`. The source belongs to the normalized divisor
`w=2*y-1`, with a nonzero first curvature amplitude. This algebraic claim uses
the previously proved source reduction in `scope_lower_exceptions.md` for its
formal near-axis interpretation. The present verifier begins with the literal
exported source equations, not a cached matrix or a modular Groebner basis.

## What the checker verifies independently

`audit_exception1_certificate.py` imports no producer module. It parses the
source and its exact saturation, extracts F and the six rows linear in the two
geometry variables, and independently computes minors for rows012,013,014,023.
Every removed monomial and scalar is restored and checked. In particular it
checks `lc_q(F)=384*x^2*y^6*(5*y-2)` and never divides by `5*y-2`.

For each normalized minor it builds its Sylvester matrix with F in q and
computes the determinant by fraction-free Bareiss elimination over Q[x,y].
It checks the complete saved resultant after restoring its x,y monomials and
nonzero scalar, allowing only an explicitly verified sign. No characteristic
specialization or numerical sample is used for these first resultants.

The checker then rebuilds all three exact Sylvester polynomial matrices in y.
It verifies every high-degree and negative-valuation dual inequality and the
attaining assignment. For each high-degree certificate it reconstructs the
truncated Toeplitz matrix, loads the saved rational kernel, checks its free-row
identity submatrix, and multiplies it by the matrix exactly. It performs the
same checks for the order15 lower certificate of dimension1200 with75 kernel
columns, reading the bounded chunks referenced by its metadata.

The proved upper degree bounds are2061,2230,2174; the first resultant's proved
valuation lower bound is `522+75=597`. The checker verifies each full modular
resultant by fixed-size scalar Sylvester determinants at2062,2231,2175 distinct
points of F_32003. This exceeds each proved degree bound, so it verifies a
polynomial identity exhaustively, including specializations where an input
leading y coefficient vanishes. It separately checks preservation of input
y degrees. It also checks that each modular resultant attains its upper bound
and that the first valuation is exactly597.

Only the first resultant's certified x^597 factor is removed. All x factors
of the other two are restored. The checker computes and saves explicit modular
Bezout multipliers giving the monic gcd `x-8/3`. It verifies all four exact
identities `G(8/3,0)=0`, then both boundary quotient polynomials, their preserved
degrees34,39 and the stored modular Bezout identity equal to1.

## Why the finite certificate proves the stated Q result

Every source solution forces the four augmented minors, and hence the four
first resultants G, to vanish. This is necessary even on coefficient-rank-drop
sets and at specializations where q degree drops. Only units on xy!=0 were
removed. Consequently the three second resultants R1,R2,R3 vanish at x.

The high-degree dual weights produce polynomial matrices
`A_ij(t)=t^(u_i+v_j)*S_ij(1/t)`. If D is the sum of weights, then
`det S(x)=x^D*det A(1/x)`. For a polynomial matrix A and its multiplication
matrix T_m on `(Q[t]/t^(m+1))^N`, Smith reduction over Q[[t]] gives

    dim ker T_m = sum_i min(alpha_i,m+1) <= ord_t(det A).

Thus the checked independent nullvectors certify the indicated degree
cancellations. If det A vanishes identically, the degree upper bound is
automatic, so this argument does not assume the later modular nonvanishing.

The negative-valuation dual weights for R1 give the polynomial matrix
`A_ij(t)=t^(u_i+v_j)*S_ij(t)` with weight sum-522. Its order15 Toeplitz kernel
has at least75 independent columns, proving `ord_x R1>=597`. These are exact
kernel products and identity submatrices, not computed floating-point ranks.

The modular polynomials attain all these bounds. Therefore H1=R1/x^597,
H2=R2,H3=R3 are integer polynomials whose degrees survive modulo32003. A
primitive common factor over Q must retain its degree modulo32003, by Gauss's
lemma and the surviving leading coefficients of the H's. The verified modular
gcd has degree1, so their rational gcd has degree at most1. The exact identities
G(8/3,0)=0 prove independently that3x-8 divides all three H's; hence their
rational gcd is proportional to3x-8. This identifies the sole possible exact
projected root without guessing a lift of a modular root.

At x=8/3, the exact boundary identities give two specialized G's equal to y
times nonzero rational scalars times integer polynomials of degrees34 and39.
Their degrees survive modulo32003, where their Bezout combination is1. Gauss's
lemma therefore proves those quotients coprime over Q. The only common y root
of these two G's is0, which the original guard excludes. This proves emptiness
over the algebraic closure and hence the rational unit ideal. All recorded
exact checks passed, so the claim is certified over Q. QED.

## Reproduction and limits

    SW_TIMEOUT=60 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/audit_exception1_certificate.py > swarm/X30/runs/audit_exception1_certificate.txt 2>&1

The arithmetic statement is restricted to the source divisor w=2y-1. Its
physical use retains the circular base, stellarator symmetry, pure mode2,
nonzero eta and nu, and particular beta-branch hypotheses. It does not settle
the generic all-eta chart, the other lower divisor, resonant homogeneous beta
freedoms, or existence of an exact spatial field.
