# Independent checks of the rotational model

The notation here follows [M181 shells](../../M181/review/shells.md) with $K$ a scalar. In the line argument the axial generator is $Z$ and $a$ has a different meaning. All geometric quantities are real.

## What must hold at the join

On the known side take $R=\partial_\phi$ and $B=(\psi_Z/\rho,A/\rho,-\psi_\rho/\rho)$ in the orthonormal cylindrical frame. The nonzero poloidal speed follows at the join since parallelism to $R$ everywhere would make the constant strength $|A|/\rho$. The cross product with $R$ is a flux multiple of the label gradient by the periods, so parallelism at one point would suffice. Thus $G=|\nabla\psi|=b\rho>0$. In formal jets put $x=\rho^2$, $F=\Phi(\psi)$, $P=p'+\Phi'/2$, $a=A^2$. This is legitimate since each nonzero Fourier coefficient has zero jet, so Fourier uniqueness applies to every transverse derivative. In these jets
$$
 \nabla_B B=P\nabla\psi,\qquad b^2(k-\eta z)=PG.
$$
Consequently $P\ne0$ at the join, since no complete straight nonstationary orbit lies in a compact set. If $A=0$, $b$ is constant there, $k=P\rho/b$, and integrating $dT/dl=kN$ would give $\oint\rho N_\rho\,dl=0$, contrary to the nonzero signed area. These two tests already work at order $j\ge2$.

From the vertical acceleration and $B x=2\psi_Z$ we get $B(\psi_\rho/\rho+Px/2)=0$. On invariant scalars this is $bT$, so the expression has flux jets $K$. Hence
$$
 f=\rho(K-Px/2)=\psi_\rho,\qquad c=x\Phi-a-f^2=\psi_Z^2.
$$
At a vertical extremum $f=0$, hence $x_*=2K/P>a/\Phi$. The signs of the cubic at $-\infty,0,x_*,+\infty$ give three simple roots, two positive. At either radial turn $f\ne0$. On an open moving arc $(T\rho)^2=c/G^2$, so $T^2\rho=\partial_\rho(c/G^2)/2$ with flux fixed. By continuity this is nonzero at the endpoint. This also rules out a stationary interval attached to such an arc. The two graphs join analytically in the signed square root of distance to a root. The signed height change is the same on each traversal from one turn to the next, namely up to orientation
$$
 \frac12 I=\frac12\int_{x_-}^{x_+}(K-Px/2)\,dx/\sqrt c .
$$
It must vanish for closure. Conversely the numerator changes sign once. If $I=0$, its cumulative integral has strict sign in the interior, giving two disjoint reflected arcs and exactly two turns of the embedded meridian.

On a moving arc the graph derivatives are $\partial_\rho+f\partial_\psi$ and $\partial_Z\pm\sqrt c\,\partial_\psi$. Their commutator vanishes exactly when $2c f_\psi-f c_\psi-c_\rho=0$. The same identity gives $\partial_\psi(f/\sqrt c)=-\partial_\rho(1/\sqrt c)$ at fixed $\rho$. Differentiate around a fixed contour encircling the two positive $\rho$ roots and no other roots. The square root returns to the same branch, and deformation to the cut recovers $I$ up to a constant. This proves constancy even off closure on a simple-root patch. There is no endpoint differentiation of a divergent integral.

Scaling $B$ by $\lambda(\psi)>0$ changes the pressure differential to $(\lambda^2p'-\lambda\lambda'\Phi)d\psi$ and the flux differential to $\lambda d\psi$. This works formally and uses flux pressure. Normalize with $\lambda=\Phi^{-1/2}$. Dividing the commutator identity by $2\rho$ now gives the three coefficients
$$
 K^2-1-aK'+Ka'/2,\quad K'-2KP+aP'/2-Pa'/4,\quad 3P^2/4-P'/2 .
$$
They vanish separately, also at every formal order by working in $(\rho,\psi)$ on the open arc. Since $2K-aP\ne0$ they give a nonsingular analytic first-order system. Its solution has the prescribed formal jet. The commuting lifts give a solution on an arc and imply
$\Delta^*\psi=f_\rho-f/\rho-a'/2=-xP-a'/2$. Analytic Cauchy data on the entire curve are constant Dirichlet data and a signed normal derivative of magnitude $\sqrt{x-a}$. The coefficient of the second normal derivative is one. Cauchy–Kovalevskaya and uniqueness glue the germs along this compact embedded curve. Agreement with the integrable solution on an open set extends the isodynamic identity throughout by analyticity. This also identifies the formal jets by normal recursion. These arguments check the reduction and the earlier conditional existence result independently of the numerical grid.

## Closure and shear

Orient $P>0$. Put the roots at $-mv,m(1-e),m(1+e)$, $0<e<1$, $m,v>0$. Comparing the $x^2,x,1$ coefficients successively gives
$$
 K=L(1-v/2),\quad L=Pm/2=(e^2+v+v^2/4)^{-1/2},\quad a=m L^2 v(1-e^2).
