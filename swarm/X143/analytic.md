# An analytic estimate for changing the inputs

**CLAIM for review.** This supplies convergence and the nonlinear remainder bound for [one_radius.md](one_radius.md). It adapts the coefficient norm in [de Lacy–Sato, §§4–6](https://arxiv.org/pdf/2611.16688). Only the fixed leading coefficients of [calculation.md](calculation.md) are used. Set the optional curl and time gauges to zero as in Definition 2.2. The inputs may now occur at every degree with sectors $|k|\le K$ for fixed $K$.

## 1. Scaling the recursion

Let $|c_N|$ denote the sum of absolute values in both signs and all sectors at degree $N$. For arbitrary fixed finite complex widths of the scaled label polydisc and time strip, there are constants $A>1$, $\delta>0$ and $r_*>0$ with the following property. Write $y=r u$ and use scaled inputs $d_N=r^{N-1}c_N$. If
\[
 |r|\le r_*,\qquad \sum_{N\ge2}A^N |d_N|\le\delta ,
\]
then $U=(X-X_0)/r$ and $\pi=p/r$ are uniformly bounded and analytic on these domains, also in the scaled inputs and $r$ including $r=0$. The linear term of $\pi$ in $d$ at $(r,d)=(0,0)$ is
\[
 -\tfrac43\langle H_1(d)\rangle_t .
\]
Here $H_1(d)$ means the sum of the **first planar components** of the scaled harmonics, evaluated at $u$. The average selects just $m=0$.

Here are details of the majorization. A coefficient of degree $N\ge1$ can have sector at most $K(N-1)$ in absolute value. In the scalar force source the two degrees are positive and sum to $N$. In $W$ they are at least two and sum to $N+1$. In the determinant two positive degrees sum to $N+1$ if the time derivative is from $X_0$, otherwise three positive degrees sum to $N+1$. The bound follows by induction since the solves in $a$ preserve sectors and the free data obey the bound. Thus every Cartesian time frequency at degree $N$ is bounded by $(K+3)N$.

At each time frequency use the maximum over transverse monomials $z^j\bar z^{N-j}$ of the absolute coefficient divided by $\binom Nj$, then sum over frequencies and vector components. Write this norm as $|\cdot|_*$ and put
\[
 \beta_N=N(|X_N|_*+|\partial_t X_N|_*+|p_N|_*).
\]
Use Cartesian components here. Products cost at most the product of norms by the binomial convolution. A label derivative costs $2N$, and the monomial inverse of $\Delta$ costs $1/[4(N+1)(N+2)]$ by shifting both exponents up one and dividing by $4(j+1)(N-j+1)$. Rotations of the frame and the change between label and $a$ derivatives cost bounded factors even with one time derivative, since the trigonometric multipliers have fixed frequencies. A zero-mean primitive together with one time derivative costs at most two.

For clarity denote the step sources by $E$ (radially contracted force divided by $N$), $J_*$ (determinant) and $W_*$. The Hodge solve of Definition 2.2 gives
\[
 \beta_N\le C_K\left(N|E|_*+|J_*|_*+|\partial_tJ_*|_*+|W_*|_*+N^2 |c_N|\right).
\]
In fact $\nabla\Delta^{-1}$ costs $O(1/N)$ on degree $N-1$ and the curl potential is the time primitive of $W_*+4J_*+\partial_{a_1}E$. The pressure average then takes only $E$ and the first preliminary component. Its correction uses two derivatives after $\Delta^{-1}$ and a time-independent input, so it costs a bounded factor even with one time derivative. The tangential primitive costs at most two times its source. The last term bounds the harmonic datum with one time derivative and the factor $N$ in $\beta_N$.

Each summand of $N E$ is $l(X_{j,tt}\cdot X_l-X_{j,t}\cdot X_{l,t})$ with $j+l=N$, and costs $C_K\beta_j\beta_l$ using the time frequency bound. In $W_*$ each differentiated factor costs at most $2\beta_j$. In $J_*$ the label derivatives including one time derivative cost at most $2\beta_j$, and a time derivative of $X_j$ including one further time derivative costs $C_K\beta_j$ for $j>0$. The fixed $X_0$ costs a constant.

Formally the scaled recursion uses $rE$ for the quadratic force contraction of scaled coefficients, the determinant with middle column $X_{0,t}+r U_t$, and unchanged quadratic $W_*$ from scaled coefficients. This follows by counting the transverse derivatives. Thus it is polynomial in $r,d$ degree by degree. Let $q_M=\sum_{N=1}^M b_N T^{N-1}$ where $b_N$ is the above $\beta_N$ for the **scaled** coefficients, $T>1$ fixed. The preceding bounds give
\[
 q_M\le b_1+C_K\left(\sum_{N=2}^M N^2 |d_N| T^{N-1}
 + |r| T(q_{M-1}^2+q_{M-1}^3)+(q_{M-1}-b_1)^2\right).
\]
Every source uses earlier indices. Choose $\eta>0$ with $C_K\eta^2<\eta/3$, $A>2T$, then $\delta,r_*$ small enough that each of the other two contributions including $C_K$ is below $\eta/3$ for $q_{M-1}\le b_1+\eta$. Induction proves this same bound at $M$. Taking $T$ larger than the sum of the two complex transverse radii times the exponential time factor from the frequency bound gives uniform geometric convergence on the desired domains with room for derivatives. This proves the analytic assertion by normally convergent polynomials. At $r=0,d=0$ only the leading term of $U$ remains. At $r=0$ the known nonlinear sources are at least quadratic in $d$ since both degrees must be at least two. The claimed derivative of $\pi$ follows from the pressure average. The algebra of the formal verification in §3 of the paper uses only the zero divergence and curl of each added harmonic, so these convergent series satisfy the bulk equations. In particular the new inputs require no assumption that the published convergence theorem already covers them.

For inputs in a bounded ball $\sum R^N |c_N|\le M$ with any fixed $R>0$, the scaled norm is $O(r)$ for small $r$. This gives a common unscaled neighborhood and uniform analytic estimates by taking one fixed sufficiently small scaling radius. For real inputs with the resonant quadratic coefficient small, $p_2$ stays negative definite by the formula above or the unscaled quadratic solve. The nonsingular differential along the embedded circle gives an embedding on a uniform smaller neighborhood by local inversion and compactness (the maps have uniform second derivative bounds and the same leading jets). Negative radial derivative of pressure for positive small radii yields the nested foliation extending past the test leaves. The transformed field has $B\circ X=X_t$, is nonzero there, and the determinant and force equations give solenoidality and MHD by Lemma 2.1 of the paper.

## 2. Uniform estimate at the physical contour

Fix a sector-zero background $c^0$ in a bounded analytic ball. Write its pressure as $p_0(|y|)=-2|y|^2+O(|y|^4)$. Fix the label radius $r$ of this background, and change nonzero sectors by $\tau c$ at the **same pressure value** $p_0(r)$. This parametrizes every small test pressure, even when it depends on the data. Let
\[
 x=\sum_{N\ge2}(A r)^N |c_N|,\qquad
 x_0=\sum_{N\ge2}(A r)^N |c_N^{\,m=0}|,\qquad
 Y=x_0/r^2+x/r^{3/2}.
\]
Enlarge $A$ as needed for bounded complex strips of both angles, scaled radius near one, and a margin for derivatives. For $Y$ sufficiently small the trace of [calculation.md](calculation.md) satisfies, in any prescribed fixed Sobolev order $b$ in the angles,
\[
 \left\| S(1)-S'(0)\right\|_{H^b}
 \le C_b\left(x_0^2/r^3+x^2/r^2\right). \tag{A}
\]
Constants are uniform for small $r$ and for the stated backgrounds.

To prove this take $|\tau| Y\le\eta$ with fixed sufficiently small $\eta$. The change of scaled data has norm at most $|\tau|x/r$. The scaled background has norm $O(r)$. Analyticity, the derivative at zero just computed and Cauchy estimates on the scaled ball show
\[
 \|\pi(\tau)-\pi(0)\|\le C\bigl(
 |\tau|x_0/r+|\tau| x+|\tau|^2 x^2/r^2\bigr).
\]
Consequently the change of $p/r^2=\pi/r$ is uniformly small. This is where the extra order needed for the pressure enters the analytic estimate. In scaled polar labels $u=\rho(\cos\alpha,\sin\alpha)$ the pressure equation divided by $r^2$ has a unique root near $\rho=1$ by the analytic implicit function theorem, since the background derivative is $-4+O(r^2)$. All these bounds apply on a slightly smaller complex neighborhood also to the derivatives needed on the graph. The normalized density is the ratio of $-\rho/\partial_\rho(p/r^2)$ to its angular mean there. Its denominator and $f=1-p_0(r)$ are separated from zero. Hence $J,v$ are bounded, while $F-1$ and $A$ are $O(r)$, so $S(\tau)=O(r)$ in the stated norm. For real physical data at $\tau=1$ the leading second harmonic has winding one by closeness to the background. At $\tau=0$ the test vanishes by symmetry. The Cauchy remainder on the parameter disk of radius $\eta/Y>2$ is $O_b(rY^2)$, giving (A). When $Y=0$ the conclusion is immediate.
