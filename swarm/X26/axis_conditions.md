# X26: exact axis conditions and an infinite-codimension invariant-mode locus

Evidence: **LEMMA, written proofs**, with the first nontrivial polynomial
independently derived by exact symbolic arithmetic in
`axis_low_order_check.py` and `axis_even_shear.py`. The latter reproduces
X25's Solov'ev cubic without importing X25's certificate.

**Scope:** these theorems concern actual analytic or formal strain modes
that extend to the circular magnetic axis. The infinite-codimension
statement concerns **rotation-invariant** non-Killing modes. It is not a
classification of all local off-axis modes, and is not a statement that
the full exceptional-everywhere rank locus has infinite codimension.
There is no implication here from finite jet rank failure to an actual
mode extending to the axis.

## 1. Setting; the rank-two invariant guard is automatic near an elliptic axis

Write physical cylindrical components as

    B=(psi_z e_R+I(psi)e_phi-psi_R e_z)/R,
    p=P(psi),
    psi_RR-psi_R/R+psi_zz+I I'+R^2 P'=0.                 (1)

Assume real analytic data near (R,z)=(rho,z0), rho>0, with

    psi(axis)=0, grad psi(axis)=0, I0=I(0)!=0,
    Hess psi(axis)=[[alpha,beta],[beta,gamma]] definite. (2)

Let F=|B|^2 and G=B(F). At the axis, exactly,

    F_R=-2 I0^2/rho^3, F_z=0,
    dG=-2 I0^2/rho^4 (beta dR+gamma dz),
    grad F cross grad G=-4 I0^4 gamma/rho^7 e_phi.       (3)

In particular the last vector is nonzero. Its nonvanishing persists in
an open meridional neighborhood. G itself vanishes on the axis, but
its gradient there is nonzero, so G is not identically zero and its
zero set is a regular analytic curve near the axis. The pressure and
class-(b) guards also hold on punctured small regular flux surfaces
when P'(0)!=0: dpsi vanishes only at the axis, dp=P' dpsi, and C=P'I.
If P' has a finite-order zero at zero but is not identically zero, these
guards hold on sufficiently small nonzero flux levels as well.

**Proof.** F=(psi_R^2+psi_z^2+I(psi)^2)/R^2. Since both first derivatives
of psi vanish, its first differential is that of I0^2/R^2. Since
G=(psi_z F_R-psi_R F_z)/R, differentiating at the axis gives (3).
Finally e_R cross e_z=-e_phi, and definiteness gives gamma!=0.
All persistence statements follow from continuity, the implicit
function theorem, and the analytic one-variable behavior of P'. QED.

These guards do not prove a stage-9 rank condition. In particular
G(axis)=0 still excludes the axis point itself from X18's theorem.

## 2. The invariant strain equations and the first necessary conditions

For a rotation-invariant field write

    v=A(R,z)e_R+R eta(R,z)e_phi+Z(R,z)e_z,
    q=psi_R, r=psi_z.

The equations div v=0 and (sym Dv)B=0 are exactly

    A_R+A/R+Z_z=0,
    I R eta_R=q(A_z+Z_R)-2r A_R,
    I R eta_z=-r(A_z+Z_R)+2q Z_z,
    R^2(r eta_R-q eta_z)+2I A=0.                       (4)

At the axis A=0 and grad eta=0. Subtract the axial Killing field
Z(axis) partial_z+eta(axis) partial_phi. The normalized fields have
A=Z=eta=0 there. If a nonzero normalized solution exists, then

    beta=0, Z_R(axis)!=0.                              (5)

For completeness, take the least nonzero degree m of (A,Z) at the
axis. The second and third equations give grad eta=O(m); the fourth
gives A=O(m+1), and divergence gives Z_m=s x^m, s!=0, with
x=R-rho,y=z-z0. Compatibility of the two eta derivatives gives

    (m+1)beta x^(m-1)+(m-1)gamma x^(m-2)y=0.

For m>=2 this contradicts gamma!=0; for m=1 it forces beta=0.
Thus every nonzero normalized mode begins with Z_1=sx. After division
by s, assume Z_R(axis)=1. This also proves uniqueness of a normalized
mode with prescribed shear, since a difference has m>=2. In
particular the invariant mode space has dimension at most three,
including the two axial Killing fields. This is X25's axis theorem,
recalled here to supply the needed normalization.

