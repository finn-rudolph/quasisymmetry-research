# Variable tilt with proportional normal speeds

**CLAIM for review.** The trace theorem of [congruent.md](congruent.md)
has another extension without a bandwidth restriction. In its planar
filling setting assume the same congruent form of the angular torus
with a **variable** body rate $\Omega(s)$ having constant third
component $\omega\ne0$. Its remaining components and $v_0$ may
vary, subject to the following one condition. The affine functions
$h(s,q)=g(s)+\beta(s)\cdot q$ defined there are proportional as
$s$ varies. Then the trace is swept by a physical rotation and
the analytic field has this symmetry.

This includes arbitrary changes in the tilt magnitude for a fixed
body direction and a common pivot. The second normal jet of MHD
and the given joint Boozer spacing enter the proof.

The congruent form, with the constant in-plane pivot chosen as in
congruent.md, is automatic for a common line profile up to rigid
motions in flow time. Indeed take a periodic oriented rigid frame
using two independent tangents. In-plane translation and the
third component of the frame rate are constant in body components
since $K$ is constant and no nonzero in-plane Killing field is
orthogonal everywhere to the tangent of a regular closed analytic
plane curve. This last fact follows by looking at the farthest
point from a possible rotation centre, and is immediate for
translations. The third component is nonzero by integration of
$K$ in time. Translating the fixed profile origin absorbs the
in-plane translation. See also [X170 rational §3](../X170/rational.md).

## 1. If the common scale varies then there is a fixed pivot

Take $K>0$, so $\omega>0$ by the area formula. Use (2) of
congruent.md, which applies unchanged on each line for variable
$g,\beta$. The coefficient $d$ is still constant throughout.
Write $h=B_* h_0$ with $B_*>0$ and $h_0=g_0+\beta_0\cdot q$ fixed,
$\beta_0\ne0$. If $B_*$ is constant the body rate is constant
and closure gives $g=0$ as at the end of that proof. Thus assume
$B_*$ varies.

Divide (2) by $B_*$ and subtract two such identities at distinct
lines. With $\bar a,\bar b$ denoting the differences of $a/B_*$
and $b_*/B_*$ respectively, we get
$$
            (\bar a q+\bar b)\cdot\nu=O(h_0^2)\quad\text{near }h_0=0,
            \qquad \beta_0\cdot\bar b=g_0\bar a .
$$
Here $v\ne0$ at the zeros by immersion. Use axes with
$\beta_0$ along the first axis. The first component of
$\bar a q+\bar b$ is a multiple of $h_0$. The second component of
$\nu$ is a nonzero constant times $\partial_\ell h_0$.
At each zero this derivative has lower vanishing order than
$h_0$ by analyticity, so the second component of $\bar a q+\bar b$
vanishes there. There are two distinct points of the curve with
$h_0=0$ by linked §1. It follows that $\bar a=\bar b=0$.

Thus $a=B_* a_0$, $b_*=B_* b_0$ in the original notation.
In particular $a_0\ne0$. Comparison of the terms multiplied
by $h_0^2$ after division by $B_*$ says
$$
       B_*^2(a_0+b_0\cdot V)-B_*\lambda-B_* d p^2
$$
is independent of $s$ at each point of the curve. Subtract
the values at any two points of the curve and use the interval
of values of $B_*$. Since $p$ is nonconstant, $d=0$.
Also $b_0\cdot V$ is constant, which gives $b_0=0$ by the
independence of the rows $(1,V)$ in congruent §2. Thus $g_0=0$
and the pivot $C$ is fixed. Use it as spatial origin.
The pressure gradient vanishes on the torus by the definition
of $d$.

Furthermore along this torus the plane equation $n\cdot x=l(n)$
has $l=0,\ dl=0$ including in the transverse direction to the
torus in the normal sphere. Indeed the affine row of both normal
displacements is $L(q+\xi)$ in congruent §1 and $\xi=b_*/a=0$.
At $q=0$ this row precisely evaluates $dl$ on the two label
directions.

