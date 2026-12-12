# What rank one would require even without an extremum

X140, R21. CLAIM pending review. This strengthens the optional
calculation for [b43e3abd]. The shell, the regular accumulation and
the strict and weak-sign extremum proofs **do not depend** on this
additional argument.

**Theorem.** For a normalized vacuum pair along a closed embedded
axis as in [N](../../lean/statements/N.md), suppose the flux Hessian
has rank one. Then either (57) of [extremum.md](extremum.md) holds
with arbitrary axial shear subject to that rank, or the primitive
has a **nonzero cubic on the null line of the Hessian**. In the
second case its transverse normal form is $\pm X^2+Y^3$ after an
analytic coordinate change and a constant shift. The null line
in physical normal coordinates is the binormal, and the quadratic
of $G$ on it is nonzero. This leaves a possible cusp, without any
existence claim.

First, if $W\ne0$ at an axis point, $u$ is analytic there from the
quotient, and analytic on a tube by extremum.md §3. Then [f27f23fa],
[568b700f] force rotation, so the primitive satisfies the elliptic
equation in degenerate.md §1. Its Hessian has zero trace at a critical
point in the meridional plane and cannot have rank one. Thus $W=0$
along the axis. Rank one is semidefinite, so (10) gives $dG=0$ on
the axis. If $W$ is identically zero on the tube use extremum.md
§§1–2 (only $dG=0$ is needed) to get (57).

Otherwise the analytic periodic coordinates (18) exist by
extremum.md §3, including the proof of the one-period property there,
which uses no extremum. We have $\Psi_2=\alpha X^2/2$, $\alpha\ne0$,
and (19). If the pure $Y^3$ term is nonzero, (18) gives the asserted
quadratic of $G$. The analytic normal form follows by completing
the square in $X$ at its minimizing or maximizing graph $X=O(Y^2)$,
which does not alter the cubic term in the remaining function of $Y$.
The real cube root of its nonzero unit is analytic. The test on
the null line is intrinsic, since the differential is zero and
the Hessian has this line in its kernel.

Suppose henceforth the pure $Y^3$ term is absent. If $G=O(\delta^3)$,
[constant_energy.md](constant_energy.md) already excludes this
rank-one case with no sign condition. Otherwise [mixed.md](mixed.md)
gives (30),(31) with $b\ne0$. Indeed its $b=0$ branch reduces to
$G=O(\delta^3)$ by periodicity. The sign condition (29) may now
fail and even $g=0$ is allowed.

Below are all the changes needed to exclude this system without (29).
The dimension-one case needs one more finite recurrence. In the
two-dimensional case we compare one more order at two of the ends.
At dimension three one extra coefficient and a quadratic resultant
suffice.

## 1. Algebraic trajectory

Use [algebraic.md §§1–2](algebraic.md), with $\alpha b\ne0$.
The finite-time analysis there is unchanged for arbitrary $g$, as
is either of its finite-pole contradictions. At a higher pole of the
time differential, if $m\sim Mv^p$ with $p>1$, the proof there for
$g\ne0$ needs one change when $g=0$. Now $y$ has degree two,
$E\sim y^2$, $S\sim2y^3$, so $S'\sim3yE'$ and $a=o(v^5)$. Thus
$a'=o(v^4)$ whereas the right side has leading term $-by^2/2$ of
degree four. All cases except $p=1,s=-2$ are thereby still excluded.

In this last case, the two leading coefficient equations there hold
without the sign. By the scaling of algebraic.md §3 with factor
$1/M$, take the new limit of $m'$ to be one. In the new symbols
$$
       4\alpha^2-19\alpha+19=0,\qquad G_*=g/b^2=(9-2\alpha)/2 .
$$
Put $z=1/(\sqrt b\,m)$ with either complex square root, and use
$$
 W=z^2 w,\quad Y=z^2 y,\quad v=m'=\alpha+2Y/W,\qquad
 d_j=v(j-z\partial_z),\quad C=c/b,\quad D=d/b^{3/2}.