Put

    u=psi_RRR(axis), v3=psi_RRz(axis),
    w=psi_Rzz(axis), t=psi_zzz(axis),
    K=rho alpha gamma/I0^2.

The quadratic meridional mode coefficients are necessarily

    A_2=-K x y,
    Z_2=h2 x^2+(K/2)y^2.

The degree-one part of I0 rho(eta_Rz-eta_zR) is

    2 v3 x + [2w+(3gamma-2alpha)K+2gamma h2-gamma/rho]y.

Consequently

    psi_Rz(axis)=psi_RRz(axis)=psi_zzz(axis)=0,          (6)
    h2=1/(2rho)-w/gamma-(3gamma-2alpha)K/(2gamma).      (7)

The first two vanishings follow from (5) and compatibility. The third
uses the z derivative of (1): v3+t-beta/rho=0 at the axis.
The formulas follow by substituting q=alpha x+u x^2/2+v3 xy+w y^2/2
and r=gamma y+v3 x^2/2+w xy+t y^2/2 into (4). The independently
reproducible symbolic computation is `axis_low_order_check.py`.

## 3. All-order theorem: reflection symmetry is necessary

**Theorem A.** Under (1)-(2), if a non-Killing rotation-invariant
analytic strain mode extends to the axis, then

    psi(R,z0+y)=psi(R,z0-y)                            (8)

near that axis. The statement also holds for formal meridional germs.

**Proof.** Let f(x)=psi(rho+x,z0) and
g(x)=psi_z(rho+x,z0). We already have g(0)=g'(0)=0, the first by the
axis condition and the second by (5). Normalize the mode as above.

Eliminate eta from the last three equations in (4). One obtains

    A=(R/I^2)[r^2 A_R-qr(A_z+Z_R)+q^2 Z_z].           (9)

Because q,r start in degree one, the homogeneous degree-m part A_m
of (9) depends only on mode coefficients through degree m-1 and flux
coefficients through degree m. No degree-m unknown mode appears on
the right. Having found A_m, divergence determines

    (Z_m)_y=[-A_R-A/R]_(m-1),

so Z_m is determined up to h_m x^m. This is a triangular recurrence;
it is valid formally since R and I are units. Its initial data are
A_1=0,Z_1=x.

Suppose inductively that the flux Taylor polynomial through degree m
is even in y, where m>=2. The initial mode has A odd in y and Z even
in y. Formula (9) and the divergence recurrence show that the same
parities hold for every mode coefficient through degree m, regardless
of the undetermined h_m: q is even, r is odd, A_R is odd, A_z+Z_R is
even, and Z_z is odd.

At total degree m-1, equation (1) determines the Laplacian of the new
flux term psi_(m+1) from lower-degree data. Its right side is even in
y: multiplication by 1/R and analytic composition with I and P
preserve this parity, and psi_R involves only degree-m flux terms in
this equation. Thus the odd part of psi_(m+1) is harmonic. Its Cauchy
data on y=0 are zero value and the one new normal derivative
g^(m)(0). Hence that odd part is exactly

    g^(m)(0)/(m+1)! Im[(x+i y)^(m+1)].                 (10)

No assertion of analytic convergence is involved in this homogeneous
polynomial statement.

The degree-m parts of the second and third equations of (4) give

    (eta_R)_m=(psi_(m+1))_x/(I0 rho)+known,
    (eta_z)_m=-(psi_(m+1))_y/(I0 rho)+known.            (11)

Here "known" means depending on the flux through degree m and the
mode through degree m. Their mixed-derivative difference is odd in
y, by the established parities. The new term contributes
2(psi_(m+1))_xy/(I0 rho) to closure. Its even-in-y coefficient of
x^(m-1), using (10), is

    2 g^(m)(0)/(I0 rho (m-1)!).                       (12)

Closure forces this coefficient to vanish, so g^(m)(0)=0. This
proves the induction for every m. The base flux quadratic is even
by beta=0. Therefore g vanishes as a formal series. The formal
Grad-Shafranov recursion now makes psi even. In the analytic case
the Taylor identity gives the actual local reflection identity (8).
Equivalently, analytic Cauchy uniqueness for (1) gives it. QED.

