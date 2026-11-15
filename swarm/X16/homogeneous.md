# Homogeneous and rotation–homothety reductions (X16 subtask)

Evidence: complete analytic proofs over the real numbers. The scripts
`homogeneous_zeros.py` and `homogeneous_verify.py` provide exact symbolic
checks of the short algebraic identities. No numerical nonexistence claim
is used. `homogeneous_check.py` is an exploratory polynomial expansion;
its long output is not a certificate and is superseded by the proofs below.

## 1. General homogeneity reduction

Let `r=|x|>0`, `t=log r`, and `n=x/r in S^2`. Set

    chi = r^m f(n),
    u = r^(-m) (a(n) partial_t + v(n)),

where `v` is tangent to the unit sphere. Equivalently, the physical radial
component of `u` is `r^(1-m) a` and its physical tangential component is
`r^(1-m) v`. In these coordinates the Euclidean metric is
`r^2(dt^2+g_S)`. Write `w=grad_S f`. The system E is equivalent to

    Delta_S f + m(m+1) f = 0,
    m f a + v(f) = 1,
    div_S v + (3-m) a = 0,
    w(a) = m + m(m-2) f a,
    [v,w] + (m-2) a w + m^2 f v = 0.                 (H)

Indeed, `grad chi=r^(m-2)(m f partial_t+w)`. The displayed harmonic and
divergence equations follow from the metric volume `r^3 dt vol_S`.
For the bracket use

    [e^(-mt)V,e^((m-2)t)W]
      = e^(-2t)([V,W]+(m-2)a W+m^2 f V),

where `V=a partial_t+v`, `W=m f partial_t+w`. Its radial component is
`m v(f)-w(a)+2m(m-1)fa`; substituting the dot equation gives the fourth
equation of (H). The tangential component gives the last equation.

This is an exact two-variable reduction, not an involutivity assertion.
For general real m, the existence question for (H) on U remains open in
this subtask.

## 2. No real rotation–homothety germ with nonzero angular character

**Theorem H2.** Let `m,k` be real constants with `k!=0`. On a spherical
coordinate patch `r>0`, `0<theta<pi`, with a local angular branch `phi`,
let

    chi = r^m exp(k phi) f(theta)

be a nonzero real harmonic function. There is no local vector field `u`
satisfying E at a point of U. In fact there is no such local solution on
any nonempty open set. The conclusion does not require equivariance of
`u` to be assumed: any witness is excluded. The same statement holds for
real formal solution germs on U.

### Reduced ODE and exact reconstruction

Put `s=cot theta`, `p=f'`, `ell=k^2`, and let a prime mean `d/dtheta`.
Harmonicity is

    f'' + cot(theta) f' + [m(m+1)+k^2 csc^2(theta)] f = 0.       (1)

The scalar invariants have the form

    F = r^(2m-2) exp(2k phi) R,
    G = r^(3m-4) exp(3k phi) T,
    H = r^(4m-6) exp(4k phi) V,

where

    R = [m^2+ell(1+s^2)]f^2+p^2,
    T = [(2m-2)m+2ell(1+s^2)] f R+p R',
    V = [(3m-4)m+3ell(1+s^2)] f T+p T'.               (2)

These formulas follow by applying

    B = r^(m-2) exp(k phi)
          (m f partial_t+p partial_theta+k f csc^2(theta) partial_phi)

to F and G.

A witness on U, if it existed, would be unique and equivariant:

    u = r^(-m) exp(-k phi)
          (A(theta) partial_t+B(theta) partial_theta+C(theta) partial_phi).

For clarity `B(theta)` in this paragraph is a scalar component, not the
magnetic vector. The exact first-order reduced E equations are

    m f A+p B+k f C = 1,
    (3-m)A+B'+cot(theta)B-k C = 0,
    m p B-p A'+alpha m f+beta A = 0,
    B f''-p B'+alpha p+beta B = 0,
    B (k f csc^2(theta))'-p C'+alpha k f csc^2(theta)+beta C = 0,

