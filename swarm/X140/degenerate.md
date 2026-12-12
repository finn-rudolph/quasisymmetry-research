# Strict primitive extrema and degenerate labels

X140, R21. Written proof, CLAIM pending review. This verifies the extra reduction
proposed in [S5](../../rounds/R21/strategy/strategy.tex) and gives it directly for
pairs. See [moment.md](moment.md) for notation and the first moment.

## 1. The pair reduction

Let $(B,u)$ be a [pair](../../lean/statements/N.md) along a closed embedded
$\Gamma$, and let $d\Psi=(B\times u)^\flat$. Suppose $\Psi$ has a strict transverse
extremum on $\Gamma$, meaning that after subtracting the axis value the primitive
has a strict sign off the axis in a tube. We make **no** assumption of a smooth
definite defining function. The following reduction applies also to [b43e3abd].

* The field $u$ and $\Psi$ are analytic near $\Gamma$, and the $u$-flow closes
  there after one axis period.
* The normal Hessian of $\Psi$ must have rank one. In unit axis speed its
  quadratic part is $\alpha k^2 a^2/2$ in physical Frenet coordinates for a
  constant $\alpha\ne0$ with
  $\alpha=-2\langle\tau/k^2\rangle_L$. Thus the linear magnetic return is a
  nontrivial shear, excluding in particular planar axes.

Here $\langle\cdot\rangle_L$ denotes arclength average over the axis. This is a
necessary condition. It gives no existence assertion for the remaining data.

**Analyticity and period.** Use (10) of the moment proof, in particular $dF\ne0$
on the axis. Scale to unit axis speed. The potential now has period equal to the
axis length $\mathcal L$. On a local potential section use the flow of $B/F$ as
in (1) of [continuation.md](continuation.md), for bounded times around the
axis. We may shrink the initial disk at will. Since $uF=0$, $[u,B]=0$ and
$u\chi=1$, write $u=\partial_t+V$ with $V$ independent of $t$,
$\operatorname{div}_\omega V=0$, $f_t+V f=0$, $d\Psi=\iota_V\omega$.
Choose analytic coordinates $x=(f(\cdot,0)-1)/2,y$ centred on the section with
$\omega=dx\wedge dy$. Then $V^x=-f_t(\cdot,0)/2$ is analytic and
$\partial_y V^y=-\partial_x V^x$.

For some small $t$, $f_y(\cdot,t)$ is not identically zero. Otherwise $V^x$
depends only on $x$ and vanishes on $x=0$ since $V(0)=0$. This would make
$\Psi$ constant on $x=0$. Fix such a time. On a horizontal line where $f_y$
is not identically zero, $V^y=-(f_t+V^x f_x)/f_y$ extends analytically by
one-variable division since $V^y$ is continuous. Now integrate its analytic
$y$ derivative from that line to deduce analyticity near the origin. This
argument works around the entire axis.

The time-$\mathcal L$ return of $u$ to the disk preserves $x$ and $\omega$.
It is therefore $(x,y)\mapsto(x,y+g(x))$ locally. It also preserves $\Psi$,
so $g$ vanishes near zero. Indeed, choose two concentric closed disks in the
chart with the smaller mapped into the larger, and a positive bound below
for $|\Psi-\Psi(0)|$ on the intervening compact annulus. Every point in the
smaller disk with value below that bound stays there under iteration, which
forces $g(x)=0$ for every sufficiently small $x$. This proves the one-period
assertion. No return type of $B$ was assumed.

Transport these area coordinates by $u$, writing them as $X,Y$ from now on.
They descend to the tube, and $F dV=dt\wedge dX\wedge dY$ since $u$ preserves
both factors on the left. The exact equations in these coordinates are
$$
 u=\partial_t,\quad F=1+2X,\quad \Psi=\Psi(X,Y),\quad
 B=F(\partial_t-\Psi_Y\partial_X+\Psi_X\partial_Y),\quad
 G=-2F^2\Psi_Y .                                                   \tag{18}
$$
The formula for $B$ follows by contracting the volume form with $B,u$.

