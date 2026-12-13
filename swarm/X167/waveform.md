# The exact last QA torus

**CLAIM.** The examples in [all_modes.md](all_modes.md), including positive toroidal field and either pressure sign, can be chosen to have the following exact set of angular QS tori. **Every regular torus from the core through the joining torus is QA. No torus beyond it is angular QS of any helicity.** Take the outer boundary sufficiently close to the join on the nonsymmetric side. The same choice works for the [fixed-boundary families](fixed.md).

This gives a test using only the physical field on the departing tori. It avoids inferring a failure of angular QS from a failure of spatial rotation.

## 1. A necessary time-average identity

Write $F=|B|^2$. On a joint Boozer torus the vector $B/F$ has constant angular components, since its contractions with the two constant leaf forms $B^\flat$ and $\iota_B\nu$ are 1 and 0. Suppose $F=f(\chi)>0$ with $\chi=M\vartheta_B-N\varphi_B$. In physical magnetic time $v$, with $d/dv=B$, one has $d\chi/dv=c f(\chi)$ for a constant $c$ on the leaf. If $c=0$ then strength is constant along each line. Otherwise on any closed line the time average of $F^2$ equals
$$
 \frac{\int_0^{2\pi} f(\chi)\,d\chi}
      {\int_0^{2\pi} f(\chi)^{-1}\,d\chi}
$$
by integrating over the integer number of phase turns. In particular it is independent of the line.

In our coordinates $B=b(s)\partial_t$. On each new torus strength varies along the lines, by continuity from the joining torus where it already varies along the reference meridian. This follows uniformly in the line label by comparison at two fixed times. The average just described is
$$
 \mathcal W(X,s)(\alpha)=\overline{F^2}
                  =b(s)^4\overline{(X_t\cdot X_t)^2},
 \tag{1}
$$
where the bar is the average in $t$ over one meridian turn. In the twisted version the line may take several such turns to close, but the integrand in the rotating frame is already periodic after one turn. It suffices to exhibit a nonzero $\alpha$ harmonic in (1) for every sufficiently small $s>0$.