with `alpha=(m-2)A+k C`, `beta=m^2 f+k^2 f csc^2(theta)`, together with (1).
On `R T !=0`, a useful algebraic reconstruction from `u(chi)=1`,
`u(F)=u(G)=0` is

    D = f(R T'-2T R')+p R T,
    N = R T'-(3/2) T R',
    B = R T/D,                  A = N/D,
    k C = (1-m f A-p B)/f,                           (3)

where the last expression extends by its equivalent linear-system
formula at f=0. Its use requires `D!=0`; on E cap U this follows from the
coordinate Jacobian. These formulas give explicit rational Taylor
constraints if finite-order exploration is desired.

### Proof of the obstruction

On E, `u(F)=0` follows from the dot and commutator equations. For example,
with curl-free B,

    u(F) = B(u.B) + B.[u,B] = 0.

Commutation then gives `u(G)=u(B F)=B(u F)=0` and `u(H)=0`.
At a point with `G!=0`, let

    h = H F/G^2.

Both `Dilation=r partial_r` and `Rotation=partial_phi` annihilate h by the
weights in (2). Their action on F,G has determinant

    det [ [(2m-2)F, 2k F], [(3m-4)G, 3k G] ] = 2k F G !=0.  (4)

Thus these two vector fields and u are linearly independent: u annihilates
F,G, cannot lie in their span, and is nonzero because `u(chi)=1`.
Since u also annihilates h, all three derivatives of h vanish. Therefore

    V R = c T^2                                                   (5)

on the initial theta interval, for a real constant c.

Every solution of (1) extends as a real analytic function to `(0,pi)`.
The coefficients R,T,V are analytic there, so the denominator-free
identity (5) continues to that entire interval. No continuation of u or
of the coordinate chart U is asserted or needed.

Now set `tau=log tan(theta/2)`. Since `dtheta/dtau=sin(theta)`, (1) becomes

    f_(tau tau) + [k^2+m(m+1) sech^2(tau)] f = 0.             (6)

Every nonzero real solution of (6) has infinitely many simple zeros as
`tau -> -infinity` (also as `tau -> +infinity`). Here is a direct proof.
Write `f=rho sin alpha`, `f_tau=k rho cos alpha`, with nonvanishing rho;
if k<0 replace k by |k| in this argument. Uniqueness rules out simultaneous
zeros of f and f_tau, and direct differentiation gives

    alpha' = |k| cos^2(alpha)
             + [k^2+m(m+1)sech^2(tau)]/|k| sin^2(alpha).

For all sufficiently negative tau this is at least `|k|/2`. Hence the
continuous phase crosses infinitely many integer multiples of pi.
At each zero `f=0`, `p=f_theta` is nonzero by uniqueness. The corresponding
values `s=cot(theta)=-sinh(tau)` tend to positive infinity, and in
particular are nonzero with infinitely many different squares.

At such a zero, (1)-(2) give exactly

    R=p^2,
    T=-2s p^3,
    V=2p^4[(ell+4)s^2+ell+(m-1)^2].                         (7)

In particular `T!=0`: no division by a zero of G occurs in the following
use of (5). Substitution yields

    c = (ell+4)/2 + [ell+(m-1)^2]/(2s^2).                  (8)

As `s^2 -> infinity`, this forces `c=(ell+4)/2`. But every finite zero
then gives `ell+(m-1)^2=0`, impossible because `ell=k^2>0`.
This proves nonexistence on every patch containing G!=0.

If a nonempty solution patch had G identically zero, (2) and analyticity
would imply `T==0` throughout `(0,pi)`, contradicting (7) at the infinitely
many zeros just obtained. Thus there is no solution on any nonempty
patch at all.

Finally, for a formal germ at an ordinary spherical-coordinate point,
(1) is a linear analytic ODE, so its formal solution converges. On U,
the equations `u(chi)=1`, `u(F)=u(G)=0` reconstruct u rationally from chi
and its derivatives with nonzero denominator. Thus a formal solution
would yield a convergent analytic solution, already excluded. QED.

