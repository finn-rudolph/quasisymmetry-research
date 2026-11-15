# X18: the symmetric MHS locus, with the pressure normalization retained

Evidence: **LEMMA, written local analytic proof.** These are statements about
local analytic germs and their finite jet images. No global torus or
nonsymmetric equilibrium is constructed.

Use M19's one-system, with p(0)=0:

    J=curl B=-u-D(p) B,  div B=0,
    u=(C(p) B+grad p cross B)/|B|^2,  B.grad p=0.

Here B cross u=grad p. Throughout this note dp(0) is nonzero. Write
F=|B|^2, G=B(F), and U={G(0)!=0, dF(0) wedge dG(0)!=0}. A stage-m jet
retains p through degree m, B through degree m-1, C through profile degree
m-1, and D through profile degree m-2. The constant of p is fixed to zero.
Take m>=4, so all the conditions defining U are present.

There are two DIFFERENT symmetric loci:

* Sym^mag_m is the image of jets of actual local analytic, Euclidean-
  symmetric one-system germs in this jet space.
* Sym^K_m is the sublocus represented by germs with the pressure-normalized
  u itself Killing.

We use images of symmetric germs, not the potentially larger set produced
by imposing selected truncated Killing equations. The distinction avoids
introducing artificial top-degree tails into the base family.

## 1. The normalization issue

**Lemma 1.** On U with dp!=0, any Euclidean-symmetric one-system germ has

    u=a(p) K

for a nonvanishing profile a and a nonzero Euclidean Killing field K.
Conversely the symmetric germs are exactly the constructions in Lemma 2
below. In general a is NOT constant: U does not force the pressure-
normalized witness to be Killing.

**Proof.** For one-system solutions, div u=0, [u,B]=0 and u(F)=0; hence
u(G)=0. Any Killing field K satisfying [K,B]=0 annihilates F and G.
At a point of U their common annihilator is one-dimensional, so K and u
are collinear provided K is nonzero. A nontrivial Killing field cannot
vanish at that point: if K(0)=0, its derivative is a nonzero infinitesimal
rotation, and invariance forces both grad F(0) and grad G(0) to lie on its
axis. That contradicts dF wedge dG!=0. Thus u=f K locally, f!=0.
The commutator gives B(f)=0 and div u=0 gives K(f)=0. Since
B cross K=grad p/f!=0, B and K span the tangent plane of each pressure
surface. Therefore df is proportional to dp, and the local submersion
coordinates for p give f=a(p). QED.

