# The zero-flux-character translation reduction is impossible on U

Evidence: a complete real local proof, using an elementary complex
continuation argument for the logarithm of a rational function. No numerical
calculation enters. This was independently derived/audited by the X16
homogeneous subagent and the parent.

**Theorem TK0.** Let `chi=exp(z)f(x,y)` be a real harmonic potential and let
u solve normalized E. In the translation reduction of `translation.md`,
let `kappa=det(grad phi,V)`, with `phi=log|f|` and `V=(chi u)_planar`.
If `kappa=0`, there is no real smooth or analytic germ on U. No equivariant
real formal germ on U with `f(0)!=0` exists either. The formal statement
at a base point with `f(0)=0` is not claimed by this proof.

No equivariance assumption on an actual witness is needed. On U, E gives
`u=e/W`, where `e=grad F cross grad G` and `W=e.B!=0`. Under translation
in z, F, G, e and W have respective weights 2, 3, 5 and 6, so the
unique witness has weight -1. Thus `u=exp(-z)(v(x,y),R0(x,y))`.
Writing `V=f v` gives exactly

    kappa=det(grad phi,V)=det(grad f,v)=(B cross u)_z.

It is a spatial constant by the reduced equations (equivalently,
B cross u is z-independent and curl-free). Thus zero kappa is precisely
the zero vertical component of the flux gradient in this normalization.

The proof uses the equivalent planar system established in
`translation.md`, Section 1:

    Delta phi=-R,  det(q,V)=0,  div V=1,  V(R)=-2R,
    q=grad phi, R=1+|q|^2.                               (1)

Work on f!=0; a putative germ at a zero of f has nearby f!=0 points,
since the nonzero harmonic potential cannot vanish on an open set.
A constant sign change of chi and u permits f>0 on the chosen patch.
Then `F=chi^2 R` with chi>0.

## 1. The scalar first integral and rank-two coordinates

Set `p=|q|`. Since `grad R=2(Hess phi)q`, (1) would give `0=-2` at p=0.
Thus p>0. Put `n=q/p`, `t=Jn`, write `n=(cos theta,sin theta)`, and define

    a=n(p), b=t(p), alpha=n(theta), beta=t(theta).

Curl q=0 and the log-Helmholtz equation give

    alpha=b/p, beta=-(R+a)/p,
    [n,t]=-alpha n-beta t.                               (2)

As det(q,V)=0, equation V(R)=-2R implies

    a!=0,       V=-R/(p a) n.

Substitute this into `div V=1`, using `div n=beta`. Direct differentiation
then gives

    n(a)=a[((p^2-2)a-R^2)/(p R)].                         (3)

Define

    C=(p^2 a+R^2)/R^(3/2).

Equations n(p)=a and (3) give n(C)=0 by differentiation. Also direct
application of B to F yields

    G=2 C F^(3/2).                                      (4)

Consequently G!=0 implies C!=0. Since F_z=2F!=0, the rank-two condition
`dF wedge dG!=0` is exactly `dC!=0`; together with n(C)=0 this means

    w:=t(C)!=0.

Since a!=0 and w!=0, `(p,C)` are valid local coordinates in the plane:

    n=a partial_p,       t=b partial_p+w partial_C.       (5)

Put `X=sqrt(1+p^2)>1`. The first integral solves for a:

    a=X^3(C-X)/(X^2-1).                                 (6)

Thus C-X!=0 on the patch.

## 2. Integrating the frame compatibility

Apply the frame bracket (2) to C. Since n(C)=0, this gives

    n(w)=-beta w.

Using (5)-(6), integration in p at fixed C gives

    w=K(C) p/(C-X),                                     (7)

where K(C)!=0 on the rank-two patch.

Apply the same bracket to p. This gives

    n(b)=(a_p+R/p)b+a_C w.

Let `h=X^3/p^2`. Since `a=h(C-X)` and `X_p=p/X`, the last equation becomes

    partial_p(b/h)=K(C) p^3/[X^3(C-X)^2].

Hence

    b=h[L(C)+K(C) I(X,C)],                              (8)

where L is an integration function and, because C!=0, one can choose

    I=(C^2-1)/[C^2(C-X)]+1/(C^2 X)
       +(2/C^3) log|(C-X)/X|.                           (9)

Indeed `I_X=(1-1/X^2)/(C-X)^2`. Any C-dependent integration constant is
absorbed in L.

## 3. Curvature produces a nonzero logarithm-squared coefficient

Apply (2) to the angle theta itself. Flatness of the planar frame is
exactly

    n(beta)-t(alpha)=-alpha^2-beta^2.

Using (5) and alpha=b/p gives

    b b_p+w b_C-2b^2/p = p(a beta_p+beta^2).             (10)

Fix any C in the patch. In (8)-(9), write

    ell=log|(C-X)/X|,
    b=b_0(X,C)+d(X,C) ell,
    d=2 K(C) h/C^3.

At this fixed C, b_0 and d are rational in X. The quantities
K(C), L(C), K'(C), L'(C) are ordinary constants when (10) is viewed as
an identity in X. Multiplying (10) by p makes every non-logarithmic
coefficient rational in X, since

    p^2=X^2-1, p partial_p=(X^2-1)partial_X/X,
    beta=-(X^2+a)/p.

The term `w b_C` has at most one power of ell: differentiating ell in C
produces the rational function `1/(C-X)`. The right side has no ell.
Thus the coefficient of ell^2 in the multiplied equation comes only
from `p b b_p-2b^2`. It is

    p d d_p-2d^2
      = d^2[3p^2/X^2-4]
      = -d^2 (X^2+3)/X^2.                              (11)

This is nonzero at every real point of the chosen patch, because X>1,
C!=0 and K(C)!=0. Therefore (10) would give a quadratic algebraic
identity

    A_2(X) ell^2+A_1(X) ell+A_0(X)=0,                  (12)

with rational coefficients and nonzero A_2.

For completeness, no such identity can hold locally. Choose a complex
analytic branch of `log((C-X)/X)` agreeing with the chosen real ell on
the initial interval; an additive constant, if needed, changes only
lower coefficients. Continue (12) along a path around X=0 which avoids
X=C, X=1, X=-1 and all poles of its rational coefficients. Since C!=0,
such a loop exists. The rational coefficients return to their initial
values, whereas ell changes by `-2 pi i`. Repeating this loop arbitrarily
many times would make a fixed quadratic with nonzero leading coefficient
vanish at infinitely many different values of ell. This is impossible.

The contradiction excludes every real E germ on U with kappa=0. The
complex continuation is only of an explicit one-variable logarithmic
identity at fixed C. It does not require global continuation of the
physical fields or of the U coordinates.

## 4. Formal germs

The same argument excludes real formal equivariant germs on U with
`f(0)!=0`, so f is a unit and the logarithmic chart is legitimate.
All coordinate changes above have nonzero Jacobians there, and equations
(3), (7), (8) are solved as formal ordinary differential equations in p,
with C a transverse formal parameter. At the base value C=C0, the values
of K, L and their first C derivatives are finite real constants. The
resulting formal identity (12) is the Taylor expansion of the explicitly
convergent one-variable rational/logarithmic expression (8)-(10), so it
would hold analytically and contradict the same monodromy argument.

This is an all-orders obstruction. It does not identify the sharp first
inconsistent finite Taylor order.