$$
Here $W$ is a scaled scalar and $D$ a constant. A derivative of
$z^{-j}q$ is $\sqrt b\,z^{1-j}d_jq$.
The constant terms are $W_0=(1-\alpha)^{-2}$, $Y_0=1/(2-2\alpha)$.
Define
$$
 \begin{aligned}
 X&=d_2W/(2W),\quad X_1=d_{-1}X,\quad Y_1=d_2Y,\\
 R&=Y^2+bz^6 X^2,\qquad E_*=R+z^2 W/4,\\
 S_*&=bz^6(XY_1-YX_1)+(E_*+R)Y,\\
 A_*&=-Y[b z^4(d_{-2}X_1+2X X_1)+WX]+bz^4 X d_1 Y_1\\
    &\hspace{2em}+(2bz^4 X^2+W/4)Y_1+3bz^4 X,\\
 H_*&=2E_*^2+z^4W^2/16-(b z^6 X_1-2Y^2)^2-bz^6(Y_1+2XY)^2 .
 \end{aligned}
$$
These give $x=\sqrt b z X$, $E=z^{-4}E_*$, $S=z^{-6}S_*$,
$a=\sqrt b z^{-3}A_*$ by (35) and $H=z^{-8}H_*$. The first two
equations to impose are
$$
 \begin{aligned}
 d_4 E_*-W&=0,\\
 z^2 d_3 A_*-W(Cz^2-Dz-G_*/2)+bz^6G_*/(2W)+R/2+\alpha W Y&=0 .
 \end{aligned}                                                     \tag{77}
$$
At each positive exponent $j$ solve for the two new coefficients
of $Y,W$ in this order of columns. The matrix is
$$
 \begin{pmatrix}
 2Y_0(4-j)+8Y_0^2/W_0 & -1-8Y_0^3/W_0^2\\
 Y_0+\alpha W_0 & G_*/2+\alpha Y_0
 \end{pmatrix},
$$
with determinant $(j-22)\alpha/8+(274-15j)/32$, nonzero for every
rational $j$. Thus only integral exponents occur by induction on
the Puiseux grid.

Finally $B_*=z^3(\mathcal B+k_0)/\sqrt b$ and $N_*=z^2 n'$ are
$$
 \begin{aligned}
 B_*={}&\frac{d_6(H_*/W)}W-\frac{2z^2Y A_*}{W^2}
      -3z^2 C+3z D/2+G_*/2+\frac{b z^6(zD+G_*)}{2W^2}\\
   &-13z^2/8+2R/W+
     b z^6(2X_1/W+2Y_1/W^2+3\alpha X/W),\\
 N_*={}&z^2 h_0-6-(4S_*+8E_*Y+2b z^6)/W^2.
 \end{aligned}
$$
The coefficient of $z^j$ in $d_3 B_*+3N_*/4$ must vanish. By (77)
through order eight the successive coefficients $j=1,4,2,6$ force
$$
 D=0,\quad C=41\alpha/24-1121/192,\quad
 h_0=19\alpha/6-251/12,\quad
 b=4459779\alpha/560896-177679063/6730752 .
$$
But the coefficient at eight is then
$(67803662795\alpha-225081261355)/35336448\ne0$.
All operations are in the quadratic number field above.
[infinite_pole.py](infinite_pole.py) checks the recurrence modulo
$z^9$, both residuals (77), the defining equation of $a$ in addition
to (35), and all four pivots and the contradiction
([output](infinite_pole.txt)). There is no loss from differentiation,
since the Euler derivative preserves the truncation ideal. This
completes the proof of independence of $w,m$.

## 2. A two-dimensional state, with torsion of at most curvature order

In [surface.md](surface.md), write $Y=\deg_w y$ again. The fast
curvature case §1 is unchanged. Consider $Y<1/2$, $X=\deg_w x\le0$,
so $x\sim 2bm$. For $0<Y<1/2$, write $y\sim C(m)w^Y$. By (35) and
the equation for $a'$ at degree $1+Y$,
$$
 L_{1+Y}\big(L_Y C/4-2bm C\big)=-b\alpha C,\qquad
 L_i=\alpha\partial_m+4i b m .
