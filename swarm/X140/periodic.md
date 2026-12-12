# Periodic return and a phase integral

X140, R21. Written proof, CLAIM pending review. This proves the periodic alternative of
[result.md](result.md) in the notation and setting of [continuation.md](continuation.md).
It develops the waveform idea of [S5](../../rounds/R21/strategy/strategy.tex).
No axis Hessian assumption is used for a shell or for accumulation at a regular level.

Suppose $P^q=1$ on the disk, $q\ge1$. Suppose there is a uniqueness set of transverse
selected circles as in §2 of the continuation proof, and its analytic identity (5) holds.
This includes accumulation at the axis if the foliation has a smooth defining function
with some nonzero finite-order jet there. We derive a contradiction.

## 1. The integral on a selected circle

By the seam, $f$ is $2\pi q$-periodic in $t$. Denote the average in $t$ over that period
by brackets and the disk differential by $d$. Use the analytic functions and one-form
$$
 h=\langle f\rangle,\qquad R=\langle f_t^2\rangle,\qquad
 z_j=\langle e^{-ijt/q} f\rangle,\quad j\in\mathbb Z,\qquad
 H=\langle f_t\,df\rangle.
$$
Analyticity follows, for example, by integrating the uniformly convergent local Taylor
series in disk coordinates, using compactness of a time period for a common smaller
radius. Define $\alpha=H/R$ on $R>0$. On a selected circle
$f_\theta=\gamma f_t$ with $\gamma=-1/\lambda\ne0$ constant. The profiles in $t$
are translates of one nonconstant function. Hence $R$ is positive and constant on
that circle, and
$$
                 \oint_{C_s}\alpha=2\pi\gamma\ne0 .                 \tag{7}
$$
We will prove that $\alpha$ extends to a closed form on the disk.

## 2. Identities on the disk

On $W_0\ne0$ the vector $V$ from the continuation proof satisfies
$V f=-f_t$ and $\mathcal L_V\omega=0$ by (2),(5) there. Differentiating under the
integrals and using periodicity gives
$$
 Vh=VR=0,\qquad Vz_j=-i(j/q)z_j,\qquad
 \mathcal L_V H=-\langle \partial_t(f_t\,df)\rangle=0.
$$
Where also $R>0$, $\alpha(V)=-1$ and $\mathcal L_V\alpha=0$. Thus
$\iota_V d\alpha=0$. Here $V\ne0$ since $V f=-f_t$, so $d\alpha=0$ in two
dimensions. This holds on all of $R>0$ by density. For any $j\ne0$ write
$z_j=u+iv$ (these letters denote real scalar functions in this file), $r=u^2+v^2$,
$du\wedge dv=J\omega$. The infinitesimal rotation of $z_j$ preserves both $r$ and
$du\wedge dv$, hence $Vr=VJ=0$. It follows that
$$
           dh\wedge dR=0,\qquad dr\wedge dR=0,\qquad dr\wedge dJ=0  \tag{8}
$$
on the whole disk by density of $\{W_0\ne0,R>0\}$. Both analytic functions defining
this set are nontrivial, one by the maximum argument and the other by (7). These
identities require no radial derivatives of a Fourier mode inferred from one circle.

## 3. The possible zeros of $R$

At such a point $a_0$ the waveform is constant, so $z_j(a_0)=0$ for all $j\ne0$.

**A mode of rank two.** If some $J(a_0)\ne0$, use $u,v$ for this mode as local
coordinates. On $J\ne0$ the analytic vector
$$
           V_*=(j/q)(v\partial_u-u\partial_v)
$$
is intrinsically specified by its action on $z_j$. It agrees with $V$ where
$W_0\ne0$ by the equation for $Vz_j$. By density $V_* f=-f_t$ for all times and
$\mathcal L_{V_*}\omega=0$ on this open set. Moreover $z_j(Pa)=e^{2\pi i j/q}z_j(a)$,
so $J\ne0$ is invariant under $P$, and uniqueness in the two coordinates gives
$P_*V_*=V_*$. It follows that $\partial_t+V_*$ descends on an open neighbourhood
of the full magnetic line of $a_0$. This line closes since $P^q=1$, and is embedded
using its least period, by uniqueness for a nonvanishing field. The vector just
constructed and $B$ satisfy the pair identities (4), and $V_*=0$ along this orbit
in the section representation. In the normal plane at $a_0$ the flux form is
$$
     \iota_{V_*}\omega=\frac{j}{qJ}(u\,du+v\,dv).
$$
Its derivative at the common zero is a definite form in these coordinates. This
contradicts (N) [a221f893], which applies at this closed orbit whether or not it
is the original axis.

**A mode of rank one.** After a constant complex rotation take coordinates $x=u,y$
centred at the point, with $dv(0)=0$. We claim $v(0,y)\equiv0$. Otherwise its
first term is $a y^l$, $a\ne0$, $l\ge2$. Give $x,y$ weights $l,1$. Since the linear
term in $x$ is absent, the lowest part of $v$ is $a y^l$. Write
$\omega=D(x,y)\,dx\wedge dy$ with $D(0)\ne0$. The lowest parts of $r,J$ are
$x^2+a^2 y^{2l}$ and $la y^{l-1}/D(0)$. Thus the coefficient of $dx\wedge dy$
in $dr\wedge dJ$ has lowest part $2l(l-1)a x y^{l-2}/D(0)$, since higher-weight
terms have strictly higher weight after the same two differentiations. This
contradicts (8). Therefore $r=x^2(1+(v/x)^2)$ with $v/x$ analytic. Replace $x$ by
$x\sqrt{1+(v/x)^2}$ to have $r=x^2$. The second equation of (8) then gives
$R=R(x)$, by first working away from $x=0$.

**All nonzero-frequency modes of rank zero.** In this case $df(a_0,t)=dh(a_0)$
for every $t$, by uniqueness of the Fourier series of the derivatives. At least one
such differential is nonzero by the straight-line obstruction of §1 of the
continuation proof. Use $x=h-h(a_0)$ as a coordinate. The first equation of (8)
again gives $R=R(x)$ near the point.

## 4. Removal and contradiction

In the last two cases $R=x^{2l}D_1(x)$ with $l\ge1$, $D_1(0)>0$, by real
analyticity, nonnegativity and nontriviality. For each fixed nearby $y$ the first
nonzero Taylor coefficient of $f_t$ in $x$, viewed as a function of $t$, has
order $l$. Indeed its square has strictly positive mean, so the first surviving
order in $R$ is twice that order. Consequently $f-h=x^l g$ for an analytic periodic
$g$, by division in $x$ since all lower coefficients are independent of $t$. We
have $\langle g_t^2\rangle=D_1$ and
$$
             \alpha=\frac{\langle g_t\,dg\rangle}{\langle g_t^2\rangle}
$$
off $x=0$, because $\langle g_t\rangle=\langle g_t g\rangle=0$. This formula
extends analytically through the zero. The extensions agree on overlaps by
density of $R>0$ and remain closed by continuity of their first derivatives.
Stokes' theorem on the enclosed disk now contradicts (7). This rules out the
transverse periodic case.