This theorem is stronger than merely requiring a diagonal Hessian.
For general analytic Cauchy data it imposes every equation
g^(m)(0)=0, m>=1. It does not assert that every reflection-symmetric
equilibrium admits a strain mode.

## 4. All-order theorem inside the reflection-symmetric subspace

**Theorem B.** Fix analytic profiles I,P, rho>0 and flux origin as in
(1)-(2). Among reflection-symmetric Grad-Shafranov formal germs with
an elliptic axis, the germs admitting a non-Killing invariant strain
mode are contained in a formal family determined by the three
numbers f''(0),f'''(0),f''''(0). Every f^(N)(0), N>=5, is uniquely
forced, successively, by the preceding f derivatives and the profiles.
The resulting formal series need not converge, and even if it does
the other compatibility conditions need not hold.

More precisely, for each m>=4 there is a necessary equation

    f^(m+1)(0)/[3 I0 rho (m-4)!]+Q_m=0,              (13)

where Q_m depends only on f through order m, finitely many profile
coefficients and rho. Its denominators are products of powers of
I0,rho,gamma and nonzero integers.

**Proof.** Use the triangular recurrence (9). At each m>=2 the new
coefficient h_m contributes to twist closure in degree m-1 by exactly

    gamma m(m-1) h_m x^(m-2)y/(I0 rho).              (14)

Indeed its only new derivative is (Z_m)_x=m h_m x^(m-1); inserting
q_1=alpha x,r_1=gamma y in (4) proves (14). Since gamma!=0, the
x^(m-2)y coefficient uniquely fixes h_m. All lower h's are already
known from previous steps.

The new even flux datum f^(m+1)(0) affects the top flux polynomial
only through

    f^(m+1)(0)/(m+1)! Re[(x+i y)^(m+1)],             (15)

because the degree-(m-1) right side of the Grad-Shafranov recursion
depends on lower flux data. Equations (11) again show that its
contribution to closure is twice its mixed derivative divided by
I0 rho. For m>=4 consider the monomial x^(m-4)y^3. In (15) the relevant
term before differentiation is

    f^(m+1)(0) x^(m-3)y^4/[24 (m-3)!].

Consequently its closure coefficient is exactly the first term in
(13). The new mode coefficient h_m contributes only to the distinct
monomial in (14); it cannot change this coefficient, even though its
value may itself depend on f^(m+1)(0). All other terms depend only
on lower f derivatives, profiles and the previously fixed mode
coefficients. This proves (13) with a nonzero leading coefficient,
and proves the successive determination. QED.

**Precise codimension consequence.** In the space of finite Cauchy/profile
jets of sufficiently high order, admitting an axis-extended invariant
non-Killing formal mode imposes independent equations of unbounded
number. First Theorem A sets every independent normal Cauchy coefficient
g^(m)(0), m>=1, to zero. Even after restricting to g=0, equations (13)
for m=4,...,N have triangular nonzero Jacobian with respect to
f^(5)(0),...,f^(N+1)(0); their common locus has codimension N-3 in
those coordinates. This remains true with the profiles allowed to
vary, because the displayed derivatives with respect to the selected
f coefficients remain nonzero and triangular. Thus the invariant-mode
locus has **infinite codimension in this explicit finite-jet sense**.
We do not claim an infinite-dimensional analytic-space theorem beyond
that precise assertion.

## 5. An explicit first even condition and its independent Solov'ev check

Choose length and field units so rho=I0=1, with psi(axis)=0. Write
the reflection-even flux jet through degree five as

    psi= a x^2/2+g y^2/2+u x^3/6+w xy^2/2
       +e x^4/24+f x^2y^2/4+h y^4/24
       +j x^5/120+k x^3y^2/12+l xy^4/24+O(6),

and put i=I'(0), jI=I''(0), p=P'(0), qP=P''(0),
S=i^2+jI+qP. Equation (1) gives exactly

    g=-a-i-p,
    w=a-u-2p,
    f=-e+u-2a-Sa-2p,
    h=w-f-Sg,
    k=-j+e-3u+6a-Su-6qP a,
    l=-k+f-w-Sw-2qP g.                            (16)