## 2. Polar family coordinates

Reparametrize the curve of unit normals by spherical arclength
$s$, writing $n_s=E,\ F=n\times E$. In the body frame $E$ is fixed
since $\beta$ has fixed direction. Write $E_s=-n+k F$,
so $k$ is $\omega$ divided by the spherical speed in the original
parameter. In particular $k$ is positive and nonconstant.
Near this curve use $y$ the geodesic distance in direction $F$.
Explicitly the frame off the curve is given by keeping $E$ fixed
in $y$ and rotating $n,F$ toward $F,-n$ by angle $y$. Put
$$
 f=\cos y-k\sin y,\qquad g=\sin y+k\cos y .
$$
Then $n_s=f E,\ n_y=F,\ E_s=-f n+g F,\ F_s=-g E$.

The normal is a good two-dimensional label by linked §1.
All nearby curves are strictly star-shaped about $l n$ since
the original curve is so about zero. Use the polar angle
$\theta$ and write
$$
  X=\cos\theta,\quad Y=\sin\theta,\quad e=XE+YF,\quad T=-YE+XF,
  \qquad x=l n+r e,\qquad D=r^2\dot\theta .
$$
A dot denotes flow time and a prime below denotes $\theta$
derivative. The functions $r,D$ depend on $(s,y,\theta)$.
On $y=0$, $r=r(\theta)$ independent of $s$ and $D$ is a positive
constant $D_0$ since the cross product of the in-plane radius and
velocity has magnitude $K/\omega$. The radius $r$ is nonconstant
there since speed is nonconstant.