$$
Indeed only $w(y'/4-xy)$ contributes to $a$ there. At $m=\infty$,
the left side has degree $\deg_m C+2$ since $(Y-2)(1+Y)\ne0$,
impossible.

For $Y\le0$ let $C$ be the constant-in-$w$ coefficient of $y$,
possibly zero. At degree one the same calculation yields
$$
 L_1(\alpha C_m/4-2bm C)=c-dm-gm^2/2-b\alpha C .
$$
The algebraic function $C$ has no finite poles by the nonzero
coefficient of $C_{mm}$. It is bounded at every place over infinity
by comparison with the quadratic forcing, so it is constant.
Write $X_0=2bm$, $r_0=X_0^2+C^2$. From $E'=bmw$,
$$
 x=X_0+X_1/w+o(1/w),\qquad X_1=-2\alpha\,\partial_m r_0 .
$$
Indeed $r'=bmw-xw/2$ and the derivation does not raise degree.
Now $\mathcal B=B_0+B_1/w+o(1/w)$ where
$$
 B_0=-P(m)-7bm/8,\qquad
 B_1=3X_1/8+\alpha\partial_m r_0+2C^2X_0+
               b(2m r_0+2m\alpha\partial_m X_0+3\alpha X_0).
$$
Use $H=3w^2/16+wr_0+o(w)$ and $a/w\to-CX_0$.
The coefficient of $1/w$ in $n'$ is $-3C$. Thus at that order
the companion equation is
$$
 0=\alpha\partial_m B_1-2X_0 B_1+2C\partial_m B_0-9b C/4 .
$$
Its coefficient of $m^4$ is $-32 b^4$, a contradiction.

For $Y=1/2$ put $J=C^2$ for $C$ the coefficient of $\sqrt w$ in $y$,
and write $X_0$ for the bounded leading value of $x$. From surface.md
§2 and the constant term of the companion as in energy.md §2, now
with $\delta=\alpha\partial_m$, we have
$$
 \begin{aligned}
 \alpha J_m&=bm-2(J+1/4)X_0,\\
 \alpha^2 C_{mm}/C+4b\alpha-3\alpha X_{0,m}-9X_0^2&=0,\\
 4J(J+1)X_0-bm(2J+7/8)&=\text{a polynomial in }m .
 \end{aligned}                                                     \tag{78}
$$
The last follows by integration since $P$ and the leading $n'$
are polynomial. A finite pole of $J$ would give $X_0$ a simple
pole by the first equation and contradict the third. At a finite
pole of $X_0$, therefore, $J\to J_0=0$ or $-1$. Then
$J-J_0\sim C_0(m-m_0)^p$ with $0<p<1$ by the first equation.
At $J_0=0$ the second derivative ratio has pole order two and
dominates in the second equation. At $J_0=-1$ the dominant term
would be
$\alpha^2 J_{mm}(1/J_0+3/(J_0+1/4))/2$, also impossible.
Thus $X_0$ has no finite poles. It is bounded at all infinities
by the second equation since $C_{mm}/C=O(1/m^2)$. Hence $X_0$ is
constant, $9X_0^2=4b\alpha\ne0$ and $C_{mm}=0$. But no affine $C$
has its square satisfy the first equation, a contradiction.

## 3. The last two-dimensional end

All of surface.md §3 works verbatim except for the final appeal to
(29). At that endpoint $C=-2\alpha\ne0$, $V=3C/2$ and
$g=3b^2/(2C)$. Use the notation $X=X_1(m)$ of that proof. Thus
$$
 \begin{aligned}
 wx&=X+o(1),& X&=5bm/(2C^2)+\text{constant},\\
 y-Cw&=J+o(1),& J&=-3bm^2/(2C^2)+O(m).
 \end{aligned}
$$
Here $J$ is polynomial of degree two and the last $O$ is at
$m=\infty$. There are no corrections of order $w^{-\delta}$
with $0<\delta<1$. Indeed take a first such coefficient $Z,K$
in these two rows. The order $w^{-\delta}$ equation of the energy,
written as $y'=(bmw-2xx'-wx/2)/(2y)$, gives
$V K_m=-2CZ$. The order $w^{1-\delta}$ equations of the companion
and $a'$ give
$$
           4C^4 V Z_m=0,\qquad -C V Z_m=-b C K/2 .
