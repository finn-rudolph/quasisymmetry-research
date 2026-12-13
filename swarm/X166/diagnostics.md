# Translating the theorem into quantities a designer can evaluate

**Evidence.** The identities below follow by substitution and elementary inequalities. X166 grades the deductions **CLAIM, internally checked** pending review. [check.py](check.py) and its [exact output](check.txt) check the algebra in §§1, 3 and 4. The test of a proposed use in §2 is [numerical](pilot.md).

## 1. What the two-term objective measures

On a regular torus take full $2\pi$ joint Boozer angles $(\theta,\phi)$, $2\pi\psi$ toroidal flux, $b=|\mathbf B|>0$, $v=1/b$ and $V=v^2$. Here $G$ is the ordinary Boozer toroidal covariant coefficient. Write
$$
 \mathbf B^\flat=\beta\,d\psi+I\,d\theta+G\,d\phi,\quad
 \mathbf B\cdot\nabla=\mathcal J^{-1}(\iota\partial_\theta+\partial_\phi),
 \qquad \mathcal J=(G+\iota I)/b^2 .
$$
Use $K=N\partial_\theta+M\partial_\phi$ for a fixed primitive target. The unsquared expression in [Landreman & Paul, PRL 128, 035001 (2022), Eq. (1)](https://terpconnect.umd.edu/~mattland/assets/pdf/LandremanPaul_2022_PRL_Precise_quasisymmetry.pdf#page=2) is
$$
 R=\frac{(N-\iota M)(\mathbf B\times\nabla b)\cdot\nabla\psi
           -(MG+NI)\mathbf B\cdot\nabla b}{b^3}
   =-\frac{Kb}{b}.
$$
Indeed $(\mathbf B\times\nabla b)\cdot\nabla\psi=(I b_\phi-G b_\theta)/\mathcal J$. With $\|\cdot\|_2$ and bars denoting normalized **flat angular** norm and mean, the flux-surface average has weight $|\mathcal J|\propto V$. Thus
$$
 E^2=\langle R^2\rangle_{\rm flux}
  =\frac{\|Kv\|_2^2}{\|v\|_2^2}
  =\frac{\sum_{m,n}(Nm-Mn)^2|v_{mn}|^2}{\sum_{m,n}|v_{mn}|^2},
 \qquad v=\sum v_{mn} e^{i(m\theta-n\phi)}.
 \tag{1}
$$
In a code indexing $n$ by field period, multiply that index by the number of periods first. Equation (1) is for **this normalization**. Compare [Rodríguez, Paul & Bhattacharjee, JPP 88, 905880109 (2022), Eqs. (2.7–8), (3.1–3.3)](https://arxiv.org/pdf/2109.13080#page=4), which weight the spectrum of $b$ after a different normalization. Taking the reciprocal mixes harmonics. Resolve this transformation on a refined angular grid and check against direct differentiation. A maximum individual Fourier amplitude in tesla and a sum of squared residuals over surfaces cannot be compared as if they had the same units or weighting.

* The null condition on this surface, at infinite angular resolution, is exactly support on the line $\mathbb Z(M,N)$ for $v$, equivalently for $b$. The integer character orthogonal to $K$ is primitive. A constant passes for **every** target, so strength variation must be checked separately. Angular origins can be translated independently on each surface.
* At $M\iota=N$ no division occurred. For varying $b$ on the line, $\mathbf B\cdot\nabla b=0$ but $(\mathbf B\times\nabla b)\cdot\nabla\psi$ is not identically zero since $MG+NI=M(G+\iota I)\ne0$. No finite ratio exists. This explains why [R21's resonant examples](../../rounds/R21/RESULTS.md#one-interior-torus) pass (1). By contrast, for $\iota$ rational but $M\iota\ne N$, the target need not be resonant. A line trace may alias torus Fourier modes on a rational surface.
* For the angular projector $\Pi$ onto the target line, $\|(1-\Pi)v\|_2/\|v\|_2\le E$ by the integer gap. The converse needs control of high modes. A single off-line harmonic of $v$ contributes its squared amplitude times the **square** of the integer mismatch in the numerator. Even for kinematic spectra with fixed off-line energy the result can differ arbitrarily. No MHD realization of arbitrary spectra is assumed.
* For the continuum squared objective with any positive radial density on the full interval, zero implies $E=0$ on every regular torus by continuity. If the field also meets [the R22 assumptions](../../rounds/R22/RESULTS.md#L8), including nonconstant strength on each torus, it is axisymmetric. The same reasoning works for all radii in a dense set. A finite grid, a truncated mode set, or a weak triple-product test does not supply this premise.

## 2. A possible diagnostic for a missed peak

The [core deduction](core.md) motivates looking at the **whole low-degree transverse polynomial**. Penalizing the formal obstruction coefficient in [X161](../X161/theorem.md) would have no such interpretation. Compare the established near-axis cost on the variation of $B_{20}$ alone in [Landreman, JPP 88, 905880616 (2022), Eqs. (3.2–3.7)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/641A10DAC5D015F8D724DDC71F07F402/S0022377822001258a.pdf/mapping-the-space-of-quasisymmetric-stellarators-using-optimized-near-axis-expansion.pdf#page=7). The present proposal is a check on a **finite-radius field**, including all symmetry-breaking harmonics through poloidal order five. It is not asserted to be a new physical invariant.

Choose a proposed core edge $\psi_c>0$, $x=\sqrt{\psi/\psi_c}$. Fix the target and angular origins. The [pilot](pilot.md) uses the same stellarator-symmetry crossing at every radius. For general data one must transport the angular origins smoothly with the radius, for example by referencing a smooth family of marked points and checking the resulting phase convention at the axis. Arbitrary per-surface shifts can invalidate the fit even though (1) is unchanged. Use
$$
 t_i\in\{(1-\sqrt{3/5})/2,\ 1/2,\ (1+\sqrt{3/5})/2\},
 \quad x_i=\sqrt{t_i},\quad w_i\in\{5/18,4/9,5/18\}
$$
in corresponding order. Compute the complex harmonics of $U=Kv/\|v\|_2$ on these three tori. If the solver gives $b$, transform its reciprocal with angular oversampling. In (1) the normalized coefficients of $U$ are $i(Nm-Mn)v_{mn}/\|v\|_2$.

1. For each $(m,n)$ fit by least squares to powers $x^{|m|},x^{|m|+2},\ldots$ through degree five. Use zero for $|m|>5$. These powers are precisely those of a smooth Cartesian disk. Denote the fitted vector by $P(x)$. Keep both sine and cosine parts unless symmetry fixes one.
2. Report $E_{\rm est}=\max_{0\le x\le1}\|P(x)\|_2$, its location and the ratio to $\max_i E(x_i)$ when resolved. The squared curve is a polynomial of degree at most five in $t=x^2$. Test both endpoints and real critical points. No high numerical derivatives are required. A large difference flags additional radii to evaluate. Check fit residuals, discarded energy, and against a second choice of $\psi_c$. Evaluate at least one interior point omitted from the fit and at the edge before relying on the predicted peak.
3. With just scalar $E$ samples an origin-free check is the weighted RMS $E_G=(\sum_i w_i E(x_i)^2)^{1/2}$. Repeat at half the core radius, a quarter of the toroidal flux. For a fixed smooth disk with leading power $j$, $\log_2(E_G(a)/E_G(a/2))\to j$ as $a=\sqrt{2\psi_c}\to0$. Numerical noise, a crossover of powers, or cancellation can dominate the measured slope. Changing the field between radii destroys this inference. The slope itself is a poor objective since it ignores amplitude.

The proposed use is **adaptive radial sampling**. The fit can detect compensation by terms with different powers that have the same angular indices. Finer direct sampling of (1) measures the same error and may be cheaper or safer. There is no additional information if the whole function $E$ is already resolved. Nor does the fit approximate a coil perturbation or a shift in pressure. A shape reoptimization changes the coefficients.

### A conditional bound for the fitted peak

For a truncation in angular modes use a fixed orthogonal projection $Q$ and let $\epsilon_i$ bound the angular error of the supplied $U$ in that band. Suppose $\|Q U(ax)-P_*(x)\|_2\le L a^6 x^6$, where $P_*$ is the true degree-five Taylor polynomial in that band. Here and in §3 the argument $ax$ means the radius $r=ax$ in fixed units. For each $0\le m\le5$ let $V_m=(x_i^j)_{ij}$ for the allowed powers, $b_m(x)=(x^j)_j$, and $V_m^+$ be the least-squares inverse. Set
$$
 C(x)=\max_{m\le5}\|b_m(x)^t V_m^+\|_2.
$$
Full column rank follows from the distinct positive $t_i$. Every angular block of the fit error is the same linear combination within that block, so by Cauchy–Schwarz and summing orthogonal blocks,
$$
 \left|\,E(ax)-\|P(x)\|_2\,\right|
 \le \|(1-Q)U(ax)\|_2+L a^6 x^6+
 C(x)\left[\sum_i (\epsilon_i+L a^6 x_i^6)^2\right]^{1/2}.
$$
The first term can be omitted for the projected objective. Without a remainder, angular tail and error budget this is no certificate of performance. Interpolating in $x$ beyond 1 deserves a new test.


## 3. What three radii can and cannot hide

There is a rigorous reason to try these nodes. Write $U(r)=\sum_{j=0}^d r^j u_j+O_{L^2}(r^{d+1})$ in a smooth disk, using the **true** coefficients in one smooth gauge. A homogeneous polynomial of degree $j$ on the unit circle changes by $(-1)^j$ across a half-turn. The angular norm in the denominator of $U$ is smooth even in $r$. Hence $\langle u_j,u_k\rangle=0$ whenever $j+k$ is odd. For $d\le5$ the squared angular norm of the truncated polynomial is of degree at most five in $t=x^2$. The three-point Gauss–Legendre rule above is **exact for that polynomial**. This is a normalized flux integral, not necessarily a volume or orbit weight.

More precisely suppose the angular norm of the truncation error is at most $L r^{d+1}$ for $0\le r\le a$. Both $E_G(a)$ and $\big[\int_0^1 E(a\sqrt{t})^2 dt\big]^{1/2}$ then obey
$$
 E_{\rm rms}\ \ge\
 \left[\frac{\big(\sum_{j=0}^d a^{2j}\|u_j\|_2^2\big)^{1/2}}{\sqrt{T_d}}
              - L a^{d+1}\right]_+ ,
 \quad T_3=70,\quad T_4=435,\quad T_5=1953.
 \tag{2}
$$
Indeed the moment matrix for either truncated squared norm has $H_{jk}=2/(j+k+2)$ for even $j+k$ and zero otherwise. Each parity block is a positive Gram matrix. Its combined least eigenvalue is at least $1/\operatorname{tr}(H^{-1})=1/T_d$, as [checked exactly](check.txt). Apply the triangle inequality in the product norm. In particular $|E_G-E_{\rm integral}|\le2L a^{d+1}$. Entirely resolved measurements of $E$ at three radii therefore control the leading coefficients collectively at small radius. There is no such assertion for a single edge sample. For instance a permitted scalar polynomial factor $x(1-x^2)$ vanishes at $x=1$. This is an illustration in the polynomial space, with no claim of equilibrium realization.

**Conditional uniform consequence.** Choose fixed nondimensional field and length scales. Suppose a family has a common $a_0$, a common $L$, and the degree-$d$ data $\{(u_0,\ldots,u_d)\}$ have compact closure in the angular $L^2$ product, with **every limit realized in a class excluded by the corresponding order test** of [core.md](core.md#statement). Then $\delta=\inf(\sum\|u_j\|_2^2)^{1/2}>0$ by continuity. For $a\le\min(a_0,1)$, (2) is at least $a^d [\delta/\sqrt{T_d}-La]_+$. Thus the three-radius RMS cannot be $o(a^d)$ even after reoptimizing in that class. The requirement on limits is substantive. Finite Fourier parametrization of a boundary alone supplies no such compactness for equilibria, disk maps or their derivatives. No $\delta$ or $L$ for a real design class has been established here. Likewise a continuous volume functional on a compact class all of whose members and limits satisfy every R22 premise except angular QS and exclude rotation has a positive minimum, but R22 alone supplies neither the compactness nor the number.

## 4. A local check with an imposed current budget

This check comes from MHD and the physics of the [R21 resonant distinction](../../rounds/R21/RESULTS.md#L30), independently of X161. Compare [Rodríguez & Bhattacharjee, Phys. Plasmas 28, 092506 (2021), Eqs. (5–6)](https://arxiv.org/pdf/2105.07807#page=3) for the Pfirsch–Schlüter denominator and the separate issue of sheet currents. Assume a smooth equilibrium, without distributional currents. Use the project's units $\mu_0=1$ with $\lambda=(\operatorname{curl}\mathbf B)\cdot\mathbf B/b^2$ and $p'=dp/d\psi$. In SI take $\lambda=\mu_0 j_\parallel/b$ and replace $p'$ by $\mu_0 dp_{\rm SI}/d\psi$.

Contracting $d\mathbf B^\flat$ with $\mathbf B$ gives $(\partial_\phi+\iota\partial_\theta)\beta=G'+\iota I'+p'\mathcal J$. Also
$$
 \lambda=\frac{I(\partial_\phi\beta-G')+G(I'-\partial_\theta\beta)}{G+\iota I}.
$$
Consequently for every nonconstant harmonic,
$$
 (m\iota-n)\lambda_{mn}=-p'(mG+nI)V_{mn}.
 \tag{3}
$$
No inversion of the field-line derivative at resonance is needed. With the flat angular norm write
$$
 \sigma_V=\|V-\bar V\|_2,\qquad \Lambda=\|\lambda-\bar\lambda\|_2,\qquad
 A=MG+NI,\quad w=M\iota-N .
$$
Project (3) onto the nonconstant target line. If $p'A\ne0$ and a designer imposes $\Lambda\le\Lambda_*$,
$$
 |p'A|\|\Pi V-\bar V\|_2=|w|\|\Pi\lambda-\bar\lambda\|_2\le|w|\Lambda_* .
$$
At exact resonance the entire nonconstant target line of $V$ vanishes. Nonconstant strength then precludes exact angular QS. For detuning small enough the following lower bound may already be nonzero:
$$
 \boxed{\quad E\ \ge\
 \frac{\nu}{2\|v\|_\infty\|v\|_2}
 \sqrt{\left[\sigma_V^2-
       \left(\frac{|w|\Lambda_*}{|p'A|}\right)^2\right]_+}\quad .}
 \tag{4}
$$
Here $\nu=1$ always works. If the spectral support is restricted to $n$ a multiple of $P$ field periods, take $\nu=\gcd(|N|,|M|P)$. Indeed $\nu\|(1-\Pi)V\|_2\le\|KV\|_2\le 2\|v\|_\infty\|Kv\|_2$. Orthogonality of $\Pi$ and (1) give (4).

**Use and limits.** Compute all inputs on the same surface in the same flux units. Check (3) against current computed from the vector field, independently of this identity. In approximate data add $\|w(\Pi\lambda-\bar\lambda)+p'A(\Pi V-\bar V)\|_2$ to $|w|\Lambda_*$ in (4) to keep the triangle inequality valid for the supplied spectra. Truncation and errors in the profiles also need allowances before making any exclusion. On off-target lines flag $m\iota\simeq n$ and compare both sides of (3) without division. Small RMS symmetry error need not suppress a nearly resonant harmonic enough to give a small current response. A violation should trigger checks of resolution, force balance and surfaces, including a solver allowing islands where appropriate. This does not predict an island width.

The added constraint is on the **variation** of parallel current divided by strength. It differs from a limit on net toroidal current and from a bootstrap consistency penalty on a surface average. There is no universal budget supplied by R22. Without one use (3) as a consistency check. Bound (4) is frequently zero away from the target resonance, is silent for $p'A=0$, and should never reward flattening pressure or removing the desired strength variation. A useful decision test would specify a target range of $\sigma_V$, bounds on $v$, a pressure scenario and a current budget first, then screen transform choices for incompatibility with the desired $E$. Recompute nearby profiles with fully resolved current and compare the actual feasible set.


## 5. Three nonzero radii if the outer edge matters

An alternative to fitting a vector, using **only the usual scalar surface errors**, is right Gauss–Radau quadrature in $t=\psi/\psi_c$. Use
$$
 t_i=\left(\frac{4-\sqrt6}{10},\frac{4+\sqrt6}{10},1\right),\qquad
 w_i=\left(\frac{16-\sqrt6}{36},\frac{16+\sqrt6}{36},\frac19\right),
 \qquad E_R^2=\sum_i w_i E(a\sqrt{t_i})^2.
$$
This evaluates the selected edge directly. It uses a different sampling and weighting of a familiar objective. The three-point set $0,t_0,1$ with $0<t_0<1$ admits an undetected component $x(t-t_0)(t-1)$ of poloidal order one. No three distinct **positive** points have this defect through degree five. Whether such a polynomial component can occur by itself in an actual equilibrium is a separate question.

For the degree-five disk polynomial $P(x)=\sum_{j=0}^5(a x)^j u_j$, use $R(P)$ for the rule and $D(P)^2=\int_0^1\|P(\sqrt t)\|_2^2 dt$. Then
$$
 R(P)^2=D(P)^2+\frac{a^{10}\|u_5\|_2^2}{600},\qquad
 D(P)\le R(P)\le\sqrt2\,D(P),\qquad
 \max_{0\le x\le1}\|P(x)\|_2\le3 R(P).
 \tag{5}
$$
These assertions concern the polynomial. They do **not** require that the three samples be phase aligned. In a single smooth gauge write $P(\sqrt t)=A(t)+\sqrt t B(t)$ with even and odd poloidal subspaces orthogonal and $A,B$ quadratic. The rule integrates powers through four and exceeds the integral by $1/600$ on $t^5$. The only term of that degree is the squared norm of the leading coefficient of $B$. For the weight $t$ the monic quadratic $t^2-6t/5+3/10$ is orthogonal to $1,t$ and has squared norm $1/600$. Thus $\int_0^1 t\|B\|^2dt\ge a^{10}\|u_5\|^2/600$, proving the RMS bounds.

For the peak let $\ell_i$ be the quadratic cardinal polynomials of the nodes. Cauchy–Schwarz bounds the two squared evaluations by the corresponding weighted sample energies times $K_e=\sum_i\ell_i^2/w_i$ and $K_o=t\sum_i\ell_i^2/(t_i w_i)$. The [exact identities](check.txt) are
$$
 \begin{aligned}
 9-K_e &=36t(1-t)(5t^2-5t+2),\\
 9-K_o &=3(1-t)\left[(10t^2-7t)^2+27(t-2/9)^2+5/3\right].
 \end{aligned}
$$
Both are nonnegative, proving (5). The factor three is sharp for this polynomial class by the even polynomial proportional to the last cardinal function. No claim of optimal sampling for all design goals is intended.

For the actual field, if $\|U(ax)-P(x)\|_2\le\delta$ throughout the core then
$$
 E_{\rm integral}\le E_R+2\delta,\qquad
 \sup_{0\le r\le a}E(r)\le3E_R+4\delta .
$$
Apply the triangle inequality twice. Numerical error in the weighted samples must be added to $E_R$ as well. The sign of the tiny quadrature bias on the true field is unconstrained. In particular one should **not** interpret $600(E_R^2-E_G^2)$ on numerical data as a measurement of $\|a^5 u_5\|^2$. Higher terms of the field can pair with lower terms at the very same degree. I would compare this weighting, the Gauss rule, and direct edge checks for sensitivity to radial compensation before using any of them in an optimizer.

