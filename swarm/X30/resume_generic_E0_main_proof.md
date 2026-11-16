# Exact exclusion of the full E=0 pressure-degree-drop chart

**LEMMA, proved over Q by a complete independently replayed certificate.**
The E=0,L!=0 subchart described below has no complex solution. Together
with `resume_generic_E0_l0_proof.md`, this excludes the entire E=0
subchart of the audited generic-h system, with exactly its original
nonzero guard. The complete audit `resume_generic_E0_main_audit.py`
passed in2.89s; its certificate records `verified=true` in
`runs/resume_generic_E0_main_audit.json.gz`.

## 1. Statement, hypotheses and all divisors

Use the finite formal P5 near-axis hypotheses of `scope_chart_cover.md`:
a unit circular base, B0=g=1, sigma0=0, stellarator symmetry, a nonzero
pure mode2 first curvature amplitude normalized to1, real eta*nu!=0,
and the phi-independent particular beta branch through radial degree3.
Pressure and all allowed second-order axis/profile corrections remain
free before the equations are imposed. The branch is forced when
m*nu is not an integer for m=1,2,3; extra resonant homogeneous beta
branches are outside this statement. Put

    x=nu^2, y=eta^4, w=eta^2*tau1/nu,
    D1=2y-1-w, D2=2y-2-w, D3=y-1-w,
    Z=x(y-1)(3y-2w)-y, E=y-1-3w.

The generic-h chart has original guard x*y*D1*D2*D3*Z!=0. On E=0,
w=(y-1)/3 and its guard is equivalent to

    g0=x*y*(y-1)*(5y-2)*Zhat !=0,
    Zhat=x(y-1)(7y+2)-3y.

Define

    L=8255*x^2*y^4+5050*x^2*y^3-33090*x^2*y^2
      +23302*x^2*y-3517*x^2+41040*x*y^3-53136*x*y^2
      +5832*x*y-216*x-2916*y^2+972*y.

The present certificate proves emptiness on E=0,g0*L!=0. Its source is
the exact specialized system `runs/resume_generic_E0simple.ms`: a
pressure equation F and five affine-in-h equations e_i=u_i*h+v_i.
Their coefficients give

    lc_p(F)=-36*y^4*(y-1)*(5y-2)*L.

Thus F has pressure degree2 on this chart. The complementary L=0
chart on the same original g0!=0 guard was separately excluded by
the complete rational proof `resume_generic_E0_l0_proof.md`. No
division by L is used to claim coverage of its zero set.

## 2. Exact necessary matrix minors without a geometric pivot

For each e_i and p*e_i, pseudo-divide by F. The identity has the form

    a^k*p^j*e_i=Q*F+c*G*r,    a=lc_p(F), j=0,1,

where c is a nonzero rational, G is a product of declared factors
x,y,y-1,5y-2,Zhat,L, and r has pressure degree at most1 and remains
affine in h. Extract its four coefficients in(hp,h,p,1). This gives
the10-by4 matrix A in `runs/resume_generic_E0module.json.gz`, with
row order e_0,p*e_0,e_1,p*e_1,...,e_4,p*e_4 after reduction.

Every source solution on g0*L!=0 satisfies

    A*(hp,h,p,1)^T=0.

The kernel vector is nonzero, so every4-by4 minor vanishes. No h
coefficient or geometric row is inverted. All removed factors are
already units on this precise chart.

Let P_0,...,P_4 be the primitive integer minors with row sets

    (0,1,2,3), (0,1,2,4), (0,1,2,6),
    (0,1,2,8), (0,2,4,6),

after removal only of declared unit factors. Also use N_0,N_1,N_2
from row sets(2,3,4,5),(2,3,6,7),(4,5,6,7). Their exact coefficients
and removed factors are in `runs/resume_generic_E0_more_minors.json.gz`.
These three minors omit both rows0 and1. Using them retains the cases
where those rows vanish and was essential to remove an extraneous
degree100 projection factor present in the first minor selection.

The independent source audit specializes the original generic-h
equations by Horner evaluation in w, checks the original guard
identity, and verifies all ten pressure-reduction identities over Q.
Every one of the eight determinants is independently reconstructed as
the sum of its24 signed permutation products, including exact
restoration of removed factors. Bareiss divisions in the producer
are polynomial identities, not pointwise exclusions of zero pivots.

## 3. Two necessary scalar projections and a preserved degree

Define the formal Sylvester determinants

    R(y)=Res_x(P_1,P_3),
    T(y)=Res_x(P_1,N_0).

The declared x-degrees are23,24 for R and23,29 for T. Both are
necessary at a common finite x root, even if a leading x coefficient
vanishes at that y. The Sylvester sizes remain47 and52 respectively.

R has an exact support degree bound1506. In detail, each nonzero
Sylvester entry has a maximum y exponent d_ij. Stored integral row
and column potentials u_i,v_j satisfy d_ij<=u_i+v_j and
sum(u_i)+sum(v_j)=1506. Expansion by permutations bounds every term
by1506. The audit checks these inequalities and a matching attaining
the bound. R's independently verified reduction modulo32003 has
degree1506. Therefore R has degree1506 over Q and its degree survives
this reduction. No upper-degree cancellation certificate is needed.

## 4. Exact local valuations from finite rational kernels

The characteristic-zero divisibilities needed are

    y^238*(y-1)^69*(3y-1)^3 divides R.

Here is the finite proof of each valuation. Translate y=c+t for
c=0,1,1/3. Reconstruct both source polynomials by Horner evaluation
and clear only nonzero rational constants. For the corresponding
Sylvester matrix S(t), integral potentials u_i,v_j satisfy
v_t(S_ij)>=-u_i-v_j. The matrix

    A_ij(t)=t^(u_i+v_j)*S_ij(t)

