# Independent exact audit of the additional pivot chart

**PASS, exact characteristic-zero certificate.**
`audit_pivotchart_certificate.py` completed in1.879 seconds under the1GB memory
cap, exit0. Its JSON `runs/audit_pivotchart_certificate.json` records
`verified: true`, and its log ends in `EXACT_PIVOTCHART_CERTIFICATE_PASS`.

The statement is that the source ideal `runs/scope_pivotchart_system.ms`, for
`w=y-1`, is the unit ideal over Q on

    x*y*(y-1)*(y-3) != 0.

The necessary source reduction is proved in `scope_lower_exceptions.md` and
`scope_pivotchart_certificate.md`. This audit begins with the actual seven
nonsaturation equations and verifies their literal expanded source file and
saturation. It imports no producer module.

## Exact checks and their interpretation

The first source equation F is quadratic in p with leading coefficient
`L=-32*x*y^5*(y-1)`, which is a unit on this chart. The audit directly verifies
each of the six supplied pressure-reduction identities

    scale*source_row = quotient*F + removed_factor*reduced_row.

It independently checks that both scale and removed_factor are nonzero
constants times products of the declared x,y,y-1,y-3 factors. The reduced
rows are affine in the two geometry variables. The checker reconstructs
their coefficient matrix, computes the selected three-by-three determinants
by six signed products, and verifies all four corresponding exact reduction
identities. It next verifies all ten x,y eliminant identities, including
the quadratic/affine elimination formula

    L*b^2-F1*a*b+F0*a^2

and each affine-row cross product. These formulas introduce no inversion of
the affine pressure coefficients. Every factor removed from any identity is
independently proved to be a unit on the original chart.

Consequently each source solution makes the first four x,y eliminants
G0,G1,G2,G3 vanish. Define the integer Sylvester determinants

    R1(y)=Res_x(G0,G1), R2(y)=Res_x(G0,G2), R3(y)=Res_x(G0,G3).

Their necessary vanishing includes degree-drop specializations. The checker
rebuilds their exact polynomial Sylvester matrices and verifies all recorded
dual inequalities and attaining assignments, both for upper degrees and for
entry valuations after the exact shifts y=t, y=1+t, y=3+t.

The R1 upper degree898 and R3 upper degree974 need no kernel correction.
For R2 the matching upper degree1008 is sharpened by32 independent rational
nullvectors of its order1 Toeplitz matrix, of size82. For R1 at y=0 the
matching valuation lower bound143 is sharpened by73 independent rational
nullvectors of its order15 Toeplitz matrix, of size624. Both full products
`T*V=0` are checked exactly, together with the identity submatrix in the
saved free-coordinate rows. No floating-point or unverified rank is used.
The resulting proved statements are

    deg R1 <= 898, deg R2 <= 976, deg R3 <= 974,
    y^216*(y-1)^4 divides R1 in Z[y].

The second factor's multiplicity4 follows directly from the shifted
valuation dual inequalities; no extra kernel is needed there.

For completeness, if A(t) is a polynomial matrix and T_m represents its
multiplication on `(Q[t]/t^(m+1))^N`, Smith reduction over Q[[t]] gives

    dim ker T_m = sum min(alpha_i,m+1) <= ord_t(det A).

For upper-degree weights use `A_ij(t)=t^(u_i+v_j)*S_ij(1/t)`; for lower
valuation weights use `A_ij(t)=t^(u_i+v_j)*S_ij(t)`. The saved independent
kernel columns then give precisely the cancellations asserted above. If a
determinant is identically zero the upper/lower bounds are automatic, so
the argument does not presume the subsequent modular nonvanishing.

The audit verifies each complete modular resultant using fixed-size scalar
Sylvester determinants at899,977,975 distinct values of y in F_32003:2851
exact determinant evaluations total. Since each count exceeds the proved
degree bound, this is a full polynomial identity check, not a random test.
Fixed-size determinants also cover grid points where an x-leading
coefficient vanishes. Input x-degree preservation is checked separately.
The modular degrees attain898,976,974, proving those exact degrees over Q
and survival of their leading coefficients modulo32003. The first modular
resultant has precisely the certified guard valuations216,4,0 at y=0,1,3.

The audit removes only the first resultant's proved factor, defining

    H1=R1/[y^216*(y-1)^4], H2=R2, H3=R3.

It retains every factor of R2 and R3. Exact finite-field Euclidean arithmetic
constructs and checks a three-way Bezout identity

    U1*H1_bar+U2*H2_bar+U3*H3_bar=1.

Its explicit ascending coefficient arrays are saved in the audit JSON.

All three H's are integer univariate polynomials whose degrees survive
modulo32003. If they shared a positive-degree factor over Q, a primitive
integer representative would divide them by Gauss's lemma. Their surviving
leading coefficients force that factor's degree to survive as well, in
contradiction with the verified modular identity1. Thus the H's are coprime
over Q. At a source solution the original guard makes the removed R1 factor
nonzero, so all three H's would vanish. This is impossible. The source ideal
has no point over the algebraic closure and is therefore the unit ideal over
Q. QED.

The producer's compact certificate also divides some already-certified
guard factors from R2,R3. The independent audit's choice to retain those
factors gives the same contradiction directly and requires fewer divisibility
claims.

## Boundaries and scope

This audit by itself covers y!=0,1,3 and x!=0 on w=y-1. The y=1 boundary is
the D2,y=1,w=0 slice independently excluded in `audit_exception2_y1.md`.
The y=3 boundary is the actual high-profile rank drop, independently audited
in `audit_rankdrop.md`. Those statements must be cited separately when
covering the entire nonzero-y divisor.

The physical corollary retains the circular base, stellarator symmetry,
pure leading mode2, nonzero eta and nu, and the particular beta branch.
Formal coefficient inconsistency is not a general theorem about spatial
fields, other modes, or resonant homogeneous beta freedoms.

Reproduce with:

    SW_TIMEOUT=10 SW_MEM_GB=1 swarm/sw run X30 swarm/X30/audit_pivotchart_certificate.py > swarm/X30/runs/audit_pivotchart_certificate.txt 2>&1
