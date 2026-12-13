# Both early harmonics can close at P4

**CLAIM, analytic proof with exact internal checks.** This answers the second part of [X164 question 2](../X164/REVIEW.md#open-questions-and-next-steps). There are real P4 data with a **spatially closed embedded axis and active quadratic transport at zero pressure slope**. All pressure derivatives can be set to zero there. There are also real P4 data with a closed embedded axis and **active first transport at nonzero pressure slope**. Both statements hold for every sufficiently large integer number of intrinsic repeats. In particular one can use closed axes to see the importance of the additional P5 equations. No exact equilibrium is constructed.

The mechanism is a helix whose frame makes an integral number of turns per repeated segment. Its translation is nonzero. A perturbation makes the two endpoint normal lines of a half segment intersect at a large distance. The return rotation can then have arbitrarily large finite order. The argument works with first and second variations, without numerical integration or a rank assertion at a singular return.

## 1. Two families passing the disk equations

Use [X164's real P4 test](../X164/REVIEW.md#verdicts), with zero shear, $B_0=\eta=1,I_0=0$, mean gauge and $c_{03}=0$. Set
$$
 t=nl,\quad n>0,\quad u=1/n,\quad r=I_2/n,\quad
 A=\sqrt{1+e^2},\quad K=k^2=A+e\cos(bt).
$$
Here $e$ will be small positive. We extend the formulas analytically through $e=0$ to take variations. The cell length in $t$ is $2L=2\pi/b$. All unlisted transported additions vanish.

**Second pair, $b=2$.** Take the matched conic of [X164](../X164/controls.md#the-two-tests-on-one-conic) with
$$
 \sigma=-e\sin(2t)/K,\qquad \tau/n=r-1/K,\qquad
 (a_{22},b_{22}^{\rm osc})=\frac n4(1-2An^2r^2)(K\sigma,K-A).
$$
The P4 solve gives $\mathrm{pp}/n^2=e^2r^2 n^2+2r-A/2$. Take
$$
          r=A/(2+\sqrt{4+2 e^2 n^2 A}).
$$
This solves $\mathrm{pp}=0$ including at $e=0$. Our free parameter is $u$. At the reference value $u_0=\sqrt{55}/4$ the amplitude factor $1-2An^2r^2$ tends to $1-2/55\ne0$.

**First pair, $b=1$.** Use the negative half-frequency branch from [the examples](examples.md), now letting $r$ vary, with
$$
 \sigma=e\sin t/K,\qquad \tau/n=r-3A/2+1/(2K),\qquad
 (a_{11},b_{11}^{\rm osc})=n v(-K\sigma,K-A).
$$
Take
$$
 D_*=7A(3A-2r)^2+81A+108r,\quad u^2=D_*/56,\quad
 r_0=(11+\sqrt{247})/21 .
$$
Our free parameter is $r$. By [X152's conic lower solve](../X152/check.py#L260) at $\Omega/n=-1/2$ with $U_1=0,V_1=nv$, the second pair is zero. The remaining rows are $[2,0]C_{32}/n=D_* n^2/8-7$, fixed above, and the affine equation $[0,0]Q_3/n^2=H+Jv$ after this substitution. Use $v=-H/J$. Here and below the two brackets are coefficients of $k^i\sigma^j$ as in [the direct check](examples.md#direct-checks). The other profile values are exactly the triangular solve there, with $I_2=rn$.

To verify the nonzero conditions, [helix.py](helix.py), [output](helix.txt) check the two input families with the X152 and Q5 recurrences. At $A=1$ and modulo the irreducible polynomial $21r^2-22r-6$ of $r_0$ the values are
$$
 H=(16r-21)/4,\qquad J=(726-152r)/(160r/3+152),\qquad
 \mathrm{pp}/n^2=2r-7/2.
$$
All are nonzero at the positive root. The remaining denominators are units near it by $D_*>0$ and the monomial pivots in $A,n$. All profile functions are analytic there. In particular the first pair is active for $e>0$ small.

For either family Riccati and the common clock transport hold directly by the conic formulas. At $e=0$ we only use limits of these identities. No coefficient separation at the constant solution is needed.

## 2. Make the normal lines coplanar

Use the half-turn construction in [X31](../X31/closure_proof.md#dimensionless-equations-and-closing-map). Let $Y$ be spatial position multiplied by $n$ with $Y(0)=0$, and $F=(T,N,B_f)$ the Frenet frame with $F(0)=I$. A prime is $d/dt$, and $[a]$ denotes the skew matrix for $a\times$. Thus
$$
 Y'=T,\qquad F'=F[\omega],\qquad \omega=(\tau/n,0,u\sqrt K).
$$
All solutions depend analytically on the parameters on compact time intervals. Both Frenet coefficients are even about $0,L$. By uniqueness, a spatial half-turn about each corresponding normal line maps the curve to itself with time reversed about that point. The product in the order $0$ then $L$ advances time by $2L$, including the corresponding frame return.

Put $N_0=(0,1,0)$, and set $\lambda=u$ for the second pair and $\lambda=r$ for the first. Solve
$$
 f(e,\lambda)=Y(L)\cdot(N_0\times N(L))=0 .
$$
At $e=0$ write $h=r-1$, $W=\sqrt{h^2+u^2}$, $d=(h,0,u)/W$ and $a=d\times N_0=(-u,0,h)/W$. The frame is the rotation about $d$ by $Wt$. Hence
$$
 f(0,\lambda)=L h\sin(WL)/W .
$$
At the reference parameters $W=2$ in both families. Indeed at $b=2$, $r=1/4$ and $u_0^2=55/16$. At $b=1$,
$W^2=4+(21r^2-22r-6)/14$. Thus $\sin(WL)=0$, $h\ne0$, and $dW/d\lambda\ne0$. The equation for $f$ has nonzero $\lambda$ derivative here. There is an analytic solution $\lambda(e)$ near zero by the implicit function theorem.

## 3. The two lines separate in direction

It is essential to show the normal lines are **nonparallel** for $e>0$. Write $s=\cos(WL)=\pm1$ and keep $d,a,h,u,W$ in this section at the reference helix. Denote its frame by $F_0$. For variations of $\omega$, the spatial perturbation frame $R=FF_0^\top$ solves
$$
 R'=R[F_0(\omega-\omega_0)],\qquad R(0)=I .
$$
In particular a first variation $\omega_1$ gives a rotation vector $g_1=\int_0^L F_0(t)\omega_1(t)\,dt$. The change of $N(L)$ is $s g_1\times N_0$, with $d$ component $-s g_1\cdot a$. Any change of the scalar parameter alone at the reference point has zero $a$ component in $g_1$, since $N(L)=\cos(WL)N_0+\sin(WL)a$ at $e=0$.

**Second pair.** At fixed $u$ the first change of $\omega$ is $(1,0,u/2)\cos(2t)$. Thus
$$
             g_1\cdot a=\frac{u(-1+h/2)}W\int_0^{\pi/2}\cos^2(2t)\,dt\ne0 .
$$
This persists along $\lambda(e)$ by the preceding observation.

**First pair.** At fixed $r$ both $u$ and $A$ are even in $e$. Here $\omega_1=(-1/2,0,u/2)\cos t$. On $0\le t\le\pi$ set
$$
 D_1=\frac{u^2-h}{2W},\qquad E_1=\frac{u(1+h)}{2W}.
$$
Both are positive at the reference root. Thus
$$
 b_1(t)=F_0(t)\omega_1(t)
      =\cos t\{D_1d+E_1(a\cos 2t-N_0\sin 2t)\}.
$$
Its integral is parallel to $N_0$. Consequently the entire first change of $N(L)$ at fixed $r$ is zero, $f_e=0$ and $\lambda'(0)=0$.

At second order use coefficients of $e^2$, without a factorial. The change $\omega_2$ is a constant vector in the first and third coordinates plus
$(1/4,0,-u/16)\cos(2t)$ by expanding $K^{-1},\sqrt K$. This remains true on $\lambda(e)$, which only changes the constant. The second rotation vector is
$$
 g_2=\int_0^\pi F_0(t)\omega_2(t)\,dt
       +\frac12\int_{0<p<t<\pi} b_1(p)\times b_1(t)\,dp\,dt .
$$
Indeed the iterated term of $R$ is the integral of $[b_1(p)][b_1(t)]$ in this order. Its symmetric part is $[g_1]^2/2$, which kills $N_0$. Thus $[e^2]N(L)=s g_2\times N_0$. Now
$$
 g_2\cdot a=-\frac{\pi u(4+h)}{32W}-\frac{\pi D_1 E_1}{4}\ne0 .
$$
The second summand uses $\int_{p<t}\cos p\cos t(\sin 2p-\sin 2t)\,dp\,dt=-\pi/2$ on this triangle. Both summands have the same sign.

## 4. Return and embeddedness

For small $e>0$ let $\theta(e)$ be the acute angle between the **unoriented** normal lines. In both families $\theta(e)>0$ by §3 and $\theta(e)\to0$. For every sufficiently large integer $m$ the intermediate value theorem gives $e_m$ with $\theta(e_m)=\pi/m$ and $e_m\to0$. For example on a fixed small compact interval the least such positive root tends to zero by positivity away from zero. The coplanar lines are then nonparallel and intersect. The product of half-turns is a pure rotation of angle $\pm2\pi/m$ about their common perpendicular through the intersection. Its $m$-th power is the identity, proving position **and** frame return. For the whole circuit the longitudinal scale is $g=m/(bn)$, so $w=ng=m/b$. All clock pairs used have the prescribed support, and the profile and shape solves are periodic on that circuit. One can also take just even $m$ if an integer $w$ is desired for the quadratic case.

Here is a uniform check of embeddedness which does not require locating the intersection. At the limiting helix the cell displacement has length $D=2L|h|/W>0$. The displacements $D_m=|Y_m(2L)-Y_m(0)|$ thus tend to $D$. The cell endpoints form a regular $m$-gon under the return rotation. For a cyclic gap $1\le j\le m/2$ the endpoint distance is
$$
         D_m\frac{\sin(j\pi/m)}{\sin(\pi/m)}
                   \ \ge\ 2D_m j/\pi .
$$
Each point in a cell lies within $2L$ of its initial endpoint by unit speed of $Y$. Thus two coincident points could only lie in cells with bounded cyclic gap, uniformly in $m$. Translate the earlier cell to cell zero by the isometry and use periodicity if needed. Both times now lie in a fixed compact interval. On that interval, $T_m(t)\cdot d$ tends uniformly to the nonzero constant $h/W$. Projection along the reference $d$ is strictly monotone there for large $m$, impossible for distinct times. This proves embeddedness for all sufficiently large $m$.

The argument uses only the half-cell symmetry, an ordinary implicit function theorem and elementary frame variations. The first-pair and second-pair families have different required variation orders. It gives no small explicit threshold for $m$ and makes no claim at P5.

Run the algebra checks from the root

    PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X165 -u swarm/X165/helix.py