After determining h2,h3,h4 in the mode recurrence, the degree-three
closure remainder is -H y^3/(6g), where

    H= -2g l-3g^3 e+(21a g^2-15g^3)f+(-9a g^2+2w)h
      +u(-21a^2g^3+69a g^4-30g^5-18g^3+6g^2w)
      +i(-12a^2g^3+42a g^4+6g^2w)
      +w(18a^3g^2-87a^2g^3+159a g^4+33a g^2-39g^3)
      +w^2(-18a g+42g^2)
      -6a^5g^3+90a^4g^4-414a^3g^5+330a^2g^6
      -33a^3g^3+249a^2g^4-168a g^5-9a g^3.         (17)

Thus H=0 is an explicit necessary axis/profile condition. Under (16)
its coefficient of j is -2g; equivalently the coefficient of j in
the closure remainder is 1/3, exactly as (13) predicts for m=4.
Equations (16)-(17) are considerably smaller than their fully expanded
profile-only substitution, which is also saved in the JSON artifact.

`axis_even_shear.py` obtains (17) directly from (4),(9), with exact
symbolic arithmetic, and verifies (16) by making the Grad-Shafranov
residual vanish through degree three. As an independent check, at

    a=8, g=2c, u=e=24, w=f=4c,
    h=j=k=l=i=jI=0,

the closure remainder is exactly

    -16c^2(7040c^3-35248c^2+32229c-9472).            (18)

This is the same cubic obstruction as X25's separately assembled
degree-seven left-null certificate, up to a nonzero factor. Its
vanishing alone does not yield a mode: X25's second certificate
excludes every remaining root in that family.

The artifacts are `runs/axis_low_order_check.txt`,
`runs/axis_even_shear.json` and `runs/axis_even_shear.txt`. They are
exact symbolic identity checks, not numerical field searches.

## 6. General angular exponents: a useful first compatibility, not a classification

For a complex exponent lambda let

    v=exp(lambda phi)(a(R,z)e_R+b(R,z)e_phi+c(R,z)e_z).

At the axis, a0+lambda b0=0. With h=c_R(axis), the equations and their
first derivatives imply

    a_R=(1+lambda^2)a0/rho,
    a_z=lambda^2 c0/rho,
    c_z=-(1+lambda^2)a0/rho,

    (lambda/rho+2beta/I0)h
      =lambda(lambda^2+2)c0/rho^2
       -2beta lambda^2 c0/(I0 rho)
       -2(alpha-gamma)(1+lambda^2)a0/(I0 rho).       (19)

To derive the last identity put
T=b_R-b/R+lambda a/R,U=b_z+lambda c/R,d=a_z+c_R.
The radial and axial kernel equations give
I0 T_z=-2gamma a_R+beta d and
I0 U_R=-beta d+2alpha c_z at the axis. Direct differentiation of
T,U gives T_z-U_R=lambda(lambda^2+2)c0/rho^2-lambda h/rho.
Substitution yields (19). `axis_low_order_check.py` verifies it.

For an analytic/formal zero-value mode, the same lowest-degree proof
as in Section 2 shows that it is zero unless

    lambda=-2rho beta/I0.                            (20)

At this exceptional exponent its lowest nonzero term can only be
c_1=h x, and its zero-value solution space has dimension at most one.
Indeed for a lowest degree m>=2 twist compatibility also contains
(m-1)gamma x^(m-2)y, impossible; for m=1 its other coefficient is
2beta/I0+lambda/rho. Subtracting two modes with the same shear excludes
their difference. For lambda different from (20), axis-value evaluation
is injective and its image has dimension at most two.

For integer modes lambda=i n, n!=0, real beta and I0 make (20)
impossible. This recovers X25's axis-value uniqueness. At n=+/-1 the
two corresponding Euclidean Killing modes span all allowable values,
so there are no additional modes. The unresolved globally periodic
frequencies are |n|>=2. In the full periodic MHS linearization the
non-Killing invariant sector is already excluded by the separate
pressure-tangency/averaging argument in X25; V(B) alone has weaker
hypotheses.

Nothing in this section asserts completeness of a spectral expansion
for arbitrary local nonperiodic germs, excludes Jordan terms, proves
global continuation of an off-axis germ, or identifies all-stage rank
failure with existence of a field. Those are the precise limitations
preventing Theorems A-B from resolving the unrestricted X26 mission.