The frequently used strong identity S_u B=0 is an ADDITIONAL
normalization condition here. The general one-system instead gives

    2 S_u B=(C'(p)-D(p)) grad p.

For u=a(p)K it becomes

    C'-D=(K.B) a'.

If C!=0, S_u B=0 forces a'=0. X7 and X10 use precisely this extra
hypothesis when concluding that magnetic symmetry forces u Killing.
Their rank-two argument alone only forces u to be a flux multiple of K.
Thus a rank theorem for the FULL M19 one-system must account for Sym^mag,
not merely Sym^K.

## 2. Quotient parametrization and exact extension

**Lemma 2.** Fix a nonvanishing Killing field

    K(x)=v+Omega cross x,   ell=K.K,   tau=K.curl K.

Let psi be a K-invariant local scalar, psi(0)=0, with dpsi(0)!=0.
Let P and I be analytic one-variable functions with

    P(0)=0,  P'(0)=1.

Then the complete symmetric construction is

    p=P(psi),
    B=(K cross grad psi+I(psi) K)/ell,
    u=P'(psi) K,
    C(P(psi))=P'(psi) I(psi),
    D(P(psi))=I'(psi),                                    (2.1)

where the prime on I is differentiation in psi, and psi satisfies

    ell div(grad psi/ell) + tau I(psi)/ell
      + I(psi) I'(psi) + ell P'(psi) = 0.                 (GS)

The normalization P'(0)=1 merely fixes the constant scaling freedom
of K; it loses no germ because u(0)!=0. Every finite jet produced by
these data and (GS) extends to an analytic symmetric germ.

**Proof.** A Killing field is divergence-free and its squared norm is
K-invariant. Standard vector calculus, or direct differentiation of
K=v+Omega cross x, gives

    curl(K/ell)=tau K/ell^2.

For K-invariant psi and I, the field in (2.1) is divergence-free,
K-invariant and satisfies B cross K=grad psi. Put Q=J.K. The curl
identities are

    Q=ell div(grad psi/ell)+tau I/ell,
    J=(-I'(psi) K cross grad psi+Q K)/ell
      =-I'(psi) B + (Q+I I')K/ell.

Thus (GS) is exactly J=-P'(psi)K-I'(psi)B. Also B(p)=0 and
B cross u=P' grad psi=grad p. Their dot product is u.B=P'I, so
all equations of the one-system hold.

Conversely use Lemma 1 and replace K by a(0)K to arrange a(0)=1.
Define psi(p) by psi(0)=0 and dpsi/dp=1/a(p). Its local inverse P
obeys P'(0)=1, and B cross K=grad psi. Let I=K.B. It is K-invariant.
The general invariant curl decomposition, before imposing I=I(psi),
is

    B=(K cross grad psi+I K)/ell,
    J=(grad I cross K+Q K)/ell.

Since K(p)=0, the component of J cross B in the K direction gives
B(I)=0. Thus I is constant along the independent fields B and K,
and hence is a function of psi. The preceding computation then gives
(GS), D=I' and C=P'I. This proves completeness.

For extension, choose analytic flow coordinates (y1,y2,t) for K,
so K=partial_t and psi=psi(y1,y2). The quotient principal matrix of
ell div(grad psi/ell) is positive definite: it is the Euclidean norm
quadratic form on covectors annihilating K. Therefore (GS) is an
analytic, noncharacteristic, second-order scalar equation in two
variables. The coefficients of psi(y1,0) through degree m and of
partial_y2 psi(y1,0) through degree m-1 determine its degree-m jet.
Their constant psi(0)=0 is fixed, leaving 2m free coefficients.
Arbitrary such finite data extend to analytic Cauchy data; arbitrary
finite profile jets extend to analytic profiles. Cauchy--Kowalevski
then constructs the analytic solution. QED.

The quotient reduction is valid at translations, rotations away from
the rotation axis, and nonzero-pitch screws, including their axis when
K(0)!=0. Choose a fixed transversal plane to K(0); its flow coordinates
and the noncharacteristic direction vary analytically with the six
Killing parameters near any such K. No cylindrical-coordinate singularity
is used in the proof. A rotation-axis point cannot be in U.

For example, translation K=partial_z reduces (GS) to

    psi_xx+psi_yy+I(psi)I'(psi)+P'(psi)=0.

For K=partial_phi+h partial_z, ell=R^2+h^2 and tau=2h;
psi=psi(R,z-h phi) gives the usual helical scalar reduction.
All these formulas concern local coordinate patches, without asserting
periodicity or compact flux surfaces.

## 3. Dimension and immersion

**Theorem 3.** Sym^mag_m on U with dp!=0 is a smooth real analytic
embedded manifold of dimension

    dim Sym^mag_m = 4m+5.                               (3.1)

Its u-Killing sublocus Sym^K_m is smooth of dimension

    dim Sym^K_m = 3m+6,                                 (3.2)

and has codimension m-1 inside Sym^mag_m. Both families have local
analytic extension sections Sym_m -> Sym_n for every n>m.

**Proof.** In Lemma 2 the effective data at stage m are:

    K: six real coefficients;
    psi Cauchy jet: 2m coefficients, with psi(0)=0;
    P profile: coefficients P_2,...,P_m, hence m-1;
    I profile: coefficients I_0,...,I_(m-1), hence m.

The sum is 6+2m+(m-1)+m=4m+5. The scalar equation through degree
m-2 uses only these profile jets; P_m need not enter the degree-m
psi jet but enters p_m and C_(m-1), so must be retained. The profile
I_(m-1) enters B_(m-1), C_(m-1) and D_(m-2). No additional profile
coefficient affects a retained variable.

It remains to prove that this count is the dimension of the image,
not a parameter count with hidden stabilizers. The retained jet determines
u through degree m-1 by the algebraic formula in the one-system. With
normalization a(0)=1, K(0)=u(0). Write g=grad p(0). Then

    S_u(0)=a'(0) sym(K(0) tensor g).

The tensor on the right is nonzero over the reals because K(0)!=0 and
g!=0. Consequently a'(0) is recovered uniquely and analytically by
orthogonal projection onto that tensor, and

    DK=Du-a'(0) K(0) tensor g

recovers the full constant skew derivative of K. Thus the six Killing
parameters are identified by the retained first jet. Select one component
of K nonzero at the base point. Dividing the corresponding u-component
by it recovers a(p) through degree m-1; because dp!=0 this determines
its profile coefficients uniquely and analytically. The scalar ODE
P'(psi)=a(P(psi)), P(0)=0 recovers P through degree m. Then
psi=P^{-1}(p) is recovered through degree m, and
I(psi)=C(P(psi))/P'(psi) through degree m-1. Finally restriction to the
chosen Cauchy section recovers the 2m Cauchy data. This is an analytic
left inverse for the parametrization, so the image is locally embedded
and has exactly the stated dimension. The condition U is open and
therefore does not change the count.

For Sym^K, the Killing condition is a constant a, hence a=1 in this
normalization, equivalently P(psi)=psi. These are the m-1 independent
conditions P_2=...=P_m=0, proving (3.2). In this case C=I and D=C'.
The profile equality D=C' must hold in all retained degrees.

For local extension sections, choose analytic Cauchy coordinates as
above, retain every supplied coefficient and set any new profile and
Cauchy coefficients to chosen fixed analytic functions of the old data
(for example zero). The same CK recursion produces the higher jet
analytically. The parameter recovery proves these are sections of the
jet projection. QED.

The recovery argument also shows why pressure-normalized nonzero strain
at a symmetric point is not evidence of magnetic asymmetry. For general
P, it has the special form

    S_u = (P''(psi)/2) [K tensor grad psi + grad psi tensor K],

and may be nonzero on U. It is tangent to the full symmetric family.
Any finite-dimensional rank criterion using the full one-system must
include these directions; deleting them by fiat changes the system.

## 4. Scope of the result

* This note proves the dimension and smoothness of the image of actual
  symmetric analytic germs. It does not identify all truncated jets with
  a finite Killing-looking lower part.
* The tail family used in a rank/implicit-function theorem must be
  constructed separately over Sym^mag_(L-2), using M19's complete
  extension obstruction. The dimension of a tail kernel is not inferred
  here from numerical ranks.
* dp!=0 is essential for the stated parameter recovery and profile
  interpretation. This note does not count pressure-critical or force-free
  strata. It also does not pursue the zero-parallel-current class excluded
  by the standing search decision.
* These results are compatible with X7's transverse-witness exclusions:
  the extra symmetric directions here are u=a(p)K, not witnesses
  transverse to the magnetic Killing direction.
