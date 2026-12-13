# Summing the nonlinear solution on a common collar

This completes the proof of [closed.md](closed.md). We give the radial inverse estimates with their dependence on the perturbation degree. This particular construction uses the strict gap between the fundamental radial rate and the rates per degree at higher harmonics. The [two-angle proof](all_modes.md) uses a different endpoint condition and dispenses with that gap.

## 1. Analytic estimates for the surface maps

Use the orthonormal cylindrical frame rotating with $\alpha$ as in [closed §2](closed.md#2-a-reference-solution-and-the-singular-linearization). Thus $\partial_\alpha$ on vector components includes a fixed matrix. The maps $\mathcal A,\mathcal G,D,E$ in (4) are analytic functions of the embedding and its first angular derivatives in the following precise sense. Use the Fourier norm $\sum_m e^{\rho |m|}|z_m|$ in $t$ on a strip of radius $\rho$, with $0<\rho_-\le\rho\le\rho_+$ strictly within a common analytic strip of the base coefficients. We can also sum absolute values over $\alpha$ harmonics. These norms are algebras. The base metric denominators and square roots have analytic inverses or branches on a sufficiently small strip. At nearby inputs expand in convergent series about them.

The only apparent extra derivative is $\partial_t n$ in $K$ of [closed (3)](closed.md#1-an-exact-system-with-two-scalar-averages). It occurs solely in an average or mean-zero primitive of a product $a\partial_t z$, with $a,z$ analytic functions of first derivatives. Both such maps are bounded bilinear maps at **unchanged** strip radius. For Fourier inputs $p,q$ with output $m=p+q$, the factor to bound is
$$
 \frac{|q|}{\max(1,|m|)}
 e^{-\rho(|p|+|q|-|m|)} .
$$
It is bounded when $|q|\le2\max(1,|m|)$, and otherwise the exponent has a loss at least $\rho_-|q|$. This proves the assertion also for the average. All factors independent of $t$, including $H$, can be pulled outside those operations. These arguments hold with the radial supremum taken separately on each weighted Fourier coefficient, by the same convolution inequalities.

Thus, writing $Y=X-X_0$ and $h=H-H_0$, the nonlinear equations are (7) of [closed.md](closed.md#2-a-reference-solution-and-the-singular-linearization) with right sides $f,e$ analytic in $(Y,\partial_t Y,\partial_\alpha Y,h)$ in the above sense and starting at degree two. No radial derivative enters either source. The linear operators satisfy uniformly, for $N_k=1+|k|$,
$$
 \begin{split}
 \|L_k y\|_\rho&\le C(N_k\|y\|_\rho+\|\partial_t y\|_\rho),\\
 |\ell_k y|&\le C N_k\|y\|_\rho,\qquad
 |T_k y|\le C N_k^2\|y\|_\rho,\qquad
 |(T_k'+T_k L_k)y|\le C N_k^3\|y\|_\rho.                    \tag{18}
 \end{split}
$$
Indeed the scalar functionals may first lose a fixed part of the positive strip, applying the first estimate successively and Cauchy's inequality, and are then bounded by the norm on the original strip. Derivatives in $s$ of the base coefficients satisfy the same fixed-strip bounds upon choosing the preliminary strip slightly smaller. In particular $\omega_k(s)-\omega_k(0)=O(s N_k^2)$ uniformly. All $k$ dependence in individual linearized maps is at most first degree before composing them.

## 2. Uniform radial estimates

Write $D=s^{2p}d(s)$ with $p=3/2$, $d(0)=-c<0$, and
$$
 \tau=-2/\sqrt s,\qquad \frac{d}{d\tau}=s^p\frac{d}{ds},
 \qquad \lambda_k=\sqrt{(c_0+c_2 k^2)/c}.
$$
Here $c,c_0,c_2$ are from [closed (8)](closed.md#2-a-reference-solution-and-the-singular-linearization). Choose once and for all
$$
 \sqrt{(c_0/4+c_2)/c}<\sigma<\lambda_1 .
 \tag{19}
$$
Thus $j\sigma-\lambda_k\ge c_* j$ for $j\ge2$, $|k|\le j$, with $c_*>0$. At degree one we use only $k=\pm1$.

Choose an integer $M>3$, and use weights and decreasing radii on the common interval $0<s\le b_*$,
$$
 W_j(s)=s^M e^{j\sigma\tau(s)},\qquad \rho(s)=\rho_+-K s\ge\rho_- .
$$
The constant $K$ will be fixed large, then $b_*$ small. For a fixed degree $j$ and toroidal harmonic $k$ define
$$
 \|y\|_0=\sum_m\sup_{0<s\le b_*}
       \frac{e^{\rho(s)|m|}|y_m(s)|}{W_j(s)},\qquad
 \|y\|_1=\sum_m (N_k+|m|)\sup_{0<s\le b_*}
       \frac{e^{\rho(s)|m|}|y_m(s)|}{W_j(s)} .
$$
For functions with no $t$ dependence $\|\cdot\|_0$ is just the weighted supremum. Use $\|\cdot\|_*$ for the version of $\|\cdot\|_0$ with $s^M W_j(s)$ in the denominator, on the sources. We work with continuous radial coefficients on $s>0$. The spaces with these sum-of-sup norms are complete.

For the regular equation $y'=L_k y+G h+f$, solve by integration from 0 for given $h,f$. The integration operator $\mathcal V$ from 0 satisfies
$$
 \|\mathcal V z\|_1\le (K^{-1}+C b_*^p)\|z\|_0,\qquad
 \|\mathcal V z\|_0\le\frac{b_*^p}{j\sigma}\|z\|_0.           \tag{20}
$$
In fact $W_j(u)/W_j(s)\le\exp[-j\sigma(s-u)/s^p]$ for $u\le s$ and the angular factor is $\exp[-K |m|(s-u)]$. Integrate the latter against $|m|$ and use $N_k/j\le2$ for the other term. This is why the supremum was placed inside the Fourier sum. By (18), (20) give a contraction for $y$ in $\|\cdot\|_1$ uniformly, with
$$
 \|y\|_1\le C(\|h\|_0+\|f\|_0),\qquad
 \|y\|_0\le (C b_*^p/j)(\|h\|_0+\|f\|_0).                   \tag{21}
$$

Introduce two scalar unknowns $x_1,x_2$ corresponding to $\ell_k y/D$ and $T_k y/(N_k s^p)$. Write $h=x_1+e/D$ and use (21) for $y$. The scalar equations, with dot denoting $\tau$ derivative, are
$$
 \begin{split}
 \dot x_1&=\frac{N_k}{d(s)} x_2
       +\frac{\nu_k h+\ell_k f}{s^p d(s)}-\frac{\dot D}{D}x_1,\\
 \dot x_2&=\frac{\omega_k}{N_k} h
    +\frac{(T_k'+T_k L_k)y+T_k f}{N_k}
    -p s^{p-1} x_2 .
 \end{split}                                                 \tag{22}
$$
These equations avoid differentiating the sources. Conversely the differences $N_k s^p x_2-T_k y$ and then $D x_1-\ell_k y$ have zero radial derivative successively by (22) and the first equation of (7). They vanish at zero by the weights. Thus these variables really give a solution of the full forced (7).

The constant matrix to retain on the right of (22) is
$$
 M_k=\begin{pmatrix}0&N_k/d(0)\\ \omega_k(0)/N_k&0\end{pmatrix}.
$$
It has eigenvalues $\pm\lambda_k$ with uniformly bounded projections $(I\pm M_k/\lambda_k)/2$. The rest of the right side, denoted $R(x,f,e)$, satisfies
$$
 \|R(x,f,e)\|_0
 \le C j\big[(b_*^{p-1}+b_*+b_*^p)\|x\|_0
                      +\|f\|_*+\|e\|_*\big].                 \tag{23}
$$
Here $C$ is independent of $j,k,b_*$ for the chosen $K$ and small $b_*$. To check the only large terms, $\nu_k=O(s^2)$, $\dot D/D=O(s^{p-1})$, $\|e/D\|_0\le C b_*^{M-3}\|e\|_*$ and $s^{-p}\ell_k f$ costs at most $C N_k b_*^{M-p}\|f\|_*$. The term with $y$ costs at most $C N_k^2\|y\|_0$ by (18), so (21) bounds its coefficient on $x$ at most $C j b_*^p$. The change of principal matrix costs $O(j b_*)$. This proves (23).

For $j\ge2$ the operator solving $\dot x-M_k x=z$ by integrating both projections from $-\infty$ to $\tau$ has norm at most $C/j$ in the weight $W_j$, by (19) and monotonicity of $s^M$. At $j=1$, $|k|=1$, integrate the negative projection forward from $-\infty$ and the positive one backward from $\tau(b_*)$. The bound is uniform also in this case because
$$
 \frac{d}{d\tau}\log W_1=\sigma+M s^{p-1}<(\lambda_1+\sigma)/2
$$
after shrinking. At degree one add a nonzero multiple of $e^{\lambda_1(\tau-\tau(b_*))}$ in the positive eigenspace, scaled by $W_1(b_*)$ for bounded norm. Prescribe conjugate choices at the two signs. The right side (23) makes this a contraction in $x$ once $b_*$ is small, uniformly in **all** degrees. Together with (21) and the definition of $h$ we obtain
$$
 \|y\|_1+\|h\|_0\le C(\|f\|_*+\|e\|_*)\quad (j\ge2),          \tag{24}
$$
and a bounded nontrivial degree-one solution for zero sources. All choices of $K,b_*$ are made before summing the series.

The first-order solution is nonzero as a germ. If it vanished on a positive initial interval, at positive radii it would solve the regular equation $y'=(L_k+G\ell_k/D)y$ with zero data. This equation is unique in a common positive strip on compact positive radial intervals. Iterating the integral equation $l$ times on a small interval, with $l$ equal strip losses from $\rho_-$ to $\rho_-/2$, bounds its norm on the smaller strip by $(C l\,|\Delta s|)^l/l!$ times the original norm. Thus it vanishes for small steps and then throughout by continuation. This contradicts the nonzero positive projection at the endpoint of (22).

In fact the first-order solution cannot have finite norms $\|y\|_1+\|h\|_0$ **with the weight $W_2$** even on a smaller positive initial interval. Otherwise choose $\widetilde\sigma<\sigma$ still satisfying (19). Both scalar variables in (22) then have finite norms for $\widetilde W_2=s^M e^{2\widetilde\sigma\tau}$, since $s^{-3}W_2/\widetilde W_2$ is bounded. Apply the preceding inverse with $j=2$, $|k|=1$, zero sources, and $\widetilde\sigma$ on a sufficiently short interval. Both projections must integrate forward from $-\infty$ because $2\widetilde\sigma>\lambda_1$, so their homogeneous boundary terms at $-\infty$ vanish. The contraction forces $x=y=h=0$ there, contradicting the germ assertion. Here $j$ only specifies a norm and the admissible range of harmonics in the linear estimates.

## 3. Nonlinear summation and smooth matching

Seek $Y=\sum_{j\ge1}\epsilon^j y_j$, $h=\sum_{j\ge1}\epsilon^j h_j$. At degree one use the constructed harmonics. At higher degree apply (24) to the Taylor coefficient of the nonlinear remainder. The harmonics obey $|k|\le j$ by convolution and rotational invariance of the maps in the rotating frame. For the sum $a_j$ of output norms over these harmonics, the algebra estimates in §1 give
$$
 a_j\le C \sum_{r=2}^j C_1^r
       \sum_{j_1+\cdots+j_r=j,\ j_i\ge1} a_{j_1}\cdots a_{j_r}.
$$
Indeed each product has weight $s^{rM}e^{j\sigma\tau}$ and the source estimates require only $s^{2M}e^{j\sigma\tau}$. The coefficients have geometric bounds by convergent power series on a fixed ball of the algebras, including the bounded bilinear primitive and averaging maps. The estimate also applies to the factors involving $H$ since $h$ enters undifferentiated. The scalar majorant $A=a_1 z+C(C_1 A)^2/(1-C_1 A)$ is analytic near zero by the implicit function theorem. Hence the series converge absolutely for small parameter in a common collar, with their first angular derivatives of $Y$. Conjugacy gives real solutions at real parameter.

The first equation in (4) now supplies the radial derivative of $X$ by the summed integral equations. In the second equation $D(X)$ differs from $D(X_0)$ by $O(s^M e^{\sigma\tau})$, uniformly for small parameter. Use $M>3$ so $D(X)$ stays away from zero by at least a constant times $s^3$ at $s>0$. The same bounds hold on smaller complex angular strips by absolute convergence, since $|k|\le j$ permits a fixed small exponential weight in $k$ after reducing the parameter radius. Thus angular derivatives of any fixed order have the same decay bounds on smaller strips. Differentiating $H=E/D$ and the first evolution equation successively costs only finitely many negative powers of $s$ for each fixed radial derivative. In the difference from the reference maps every term has at least one exponentially small factor, as is also seen by subtracting the reference equations before differentiating. These estimates give smooth flat matching to every order, including uniform convergence on a smaller parameter disk for each derivative at fixed positive radius. This proves the assertion used in [closed §3](closed.md#3-from-the-linearization-to-exact-loss-of-symmetry).

For every sufficiently small nonzero real parameter, the pair $(X,H)$ retains a nonzero $k=1$ harmonic in the rotating frame on every positive initial interval. Otherwise the first-order coefficient at $k=1$ would equal the negative of the corresponding higher-order tail divided by the parameter. That tail has finite norms $\|\cdot\|_1,\|\cdot\|_0$ respectively with weight $W_2$ since $W_j\le W_2$ for all $j\ge2$. This contradicts the stronger first-order assertion just proved.
