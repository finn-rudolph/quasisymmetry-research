# Independent cylinder check and higher harmonics

**CLAIM, written proof.** I obtain both [referee replacements](../M180/review/cylinder.md#referee-replacement-for-the-two-failed-examples). One can require a positive radial displacement on the open interior, include a smooth first-order invariant label, and exclude every higher multiple of the helicity from the kernel with the same endpoint conditions. The proof uses helical flux, a first-zero threshold and a positive solution identity. No numerical matching is used.

This concerns the **first variation** of scalar MHS in a flat periodic cylinder. No Euclidean torus or exact nonlinear branch follows.

## Flux reduction

Use cylindrical coordinates $(r,\theta,z_{\rm ax})$ with period $2\pi/a$ in $z_{\rm ax}$, $a>0$, and put $\eta=\theta-a z_{\rm ax}$. The base physical components are $(0,T,Z)$ with $Z>0$. Use
$$
 d=T/(rZ)-a,\quad z=T-arZ=rZd,\quad G=-arT-Z,\quad
 K=1+a^2r^2,\quad A=r/K.
$$
Here $z$ is a flux derivative, distinct from the axial coordinate. For mode $e^{ij\eta}$, $j\ge1$, put $\delta\psi=-z\xi$ and $\delta G=-G'\xi$. In this normalization $V=-a\partial_\theta-\partial_{z_{\rm ax}}$, $\nabla\psi=V\times B$, $G=V\cdot B$, and $\psi_0'=z$. Resolve $\delta B$ along and across $V$ to get
$$
 u=ijz\xi/r,\qquad b=(-(z\xi)'+arG'\xi)/K,\qquad
 c=(ar(z\xi)'+G'\xi)/K,\qquad q=-p_0'\xi.       \tag{1}
$$
These are the physical radial, azimuthal, axial and scalar pressure variations. On an interval $z\ne0$ they are necessary as well. Linearized divergence makes $V\times\delta B$ curl-free, and its period vanishes for a nonconstant Fourier mode. The linearizations of $Bp=0$ and $B G=0$ determine $q,\delta G$ since $B_0\eta=z/r$. The latter integral follows by dotting the acceleration equation with the Killing field $V$.

For clarity the helical flux equation has radial part $(A\psi_r)_r$, angular part $\psi_{\eta\eta}/r$ and source $rQ$, where $Q=P_\psi+G G_\psi/K-2aG/K^2$. One can use profiles locally on $z\ne0$. The background satisfies $(Az)'+rQ=0$. The linearized operator on a nonconstant harmonic is $L_j y=(A y')'-j^2 y/r+rQ_\psi y$. Differentiating the background gives
$$
 -z L_j z=z\left((A'z)'+j^2z/r+Q+r\partial_r Q|_{\psi}\right).
$$
Thus $z L_j(z\xi)=0$ is equivalent to
$$
 (f\xi')'=g_j\xi,\qquad f=A z^2,\qquad
 g_j=g_1+(j^2-1)z^2/r,
$$
$$
 g_1=a^2\left[\frac{2r^2p'_0}{K}
 +\frac{r^3 Z^2}{K^2}\big((a^2r^2-1)d^2-4ad\big)\right].             \tag{2}
$$
In particular the $-4ad$ term is positive for $d<0$. As a check directly in the physical equations, inserting (1) gives zero divergence and tangential force, and the radial force multiplied by $r$ is $(f\xi')'-g_j\xi$. Only $p'_0=-TT'-T^2/r-ZZ'$ is needed. For $s=r^2/2$, $\delta s=-r\xi$ gives $B_0\delta s+\delta B\cdot\nabla s=0$ with the same harmonic and $\delta p=P'(s)\delta s$ when $p_0=P(s)$. See [exact identities](cylinder_check.txt) from [cylinder_check.py](cylinder_check.py), run at the repository root by

    SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X167 swarm/X167/cylinder_check.py

## Two analytic bases and a flat mode on each

Use the referee's family
$$
 d=-t(1-r^2)^n,\qquad a\le t\le1,\qquad
 (n,p'_0)=(2,ar)\ \text{or}\ (3,0).
$$
Let $\mu=a+d$, $H=Z^2(1+r^2\mu^2)/2$ and take the positive square root after solving
$$
 H'+2r\mu^2 H/(1+r^2\mu^2)=-p'_0,\qquad H(0)=1/2.
$$
This enforces radial balance. The coefficients after setting $x=r^2$ are analytic near $[0,1]$. The integrating factor on $[0,1]$ is at most $\exp(4)$ for $a\le 1$, so for $a$ sufficiently small $H$ stays positive there and on a collar. The resulting $Z$ is analytic in $r^2$ and $T=r\mu Z$ gives Cartesian analyticity. In the force-free case $(2\mu+r\mu')/(1+r^2\mu^2)$ is the multiplier by the axial curl equation. At $0$ it is $2(a-t)$ and at 1 it is $2a/(1+a^2)$, so the current profile is nonconstant.

In (2) for $j=1$, $f/r^3$ is positive even analytic near the axis and $g_1/r^3$ is even analytic. The indicial roots are $0,-2$. Normalize the regular solution $\xi_t(0)=1$. Existence, even analyticity and continuous dependence up to any radius below 1 follow, for example, by the integral equation
$$
 \xi_t(r)=1+\int_0^r \frac{1}{f(y)}
                   \int_0^y g_1(x)\xi_t(x)\,dx\,dy.
$$
The integral part has norm $O(r^2)$ on a small interval, also on even analytic functions in a small complex disk by integrating over straight segments. The bounds are uniform in $t$ for fixed $a>0$. Continue by ordinary linear ODE theory.

At $r=1$ the order of $f$ is $2n$ and that of $g_1$ on the inner side is $l=0$ for pressure and $l=3$ for force-free. The leading coefficient of $g_1$ in $1-r$ is positive in both cases. Here is a direct check of the endpoint dichotomy. Set
$$
 y=\int^r\sqrt{g_1/f}\,dr,\qquad h=(fg_1)^{1/4},\qquad w=h\xi.
$$
Then $y\to+\infty$, $y\sim C(1-r)^{-(n-1-l/2)}$, and $w_{yy}=(1+h_{yy}/h)w$. The power laws with analytic unit factors give $h_y/h=O(1/y)$ and $h_{yy}/h=O(1/y^2)$. On a sufficiently far tail the integral operator
$$
 w=e^{-y}+\int_y^\infty \sinh(v-y)(h_{vv}/h)(v)w(v)\,dv
$$
is contractive in $\sup e^y |w|$ and gives $w\sim e^{-y}$, $w_y\sim-e^{-y}$. A second solution $w\int^y w^{-2}dv$ grows like $e^y/2$ with the same leading derivative. Returning to $\xi$, the recessive solution and its first derivative vanish faster than any power, and differentiating the ODE proves flatness of all derivatives. Any other solution eventually has $\xi,\xi'$ of the same strict sign.

At $t=a$, (2) is positive on $0<r<1$, since $0<-d\le a$, so the regular solution increases and stays positive. At $t=1$, as $a\downarrow0$,
$$
 a^{-2}g_1\longrightarrow -r^3 Z_{0,1}^2(1-r^2)^{2n}
$$
uniformly on $[0,1]$. Fix $a$ so small that $\int g_1<0$ there. If $\xi_1$ were positive throughout, every real smooth $v$ supported away from 1 would satisfy
$$
 \int_0^1(f v'^2+g_1 v^2)\,dr
 =\int_0^1 f(v'-v\xi_1'/\xi_1)^2\,dr\ge0.                \tag{3}
$$
This follows by integration by parts, with zero boundary term at 0. A cutoff equal to 1 up to $1-2\epsilon$ and 0 from $1-\epsilon$ has derivative cost $O(\epsilon^{2n-1})$, a contradiction.

Let $t_*$ be the infimum of the parameters with an interior zero. An interior zero is simple and persists, so $\xi_{t_*}$ has no zero and stays positive. It must be recessive. Otherwise at some radius in a common left neighbourhood of 1 where $g_1>0$ it has $\xi,\xi'>0$. These two signs and positivity on the preceding compact interval persist for nearby parameters. Monotonicity of $f\xi'$ while $\xi>0$ then precludes a zero all the way to 1. This also rules out $t_*=a$, where the solution increases. Simplicity at $t=1$ implies $t_*<1$.

Extend by zero across $1$. At $0$, (1) gives even analytic $u,b$ with $u+ib=O(r^2)$ for $j=1$, and odd analytic $c,q,\delta s$. The frequencies of $u\pm ib$ in Cartesian components are $2,0$ respectively. This proves Cartesian smoothness. Taking real parts gives a nonzero mode with regular invariant label variation. In fact a label family alone can be realized by transporting $r^2/2$ by a smooth displacement with radial part $\xi\cos\eta$ and azimuthal part $-\xi\sin\eta$ (a rotating Cartesian translation times an even radial amplitude). This assertion only concerns the labels.

## Higher harmonics at this threshold

For $j\ge2$, any Cartesian smooth solution zero outside has $\xi=O(r^{j-1})$ and $\xi'=O(r^{j-2})$ near the axis by (1) and the frequencies $j\pm1$ of the horizontal field. It is flat at 1 by division by a finite-order zero. Its equation gives $\int(f|\xi'|^2+g_j|\xi|^2)=0$. Apply (3) using the positive $\xi_{t_*}$ in the square, cutting off $\xi$ near 1 and passing to the limit on the left. Thus the contribution with $g_1$ is nonnegative. The remaining term $(j^2-1)\int z^2|\xi|^2/r$ forces $\xi=0$. There are no extra solutions supported only on the two endpoints. This tests higher multiples of this helicity only. It supplies no inverse estimate for a nonlinear continuation.
