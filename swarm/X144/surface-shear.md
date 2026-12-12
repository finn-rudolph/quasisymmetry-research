# The initial surface at nonzero shear

This file completes the initial step (5),(8) of [radial-shear.md](radial-shear.md). The starting surface is the closed solution of [phase.md](phase.md). We prove a local correction result for the trace alone. It allows the initial surface to agree to all orders in $\gamma$ with that of [formal-shear.md](formal-shear.md). The radial coefficients are determined separately.

## 1. Three residuals on the boundary

Use the scaled boundary unknowns of phase.md
\[
 U_{\rm pl}=R(t)(y+u Y_{\rm pl}),\quad Z_{\rm ax}=u Z_1,\qquad
 A_{\rm wave}=u A_1,\qquad u=m^{-2/3},\quad y=(\cos\theta,\sin\theta),
 \quad t=m\tau .
\]
They define $X$ by transverse.md §1. Keep the symmetries, phase $z$, scalar $c_0$, fixed first sine coefficient of $z$ and real amplitude of phase.md. Here $R(t)$ is planar rotation. The scalar profile $R(x)$ of radial-shear.md equals one at the surface. Take $a=\widehat E_1$, $E=e^{-i\chi}$, $\chi=4\theta-z$, and $C=4 m u\epsilon^2 c_0/a^2$. On any trial trace put
\[
 h=|V|^2,\quad F=\log h/(2u),\quad
 b=\frac{V\cdot X_\theta}{h},\quad b_s=\frac{b}{m\epsilon^2},\quad
 A=X_\theta-b V,\quad N=\frac{X_\theta\times V}{|X_\theta\times V|}.
\]
These use the unscaled $b$ of radial-shear.md and scaled $b_s$ of transverse.md. Write $H(0)$ for the time mean of the prescribed $h$ from the strength trace. Solve
\[
 \frac1u Q b_s=0,\qquad
 \frac1u(F-\tfrac12)-\operatorname{Re}(A_1 e^{it} E)=0,\qquad
 \frac{a^2 C}{2m u^2}\mathcal Q_\theta[\text{right side of (8)}]=0 .
                                                               \tag{11}
\]
In the last expression (8) is from radial-shear.md and $\mathcal Q_\theta$ removes ordinary angular mean. In off-solution evaluations use $\Pi b$ for $b$ in (5) there and in the terms exterior to time averages in (8) and $D_Y$. Use the geometric $A,N$ as just defined. In terms involving $E_0$ one can use $\partial_\theta-b\partial_\tau$. The resulting expressions are analytic functions of the trace and its derivatives on a neighborhood in a narrow strip. At a solution define $H'(0)$ by the mean in the last equation. At $\gamma=0$ the third residual is identically (4) of phase.md, including off solutions. Indeed the $C kD_0$ term after the scaling is $4c_0\mathfrak D$ and the subtracted constants in the $\mathfrak L$ term vanish under projection.

## 2. Surface variations

At fixed sufficiently large $m$, and sufficiently small $\gamma$ depending on $m$, the **exact** derivative of (11) has a right inverse bounded from analytic data to analytic corrections on narrower strips with polynomial width cost. The bounds are uniform near the closed surface in a low smooth norm on each strip. We prove this directly, without varying the equations on the disk.

Write the correction as
\[
 \delta X=u\big(m\epsilon^2 v_* V+\eta_* A+\epsilon q_* N\big).
\]
Here $v_*,\eta_*,q_*$ are three scalar surface functions. Direct differentiation, or the general radial formula of formal-shear.md §4, gives
\[
\begin{split}
 \delta F/u&=T v_*+u v_* T F
            -\frac{\partial_\tau V}{u h}\cdot(\eta_* A+\epsilon q_* N),\\
 \delta b_s/u&=\partial_\theta v_*-u b_s T v_*+u v_* T b_s
         +\frac{|A|^2}{\epsilon^2 h}T\eta_*
                   -\frac{2}{h}N\cdot T(A/\epsilon)\, q_* .
\end{split}                                                       \tag{12}
\]
Here $T=m^{-1}\partial_\tau$ on physical vectors, with the moving-frame terms included. In particular there is no meridional derivative of $\eta_*,q_*$ and no time derivative of $q_*$. On bounded smooth scaled traces near the limiting one, as $u\to0$ the two expressions tend in coefficient norms to
\[
                  T v_*+q_*,\qquad
                  \partial_\theta v_*+T\eta_*+2 q_* .          \tag{13}
\]
For example $\partial_\tau V/(m\sqrt u)$ tends to the inward radial vector in the rotating section, $\epsilon m=\sqrt u$, and $A/\epsilon$ tends to the unit tangent of that section. These limits include the conversion to scaled embedding variations
\[
 \delta Y_{\rm pl}\longrightarrow q_* y+\eta_* Jy,\qquad
 \delta Z_1\longrightarrow v_*-\eta_*.
\]
The convergence follows also from (1),(6) of transverse.md.

