# Exact high-degree families and local rigidity from a rank certificate

Evidence: **LEMMA, written real-analytic argument**. This note audits the
parent agent's construction independently. A numerical or modular rank is
not an assumption hidden in the proof: the required rank is displayed
explicitly below. Its verification at particular rational seeds is the
separate task of `ranks.py` and the parent's certificate files.

## 1. Notation and established inputs

Let `Z_L` be the stage-L vacuum witness variety, with harmonic chi of
degree at most L, its constant omitted, and u of degree at most L-1.
The equations are div u and [u,grad chi] through degree L-2 and
u.grad chi-1 through degree L-1. Let `E_L` denote all these equations.
The ambient number of unknowns is denoted N_L.

A level-j coefficient consists of `(chi_j,u_(j-1))`. Every bilinear
equation monomial at level k pairs levels i,j with i+j=k+1.

Let `Sym_L` be the literal Killing locus: the retained u-jet is affine
with skew linear part. On U, and in fact whenever u(0) is nonzero,
`symmetric_geometry.md` proves that Sym_L is a smooth analytic manifold
of dimension 2L+6. Projection Sym_L -> Sym_(L-2) is a local submersion
with four-dimensional fibers. In the quotient elliptic Cauchy-data
description, this projection simply forgets the two new scalar harmonic
data at each of the last two degrees. In particular it has local
analytic sections.

Write Sigma_j for the homogeneous level-j extension symbol, and
K_j=ker Sigma_j. The real symbol theorem of X12 gives

    dim K_j = j+5.

For L>=6, at symmetric second-order data on U, M18 Lemma 2 gives the
transfer rank

    rank(T_L : K_(L-1) -> genuine level-L conditions) = L-3.

Thus its kernel H_(L-1) has dimension

    (L+4)-(L-3)=7.                                      (1)

These ranks are constant while the symmetric data vary in U. All kernel
spaces and all choices of right inverses below consequently form local
analytic vector bundles. The symbol and transfer statements can also
be proved in the real normal form B0=e_z, u0=(a,0,1); G0!=0 implies
a!=0 and H13!=0, exactly the hypotheses of M18's formula.

## 2. An exact family at every symmetric point of U

**Lemma 1.** Fix L>=6 and s in Sym_L cap U. There is a local embedded
analytic manifold M_L in Z_L through s, of dimension

    dim M_L = 3L+14,                                    (2)

whose projection to levels at most L-2 is precisely a neighborhood in
Sym_(L-2). Its fibers over that projection have dimension L+12.

**Proof.** Choose a local analytic symmetric extension section

    sigma : Sym_(L-2) -> Sym_L

through s. For b near the lower projection of s choose h in H_(L-1)(b),
insert h only in level L-1 of sigma(b), and initially leave level L
unchanged. Since h is in K_(L-1), every equation through level L-1
remains zero.

At level L the new residual is linear in h: the only possible products
containing it pair level L-1 with level 2. Products of two modified
coefficients have level at least 2(L-1)-1=2L-3>L and do not occur.
By definition of H_(L-1), all genuine compatibility conditions of this
residual vanish. The divergence syzygies vanish because the lower
equations hold. The complete compatibility theorem of X12 therefore
places this residual in im Sigma_L.

Choose an analytic right inverse on im Sigma_L and use it to find a
level-L correction q(b,h), linear in h, which cancels the residual.
Every further k in K_L(b) preserves all equations. Consequently

    P(b,h,k) = sigma(b) + h + q(b,h) + k                (3)

is an exact stage-L solution, not just a tangent vector or an asymptotic
solution. Adding q and k creates no lower equations and no high-high
terms within stage L. The dimension of the parameter domain is

    (2(L-2)+6) + 7 + (L+5) = 3L+14.

The parametrization is locally embedded by its triangular structure:
the projection through level L-2 recovers b; level L-1 then recovers h;
and level L recovers k. The same argument makes its derivative injective.
This proves all assertions. QED.

**Corollary 1.1 (rank bound on the symmetric locus).** At every such s,

    rank D E_L(s) <= N_L-(3L+14).                       (4)

This follows because the tangent space of M_L is contained in the
kernel. It is a characteristic-zero upper bound. Thus a nonzero minor
of size N_L-(3L+14), proved for a rational seed by reduction modulo even
one good prime, proves equality over Q at that seed. No inference of a
rational upper bound from modular vanishing is needed.

## 3. The rank criterion implies nonlinear local rigidity

**Theorem 2.** In addition to Lemma 1, assume

    rank D E_L(s) = N_L-(3L+14).                        (R_L)

Then a neighborhood of s in Z_L is exactly the family M_L in (3).
In particular every nearby stage-L solution has its projection through
level L-2 in Sym_(L-2), and has S_u(0)=0. There is no nonlinear branch
with nonsymmetric lower data leaving this s.

**Proof.** Put r=N_L-(3L+14). Select r components of E_L with independent
differentials at s. Their common zero set Y is, by the analytic
implicit-function theorem, a smooth manifold of dimension 3L+14 near s.
There are inclusions M_L subset Z_L subset Y. The embedded manifold
M_L and Y have equal dimensions, so M_L is relatively open in Y near s
(apply the inverse-function theorem in manifold charts). Shrinking the
ambient neighborhood makes Y=M_L there. The two inclusions then give
Z_L=M_L. Projection yields the asserted rigidity. QED.

The argument does not rely on an expected equation count, on smoothness
of Z_L asserted in advance, or on the absence of higher-order branches.
The exact family supplies the upper bound and exhausts the selected
equation zero set. This is the nonlinear step usually missing when a
linearized strain calculation alone is used.