The proof uses only harmonicity, the dot equation and commutation; div u
is not needed for H2. It is a local-germ theorem proved by analytic
continuation of the harmonic ODE. It does **not** identify the first
inconsistent finite Taylor order at an arbitrary base point, and no such
order is claimed here.

## 3. Degree-zero homogeneity: rigidity on G!=0

**Theorem H3.** Suppose E holds with `chi=f(n)` homogeneous of degree zero
and with the homogeneous witness `u` of degree one in Cartesian
components. On a patch where `G!=0`, u is a Euclidean Killing field.
Consequently this reduction gives no magnetically nonsymmetric germ on U.
On U the equivariance of u follows from its uniqueness, so it need not be
an extra hypothesis there.

**Proof.** Equation (H) at m=0 is

    Delta_S f=0,  v(f)=1,  div_S v+3a=0,
    grad_S f(a)=0,  [v,grad_S f]=2a grad_S f.              (9)

The gradient of f is nonzero by `v(f)=1`. Choose local harmonic conjugate
p on the oriented sphere to q=f, so the spherical metric is

    g_S = exp(2L(q,p))(dq^2+dp^2).

Write `v=partial_q+h(q,p)partial_p`. The p component of the bracket in
(9) gives `h_q=0`. Its q component gives `v(L)=-a`. The radial equation
gives `a_q=0`. Finally divergence is `2v(L)+h_p`, so the divergence
equation yields `a=-h_p` and therefore

    h=h(p), a=-h'(p), L_q+h L_p=h'.                       (10)

If h vanishes identically on an open interval, (10) gives L_q=0 and

    G=-2r^(-4) exp(-4L) L_q=0,

contrary to the hypothesis. Work first on a rectangle where h!=0. Put
`eta=int dp/h(p)-q`. The general solution of (10) is

    L=log|h(p)|+A(eta).                                   (11)

The Gaussian curvature of the unit sphere is one, so
`L_qq+L_pp+exp(2L)=0`. Substituting (11) and multiplying by h^2 gives

    (1+h^2)A''-h'A'+h^4 exp(2A)+h h''-(h')^2=0.          (12)

After shrinking, `(p,eta)` are independent local coordinates. Also
`G!=0` implies `A'!=0`, so A is nonconstant.

Consider the real vector space of functions of eta spanned by
`A'', A', exp(2A), 1`. Its dimension is at least three. Otherwise the
independent functions `exp(2A),1` would be a basis, so
`A'=alpha exp(2A)+beta` with constants alpha,beta. Differentiation gives
`A''=2alpha^2 exp(4A)+2alpha beta exp(2A)`. Independence of
`exp(4A),exp(2A),1` forces alpha=0. Then A is nonconstant affine; (12)
contains the nonconstant term `h^4 exp(2A)` while its other terms are
constant in eta, a contradiction.

Equation (12) says that each coefficient vector

    (1+h^2,-h',h^4,h h''-(h')^2)

belongs to the annihilator of this at-least-three-dimensional function
space. That annihilator has dimension at most one. Its first component
is positive, so all these vectors are proportional with nonzero first
component. In particular `h^4/(1+h^2)` is constant in p. For real h,
the function `z -> z^2/(1+z)` is strictly increasing for z>0; hence h^2,
and thus h on the nonzero interval, is constant. Therefore a=0, v has
constant coordinate components, and v(L)=0. It follows directly that
`L_v g_S=0`.

The Euclidean metric is `dr^2+r^2g_S` and u is the radial-independent
angular field v, with no radial component. Thus `L_u g_E=0`: u is
Euclidean Killing on the patch. If h has zeros, the same conclusion
holds on every nonzero h interval, and hence everywhere by continuity
of the strain. An open zero interval was already excluded by G!=0.
QED.

This proof is local and does not require a global single-valued harmonic
function on the sphere. It excludes degree-zero symmetry breaking on U,
not the separate affine-character ansatz `chi=c log r+f(n)`, c!=0.