Prescribe $v_*,\Pi\eta_*,\delta A_1$ temporarily. Solve the linearized second equation of (11) algebraically for $q_*$ since its coefficient is near one. Then solve the first equation for $Q\eta_*$ by the zero-mean $T$ primitive. To see the estimate precisely, use $\mathcal B_w$ of [phase-inverse.md](phase-inverse.md), the exponentially weighted strip $L^2$ norm with one extra meridional derivative. For $Q\eta_*$ use the sum of the norms of it and $T\eta_*$. After the algebraic substitution the projected operator on this space is $T$ plus a small bounded perturbation into the zero-mean part of $\mathcal B_w$, by (12),(13). The perturbation uses only multiplications by smooth small coefficients, controlled on the two-variable strip edges by the product rule. Hence the inverse exists by a geometric series, with uniform bound. The data consist of the first two right sides, the phase variation, the prescribed $\delta A_1,\Pi\eta_*$, and $v_*,T v_*,\partial_\theta v_*$ in $\mathcal B_w$ (circle norm for a time mean). Thus the whole trace response is controlled at the same width.

For the particular solution at fixed phase set all temporarily prescribed variations to zero. For the response to a phase variation $\delta z$, use the following choice. Differentiate the **explicit limiting solution** in phase.md §1 for the phase $z$ at the bifurcation point used to start phase-inverse.md, in direction $\delta z$. Prescribe $\delta A_1$ from $A_1=1/a$, $v_*$ from the limiting $v$ in that formula, and $\Pi\eta_*=0$. The differentiated $v$ has only fast modes $\pm1$ and gains one meridional derivative by the denominators $j-1,j+3$ in the harmonic potentials. This proves the required bounds for the prescribed data from the $\mathcal B_w$ circle norm of $\delta z$. At the limiting point the differentiated full solution satisfies both trace equations and has precisely these choices in (13). Hence the response there is the exact derivative of that explicit solution by uniqueness of the two solves. These choices are equivariant under the finite symmetries, also by uniqueness or by averaging over the symmetries. In particular all data for the final scalar equation have the even symmetry of phase.md. The response for positive $u$ and nearby scaled traces is close to this limiting response in operator norm by (12) and the geometric series estimate.

## 3. The remaining angular equation

As in phase-inverse.md §2, the derivative of the last residual at $\gamma=0$ acts boundedly from trace $\mathcal B_w$ and phase $\mathcal B_w$ to the circle norm $\mathcal D_w$ with no meridional derivative. This bound and its continuity at the limiting data were proved there using the expansions of phase.md. Therefore upon using the response from §2 here at $\gamma=0$, the remaining operator on $(\delta z,\delta c_0)$ is close to the derivative of (5) of phase.md at the bifurcated phase. This uses the same chain rule along the explicit limiting solutions as in phase-inverse.md. It is invertible on the subspaces with the first phase coefficient fixed and range even with zero mean, by phase.md §4, for sufficiently large $m$ and sufficiently close scaled traces.

At fixed such $m$ the extra terms for $\gamma\ne0$ are a small bounded perturbation in the same norms. Indeed they have an explicit factor $\gamma$, and (6)–(8) of radial-shear.md involve at most one meridional derivative on a variation. This includes $E_0 v_1^*$, where the meridional derivative falls on a primitive of $Qh$ and $h$ contains only time derivatives of $X$. All the variation terms with time derivatives in the scalar row are averaged. A centered primitive inside an average pairing can be transferred to the smooth coefficient with a minus sign. Move the time derivatives onto smooth coefficients by integration by parts as in phase-inverse.md §2. This works also for a primitive inside another primitive by successive transfers. The resulting operators have the claimed bounds, uniformly for nearby traces with bounded low derivatives, for example through order 60 on the strip. In particular there is no loss of an extra meridional derivative from the new terms.

Solve the last equation after moving the effect of the particular solution to its right side. Add the response of §2 to obtain the correction. This proves the claimed exact right inverse. From the weighted $L^2$ estimate, ordinary derivatives through any fixed order on a smaller strip follow by exponential Fourier summation with polynomial cost in the inverse width difference.

## 4. From an approximate trace to a solution

Start on a strip strictly within those above from a trace close to the closed solution in $C^{60}$ and with sufficiently small residual in that norm. Use successive strip widths $W(1+2^{-i})$ with $W>0$. For each Newton correction the $C^{63}$ norm on the next strip is at most $C_1 2^{p i} e_i$ where $e_i$ is the $C^{60}$ residual on the current strip. This is the right inverse estimate just proved. For the Taylor remainder we need uniformly bounded $C^{63}$ traces on the next strip, which we can ensure by starting close in $C^{63}$ and summing the corrections. The nonlinear expressions use at most two derivatives, analytic products and the bounded averages and primitives. Thus $e_{i+1}\le C_2 2^{2pi} e_i^2$ with $p$ the fixed width exponent. Increasing a constant $D>1$ gives $e_{i+1}\le D^{i+1} e_i^2$. Then $D^{i+3} e_{i+1}\le (D^{i+2}e_i)^2$, proving convergence and the required closeness by the summable bound, for small $e_0$. Convergence with every derivative on a still smaller fixed strip follows by Cauchy estimates. In particular the change in every fixed smooth norm there is $O(e_0)$. All constants can depend on the fixed $m$ and the phase branch.

Applied to initial data whose residuals are flat in $\gamma$ in these norms, this correction is flat in $\gamma$ as well, in the sense of bounds by every power of $|\gamma|$. Parameter differentiability away from zero is not needed. This proves the surface assertion required for the smooth realization.