**The Hessian.** If $W\ne0$ at some axis point, [f27f23fa] and [568b700f]
force $u$ to be a rotation about the axis of a circle. These are the closed
$W\ne0$ theorems, exact and ACCEPTED. Their $C^2$ interface holds by the
analyticity just proved. In cylindrical coordinates with $u=c\partial_\phi$,
$\Psi_R=-cR B_z$, $\Psi_z=cR B_R$ and $\Psi_\phi=0$. Thus
$\Psi_{RR}+\Psi_{zz}-\Psi_R/R=0$ by vacuum, impossible at a strict extremum
by the strong maximum principle. Hence $W=0$ throughout the axis. By (10),
semidefiniteness makes the Hessian annihilate the binormal, as $Z=2k e_2$.
Here $k>0$ by the argument for $dF\ne0$ in §1 of the moment proof. In
particular $dG=0$ there. The only possible quadratic term of $\Psi$ is
$\alpha X^2/2$ with $\alpha$ constant, possibly zero at this stage, since
$dX=k e_1^\flat$ on the axis.

Write the linear parts of $X,Y$ as
$$
            X_1=ka,\qquad Y_1=b/k+m(L)ka.
$$
The coefficient of $b$ follows from $dX\wedge dY$ being unit normal area on
the axis. The variational equation (15) needed only $dG=0$, so
$B(Y)=F\Psi_X$ to degree one in (18) gives
$$
                      m'=2y/w+\alpha.                             \tag{19}
$$
The frame and the coordinates are periodic, hence $m$ is periodic. This proves
the claimed formula for $\alpha$. We show next why $\alpha=0$ is impossible.

## 2. The companion moment when the Hessian vanishes

Suppose $\alpha=0$. Analyticity and a strict extremum imply that $\Psi$ has
a first nonzero term of even degree $d\ge4$. Thus $G=O(\delta^{d-1})$ and
all identities of §2 of the moment proof apply, with $E$ constant. In the
notation of that proof set
$$
 \nu=1/w,\qquad j=(m^2+\nu^2)/2,\qquad
 H=2E^2+w^2/16-p^2-q^2,\qquad T_0=\nu H-m S',\qquad
 J_1=e_1/k-m J .
$$
In particular $H$ is exactly X62's expression with
$p+iq=(x+iy)'+2iy(x+iy)$. We derive
$$
                 D_{J_1}(\Delta G/4)=-4T_0'.                      \tag{20}
$$

Indeed $D_L J_1=A J_1-2e_0$ by (19) with $\alpha=0$, so
$$
 D_{J_1}(\Delta G/4)=(D_{J_1}V)'+2V'+D_{J_1}U.
