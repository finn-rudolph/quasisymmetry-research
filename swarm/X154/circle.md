# A circular axis suffices for formal rotation

**CLAIM, written proof, internally checked.** In the actual angular
setting of [the brief](BRIEF.md), assume just that the magnetic axis
is a Euclidean circle. Then the free generator $K$ agrees to infinite
order there with the corresponding Euclidean rotation $R$, oriented
to agree with $K$. This includes all ranks of the primitive Hessian
and a possible genuine angular defect. The argument is independent
of the earlier axis-constraint lanes. It is an alternative to using
the polar and nonpolar formal inductions of S6 where they apply.

This does **not** deduce that an arbitrary core is a circle.
Combining with the continuation results of this lane gives actual
local symmetry once the circle has been obtained.

## Setup

Use [S6 Appendix C](../../rounds/R22/strategy/strategy.tex#L732)
and [Q5 §§1–3,5](../../rounds/R22/strategy/REVIEW.md). The axis
strength is constant, $A=B\cdot K$ is constant on the core, and
$K$ is tangent to the field there. Thus the angular speed of $K$
on the circle is constant. Its least period is $2\pi$, so $K=R$
in **value** on the circle. Normalize the major radius and the
core field strength to one, orienting $B$ along $R$ by reversal
if necessary. Work in cylindrical coordinates
$R=\partial_\phi$, $x=\rho-1$, $y$ vertical. All vector components
are physical components in the rotating orthonormal frame
$(e_\rho,e_\phi,e_y)$. Subscripts on scalar functions below denote
partial derivatives.

If an open interval of zero relative phase speed occurs arbitrarily
nearby, Q5 §3b and §5c already give a rotational shell and propagation
along the regular interval where $A\ne0$. The rotation obtained
agrees with $R$ by its values on the core, since an affine Killing
field vanishing at three noncollinear points is zero. We may therefore
assume that $d\Psi\ne0$ on a dense set. As in
[cylindrical.md](cylindrical.md), the smooth function
$$
 n=\langle (\operatorname{curl}B)\cdot B/F\rangle_K-
                                 (\operatorname{curl}B)\cdot B/F
$$
satisfies
$$
 B n=0,\quad \langle n\rangle_K=0,\qquad
                (\mathcal L_{K-R}g)(B,\cdot)=-n\,d\Psi       \tag{80}
$$
by the angular equations on $d\Psi\ne0$ and continuity. Here
$g$ is the Euclidean metric. In particular $n$ vanishes on the
core, since $B$ and $K$ have the same direction there.

Put $(u,b,Z)=K-R$, $s=B_\rho/B_\phi$, $q=-B_y/B_\phi$.
Order $O_j$ in this file means vanishing in transverse Taylor degrees
below $j$, smoothly around the circle. We have $s,q=O_1$ and
$d\Psi=O_1$. The meridional rows of (80) are exactly
$$
 \begin{split}
 b_x-b/\rho+u_\phi/\rho
   &=q(u_y+Z_x)-2s u_x-n\Psi_x/B_\phi=:T_1,\\
 b_y+Z_\phi/\rho
   &=-s(u_y+Z_x)+2q Z_y-n\Psi_y/B_\phi=:T_2.                 \tag{81}
 \end{split}
$$
Equality of the crossed derivatives of $b/\rho$ gives
$$
 \partial_\phi(Z_x-u_y-2Z/\rho)
     =\rho^2\{\partial_x(T_2/\rho)-\partial_y(T_1/\rho)\}.     \tag{82}
$$

## First order, without assuming rotational linear data

Suppose $K-R=O_m$ and $n=O_{m-1}$, first with $m=1$ and in fact
$n=O_1$. Then $T_1,T_2=O_m$, so the homogeneous term $b_m$ is zero
by (81). The azimuthal row of (80) gives
$u+b_\phi=O_{m+1}$. Indeed the two mixed strain components are
$O_m$ by (81) and are multiplied by $s,q$. Further
$\Psi_\phi=-(K-R)\Psi=O_{m+1}$ since $K\Psi=0$.
Thus $u_m=0$. Finally divergence gives $\partial_y Z_m=0$.
Write $Z_m=f(\phi)x^m$. The mean of $f$ is zero. For $m=1$ the
linearized transverse action is $\dot x=0$, $\dot y=f(\phi)x$,
$\dot\phi=1$ on the core and it returns identically. For $m\ge2$
use the degree-$m$ term of the same return. Inserting the varying
position into a homogeneous term of degree $m$ changes only higher
orders since the entire displacement starts in degree $m$.

Write the linear ratios as
$$
           s_1=a x+\beta y,\qquad q_1=c x+a y ,
$$
initially with coefficients depending on $\phi$. Here $s_{1,x}=q_{1,y}$
by $\operatorname{div}B=0$ and constant $B_\phi$ on the core.
For $m=1$ equation (82) in degree zero gives
$$
                          f'=-2a(\phi) f .
$$
The defect has no term there since $n=O_1$. A real solution is zero
or has a strict sign. The mean kills it. We now have $K-R=O_2$.
Since $B$ is tangent to the core, $[K-R,B]=O_2$, so
$[R,B]=O_2$ by commutation. Consequently $a,\beta,c$ are **constant**
in $\phi$. Also $\nabla\Psi=B\times K$ gives
$(\Psi_x,\Psi_y)_1=(q_1,s_1)$.

## Higher orders and the resonant defect

For $m\ge2$ induct on the pair $K-R=O_m$, $n=O_{m-1}$. The
argument preceding the first-order calculation gives $b_m=u_m=0$,
$Z_m=f(\phi)x^m$ of zero mean. Write $p=n_{m-1}$ for the homogeneous
polynomial of the indicated degree, unrelated here to pressure, and
put $L=s_1\partial_x-q_1\partial_y$. By (80)
$$
            (\partial_\phi+L)p=0,\qquad \langle p\rangle_\phi=0 .
$$
The mean follows from $K-R=O_2$. The degree $m-1$ of (82) gives
$$
 \partial_\phi p
    = m\big\{(f'+(m+1)a f)x^{m-1}
                         +(m-1)\beta f x^{m-2}y\big\}.        \tag{83}
$$
Indeed the strain contribution to its right side before rearrangement
is $-m f\{2 a x^{m-1}+(m-1)s_1 x^{m-2}\}$. The defect gives
$-\partial_x(s_1 p)+\partial_y(q_1 p)=-L p=\partial_\phi p$.

Work in any nonzero angular mode, with $l=i k$, $k\in\mathbb Z$
nonzero. If $\beta=0$, $L$ is triangular on real homogeneous
monomials with real diagonal entries. Thus the mode of $p$ is zero
and then so is that of $f$ by (83). If $\beta\ne0$ and $m\ge3$,
(83) makes the mode of $p$ vanish at $x=0$. But it is an
eigenpolynomial of $L$, and the real flow of $L$ sweeps an open
set from the line $x=0$ near $(0,1)$, by $s_1(0,1)=\beta\ne0$.
It vanishes identically. Again (83) kills the mode of $f$.
For $m=2$ a nonzero mode of $f$ would require the linear polynomial
$(l+3a)x+\beta y$ to be killed by $l+L$. The $y$ coefficient after
application is $2\beta(l+a)\ne0$. This also kills the mode of $f$,
then the mode of $p$.

All modes vanish, so $K-R=O_{m+1}$ and $n=O_m$. Induction proves
formal rotation and flatness of the defect. The proof never assumes
that a closed-line contribution at a nonzero resonance is a profile.
