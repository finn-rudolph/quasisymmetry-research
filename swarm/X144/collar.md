# Continuing the filled disk through its boundary

This step uses (1) and the mean gauge (2) in [construction.md](construction.md). It is important that the leaf be interior. We solve a radial evolution for the embedding itself. In this section work in action time, so $T=\partial_\tau$ and $P$ is the ordinary time average.

## 1. Recovery of the radial derivative

In an annulus around $r=1$ put
\[
 V=X_\tau,\quad h=V\cdot V,\quad \beta=V\cdot X_s/h,\quad
 W=X_s-\beta V,\quad L=\sqrt{W\cdot W},\quad N=W\times V/(L\sqrt h).
\]
The orientation gives $\det(V,N,W)>0$. Write $X_r=w V+\eta W+\rho N$. Independence of the radial covector component and scaled determinant from $\tau$ means precisely
\[
 w=\epsilon u,\qquad \rho=\epsilon^2 k\sqrt h/L ,
\]
with $u,k$ independent of time. In particular $\det(V,X_r,X_s)=\epsilon^2 k h$ and $k=r e^\mu$. Differentiating $\beta$ gives
\[
 \partial_r\beta=\partial_s w+w\,T\beta+
                     (L^2/h)T\eta-(2\rho/h) N\cdot TW.            \tag{31}
\]
Indeed the numerator after differentiation is
$W\cdot T X_r+V\cdot(\partial_s-\beta T)X_r$, and
$(\partial_s-\beta T)V=TW+(T\beta)V$. The undifferentiated $\eta$ terms cancel.

Define
\[
 D_*=\frac{2\epsilon^2\sqrt h}{L^3} N\cdot TW,\qquad
 C_*=\frac{h}{L^2},\qquad
 Z=T^{-1}\left(D_*-\frac{P D_*}{P C_*}C_*\right),\qquad \eta=l+k Z,
                                                               \tag{32}
\]
with $l$ independent of time and the zero-mean primitive. This makes the last two terms of (31) together independent of $\tau$. If $T\beta=0$ already on an annulus these are also necessary formulas by taking the average of $T\eta$. Fix the three functions $(u,l,k)$ by
\[
 P\left[R^t\big(\epsilon u V+(l+k Z)W+
               k\epsilon^2(\sqrt h/L)N\big)\right]
      = P[R^t \partial_r X_*].                                \tag{33}
\]
At the constructed boundary $V=e_\phi+O(\epsilon)$,
$W=\epsilon R(\partial_s y,0)+O(\epsilon^2)$, $L=\epsilon+O(\epsilon^2)$, $N=R(y,0)+O(\epsilon)$, and $N\cdot TW=O(\epsilon^2)$ since the first time derivative of the leading transverse frame is tangential. Thus $Z=O(\epsilon)$ and the matrix after division by $\epsilon$ has columns within $O(\epsilon)$ of the third coordinate vector, $(\partial_s y,0)$, and $(y,0)$. It is invertible. The same holds on a sufficiently small complex angular strip and on a neighborhood of the initial data. The radial system is now determined:
\[
 X_r=\mathcal G(r,V,X_s)
       :=\epsilon u V+(l+k Z)W+k\epsilon^2(\sqrt h/L)N.           \tag{34}
\]
The solution from [iteration.md](iteration.md) satisfies it on an inner collar, by (1),(2).

## 2. Analytic existence and agreement

For fixed small $\epsilon$ take strips of common angular width $b$ in $(s,\tau)$ with $0<b\le b_0$, endowed with the norm of a function and its first $\tau$ derivative in supremum. Use the sum of these norms, a Banach algebra. On these spaces $\mathcal G$ is analytic from a ball about the boundary pair $U_0=(X_\tau,X_s)|_{r=1}$ into the same space, with radii and bounds independent of $b$. Indeed $TW$ inside $D_*$ is needed only in the norm without a time derivative. Taking its average or forming the centered primitive in (32) gives a bounded map back to the indicated space, by integrating over a period and bounded imaginary segments. The other operations are products and pointwise analytic functions or finite matrix inversion in a fixed neighborhood. The explicit $r$ dependence in (33) is analytic by the finite seed. We can reduce $b_0$ first to keep the denominators away from zero.

Solve
\[
 U_r=(T,\partial_s)\mathcal G(r,U),\qquad U(1)=U_0.            \tag{35}
\]
Here is a direct power-series justification with the one derivative loss. Taylor coefficients of the analytic map in $(r-1,U-U_0)$ as multilinear operators are bounded by $C^{1+j+m}$ at bidegrees $(j,m)$ for some fixed $C$, uniformly on these strips. This follows by expanding the local analytic operations above, or by Cauchy estimates and polarization. Write $U-U_0=\sum_{n\ge1}U_n(r-1)^n$. If $\|U_n\|_b\le a_n(b_0-b)^{-n}$, the degree-$n$ coefficient of $\mathcal G$ is bounded by $(b_0-b)^{-n}$ times the degree-$n$ coefficient of
$C/(1-C(z+\sum_{j\ge1}a_j z^j))$, taking $b_0\le1$. In the recurrence for $U_{n+1}$ evaluate this estimate at $b+(b_0-b)/(n+2)$, use Cauchy's estimate for the angular derivative and divide by $n+1$. The net extra factor is at most $C'/(b_0-b)$ including the ratio of the width powers. The required $a_n$ are therefore supplied by the positive series of the scalar analytic solution $A=C'Cz/(1-C(z+A))$, $A(0)=0$. This proves convergence on each smaller strip for a positive radial interval. Integrating (34) with the boundary $X$ then has derivatives $U$ by (35), since their initial values agree.

There is uniqueness even against the original inner solution which a priori is only continuously differentiable in radius in these strip norms (reduce the width to take derivatives). On a smaller closed annulus where both pairs remain in the ball, the difference satisfies the integral inequality from (35) with Lipschitz cost $C/(b'-b)$ for any $b<b'\le b_0$, by the same analytic operation bounds. Iterating $n$ times with equal width increments between two fixed widths bounds it by a uniform difference bound times
$(C n |r-1|/(b'-b))^n/n!$. This tends to zero sufficiently near 1. Thus the radial continuation actually agrees on an open inner collar.

Finally (31) gives $\partial_r(T\beta)=w T(T\beta)$ since $w$ is time independent. Real uniqueness by transport preserves $T\beta=0$ from the boundary. The other two bulk constraints are built into (34), and positivity persists by continuity. Consequently the continuation is a smooth exact filling across the selected leaf. No QS assumption on the collar entered the construction.