First compute the response to the normal and shift vector $G$ of [closed (7)](closed.md#2-a-reference-solution-and-the-singular-linearization). At zero azimuthal advance and at the join, $G=d n+\xi X_t,\ K=2d\kappa,\ \partial_t\xi=-K$ by [rates (1)](rates.md#1-meridians-and-derivatives-of-the-averages). For fixed $b$,
$$
 \delta_G F=2d\kappa F+\xi\partial_t F+2F\partial_t\xi
           =-K F+\xi\partial_t F,\qquad
 \delta_G\mathcal W=-\overline{K F^2}.
$$
The last equality integrates by parts. At the zero-thickness data $u=1$ this is
$$
 -2b^2\oint \rho^{-3}\kappa\,\frac{d\ell}{2\pi}\ne0 .
 \tag{2}
$$
Indeed the limiting signed moment of the polygons is $(3+R^{-3}-2a^{-3})/2>0$, for right edge $R$ and tip $a$ in either [filling §1](filling.md#1-target-data-at-the-join) or [all_modes §3](all_modes.md#3-realization-with-decreasing-pressure-and-finite-winding). The smoothing argument works for the smooth weight $\rho^{-3}$ since $\rho$ stays bounded away from zero. Choose the approximations to retain this strict sign. The nonzero pairing persists for small positive thickness and small positive rational advance by continuity in the rotating frame. There is no loss at high frequency in this pairing. A factor $e^{ik\alpha}$ on $G$ simply factors out of the derivative of (1), which uses only $\partial_t$.

## 2. A leading harmonic of the nonlinear field

Here are details ensuring that the tail of the exact solution cannot hide (2). Use (1)–(8) of [all_modes.md](all_modes.md) with the following choice of weights. Restrict the harmonics to $k_*\mathbb Z$ with a fixed admissible integer $k_*>0$ large enough that
$$
 \lambda=\sqrt{(A_0+A_2 k_*^2)/d(0)}
       >\beta_0=\sqrt{\max(0,A_0/d(0))}.
$$
In this section $d(0)$ means the cubic coefficient in [all_modes (1)](all_modes.md#1-linear-estimate-in-two-angular-strips). Take
$$
 \max(\beta_0,\lambda/2)<\sigma<\lambda .
$$
For nonzero multiples, $c=\inf_{k\ne0}(\lambda_k-\sigma)/N_k>0$ by the positive leading slope of $\lambda_k$ in $|k|$ and its strict increase. Use both projections forward at $k=0$, where the matrix exponential for positive times $v$ is bounded by $C(1+v)e^{\beta_0 v}$. At the nonzero modes use the same forward negative and backward positive inverses as before. In place of (7) there take
$$
 \sigma\le\partial_\tau\log W_k\le\sigma+cN_k/2 .
$$
This gives exactly the required inverse bound $C/N_k$, since the backward gap at nonzero modes is at least $cN_k/2$, and at the zero mode $\sigma>\beta_0$. The rest of the proof is unchanged. Prescribe nonzero small conjugate endpoint inputs just at $\pm k_*$, of modulus $\delta$. The summed solution norms are $O(\delta)$ and the summed source norms are $O(\delta^2)$.

Fix the harmonic $k=k_*$ and use the equations (2), (5) of [all_modes.md](all_modes.md). Write $x=x_+v_++x_-v_-$ in eigenvectors with first component 1. This normalization is possible since the upper right entry of $M_k$ is nonzero. Then $h=x_++x_-+e/D$, and $|x_+(\tau_b)|$ is a fixed positive constant times $\delta W_k(b_*)$. All constants below may depend on $k_*$. We prove
$$
 x_+\ne0,\qquad
 \frac{\dot x_+}{x_+}\longrightarrow\lambda,\qquad
 \frac{h}{x_+}\longrightarrow1,\qquad
 \frac{y}{s^p x_+}\longrightarrow G(0)/\lambda
 \quad(s\downarrow0),
 \tag{3}
$$
in a smaller positive strip for the last limit, with $p=3/2$ as in that proof.

Use the same norms restricted to $(0,s]$, writing $Z(s)=\sup_{0<u\le s}|x(u)|/W_k(u)$. For the fixed harmonic, integration in the regular equation from zero without the angular derivative factor gains $s^p/\sigma$ in norm 0. Using (4) there to control $L_k y$ by the norm 1 gives
$$
 \|y\|_{0,(0,s]}\le C s^p\big(Z(s)+\delta^2s^{-3}W(s)\big).
$$
In fact $\|e/D\|_{0,(0,s]}\le C\delta^2 s^{-3}W(s)$ and $\|f\|_{0,(0,s]}\le C\delta^2 W(s)$ by the source norms and monotonicity of $W/s^3$. Thus the remainder in $\dot x=M_k x+R$ satisfies the local version of (6),
$$
 \|R\|_{0,(0,s]}\le C\sqrt{s}\,Z(s)+C\delta^2 s^{-3}W(s).
$$
Here $s^{-p}\ell_k f$ on the interval uses monotonicity of $W/s^p$, and the fixed-$k$ term with $y$ uses the preceding bound. Integrating on this shorter interval with positive endpoint datum $x_+(s)$ bounds $Z(s)$ by $C|x_+(s)|/W_k(s)+C\|R\|_{0,(0,s]}$. The negative projection uses no endpoint term. After absorption we obtain
$$
 |R(s)|+|x_-(s)|\le C\sqrt{s}\,|x_+(s)|+C\delta^2 s^{-3}W(s)^2 .
 \tag{4}
$$
The constants in these inequalities are uniform for a sufficiently small preliminary endpoint $b_*$ by the estimates of [all_modes §1](all_modes.md#1-linear-estimate-in-two-angular-strips).

Choose $\eta>0$ with $\lambda+\eta<2\sigma$ and the endpoint small enough that the coefficient of $|x_+|$ in the projected error is at most $\eta$. The scalar inequality
$$
 \partial_\tau |x_+|\le(\lambda+\eta)|x_+|+C\delta^2 s^{-3}W^2
$$
holds almost everywhere. Integrating to $\tau_b$ gives
$$
 |x_+(\tau)|\ge e^{(\lambda+\eta)(\tau-\tau_b)}
 \left(|x_+(\tau_b)|-
 C\delta^2\int_{-\infty}^{\tau_b} e^{(\lambda+\eta)(\tau_b-v)}
                            s(v)^{-3}W(s(v))^2\,dv\right).
$$
The integral is finite by the strict inequality on $\eta$. With $b_*$ fixed take $\delta>0$ small enough to keep at least half the endpoint magnitude. Hence $\delta^2s^{-3}W^2=o(|x_+|)$, even after multiplication by any fixed power of $s^{-1}$. This proves the first three assertions of (3) by (4) and the formula for $h$.

The local regular bound now gives $\|y(s)\|_{\rho(s)}\le C s^p|x_+(s)|$, where $\rho(s)$ is the angular strip radius. On a smaller strip $L_k y=o(|x_+|)$ by the one-derivative estimate, and $f=o(|x_+|)$. Integrate $y'=G h+L_k y+f$ from zero. In the rescaled integral for $y(s)/(s^p x_+(s))$, let $v=\tau(s)-\tau(u)$ at the integration point $u$. The factors $u^p/s^p$ and $x_+(u)/x_+(s)$ tend to $1$ and $e^{-\lambda v}$ at each fixed $v\ge0$. The first factor is bounded by 1 and the second by $e^{-\lambda v/2}$ for small $s$, by the logarithmic derivative in (3). Dominated convergence gives the last limit in (3). It holds with one $t$ derivative upon a further small strip loss.

## 3. Consequence

The $k_*$ coefficient of (1) at the actual solution is its first differential at the reference applied to this $y$, plus $O(\delta^2 W^2)$ from the nonlinear terms, by the two-angle norm. Dividing by $s^p x_+(s)$ thus gives a limit $\delta_G\mathcal W(0)/\lambda\ne0$ by (2)–(3). This excludes every angular QS helicity on each sufficiently close exterior torus, and the domain may end at any such nearby leaf.

On the inner side rotation gives QA in the marked joint angles by [filling §5](filling.md#5-a-sheared-qa-shell-with-both-field-components-present). On the whole transition the squared strength is uniformly close to $\rho^{-2}$ on the initial meridian by the smallness estimates for $x-1$, displacement and change of the toroidal coefficient. It therefore varies on each leaf up to and including the join. In the vacuum, $\rho$ varies on every regular compact rotational torus. In the optional [fixed-boundary insert](fixed.md) the added term in (3) there is constant on each such torus and cannot remove the variation. This proves the claimed exact set of angular tori.
