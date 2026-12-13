# The fast point of the transverse system

**CLAIM.** Use the real profiles and the four equations of
[disk.md](disk.md) in the transverse case. In the two-dimensional
orbit-closure test of [X153](../X153/fast.md), the same fast equilibrium
(F) cannot be reached by the proposed angular branch. On an algebraic
moving curve, a fast pole requires
$$
 D_4=0,\qquad c_{30}=1/6-3d/8,\qquad d\in\{0,-7/8\},
 \qquad X=O(k^{-3}),\quad T=O(1).                         \tag{F1}
$$
These restrictions include the case of flat residual minimum.

## Setup for the two applications

Write $K=k^2$, $z^2=-4/K$, $\mathsf X=zX$, $V=z(p-X)$,
$U=zT$. Take the fast constant terms $(0,1,0)$, choosing the sign
of $z$ accordingly. Put $\Delta=-D/(p-X)$. Then $\Delta z=z$,
$$
 V(1-\Delta)\mathsf X=\mathsf X^2-z^6/16-z^3U/2 .
$$
For the normalized $i$th arclength jets $z^{1+i}D^if$, iterate
$V(i+1-\Delta)$ starting at $\mathsf X+V$ for $p$, $U$ for $T$.
Use $z^{4,5,5,7}$ on $Q,C,M,N$ respectively. All powers are nonnegative.
The first three equations (Riccati, $Q,C$) at an exponent $r$ have
the following coefficient matrix for the three unknown jets in the
indicated order:
$$
 \begin{pmatrix}
 1-r&0&0\\
 8(r-1)^2/3&8(r-1)(r-2)/3&0\\
 0&0&(r-1)(r-3)(r-4)
 \end{pmatrix}.                                             \tag{F2}
$$
It depends only on the highest weights for $k,X,p,T,D$ of weight one,
the same as [X153](../X153/fast.md). For the curve this shows that no
nonintegral Puiseux power occurs, by taking the first one.