therefore has polynomial entries, and

    v_t(det S)=-sum(u_i)-sum(v_j)+v_t(det A).

The exact support bounds and additional verified kernel dimensions are:

| c | Support valuation | Extra kernel dimension | Truncation order | Total |
|---|---:|---:|---:|---:|
|0|225|13|3|238|
|1|60|9|2|69|
|1/3|3|0|none|3|

For c=0,1, write A(t)=A_0+A_1*t+.... The saved transition matrices
construct respectively13 and9 independent vectors in the kernel of
the lower triangular coefficient map for multiplication by A modulo
t^4 and t^3. Each transition satisfies its exact rational coefficient
equations. Its declared free rows form an identity matrix, so the
new vectors remain independent. The audit checks every transition
equation, every identity submatrix and the final free coordinates.
It does not merely trust a computed rank or a solver status.

For completeness, over the discrete valuation ring Q[[t]], a regular
square matrix has Smith form with diagonal units times t^s_i. Its
kernel modulo t^(d+1), viewed as a Q-linear coefficient map, has
dimension sum_i min(s_i,d+1), bounded above by sum_i s_i, which is
the determinant valuation. Thus k explicitly independent truncated
kernel vectors imply v_t(det A)>=k. Regularity here follows already
from the nonzero modular determinant. This proves the displayed
valuation lower bounds. The modular valuations attain them, so no
unrecorded cancellation is being inferred.

The exact transition metadata are
`resume_generic_coord_E0r13_shift0_valuation_0_1_factor.json` and
`resume_generic_coord_E0r13_shift1_valuation_0_1_factor.json`, with
all referenced rational matrix chunks under `runs/`. The shift1d3
support bound requires no kernel computation.

R is an integer polynomial, since P_1,P_3 have integer coefficients.
The three linear factors are primitive and mutually coprime over Q.
Gauss's lemma therefore makes their displayed product an exact divisor
in Z[y], including the factor(3y-1)^3. Set

    H=R/[y^238*(y-1)^69*(3y-1)^3] in Z[y].

Its degree is1506-238-69-3=1196. The divisor's leading coefficient
is27, a unit modulo32003, so H's degree is also preserved.

## 5. Complete independent verification of modular resultants

The two saved multivariate resultant outputs are not trusted without
independent reconstruction. The audit evaluates each source polynomial
at successive distinct y values in F32003, forms the full scalar
Sylvester matrix with the declared x-degrees, and computes its
determinant. Leading-coefficient zeros are retained with zero matrix
entries; no trimmed-degree scalar resultant is substituted.

The elementary raw degree bounds are

    deg R <= 23*42+24*40 = 1926,
    deg T <= 23*48+29*40 = 2264.

Agreement at1927 and2265 distinct field points respectively proves
each complete polynomial identity, since both bounds are below32003.
These are full interpolation certificates, not numerical samples.
The scalar determinant implementation is distinct from the producer's
multivariate resultant routine. Coefficients are reduced individually
from arbitrary-precision rationals, bypassing the defective msolve
large-integer reader entirely.

`runs/resume_generic_coord_E0bezout.json.gz` stores the explicit field
polynomials and multipliers U,V. Independent multiplication verifies

    U*H + V*T = 1 in F32003[y].

This proves gcd_Q(H,T)=1. Indeed, a primitive nonconstant common
integer divisor would divide the degree-preserved H. Its own leading
coefficient would consequently be nonzero modulo32003, so it would
retain its positive degree and divide both reductions, contradicting
the displayed identity. No degree-preservation assumption for T is
needed. Hence H and T have no common complex root.

## 6. The only remaining boundary y=1/3 is impossible

A source solution requires R=T=0. The original guard already excludes
y=0 and y=1. If y!=1/3, the factor defining H is nonzero, forcing
H=T=0, which section5 excludes. Therefore a possible solution must
have y=1/3.

Specialize all eight exact minors at this rational value. Their
univariate gcd in Q[x] is exactly x. More explicitly, the certificate
`runs/resume_generic_E0_main_boundary.json.gz` records rational
polynomials a_i(x) satisfying

    sum_i a_i(x)*M_i(x,1/3) = g0(x,1/3)*(-L(x,1/3)),

where M_i are P_0,...,P_4,N_0,N_1,N_2. The sign is the stored
`extra_lc=-L`; it does not affect the guard. This identity is produced
from a rational extended gcd and independently checked using Python
Fraction specialization and convolution, without relying on the
producer's polynomial multiplication. Any common minor zero would
make the right side zero, contrary to the original g0*L!=0 guard.
Equivalently, their gcd x already contradicts x!=0.

This excludes y=1/3 and completes the proof on g0*L!=0. The separate
L=0 proof applies on all g0!=0 with no pressure-pivot omission. Their
union proves that the original generic-h chart has no complex zero
on E=0. QED.

## Replay and limitation

The complete replay is

    PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=60 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/resume_generic_E0_main_audit.py

It imports only independent source auditing, reconstructs all new
identities, and writes `runs/resume_generic_E0_main_audit.json.gz`.
Its passing log is `runs/resume_generic_E0_main_audit.txt`. All
coefficient files and finite kernel matrices are retained; no hidden
cache, msolve conclusion, or large rational resultant is needed.

The remaining generic problem lies on E!=0, with
x*y*D1*D2*D3*Z*E!=0. The theorem does not decide that system, add
resonant homogeneous beta modes, remove stellarator symmetry, or
construct a convergent spatial equilibrium. It concerns the stated
finite formal near-axis compatibility problem only.