$$
With $u=1+e\cos t$ on $[0,\pi]$ and probability density proportional to $(u+v)^{-1/2}$, closure is $v+2e\langle z\rangle=0$, $z=\cos t$. This left side is negative at zero by pairing $z,-z$, positive at $2e$, and has derivative $1-e\operatorname{Cov}(z,1/(u+v))>1$. This proves uniqueness and analytic dependence. The strict interior location of $x_*$ implies $x_--a>0$. Every resulting curve gives the regular analytic collar just constructed.

Poloidal time is $dl/b$ and azimuthal angular speed is $A/x$. The two arcs give
$$
 |\Theta|=\sqrt a\int_{x_-}^{x_+}\frac{dx}{x\sqrt c}
 =\sqrt{v(1-e^2)}\int_0^\pi\frac{dt}{u\sqrt{u+v}} .
$$
To see the sign of its derivative, hold $v/e=w$ fixed temporarily. Closure reads $w+2\langle z\rangle=0$. Its derivative in $e$ at fixed $w$ is
$-\operatorname{Cov}(z,(z+w)/(1+e(z+w)))<0$, since the second argument is strictly increasing in $z$. Its derivative in $w$ is positive. Hence $w'>0$. In the integral use $\tan(\theta/2)=\sqrt{(1-e)/(1+e)}\tan(t/2)$. The integrand with respect to $d\theta$ is $(1+u/v)^{-1/2}$ with $u=(1-e^2)/(1-e\cos\theta)$. Now $\partial_e\log u\le1/(1+e)<1/e<v'/v$. Thus $d|\Theta|/de>0$. If $de/d\psi=0$ then $K'=(aP)'=0$ there. The normalized ODEs force $aP=16K/9$ and $K^2=-3$, impossible over the reals. This proves nonzero flux derivative at each member of the family.

In the poloidal-turn marking, the signed advance over $2\pi$ is determined by the two periods of $\iota_B\nu$, with nonzero denominator. These are smooth across the join. A positive field rescaling leaves the slope unchanged and a regular relabeling multiplies its derivative by a unit. Thus the actual slope has nonzero derivative across the join, as does the reference advance. Irrational tori are dense locally. No shear hypothesis is imposed on the original field.

## The flat rotational example

For a plane normal flow $r_\psi=N/G$, write $r_\vartheta=h_*T$. Differentiation gives $h_{*\psi}=-kh_*/G$ and $T_\psi=N\partial_\vartheta(1/G)/h_*$. Conversely these preserve the speed relation and the unit tangent. For $\hat a=a+\delta$, $W=G^2+\hat a-x$, the plane divergence of $N$ is $-k$, so Grad–Shafranov gives
$$
 W_\psi=2NG+\hat a'-2xz/G
 =2G(k+z)-2xP-2xz/G .
$$
This gives exactly (4) including cancellation of the profile derivative. The derivative of this **entire right side** with respect to $\hat a$ holding $r,T,h_*,W$ fixed is $-(k+z)/G-xz/G^3$. At $W=0$ on the unperturbed solution, $G^2 k=az+xPG$ and $Gz=K-xP/2$, so it is $-x(2K-aP)/G^4$.

I checked [Baouendi and Goulaouic, §1, p. 2, theorem of Nishida](https://www.numdam.org/item/JEDP_1977____1_0.pdf#page=3). The time variable may be real with continuous time dependence. After subtracting analytic initial data, use the decreasing scale of bounded periodic holomorphic functions, real on the real axis. On a small uniform ball the analytic square root, reciprocal speeds and their derivatives in the values are bounded. Affinity in angular derivatives and Cauchy's estimate give the required Lipschitz bound $C/(s-s')$ including differences of the coefficients. The inhomogeneity at zero is uniformly bounded because the initial strip is larger. Work on a strictly smaller common strip for short times. Repeated differentiation on intermediate strips gives each finite time derivative, and flatness of the forcing leaves all initial jets unchanged. The map is a collar by compactness, embedding of the initial curve and the nonzero Jacobian. Choose the continuous signed square root of $\hat a>0$.

For either orientation put $t=|\psi|$ and $D(t)=\int_0^t|\delta(\pm u)|du$. Linearize the difference equation along the segment between the two solutions as in [M186 lines 202–212](../result.md#L202). Its integral source has norm at most $CD(t)$ on a fixed smaller strip. Iteration $j$ times with strip loss $d$ gives norm factor $(Cj/d)^j t^j/j!\le(eCt/d)^j$. Each term is an iterate of the same linear Volterra operator, so subdivisions may be chosen independently. The remainder tends to zero for small $t$ using the uniform bound on the original strip. Thus the displacement is $O(D(t))$, also with any fixed number of angular derivatives on a still smaller strip. Its integrated contribution costs $O(tD(t))$, as do freezing the coefficient and the quadratic forcing since $\sup|\delta|=O(t)$. Dividing by $x$ therefore yields
$$
 |B|^2=1-\frac{2K_0-a_0P_0}{(x_0-a_0)^2}\int_0^\psi\delta(u)du+O_{C^j}(tD(t)).
$$
For one sign on each desired side with $D(t)>0$ for every small $t>0$, two fixed angles give different strengths on every such leaf. Rotation translates the period angles. Taking $\delta=e^{-1/\psi^2}$ on both punctured sides realizes the isolated infinite-order join. Taking it on just one side leaves an isodynamic interval on the other by uniqueness. Neither construction gives a nonsymmetric filling.