Write $H$ for total pressure, $\pi$ for pressure in the section
coordinates, and $U,W$ for the radial and angular components of
the acceleration. Direct differentiation and force balance give
$$
\begin{split}
 H &=\pi+D^2(r^2+r'^2)/(2r^4),\qquad W=DD'/r^3,\\
 U &=D^2[rr''-r^2-2r'^2]/r^5+DD'r'/r^4,\\
 H_s&=U(r_s+l f X)+W(rg-l f Y),\\
 H_y&=U(r_y+l Y)+W l X .                                        \tag{1}
\end{split}
$$
Indeed the acceleration has no component in direction $n$.
Also by divergence the following quantity is independent of
$\theta$, with $\tau=r'/r$:
$$
 \mathcal V=\frac D r
 \left[(l_s-r f X)(r_y+lY-\tau l X)
       -(l_y-rY)(r_s+l f X-\tau(rg-lfY))\right].                  \tag{2}
$$
This is the volume determinant with the field and the two
section derivatives, up to sign, obtained by eliminating angular
components of the latter using $x_\theta$.

Henceforth evaluations of derivatives are at $y=0$. Put
$v=r_y$. From (2),
$$
               \mathcal V=-D_0(X v+k Y r').
$$
Evaluating at $X=0$ gives a fixed nonzero $A=Y r'$ there,
so
$$
            v=k\rho,\qquad X\rho+Y r'=A                           \tag{3}
$$
for a smooth function $\rho$ of $\theta$ alone.

One more consequence of this normalization is
$$
                       \pi_{yy}\text{ constant in }s .            \tag{4}
$$
In fact let $\sigma$ be the supplied regular level label.
In the original phase parameter the volume determinant with
field and $y$ derivative is $(\omega/k)\mathcal V=-\omega D_0 A$,
constant along the torus. Correcting phase to fixed flow time
does not change the determinant. The contravariant Boozer
relation, with phase parameter the original linear generator,
says this determinant is a fixed nonzero multiple of $\sigma_y$.
Thus $\sigma_y$ is constant. Since $\pi$ is a function of $\sigma$
and its first derivative vanishes on the torus, (4) follows.


## 3. Two normal derivatives

Differentiate the two last equations of (1) and compare $H_{sy}$
from both. Since $l=l_y=W=0$, $U_s=0$, $r_s=0$ there,
this gives $W_y=0$ and thus $D_y'=0$. Now $H_y=U v$ in (1)
and $\pi_y=0$ give, with $R=r^2+r'^2$,
$$
                r''v-r'v'=(D_y/D_0) R .
$$
By (3) there is therefore a constant $c$ with
$$
              D_y/D_0=ck,\qquad r''\rho-r'\rho'=c R.              \tag{5}
$$
Moreover $c\ne0$. Otherwise $\rho$ is a multiple of $r'$ on
a regular interval and (3) contradicts a vanishing of $r'$
at its endpoint.

Write $V=r_{yy},\ L=l_{yy}$ and $Z=D_{yy}/D_0$. From (1),
$U_y$ is $k$ times a fixed function of $\theta$. We have
$$
 H_{yy}=U V+U_y v,\qquad
 H_{syy}=U(V_s+L X)+2U_y v_s+W_{yy}r k .
$$
Comparison by differentiating the first in $s$ cancels both
products involving $U_y,v$, since they are both proportional
to $k$. Consequently
$$
         Z'=(L/k)\mu X,\qquad
         \mu=\frac{r^2+2r'^2-rr''}{r^3}.                           \tag{6}
$$
Here $W_{yy}=D_0^2 Z'/r^3$. Expand $H_{yy}=U V+U_y v$ also
using the kinetic expression in (1). The terms linear in $V,V'$
on moving $U V$ to the left give
$D_0^2(r' V'-r'' V)/r^4$. All quadratic terms in first derivatives
are $k^2$ times a function of $\theta$ by (3),(5), so
$$
       r'' V-r' V'=R Z+\pi_{yy}r^4/D_0^2+k^2 Q(\theta) .           \tag{7}
$$
Finally differentiate (2) once in $y$. The terms with $V,v_s,L$
in $\mathcal V_y/D_0$ are respectively $-X V,\ Y k_s\rho,\ k L\tau$.
All other terms are fixed functions of $\theta$ times $1,k^2$,
since $g_y=1,\ f_y=-k$. Thus
$$
 X V=Y k_s\rho+k L\tau+C(s)+Q_0(\theta)+k^2 Q_2(\theta).          \tag{8}
$$

## 4. Comparing a rising and a falling slope

For a regular interior value of the nonconstant periodic $k$,
take two points with that value and opposite signs of $k_s$.
Subtract their equations and divide by the difference of $k_s$.
Denote this operation by a hat. By (8),
$$
             X\widehat V=Y\rho+k\widehat L \tau+\widehat C .
$$
At $X=0$ the two values of $\tau$ have opposite signs by (3).
Consequently $k\widehat L$ and $\widehat C$ are uniquely fixed,
independent of the chosen value of $k$. So is $\widehat V$.
By (4),(7), $\widehat Z=(r''\widehat V-r'\widehat V')/R$ is
also fixed. But (6) gives
$$
                      \widehat Z'=(k\widehat L)\mu X/k^2 .
$$
There are at least two distinct such values of $k$ (or take a
small interval using the same two regular arcs), and $\mu X$
is nonzero at a maximum of $r$ by (3). Hence $k\widehat L=0$
and $\widehat Z$ is constant.

By (5), $\widehat V=\alpha\rho+\delta r'$ for constants
$\alpha,\delta$. This follows first where $r'\ne0$ by the
Wronskian equation, and across the zeros by (5) which makes
them simple, and smoothness. We have
$$
         X\rho+Y r'=A,\qquad
         (Y-\alpha X)\rho-\delta X r'=-\widehat C .
$$
The determinant of this system is not identically zero by
evaluation at $X=0$. Both $\rho$ and $r'$ must be antiperiodic
under $\theta\mapsto\theta+\pi$, since the coefficients change
sign and the right sides are fixed. By (5), $R$ is then
$\pi$-periodic. This makes $r$ itself $\pi$-periodic by
positivity, contradicting nonzero antiperiodic $r'$.
This proves the claim, with [unique.md](unique.md) giving the
global symmetry.