$$
These follow by varying just the leading coefficients displayed
in surface.md, since $m'=V+O(1/w)$ and $w'=O(1)$.
Both corrections therefore vanish.

Write $wx=X+Z/w+o(1/w)$, $y-Cw=J+K/w+o(1/w)$ afresh.
Put $a=w A_1+A_0+o(1)$ and $\mathcal B=wB_1+B_0+o(1)$. Then
$$
 \begin{aligned}
 A_1&=-CX+bm/(8C),&
 A_0&=-CZ-JX-X/(16C)-bmJ/(8C^2),\\
 B_1&=4C^4 X-2bm C^2,&
 B_0&=4C^4 Z+16C^3 XJ-4bm C J+4C^2X-7bm/8-P(m),\\
 n'&=-16C^3 w+N_0+o(1),&
 N_0&=h_0-6bm^2-48C^2J-3C .
 \end{aligned}
$$
For $A_0$ use (35) with $x''=o(1/w)$ since $X$ is affine.
For $B_0$ expand $H=-2y^4+w y^2+3w^2/16+O(w)$ and use the
energy for $y'$. The terms at degree zero in $E'$, $a'$ and the
companion are respectively
$$
 \begin{aligned}
 0&=4C^2 Z+2X(2CJ+1/4)+4C J J_m+V(J^2+2CK)_m,\\
 -b(J^2+CK)/2&=2X A_1+2J A_{1,m}+V A_{0,m},\\
 0&=2X B_1+2J B_{1,m}+V B_{0,m}+3bN_0/4 .
 \end{aligned}                                                     \tag{79}
$$
In the last equation $Z_m$ has constant nonzero coefficient, and
the rest is polynomial of degree at most two. Thus $Z$ is polynomial
of degree at most three. Now the middle equation gives
$K=-J^2/C+O(m^2)$, so the first gives
$Z=21b^2m^3/(8C^5)+O(m^2)$. Then $B_0=-171b^2m^3/(4C)+O(m^2)$,
and the coefficient of $m^2$ in the last row is $-1015 b^2/8$,
impossible. The full coefficient equalities for this step are
checked directly from (30),(31) by [no_sign.py](no_sign.py),
[output](no_sign.txt).

This proves $w,m,E$ independent as in surface.md §4.

## 4. Dimension three

[dimension.md §3](dimension.md) now explicitly gives the coefficient
of $z$ that handles $g=0$ too. The proof of the upper bound needs no
other change. In [energy.md](energy.md) the only use of (29) is at
the end of §2. There we must exclude $\alpha g=3b^2$.

Use the quadratic companion equation of that section after (43),
at $m=\infty$ with $J$ generic. At $J=0$ its leading coefficient
in $x_0$ is 24, so this coefficient is nonzero generically. The
other coefficients have degrees in $m$ at most one and two as
appropriate. Hence write $x_0=b m L+o(m)$, allowing $L=0$. Put
$$
 V=1-2(J+1/4)L,\qquad
 T=\frac{-4+4L-(128J^2+1)L^2}{4J(16J+1)} .
$$
These are the leading values of $(\delta J)/(bm)$ and
$(\delta x_0)/(b^2m^2)$. Therefore $V\,dL/dJ=T$, since at this
degree $\delta$ acts on coefficients by $bm V\partial_J$.
At degree two in $m$ the terms with $g$ and $n'$ cancel, giving
$$
 P_*=4J(J+1)T+[4(2J+1)L-2]V=0,\qquad
                V\partial_J P_*+T\partial_L P_*=0 .
$$
There is no common root over the algebraic closure of $\mathbb C(J)$.
At $J=1$ the resultant in $L$ of these two expressions is
$-168590283768/1419857\ne0$ with degrees two and three, their upper
bounds for generic $J$. This computation, also in no_sign.py, proves
nonvanishing as a rational function, with no specialization of any
profile constant. [bounded.py](bounded.py) checks the corresponding
full resultant separately. All of energy.md §§3–4 and
[angle.md](angle.md) use neither the sign nor nonvanishing of $g$.

This proves the theorem. It gives no restriction here on a nonzero
cubic on the null line, or on rank zero or indefinite Hessian in
the absence of an extremum.
