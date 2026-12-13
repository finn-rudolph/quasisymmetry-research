# Two extensions at stationary transform

**CLAIM.** Here are two further continuation results for actual smooth Euclidean equilibria. The conventions are those of [Theorem 1](continuation.md#1-statements-and-geometry). Use $s=0$ for the joining torus and $s>0$ for the unknown side. Neither argument requires the given tori to be rotational on the known side.

## 1. Finite-order stationary transform in force-free fields

**Theorem 2.** Let $[R,B]=0$ for $s<0$ and $p$ be constant for $s>0$ near the join. Suppose in some finite slope chart
$$
 \iota(s)=\iota(0)+s^n l(s),\qquad n\ge1,\qquad l(0)\ne0
$$
with $l$ smooth. On a small positive interval $J=\lambda(s) B$ automatically. If
$$
 |\lambda'(s)|\le C s^{n-2} ,                                \tag{1}
$$
then $[R,B]=0$ across the join. There is no current hypothesis for $n=1,2$. Equivalently for $n\ge3$ it suffices that the first $n-2$ derivatives of $\lambda$ at the join vanish. No arithmetic condition on $\iota(0)$ is used.

**Proof.** The transform has derivative of fixed sign comparable in magnitude to $s^{n-1}$ on $0<s\le d$ for small $d$. Hence irrational tori are dense and $B\lambda=0$ gives the smooth profile, up to the endpoint by restriction to a transverse section. Write $b=[R,B]$, $u=R s$. All jets of $b$ vanish at $0$. In the straight angles (1) of [continuation.md](continuation.md), $D u=-b^s/g$. Every nonconstant Fourier coefficient of $u$ is flat at 0, since the divisor has either a nonzero limit or a finite-order zero for that fixed coefficient. This proves flatness of every nonconstant mode of each jet, without interchanging an infinite sum of divided functions with a limit. The constant mode is fixed by $\int H u\,d\theta=0$ so all jets vanish.

Use the cutoff normalization (5) there on the positive side with $\Phi=\log s$, taking the cutoff equal to one near zero and zero in a neighbourhood of $d$. The fields $v,h$ after multiplication by $s^{-\tau}$ are still flat for each $\tau$, and any cutoff errors are exponentially small relative to the norm if $b$ is nonzero arbitrarily close to the join. In this case the div-curl estimate is
$$
 \sqrt\tau\|v/s\|\le C\|L_\tau v\|,\qquad A=1/s.              \tag{2}
$$
Indeed the square expansion of §2 there now contributes $\tau|\nabla s|^2/s^2+O(\tau/s)$ to the coefficient of $|v|^2$. The gradient error is at most $C\|v\|(\|L_\tau v\|+\tau\|v/s\|+\|v\|)$. Shrinking $d$ and using $\|v\|\le d\|v/s\|$ absorbs it. The integrations at zero are justified by flatness, or by approximation for each fixed $\tau$.

For a nonzero angular frequency $\ell$ let $D_\ell=\ell_2+\ell_1\iota(s)$. If $|\ell_1|\gtrsim|\ell|$, there exists $\rho\in[0,d]$ with
$$
 |D_\ell(s)|\ge C^{-1}|\ell|\,s^{n-1}|s-\rho|.
$$
Use the root if it exists and otherwise the endpoint of smallest absolute value. The bound follows by integrating $|\iota'|$ from $\rho$ to $s$ and using $|s^n-\rho^n|\ge s^{n-1}|s-\rho|$. If $|\ell_1|$ is smaller than a sufficiently small fixed fraction, the bound holds with $\rho=0$ by $|D_\ell|\gtrsim|\ell|$.

Again $a_\ell=(H v^s)_\ell=-i(Hg)D_\ell h_\ell$. The function $a_\ell/s$ vanishes at $\rho$ in all cases. The ordinary Hardy inequality about $\rho$ gives
$$
 \|s^{n-2} h_\ell\|_{L^2(ds)}
 \le \frac C{|\ell|}\left\|\frac{a_\ell/s}{s-\rho}\right\|_{L^2(ds)}
 \le \frac{2C}{|\ell|}\|\partial_s(a_\ell/s)\|_{L^2(ds)} .
$$
For the second inequality integrate the derivative of $|a_\ell/s|^2/(s-\rho)$ on either side and apply Cauchy–Schwarz. Bound the derivative by $(\partial_s+(\tau+1)/s)(a_\ell/s)=(\partial_s+\tau/s)a_\ell/s$ with the derivative on $a_\ell$ in the numerator. The norm inequality follows by expanding the square in $ds$. Weighted divergence supplies the last expression from $-i\ell\cdot(H v^\theta)_\ell/s$ and the cutoff error. Summing and controlling the mean by zero flux proves
$$
 \|s^{n-2}h\|\le C\|v/s\|+\epsilon.
$$
Since $W j=\lambda v+\lambda' h B$, (1) and (2) are contradictory for large $\tau$. This proves the assertion.

**An automatic case of (1).** Suppose the known side preserves the given tori as well as the field, $R=\partial_\phi$ is a rotation and $B\parallel R$ at $S_0$. Then (1) is automatic at every finite order of the transform departure from zero. In cylindrical coordinates $(\rho,\phi,z)$ off the rotation axis the meridional part of $B$ is a smooth multiple of $\nabla s\times\nabla\phi$ with coefficient depending only on $s$, by divergence and rotation invariance. This coefficient is a nonzero constant multiple of the value of $\mu$ on $R$, by taking the triple product. Its vanishing order is $n$ by the period description of the transform (the complementary period is nonzero). Thus $B_{\rm mer}=O(s^n)$ there and $(\operatorname{curl}B)_\phi=O(s^{n-1})$. The corresponding jets hold across the join by smoothness. On the unknown side divide the azimuthal curl by the nonzero azimuthal field to get $\lambda=O(s^{n-1})$ and (1). Here the subscript denotes the physical azimuthal component. This argument does not require force balance on the known side beyond the stated collar hypotheses.

## 2. A plateau of azimuthal homology

**Theorem 3.** Suppose $R=\partial_\phi$ is a Euclidean rotation, $[R,B]=0$ for $s<0$, and $B$ is everywhere parallel to $R$ on $S_0$, which is disjoint from its axis. Suppose on $0<s<d$ every field line closes. The pressure profile is arbitrary. Then $B=C\nabla\phi$ with constant $C\ne0$ on a smaller positive collar.

**Proof.** $S_0$ is a rotational torus. On it $B^\flat$ restricts to $C\,d\phi$ with constant $C$ by closedness, rotational invariance and connectedness. Thus the travel time for a turn under $B$ is $2\pi\rho^2/|C|$, nonconstant since the cylindrical radius $\rho$ varies on an embedded compact rotational torus.

The transform in a chart about the azimuthal slope is continuous and rational on the whole positive interval, so is constant. The common primitive homology is the one-turn azimuthal class, by (1) of [continuation.md](continuation.md). Shrink the collar so $B^\phi$ is bounded away from zero. The one-turn return map on the meridian section is the identity, and the positive travel time is smooth, bounded above and below. It stays nonconstant on every nearby torus by continuity. If $p'\ne0$ on one of them, $B,J$ are independent tangent commuting fields there ($[B,J]=0$ by taking curl of force balance). Their flows act transitively and preserve the least $B$-period, a contradiction. Hence $p$ is constant on the positive collar, $J=\lambda B$, and $B\lambda=0$ without assuming a flux profile.

Use cylindrical coordinate components and put $U=(B^\rho,B^z)$, $V=U/B^\phi$. Then $V=0$ on $S_0$ and the meridional ODE with independent variable $\phi$ is $x'=V(x,\phi)$. Its derivative matrix $L=D_x V$ at any of the stationary points on the meridian of $S_0$ is constant in $\phi$ by smooth matching to the rotational side. It annihilates the tangent to the meridian curve. The identity return gives $\exp(2\pi L)=I$, by differentiating up to the boundary from the open positive side. The eigenvalues are $0,\operatorname{tr}L$ and real, so both vanish, and $L^2=0$ implies $L=0$. It follows that $D_x U$ is uniformly small on a sufficiently short positive collar.

On each closed line parametrized by magnetic time, $U=dx/dt$ has zero mean. By the periodic Poincaré inequality with the uniformly bounded periods and
$$
 B U = B^\phi (b^\rho,b^z)+D_x U\, U,\qquad b=[R,B],
$$
we have $\|U\|_{L^2(dt)}\le C_1\|b\|_{L^2(dt)}$ there, absorbing the small term. This estimate integrates to $\|W U\|\le C_1\|W b\|$ in volume for any flux weight. Indeed flow coordinates from the section disintegrate the volume as the absolute magnetic flux measure on the section times $dt$, by divergence. Also
$$
 R\lambda=-U\cdot\nabla_x\lambda/B^\phi ,
$$
so $\|W [R,J]\|\le C_2\|W b\|$. The regular-weight argument (4)–(5) of [continuation.md](continuation.md) applied to $b$ now gives $b=0$ on a smaller collar. It needs only the cutoff error involving $b$, with the negative side identically zero. The line estimate gives $U=0$ there as well. Finally a purely azimuthal rotational field has meridional curl. Force freedom gives zero curl, hence $B=C\nabla\phi$ as claimed.

In Theorem 3 the resulting field is azimuthal, so $B s=0$ also forces $R s=0$ on the smaller positive collar. The proof does not pass from an isolated closed torus to a plateau.