**Corollary 2.1 (germ rigidity).** A genuine sufficiently regular
solution whose stage-L jet belongs to the neighborhood in Theorem 2
has Killing u on a neighborhood of its base point. It is enough that
chi is C^L and u is C^(L-1), so their stage-L jets vary continuously.

**Proof.** Identify jets at nearby spatial points using translated
Cartesian coordinates. The equations are autonomous. By continuity
these jets stay in the same ambient neighborhood for points sufficiently
close to the base point. Theorem 2 gives S_u(x)=0 at every such point.
The Euclidean Killing equation implies that u is affine with skew
linear part there. QED.

The formal version also follows. Locally the selected equations give
analytic graph coordinates for Z_L, and each strain coordinate vanishes
identically on that graph. In these coordinates it is an analytic
linear combination of the selected equations (integrate the derivative
in the transverse coordinate). Substitute the formal spatial translate
of any formal solution with the indicated constant jet. The selected
equations vanish formally, hence the full formal strain vanishes. Thus
the conclusion is not restricted to convergent formal solutions.

## 4. Literal finite-jet symmetry is a stronger, false conclusion

**Lemma 3.** Every s in Sym_L cap U, L>=6, lies on exact affine
stage-L solution curves whose projection to stage L-1 is not in
Sym_(L-1), although their projection through L-2 is unchanged.

**Proof.** In the normal form B0=e_z choose a nonzero real homogeneous
harmonic polynomial psi(x,y) of degree L-1, and set

    h_chi=0,
    h_u=(psi_y,-psi_x,0),

at level L-1. Then div h_u=0, B0.grad h_u=0, and B0.h_u=0, so h is in
K_(L-1). M18's stream transfer is

    T_L(h)=2(H13 d_y-H23 d_x) Delta psi=0.

Thus h is in H_(L-1). The correction q(s,h) from (3) makes

    t -> s+t(h+q(s,h))                                 (5)

an exact affine curve in Z_L for every sufficiently small real t.
The homogeneous component h_u has degree L-2>=4 and is nonzero.
It cannot be a Killing field: every Euclidean Killing polynomial has
degree at most one. Therefore the retained u-jet at stage L-1 is
non-Killing for t!=0. Lower data, including G0,W0 and base-point strain,
are unchanged. QED.

At rational seeds the curve can be chosen over Q. One may construct
the planar homogeneous harmonic polynomial in a rational coordinate
plane perpendicular to the rational B0, using its induced rational
positive definite metric. The relevant two-dimensional harmonic space
is the kernel of a rational matrix. The level-L correction then solves
a consistent rational linear system and has a rational solution.

More generally H_(L-1) has dimension seven. Its subspace with h_u=0
is the two-dimensional space of homogeneous harmonic polynomials
annihilated by u0.grad. Those are exactly the leading symmetric
extensions with fixed lower data. Hence the finite-jet transverse tail
space is five-dimensional. These are genuine non-Killing finite jets,
but not germs and not jets with nonzero strain at the base point.

Consequently the literal statement “a neighborhood of Sym_9 in Z_9
contains no non-Killing 9-jet extending to stage 10” is false at every
symmetric point on U, for the truncation conventions in this lane.
This does not produce a nonsymmetric vacuum germ on U.

## 5. The stage-10 derivative and the next stage

Suppose (R_9) and (R_10) hold at compatible symmetric jets. Then

    dim T Z_9 = 41,
    dim T Z_10 = 44,
    dim ker Sigma_10 = 15.

The tangent vectors in T Z_9 annihilated by the differential of the 28
level-10 compatibility coefficients are exactly those extending to
linearized level 10. This follows either by differentiating the complete
compatibility statement on the smooth local Z_9, or directly from the
symbol cokernel and the differentiated syzygies. Their dimension is

    dim pi_9(T Z_10)=44-15=29.

Therefore the derivative has rank 41-29=12. Since dim Sym_9=24,
the normal quotient T Z_9/T Sym_9 has dimension 17 and the derivative
on that quotient has a five-dimensional kernel. It consists exactly
of the preceding tail directions, as the exact local description (3)
at L=10 shows. This is an exact geometric interpretation of the
rank-12 case in M16's numerical calibration.

If also (R_11) holds, the corresponding stage-11 derivative on T Z_10
has rank

    44-((3*11+14)-(11+5)) = 44-31 = 13.

Every stage-11 solution sufficiently close to the symmetric jet has
its stage-9 projection in Sym_9. Hence the nonsymmetric stage-9 tails
which survive to stage 10 are eliminated at stage 11 near that seed;
the free nonsymmetric tails move up by one level.

This last exclusion does not require a bound on newly added level-11
coefficients. Indeed suppose X_10 is close to s_10 and has any level-11
extension at all. Sigma_11 has constant rank nearby. Starting with the
known symmetric level-11 coefficients, its residual at X_10 is small.
If the extension is solvable that residual belongs to im Sigma_11;
a continuous bounded local right inverse produces a small correction.
There is consequently also an extension close to s_11. The local
Theorem 2 at level 11 applies and forces pi_9 X_10 in Sym_9. Arbitrarily
large choices of the free level-11 symbol kernel cannot evade this.

## 6. Scope and remaining exceptional data

The universal assertions are the exact family, its dimension and rank
bound, and the existence of finite tail curves. The local rigidity
conclusion additionally requires (R_L). At L=9 its failure is the
explicit determinantal set on Sym_9 where all 553-by-553 minors of the
594-column full witness Jacobian vanish. Showing a nonzero minor at
one rational seed proves this is a proper closed algebraic condition
on its symmetric parameter chart. It does not prove that the set is
empty on U. Other branches may meet that exceptional set.

No conclusion about compact nested tori, global symmetry, or existence
far from the symmetric locus is asserted here.