$$
For $D_*=D_{e_1/k}$ and with $a,b$ denoting the two third-jet entries of §2 of
the moment proof in the next display only, symmetry and zero trace give
$$
 \begin{aligned}
 k C_1&=\begin{pmatrix}
 2wx&k(2w-p)&-kq\\k(2w-p)&-b-2wx&a\\-kq&a&b
 \end{pmatrix},\\
 D_* V&=4\nu\{w(2w-p+x^2)+xb-ya\},\\
 D_* U&=3\{(2r+p)'+2xp-4wx\}.
 \end{aligned}
$$
These are the traces with $2A/w$ and $3A^2/w$ respectively. Substituting the
entries, using $xp+yq=r'/2$, $xq-yp=S-wy/4$, gives
$$
 D_* V+2V+9r+3p-6w
   =27E-4\nu H-\nu(8xE'+2E'')=27E-4\nu H .
$$
For clarity, in $xb-ya$ the differentiated part is
$-xr'-r''/2+p^2+q^2-2y(xq-yp)$ and the remainder is
$-2r(r+p)+2wy^2$. Also $D_J U=3(wy)''$ by (13), so
$$
 D_{J_1}U=3(3r+p-2w-m(wy)')'
$$
by $m'=2\nu y$, $(wy)'=wq$ and $2xp+2yq=r'$. Substituting
$D_J V=-4S'-3(wy)'$ cancels the terms in $m(wy)'$ and gives (20).
The expression for $H$ and all these equalities are regular at $r=0$.

## 3. The exact input to X62

By (18) the physical cubic of $G$ is
$$
 G_3=A_3 X_1^3+B_3 X_1^2Y_1+C_3 X_1Y_1^2+D_3 Y_1^3
$$
with constant coefficients. At this order $D_J,D_{J_1}$ act as
$\partial_{Y_1},\partial_{X_1}$ respectively, and the planar Laplacian is
$w(\partial_{X_1}^2+2m\partial_{X_1}\partial_{Y_1}+2j\partial_{Y_1}^2)$.
Tangential third-derivative terms vanish as in §3 of the moment proof. Thus
(14),(20) read
$$
 \begin{aligned}
 \nu S''&=-(2B_3+4mC_3+12jD_3)/16,\\
 \nu T_0'&=-(6A_3+4mB_3+4jC_3)/16 .
 \end{aligned}                                                    \tag{21}
$$
In [X62's reduced equations (1)](../X62/lane/result.md) take $u=\nu$,
$a=S'$, $T=T_0$, $d_{FG}=C_3/4$, $d_{GG}=3D_3/4$. Then
$$
 C=\nu S''+d_{FG}m+d_{GG}j=-B_3/8,\qquad
 K=\nu T_0'-2mC+d_{FG}j=-3A_3/8 .
$$
Thus $E,C,K$ are constant, $m'=2\nu y$, and $k,y,m$ are periodic. This is
exactly the periodic system in [409e2084] with $a_F=a_G=0$, including stops.
Equivalently the bridge above X62's (1) and immediately below it gives the
original equations with $I=a_{FFF}=0$. We use the accepted periodic theorem
[X62 review, verdicts 6–7](../X62/REVIEW.md), which forces a circle. This is
a direct substitution into that theorem. The fact that its original motivation
was a singular limit is immaterial here.

## 4. Excluding the remaining zero Hessian on a circle

For this circle $G=O(\delta^{d-1})$. The harmonic leading-term argument (17)
implies that the potential differs from the unit-speed azimuthal potential by
terms of degree at least $d$. Call the term of degree $d$ $P_d$, allowing zero.
In physical Frenet coordinates the leading normal polynomial $\Psi_d$ of the
primitive is independent of $L$, since $B\Psi=0$ and the normal velocity of
$B$ is $O(\delta^{d-1})$. It is nonzero and of one sign, by (18) and the
invertibility of the transverse coordinate map.

Use $u=(B+\nabla\Psi\times B)/F$. In the circular Frenet tube its normal
velocity to degree $d-1$ is
$$
             \nabla_{a,b}P_d+(\partial_b\Psi_d,-\partial_a\Psi_d).
$$
Its $L$-velocity is $1+O(\delta)$, so the displayed expression is unchanged
when using $L$ as time. The displacement after one turn to degree $d-1$ is
the integral of this polynomial at the initial transverse point. Indeed the
transverse change during a bounded time is $O(\delta^{d-1})$, so substitution
in that polynomial costs $O(\delta^{2d-3})$, which has higher degree. This
displacement vanishes by the one-period result of §1. Taking planar curl gives
$\mathcal L\Delta_{a,b}\Psi_d=0$, impossible for a nonzero homogeneous
harmonic polynomial of one sign and positive degree. This excludes the zero
Hessian and proves the reduction.

## 5. Consequence for a shell or accumulation

The recovered pair of [continuation.md](continuation.md) has a strict primitive
extremum whenever the selected family is transverse and irrational radii are
dense. It therefore must have the rank-one form above if it exists. In particular
the **supplied** foliation cannot admit a definite label, since a nontrivial shear
cannot preserve a positive definite form. If $\oint\tau/k^2=0$ this case is
excluded even without that label. If the axis has any zero of curvature it is
already excluded by (10) and invariance of $dF$. None of this requires using a
formal small-$W$ limit of the nondegenerate theory.
