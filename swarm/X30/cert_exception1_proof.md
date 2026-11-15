# All-eta exclusion on the lower divisor w=2y-1

## Statement

**Exact characteristic-zero certificate constructed and independently verified.**
The eight-polynomial ideal in `runs/scope_exception1_system.ms` is the unit ideal
over Q. Its sole saturation is `sat*x*y-1`; no other parameter divisor is removed.
In particular the retained first- and second-epsilon-order equations have no
point on this divisor over any extension of Q with x*y!=0.

Together with the previously audited reversible reconstruction in
`scope_lower_exceptions.md`, this excludes the entire lower exceptional branch
w=2y-1 for every nonzero eta and nu in the normalized formal near-axis setting.
Here x=nu^2, y=eta^4, z=nu*w/eta^2. For real data, x,y>0. The underlying hypotheses
remain: unit circular base, stellarator symmetry, pure n=2 first axis mode with
nonzero curvature amplitude normalized to1, and the phi-independent particular
beta branch through radial degree3 (forced if m*nu is not an integer for
m=1,2,3). Second-order axis corrections and allowed higher scalar profiles are
retained. This statement concerns finite formal equations, not convergent fields.

The certificate follows the determinant-degree method proved in `certificate.md`.
It uses exact rational matrices and exact modular polynomial identities with
proved degree preservation. Modular emptiness alone is not used as a Q proof.

## 1. Four necessary bivariate polynomials, with no new guard

Write the source system, omitting saturation, as

    F(q,x,y)=0,
    A_i(q,x,y)*K2+B_i(q,x,y)*T+C_i(q,x,y)=0, i=0,...,5.

For triples ijk=012,013,014,023, take the determinant Mijk of the corresponding
three rows (A_i,B_i,C_i). Consistency of the two geometric unknowns implies
Mijk=0, including every coefficient-rank-drop case. Define

    Gijk(x,y)=primitive_xy(Res_q(F,primitive_xy(Mijk))),

where primitive_xy removes only common powers of x,y and nonzero rational
content. These factors are invertible on the declared xy guard. The complete
polynomials and removed factors are saved in
`runs/cert_exception1_minor_{012,013,014,023}.json.gz`.

The q-leading coefficient of F is384*x^2*y^6*(5y-2). **It is not inverted.** Raw
resultants are used, with no q pseudo-division introducing this divisor. Thus
y=2/5 and all other nonzero y remain included. A common finite q-root always
forces the Sylvester resultant to vanish, even when specialized degrees drop.
The four (x,y)-degrees are (26,35),(30,40),(32,44),(31,43).

Every source solution therefore gives nonzero x,y satisfying

    G012=G013=G014=G023=0.                               (1)

## 2. Univariate projection and certified degrees

Define exact integer polynomials by their Sylvester determinants:

    R1(x)=Res_y(G012,G013),
    R2(x)=Res_y(G012,G014),
    R3(x)=Res_y(G012,G023).

Their large coefficients need not be expanded over Q. The compact certificates
prove the following data:

| Polynomial | Sylvester dimension | Matching degree bound | Exact kernel correction | Exact degree |
|---|---:|---:|---:|---:|
| R1 |75|2065|4|2061|
| R2 |79|2234|4|2230|
| R3 |78|2178|4|2174|

Each degree is unchanged modulo32003. The corresponding files are
`runs/cert_exception1_mod_resultant_012_{013,014,023}_p32003.json` and
`runs/cert_exception1_degree_toeplitz_012_{013,014,023}.json.gz`.

For completeness, the degree argument is as follows. Integer row and column
weights u_i,v_j satisfy deg S_ij<=u_i+v_j for every nonzero Sylvester entry. Their
sum is the displayed matching bound D. Then

    A_ij(t)=t^(u_i+v_j)*S_ij(1/t)

is polynomial, and det S(x)=x^D det A(1/x). The exact rational lower block-Toeplitz
matrix formed from A0,A1,A2 has four explicitly saved independent nullvectors.
Over Q[[t]], diagonal reduction gives Smith exponents alpha_i, so

    dim ker T_2 = sum_i min(alpha_i,3) <= ord_t det A.

Hence the characteristic-zero degree is at most D-4. The computed modular
resultant has degree exactly D-4, proving equality and a nonzero leading
coefficient modulo32003. Each kernel certificate is verified by matrix-vector
multiplication and an identity submatrix in its free coordinates; no numerical
rank inference enters.

## 3. The exact x^597 factor of R1

For R1, integer dual weights applied to **negative entry valuations** give a
baseline determinant valuation522. With these weights,

    A_ij(t)=t^(u_i+v_j)*S_ij(t),
    sum u_i+sum v_j=-522,
    det A(t)=t^(-522)*R1(t).

