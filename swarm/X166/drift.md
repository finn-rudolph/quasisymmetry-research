# From a two-term residual to an upper bound on orbit-averaged radial drift

**X166 CLAIM, internally checked.** This deduction is independent of the high-order proof. It identifies what **small** angular error controls in one local particle model. The inequality is in the opposite direction to a no-go theorem. It gives no lower bound on losses from a nonzero symmetry error.

## 1. An inexpensive pitch weight

Use [the surface notation](diagnostics.md#1-what-the-two-term-objective-measures). For a primitive target $(M,N)$ put
$$
 K=N\partial_\theta+M\partial_\phi,\quad
 X=\iota\partial_\theta+\partial_\phi,\quad
 C=G+\iota I,\quad A=MG+NI,\quad w=M\iota-N.
$$
Write $b=|\mathbf B|>0$, $v=1/b$, $L=\log b$ (in fixed units). Take a smooth scalar-pressure equilibrium with joint Boozer data on the regular surface. The flux average $\langle\cdot\rangle_\psi$ is angular integration weighted by $v^2$ and normalized to one. Then the surface two-term error is $E=\langle (KL)^2\rangle_\psi^{1/2}$.

Consider the **lowest-order local mirror motion**, at fixed speed $u>0$ and pitch cosine $\xi=v_\parallel/u$. Field lines are followed on the one surface, with the mirror force. Evaluate the leading magnetic drift on these orbits. There is no feedback from drift on the orbit and no parallel electric force. Define
$$
 g=\frac{e_*}{m_* u^2}\,\mathbf v_M\cdot\nabla\psi,\qquad
 \mathcal D^2=
 \left\langle\frac12\int_{-1}^1 {\bf1}_{\rm trapped}\,|\bar g|^2 d\xi\right\rangle_\psi .
$$
Here $e_*$ is signed particle charge in SI, $m_*$ mass and $\psi$ toroidal flux per radian. The bar is the time average over a complete bounce in a simple well with finite bounce time. Count every such trapped trajectory, with weight zero for the rest. This is an isotropic, uniformly spatially sampled mean square on a thin flux shell, **without dividing by the trapped fraction**.

For $w\ne0$ define the local cutoff and a polynomial
$$
 x=\sqrt{1-b/b_{\max}},\qquad H(x)=\frac{x}{4}+\frac{x^3}{6}+\frac{x^5}{20},
 \qquad b_{\max}=\max_{\psi\ {\rm fixed}} b.
$$
Then
$$
 \boxed{\displaystyle
 \mathcal D^2 \ \le\ U_{\rm trap}^2:=
 \frac{\langle H(x)(KL)^2\rangle_\psi}{w^2}
 \ \le\ \frac{7}{15}\frac{E^2}{w^2}.}
 \tag{1}
$$
The last bound also works for the full ensemble including passing orbits, interpreting the bar as a long-time average in mean square. To express the RMS in $\psi$ per second multiply by $m_*u^2/|e_*|$. For a normalized flux derivative divide again by the corresponding $\psi_{\rm edge}$. In convention with the speed defined by kinetic energy $\mathcal E$, $m_*u^2=2\mathcal E$.

**Computation.** Square the ordinary unsplit Landreman–Paul integrand, multiply pointwise by $H(x)$, take the usual flux average and divide by $w^2$. Sum over radii with the intended weights. Use the true maximum, or a conservative upper estimate since $H$ is increasing. A coarse-grid underestimate of $b_{\max}$ can invalidate the bound. A narrower subset of pitch and flux can be treated by restricting to a specified invariant pitch interval as below. The weighting suppresses regions near field maxima, where fewer of these isotropically sampled states can mirror. The division reflects the orbit model and is inappropriate for interpreting a resonant zero of the undivided residual.

## 2. Derivation and physical scope

Use the standard guiding-centre magnetic drift and mirror equations. For the radial component compare [Calvo, Parra, Velasco & Alonso, *Stellarators close to quasisymmetry*, Eqs. (103), (153)–(155)](https://arxiv.org/pdf/1307.3393#page=33), translating their units, velocity and flux conventions. For the bounce average and second invariant see [Velasco et al., *Robust stellarator optimization via flat mirror magnetic fields*, Eqs. (1), (4), (6)–(7)](https://arxiv.org/pdf/2306.17506#page=9). In our notation put $a(\xi)=(1+\xi^2)/2$. Then
$$
 \dot{\mathbf r}=u\xi\widehat{\mathbf b},\quad
 \dot\xi=-\frac{u(1-\xi^2)}{2}\,\widehat{\mathbf b}\cdot\nabla L,\quad
 g=a(\xi)\frac{(\mathbf B\times\nabla b)\cdot\nabla\psi}{b^3},
 \qquad \widehat{\mathbf b}=\mathbf B/b .
$$
The two parts of the drift are proportional to $v_\parallel^2\widehat{\mathbf b}\times\boldsymbol\kappa$ and $(v_\perp^2/2)\widehat{\mathbf b}\times\nabla L$, with common factor $m_*/(e_* b)$. The difference $\boldsymbol\kappa-\nabla_\perp L$ is parallel to $\nabla\psi$ by scalar force balance with surface pressure, so only the speed factor differs upon taking radial components. In Boozer variables $\widehat{\mathbf b}\cdot\nabla=(b/C)X$. Thus
$$
 g=a(\xi)\left[\frac I C XL-\partial_\theta L\right],
 \qquad
 \frac{d}{dt}\frac{\xi}{b}=-\frac{u}{C}\,a(\xi) XL,
 \qquad
 \boxed{\displaystyle w g=a(\xi)KL+\frac{A}{u}\frac{d}{dt}\frac{\xi}{b}.}
 \tag{2}
$$
This uses $K=MX-w\partial_\theta$. The sign of $KL$ is opposite to the unsquared Landreman–Paul Eq. (1) residual. The total derivative has zero bounce average, and vanishing long-time average by boundedness. There is no inference at $w=0$ after division. In fact a resonant exact zero can have constant strength along a line, so the usual mirror-well picture itself can fail.

The probability measure $d\mu\propto b^{-2}d\theta\,d\phi\,d\xi$ is invariant. In $(\theta,\phi)$ the divergence of weighted velocity is $-(u/C)\xi v XL$ times the constant normalization, canceled by the $\xi$ derivative of the weighted mirror acceleration. There is zero flux through $\xi=\pm1$. Also $\lambda=(1-\xi^2)/b$ is conserved. Trapped states lie in the invariant set $\lambda\ge1/b_{\max}$, i.e. $|\xi|\le x$. This set need not equal the trapped set on a rational torus.

Apply Jensen's inequality to the time average in (2) and integrate over trapped initial conditions. Equivalently use invariance for finite-time averages of the square, then bounded convergence for trapped orbits. Enlarge the integral of the nonnegative **unaveraged** square to $|\xi|\le x$. The angular factor $KL$ is pitch independent and $\frac12\int_{-x}^x a(\xi)^2d\xi=H(x)$. This proves (1). The same reasoning over all pitches gives $H(1)=7/15$. None of the estimates require uniform control of bounce time near a separatrix.

If a pitch band $\lambda_1\le\lambda\le\lambda_2$ is desired, intersect it with $[1/b_{\max},\infty)$. Replace $H(x)$ by the corresponding difference $H(\sqrt{[1-b\lambda_1]_+})-H(\sqrt{[1-b\lambda_2]_+})$ after intersection, zero for an empty band. For a **conditional** RMS on trapped or band-limited states, divide the squared bound by the actual probability of the selected set, not its upper estimate.

**Limits.** The estimate does not propagate finite radial excursions, electric precession, collisions, scattering, multiple orbit families at finite orbit width, or survival at the wall. Even a small average radial component need not win against a large radial-to-tangential drift ratio. Compare [Velasco et al., §III following (7)](https://arxiv.org/pdf/2306.17506#page=10). Local symmetry errors can cancel in a bounce. The two bounds may rank fields incorrectly, particularly when the degree of cancellation differs. Rescaling by a factor singular near $w=0$ can drive a transform change unrelated to the intended physics.


## 3. Remove terms that cancel over a bounce

**Additional CLAIM.** There is a sequence of least-squares **upper** bounds in the same model. It uses one equilibrium surface at a time and avoids dividing by $w$. It does not require tracing a bounce or resolving its endpoints. For a chosen finite basis let $f$ range over its real span, first using angular functions only. Put
$$
 R_f=a(\xi)(\partial_\theta L-f XL)+\xi^2 X f,\qquad
 U_{\mathcal F}^2=\min_{f\in\mathcal F}
 \left\langle\frac12\int_{-x}^x R_f^2\,d\xi\right\rangle_\psi .
 \tag{3}
$$
For any such $f$ the mirror derivative satisfies
$$
 g+\frac C u\frac{d}{dt}\left[\frac{\xi}{b}\left(\frac I C-f\right)\right]=-R_f .
$$
Hence $\mathcal D^2\le U_{\mathcal F}^2$. If constants are included and $w\ne0$, $f=M/w$ reproduces $U_{\rm trap}$ exactly. The minimum over **constants** is just a scalar regression of $\partial_\theta L$ on $XL$ with weight $H(x)$ in the flux average. If the denominator vanishes use zero for the coefficient. With the constant basis included the optimized result has no target, so it cannot enforce QA versus QH. The undivided target error is still needed.

For an angular basis define $p=\partial_\theta L-f XL$ and $q=Xf$. Evaluate the pitch integral analytically as
$$
 H(x)p^2+2H_1(x)pq+H_2(x)q^2,\qquad
 H_1=\frac{x^3}{6}+\frac{x^5}{10},\quad H_2=\frac{x^5}{5}.
$$
Use the corresponding differences for a band. This is an ordinary weighted linear least-squares problem. In excellent QS, subtract the large known constant $M/w$ first and work with the much smaller residual. Check rank, quadrature, agreement of the basis derivatives with their Fourier values, and sensitivity to expanding the space. An approximate minimizer remains a valid **upper** bound if its cost is accurately integrated. Optimizing and evaluating on one unresolved grid can give a spurious small cost.

One may also use products of angular functions with polynomials in the invariant $\lambda$, interpreting $X f$ in (3) at fixed $\lambda$. The derivation is unchanged. The increasing full sequence using all angular trigonometric polynomials times all such powers converges in its infimum to the mean square of the orbit-averaged $g$ on the invariant band. If this band consists of trapped orbits up to a null set, the limit is exactly the corresponding contribution to $\mathcal D^2$. In general it can include passing orbits.

**Proof of convergence.** Let $\mathcal T$ generate the mirror flow $F_t$ on angles and pitch. The flow is smooth on a compact manifold with invariant boundary and preserves $d\mu$ and the chosen band. Time averages $g_T$ on that band converge in $L^2$ to the invariant projection. One direct proof splits $L^2$ into invariants and the closed span of differences $h\circ F_s-h$. The orthogonal complement of the differences consists of invariants by unitarity, and the average of any such difference has norm at most $2|s|\|h\|/T$. Let
$$
 H_T=\int_0^T(1-t/T)\,g\circ F_t\,dt .
$$
It is smooth on the full domain and $\mathcal T H_T=g_T-g$. Since $g$ is even and pitch reflection reverses the flow while preserving the band, using just the odd part of $H_T$ gives an error no larger than $\|g_T\|$. Conversely the invariant projection annihilates the derivative of any smooth function by the bounded endpoint difference. Any smooth odd function on angles and $[-1,1]$ can be approximated in $C^1$ by finite sums of odd pitch polynomials times angular trigonometric polynomials. For example truncate the smooth angular Fourier expansion then uniformly approximate the pitch derivatives and integrate from zero, imposing parity. An odd polynomial factors as $\xi$ times a polynomial in $\xi^2=1-\lambda b$. After multiplying by $b$ its coefficients are smooth angular functions, again approximable in $C^1$ by trigonometric polynomials. Thus the correction in (3) with the extended basis approximates the required derivative arbitrarily well. No uniform convergence rate follows. A fixed small basis trades off cost and resolution of cancellation.

## 4. Relation to existing work

[Rodríguez, Paul & Bhattacharjee, §3.1, especially Eqs. (3.1)–(3.5)](https://arxiv.org/pdf/2109.13080#page=6) already connect QS metrics to particle momenta, bounce integrals and the importance of the transform denominator. [Fu & Bhattacharjee, arXiv:2607.06903, §VII A, Eqs. (66)–(69)](https://arxiv.org/pdf/2607.06903#page=23) propose a distribution-weighted momentum defect and a bounce-averaged variant, minimizing over a class of symmetry fields. Their setting includes anisotropy. The present calculation uses a fixed flux of scalar-pressure MHD, subtracts derivatives along the unperturbed mirror flow and optimizes **scalar functions**. It needs no approximate Noether vector. In particular $K/w$ need not be divergence free when $KL\ne0$, since the Boozer volume density varies as $b^{-2}$. [Chen et al., arXiv:2608.02418, §§2.2–2.3 and 3](https://arxiv.org/pdf/2608.02418#page=4) pursue an objective constructed directly from a smoothed action and normalized pitches. The intended contributions here are the specific inequalities (1) and (3), the role of normalization and a test of their value. No claim of priority for particle weighting, drift or symmetry optimization is intended.

A lower bound on symmetry error, even if sharp, cannot be substituted on the right of an **upper** bound to get a lower bound on drift. These equations give a reason to compare the objectives, not a way around that logical gap.