For the surface, use the positive grading construction of
[X153 Lemma F](../X153/fast.md#grading-at-the-fast-point).
Here are the precise hypotheses used from that argument.
The compact chart uses
$x=X/p$, $v=T/p$, $a=DG/(2Gp)$, $b=(pDT-TDp)/(Gp)$,
$s=D(pb)/p^2$, $c=1/p$, $Y=K/G$, and
$\ell=c^2/(Y(1+v^2))$. At $(x,v,a,b,s,c,Y)=(0,0,1,0,0,0,-4)$
the field $\Delta$ has eigenvalues $1,1,1,1,2,3,4$ with the first
semisimple. The parameter $z=c\sqrt{-4/(Y(1+v^2))}$ has unit
quotient $z/c$ with value one. On the irreducible completed surface
branch the coordinate $z$ does not vanish identically. As in X153,
the compatible generalized eigenspaces of $\Delta$ on finite quotients
give a graded domain. Coefficients of weight $r$ divided by $z^r$
belong to its degree-zero fraction field, of transcendence degree one.
The derivation $\mathcal N=\Delta-\mathrm{Euler}$ is nilpotent on
each homogeneous piece and kills $z$. Use the formal polynomial
$\exp(w\mathcal N)$ on each coefficient, so an exponent $r$ carries
$r+\partial_w$. All degree-one coefficients are constant in $w$.
In (F2), polynomial solutions without resonances are unique, with
no increase in the degree in $w$. At a simple resonance there is one
constant of integration and the log degree can increase by one.
The curve application uses the same tests with every log derivative
zero. This allows a single computation for both.

## A new degeneracy and its exclusion

Write $A=\mathsf X_1$, $t=U_1$, $Z=V_2(0)$, $R=U_3(0)$,
$H=U_4(0)$, where the argument is $w$. Row subscripts denote the
order in $z$ after the above normalizations. From $N_1$ obtain
$V_1=0$. At order two
$$
 \mathsf X_2=-A^2,\qquad U_2=0,\qquad V_2=Z+(d+4)A^2w/2,
 \qquad N_2=16d A^2/5 .
$$
At order three the coefficient of $w$ in $N_3$ is $16(d+4)A^3/3$.
Hence $A=0$ and $M_3=-24D_4$ implies $D_4=0$. The Riccati row
then makes $\mathsf X=O(z^4)$. Put
$$
 h_*=(4-9d-24c_{30})/8,\qquad U_3=R+h_* w .
$$
The old nonzero-frequency comparisons at $A\ne0$ no longer apply.

The following eliminations use exact polynomial identities.
Write $I=I_2$ and $P$ for the pressure derivative in the disk
(`I6` in [vfast.py](vfast.py), to leave X151's automatic
pressure substitution inactive). Then
$$
 \begin{aligned}
 N_4-16M_5/15&=32 h_* (9 I-3P+t)/15,\\
 \partial_w M_5&=12 h_* (3I-P+t),\\
 J_7&=M_7-8ZM_5/3,\qquad
 \partial_w J_7=h_*(34d+48c_{30}+16),\\
 L_6&=N_6-32 M_7/15-16Z M_5/15 .
 \end{aligned}
$$
Thus if $h_*\ne0$ then $P=3I$, $t=0$ and
$c_{30}=-(34d+16)/48$. Now $75L_6=512d^2+1415d+1008$,
impossible over the reals by its negative discriminant. If
$h_*=0$ then $15L_6=d(8d+7)$. This proves (F1) for the curve.

We still have to exclude a nonconstant angular branch on the surface.
For both surviving $d$, $J_7$ is affine in $R$ with coefficient
$16d+24\ne0$. Solve it and then use $M_5$ for $Z^2$ with pivot
$24$. This gives expressions
$$
 R=R_0(t,Z),\qquad Z^2=Z_2(t,Z)
$$
with $Z_2$ of degree at most one in $Z$ and weights at most three
and four respectively for $t,Z$ of weights one and two. All parameters
in the expressions are constants. The coefficient of $H$ in $M_6$
is $12(7I-2P+4t)$ and its remaining term is constant.

Suppose $t$ is transcendental. At a pole of $t$ in the degree-zero
field the monic equation gives $Z=O(t^2)$, and $M_6$ gives
$H=O(t^{-1})$. Replace $R$ in $N_8,M_9$ and reduce by the monic
equation. Assign $H$ weight $-1$ and the earlier weights to $t,Z$.
Both residuals have weight at most five. The weight-five parts $A_1,A_2$
are linear combinations of $t^3 Z,t^5$. Directly
$$
 \frac{A_1\partial_Z A_2-A_2\partial_Z A_1}{t^8}=
 \begin{cases}
 1410461/302400,&d=0,\\
 80846528573/241920000,&d=-7/8.
 \end{cases}
$$
Division by $t^5$ and reduction at the pole would force both linear
forms in the residue of $Z/t^2$ to vanish, a contradiction.
Thus $t$ is constant, and so too are $Z$ and $R$ by their equations.
All comparisons through order nine use degree at most $\lfloor r/3\rfloor$
in $w$ after order four. This suffices by products and the nonresonant
pivots, with $U_4$ allowed affine dependence on $w$.

Finally on an invariant curve of the section $c=0$ at (F) where
$v$ is nonconstant and $\Delta v/v$ tends to $1$ or $3$, the leading
term of $U=(z/c)v$ has that same eigenvalue. Projection to the
corresponding generalized degree on the completed curve is nonzero,
by considering the finite quotient through that term on its normalization.
But both homogeneous parts $zt,z^3R$ vanish there, because $t,R$
are constants and $z$ vanishes on the curve. This proves the angular
branch exclusion required by X153's surface argument.

Reproduce the algebraic identities with

~~~sh
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/vfast.py
~~~

[Verifier](vfast.py) · [transcript](vfast.txt). The polynomial logarithm
jets use [X153's implementation](../X153/fast_space.py) with the
rank-one Riccati correction and (2) as source.