All entries of A are polynomial because each entry valuation plus its row and
column weights is nonnegative. The order15 lower block-Toeplitz matrix built
from A0,...,A15 has size1200 and has75 explicit independent rational nullvectors.
The certificate is `runs/cert_exception1_valuation_toeplitz_012_013.json.gz`,
with its referenced bounded gzip row chunks. Thus the same Smith-exponent
argument gives

    ord_x R1 >= 522+75=597.

The modular resultant has valuation exactly597, so equality holds over Q and
modulo32003. Consequently

    H1=R1/x^597, H2=R2, H3=R3

are integer polynomials with degrees1464,2230,2174 preserved modulo32003, and
H1 modulo32003 has nonzero constant term.

The large kernel was generated by exact incremental extension, not a numerical
rank calculation. Given a kernel basis V through order m, extension to order
m+1 solves only the75-row constraint

    [sum_(j=0)^m A_(m+1-j)*V_j, A0] * (c,z) = 0.

The old coefficient vector is V*c and the new coefficient is z. Exact RREF of
this small matrix supplies the next basis. Its product is checked to be zero;
free-coordinate identity rows propagate independence. The nullspace dimensions
at orders8,...,15 are59,63,66,69,71,73,74,75. The stored final kernel itself can
be checked independently without trusting this generating recurrence.

## 4. The only possible projected Q root is x=8/3

Exact finite-field computation gives

    gcd(H1_bar,H2_bar,H3_bar)=x+10665
                            =x-8/3 in F_32003[x].       (2)

The script stores each modular resultant with all modular x-powers removed.
Restoring those powers for R2,R3 does not change (2), since H1_bar has nonzero
constant term. Only the rigorously proved x^597 factor of R1 is divided out in
the characteristic-zero argument.

The modular gcd degree1 alone would not identify a characteristic-zero root.
The extra exact fact needed here is explicitly verified:

    G012(8/3,0)=G013(8/3,0)=G014(8/3,0)=G023(8/3,0)=0.

Thus every Ri(8/3)=0 by the common finite y-root0, and H1(8/3)=0 since8/3!=0.
Hence3x-8 divides all three Hi over Q.

Let H be their primitive integer gcd. The degree preservation proved above
implies that H retains its degree modulo32003: its leading coefficient divides
the nonvanishing leading coefficient of each Hi. Its reduction divides (2), so
deg H<=1. Since3x-8 already divides H, H is precisely a nonzero scalar multiple
of3x-8. Every common zero of the three characteristic-zero Hi therefore has
x=8/3. This step uses both the known exact common factor and the certified
modular degree bound; it does not lift a modular root by guessing its rational
representative.

## 5. The projected root has no allowed y

At x=8/3, exact substitution shows that y divides both G012 and G013. Clear
rational scalar denominators and divide this known y factor. The resulting two
primitive integer polynomials in y have degrees34 and39, both preserved modulo
32003. The explicit finite-field Bezout identity in
`runs/cert_exception1_boundary.json` gives gcd1 for these quotients. Gauss's
lemma and degree preservation therefore give gcd1 over Q as well. Equivalently,

    gcd_Q[y](G012(8/3,y), G013(8/3,y))=y.

The only common finite y-root is0, excluded by the original guard xy!=0. Thus
(1) has no point on the guard, proving emptiness of the original exported ideal.
The weak Nullstellensatz yields the unit ideal over Q. QED.

## Reproduction

All Python must run through the X30 wrapper. The successful producers are
`cert_exception1_prepare.py`, `cert_exception1_mod.py`,
`cert_exception1_toeplitz.py`, `cert_exception1_kernel_extend.py`, and
`cert_exception1_boundary.py`. The first four resultants and three modular
projection polynomials take about2s total. The high-degree kernels take a fraction
of a second. The lower kernel is generated first at order8 (~3s), then extended
to order15 (~84s), with resumable per-order cache checkpoints. A static full
order16 RREF and an initial uncheckpointed60s continuation timed out; neither is
part of the certificate. The cached `.pkl` chunks are regenerable and are not
needed once the final tracked kernel chunks exist.

`audit_exception1_certificate.py` independently verified the complete certificate
in9.8s, including the full1200-by75 low-kernel product, all exact first resultants,
the6,468 modular determinant evaluations, and both boundary arguments. See
`audit_exception1_certificate.md` and `runs/audit_exception1_certificate.json`.
No other moving divisor,
the generic all-eta chart, mixed first modes, asymmetric bases, or resonant beta
freedoms is excluded by this theorem alone.
