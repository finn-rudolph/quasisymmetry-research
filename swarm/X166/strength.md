# Direct bounds for strength errors, without differentiating the surface spectrum

**X166 CLAIM, pending review.** This is an extension of the [field-line argument](tracing.md). It addresses the ordinary symmetry-breaking part of $b=|\mathbf B|$, as distinct from its helical derivative. One cannot infer a lower bound on the former by dropping the frequency weights in a lower bound on the latter.

Throughout use the vacuum hypotheses and notation of [tracing §§1–2](tracing.md#2-what-it-takes-for-this-relaxation-to-give-a-nonzero-floor), $M=1$, $G>0$, $d\phi=\mathbf B^\flat/G$, $Y=G\mathbf B/b^2$ and $F_s$ its flow. Denote the flat Boozer projection onto $n=mN$ by $\Pi_N$. For a given torus consider
$$
 Q_2=\|(1-\Pi_N)b\|_{L^2_{\theta,\phi}},\qquad
 Q_\infty=\|(1-\Pi_N)b\|_{L^\infty_{\theta,\phi}}.
$$
Use normalized angular measure. The former is the square root of the sum of squared off-line **complex** Fourier coefficients. The latter is the supremum of the entire discarded field, not of individual coefficients. Uniform upper and lower field bounds allow division by the mean strength at the price of a constant. An area-weighted projection also has a lower bound in terms of $Q_2$ if its normalized weight relative to flat angular measure is bounded below positively, by minimizing over the same space of profiles.

## 1. A necessary test from shifted waveforms

Take any fixed finite set of shifts $S$ with probability weights $p_s>0$. Write $b_s=b\circ F_s$. At $x$ consider
$$
 L(x,t)^2=\inf_{\substack{y\in\mathcal U\\\phi(y)=\phi(x)+t}}
        \sum_{s\in S}p_s |b_s(y)-b_s(x)|^2 ,\qquad -\pi\le t\le\pi .
$$
The search region $\mathcal U$ must contain the torus under test. Use a region where all the shifted observations exist. Compare [X140's strength profiles in potential time](../X140/continuation.md#1-geometry-and-the-meaning-of-a-selected-leaf) and [its local test](../X140/weak.md). The infimum here allows any corresponding point in the destination section. It can understate the QS error. A local search gives an **upper** estimate of the infimum and cannot alone certify an exclusion.

For the actual helical shift $T_t:(\theta,\phi)\mapsto(\theta+Nt,\phi+t)$ on the torus, $y=T_t x$ is admissible and $F_s$ commutes with $T_t$. Both preserve flat angular measure. Thus
$$
 \langle L(\cdot,t)^2\rangle_{\theta,\phi,t}\le 2Q_2^2,
 \qquad \sup_{x\ {\rm on\ torus},\,t} L(x,t)\le 2Q_\infty . \tag{1}
$$
For the first bound, the mean of $b\circ T_t$ in $t$ is the orthogonal projection $\Pi_N b$. Expanding the squared difference gives the factor two. The second uses invariance of $\Pi_N b$. On a filled core $\mathcal V\subset\mathcal U$, use $dV=G b^{-2}\,d\psi\,d\theta\,d\phi$ to obtain
$$
 \int_0^{\psi_c} Q_2(\psi)^2\,d\psi
 \ \ge\ \frac{1}{2(2\pi)^2G}
       \int_\mathcal V b^2 \langle L(x,t)^2\rangle_t\,dV . \tag{2}
$$
The targets can even vary measurably by torus.

## 2. Uniform volume bound

In the uniform vacuum class of [tracing B](tracing.md#2-what-it-takes-for-this-relaxation-to-give-a-nonzero-floor), for any fixed $C$, consider filled cores of total flux $2\pi\psi_c=\pi a^2$ lying inside the radius $Ca$ geometric tube. There are class constants $c_*,a_0>0$ such that
$$
 \boxed{\displaystyle
 \left(\frac1{\psi_c}\int_0^{\psi_c}Q_2(\psi)^2\,d\psi\right)^{1/2}
 \ \ge\ c_* a^4,\qquad 0<a<a_0 .} \tag{3}
$$
In particular at least one torus has that much aggregate off-line strength RMS.

*Proof.* Take the [five shifts](tracing.md#6-five-shifts-suffice) with $T=2\pi$. Work on a compact arc of strictly positive axis curvature. There the pair of observables
$$
 P(x)=(b(x),b_T(x))
$$
is a local coordinate system on each section by the elliptic return and [the rank calculation](tracing.md#3-proof-of-a). The gradients of $b_s$ are nonzero multiples of those of $1/b_s$ wherever either is nonzero. For small $|t|$ define $H_t x$ uniquely near the axis by
$$
 \phi(H_t x)=\phi(x)+t,\qquad P(H_t x)=P(x).
$$
Take the arc and time interval sufficiently short and nested inside the coordinate patch. The construction applies on a fixed smaller tube. For any $y$ as in §1 lying in this patch, bounded inverse derivatives give
$$
 \big|b_s(H_t x)-b_s(x)\big|
 \le |b_s(y)-b_s(x)|+C'|P(y)-P(x)|.
$$
One can make the estimate uniform by using smaller product boxes in the coordinate image. Consequently, for a sufficiently small search tube $\mathcal U$ containing the core,
$$
 \sum_{s\in S}|g_s(x,t)|^2\le C'' L(x,t)^2,\qquad
 g_s(x,t)=b_s(H_t x)-b_s(x). \tag{4}
$$
No differentiation of the measured error has been used.

There must be a curved arc and an arbitrarily small time interval about zero on which the transverse Taylor coefficients of the $g_s$ through degree four are not all zero. Otherwise differentiate these **identities for the coefficients** at $t=0$. The resulting vector $K_p=\partial_t H_t|_0$ has $d\phi(K_p)=1$ and $K_p b_s=O_5$ at every curved point for all five shifts. It would also annihilate $1/b_s$ through four. This contradicts [the five-shift argument](tracing.md#6-five-shifts-suffice), since this admissible vector would make the smooth least-squares residual vanish to the forbidden order.

If (3) failed, take the compact subsequence of [tracing §4](tracing.md#4-proof-of-b). Choose such an arc, times and coordinate patch for its limit. The pair maps, inverse charts and $g_s$ converge in the needed derivatives after shrinking the patch. Thus the unscaled Taylor coefficients have integrated squared norm bounded below by a positive constant on that fixed arc and time interval. The rescaled section interiors have uniformly positive area in a fixed disk. Apply exactly the polynomial norm and remainder estimate of tracing §4 to the $g_s$, integrating also in $t$. Equation (4) gives the corresponding squared lower bound of order $a^8$ in the normalized volume, contradicting (2). The overall factor is consistent because $|\mathcal V|$ and $G\psi_c$ are comparable under the field bounds.

## 3. Three surfaces

Use the same class and three fixed positive flux fractions as [tracing C](tracing.md#2-what-it-takes-for-this-relaxation-to-give-a-nonzero-floor), with simple section circles and smooth angular charts on those tori. The following are two further consequences for tori in a sufficiently small geometric tube.

* With no further shape assumption, $\max_i Q_{\infty,i}\ge c a^4$.
* Suppose additionally that the section curves in the angular parameter $\theta$, divided by their maximum distance $\rho_i$ from the axis, are uniformly equicontinuous, with a common modulus. For instance a common upper bound for $|\partial_\theta z_i|/\rho_i$ suffices. Then $\max_i Q_{2,i}\ge c a^4$. The constant may depend on that modulus.

Here $c>0$ is uniform under the indicated bounds. Either statement permits replacing one of the three tori by the axis with its corresponding error $\|b_0-\bar b_0\|$ in longitude. In the $L^2$ version no estimates on higher angular derivatives are assumed.

*Proof.* Suppose the respective three measurements are $o(a^4)$ on a countersequence shrinking into the axis. A contradiction to the existence of any common tube and positive constant provides such a sequence by choosing the tube radius and putative constant both tending to zero. Take a compact limit and an arc and interval $|t|\le t_0$ for (4), with nonzero limiting coefficient energy. For $x$ on a measured torus, write
$$
 e_t(x)^2=\sum_{s\in S}p_s|b_s(T_t x)-b_s(x)|^2.
$$
By the argument of (1), $e_t$ is $o(a^4)$ uniformly in the first case, or has $L^2_{\theta,\phi,t}$ norm $o(a^4)$ in the second. Both $|T_t x-H_t x|$ and every $|g_s(x,t)|$ are bounded by a constant times $e_t$ on the patch, using the same coordinates. In the second case restrict to good longitudes on the arc with $\|e_t\|_{L^2_{\theta,t}}\le a^2$ simultaneously on the measured curves. This excludes a set of measure $o(1)$. In the first case use the entire arc.

On a section let $J_t=F_{-t}H_t$ and $A_t$ be its transverse derivative at zero. Then $A_0=1$ as a linear map. In the coordinates $z$ of tracing §4, divide the curves by $\rho_i$ and subtract their angular means, writing $u_i=\zeta_i-\bar\zeta_i$, $\zeta_i=z_i/\rho_i$. As in [tracing §7](tracing.md#7-stronger-sampling-conclusions) we have $a=O(\rho_i)$ and the maximum modulus of each $\zeta_i$ at each section is bounded below. The true map $F_{-t}T_t$ advances $\theta$ by $-w_i t$, $w_i=\iota_i-N_i$, so Taylor expansion and mean subtraction give
$$
 u_i(\theta-w_i t)=A_t u_i(\theta)+o(1)
 \tag{5}
$$
uniformly in the first case, in $L^2_{\theta,t}$ in the second. The remainder is controlled by $O(\rho_i)$ plus the rescaled $e_t$ bound. The same angular return argument as in tracing §5 gives $|w_i|\ge c_0>0$.

In the first case, use $t=-h/w_i$ in (5) for small $h$. Since $A_t-1=O(|t|)$, the curves are equicontinuous up to a uniform $o(1)$, which suffices for subsequential uniform convergence. In the second case this compactness is assumed. A constant limit is impossible by invariance under the elliptic linear return and the positive lower bound on maximum modulus. Nor can $|w_i|\to\infty$. In that case the left side of (5) tends weakly to zero in $(\theta,t)$ by finite Fourier approximation of the limiting centered curve and oscillation in $t$. The right side has a nonzero strong limit since $A_0$ is the identity. Thus take a finite nonzero limiting $w_i$.

The limiting translation equation holds for every $(\theta,t)$ by continuity. Differentiating in $t$ at zero is legitimate since for any fixed $\theta$ the right side gives a smooth parametrization near it. This gives a two-dimensional autonomous linear ODE for the centered curve. As in tracing §§5–7 its image is a nondegenerate ellipse covered once, centered at zero. The enclosed areas converge even without derivative convergence. Indeed the winding of the approximating simple curves about every point off the limiting ellipse is eventually the winding of that ellipse, and the indicators of the interiors converge almost everywhere in a bounded disk. Thus $\rho_i/a$ stays bounded. Rescale by $a$ and the limiting ellipses are distinct by the different fluxes. These arguments apply to any converging sequence of good sections.

Apply the polynomial inequality (9) of [tracing §5](tracing.md#5-proof-of-c) to each $g_s$ for each small $t$. Its uniformity on good sections follows by the same contradiction using these three limiting ellipses. With an axis sample use the two-ellipse argument of tracing §7, and the axial translation $T_t$ for the two-value estimate there. Integrating the squared norm over good sections and the small time interval contradicts $g_s=o(a^4)$ in the measured norm just as in §2 above.

**Limits of §3.** With these hypotheses alone this argument gives neither a lower bound on one reported maximum Fourier amplitude nor the value of an objective truncated to a prescribed Fourier box. Section 4 adds shape control for the first question. Neither gives a numerical confinement floor. The shape hypothesis in the sampled $L^2$ statement prevents almost all the angular weight concentrating on a small part of a section. I have not removed it for this strength norm. The derivative-based result in tracing §7 has its own parameter control from (8) there.


## 4. A bound on the largest individual off-line coefficient

**Additional X166 CLAIM.** Suppose in §3 there is a common bound
$$
 \|\partial_\theta z_i\|_{L^2_{\theta,\phi}}\le C_\theta\rho_i
 \tag{6}
$$
on each positive-radius torus. Here $z_i$ is the transverse position at fixed vacuum longitude, using the uniformly regular frames in [tracing §4](tracing.md#4-proof-of-b). It suffices to impose the same type of bound on the physical poloidal tangent. It requires only a mean square, with no uniform higher derivatives of the angular maps. Let $b_{mn}^{(i)}$ be the actual **complex** Fourier coefficients on torus $i$, in full-turn convention. Then in the same near-axis regime,
$$
 \boxed{\displaystyle
 \max_i\ \sup_{n\ne m N_i}|b_{mn}^{(i)}|\ \ge\ c a^4 .} \tag{7}
$$
The supremum is over both integers. For the axis version take the supremum over its nonconstant longitudinal coefficients. Again $c>0$ is class dependent and **unevaluated**. For a real cosine amplitude convention with stellarator symmetry the nonconstant amplitudes are twice the complex moduli. The estimate controls the maximum over the **whole** spectrum. It does not locate an index in any prescribed finite truncation.

Here is a proof. The extra difficulty is that many small modes can carry a much larger combined norm. Denote the left side by $\eta$ and suppose $\eta=o(a^4)$ along a shrinking countersequence. Integer twists in $\theta$ let us assume $|\iota_i|\le1/2$, shifting $N_i$ by the same integer. This permutes the Fourier indices bijectively and preserves (6) and the off-line selection.

**Step 1. Obtain compactness of the curves and the limiting ellipses.** In transverse coordinates write $Y=\partial_\phi+V(z,\phi)\cdot\partial_z$ with $V=O(|z|)$ and uniformly bounded derivatives. Put $D_i=\partial_\phi+\iota_i\partial_\theta$. The rescaled curves $\zeta_i=z_i/\rho_i$ satisfy
$$
 D_i\zeta_i=V(\rho_i\zeta_i,\phi)/\rho_i,\qquad
 D_i\partial_\theta\zeta_i=V_z(\rho_i\zeta_i,\phi)\partial_\theta\zeta_i .
$$
Thus $D_i\zeta_i$ is bounded uniformly and $\partial_\theta\zeta_i$ is bounded in $L^2_\theta$ uniformly in $\phi$ by (6) and propagation from a section with bounded norm over at most one turn. Cauchy–Schwarz gives a common modulus in $\theta$. Comparing along characteristics gives one in $\phi$. Extract uniform limits of the scaled curves in the full angles.

For any $s\in S$ and $t$ set
$$
 d_{i,s,t}(\theta,\phi)=b_s(T_t x_i)-b_s(x_i),\qquad
 x_i=X_i(\theta,\phi).
$$
Both evaluations are translations of the torus function $b$ in the two angles, with shifts depending on $s,t,\iota_i,N_i$ but constant on that torus. Every Fourier coefficient of $d_{i,s,t}$ is bounded in modulus by $2\eta$, since all target coefficients cancel. Its angular $H^1$ norm is bounded uniformly by the physical field estimates, (6), bounded $\iota_i$ and the field-line equation above. Splitting Parseval at frequency $R\ge1$ gives
$$
 \|d_{i,s,t}\|_2^2\le C(R^2\eta^2+R^{-2}).
$$
Thus $\|d_{i,s,t}\|_2=O(\sqrt\eta)=o(a^2)$ uniformly in $t$ (trivial at $\eta=0$). This is enough for the limiting translation equation (5), now with error $o(1)$ in the joint $L^2_{\theta,\phi,t}$ norm on the chosen arc since $\rho_i\gtrsim a$. Repeat the bounded-$w_i$ argument there. In detail, if $|w_i|\to\infty$, the left side tends weakly to zero by oscillation in $t$ and uniform convergence of the curves in both angles. Every limiting section curve has nonzero maximum modulus and is invariant as a set under its elliptic linear return. No such limit is constant. Thus the right side is nonzero near $t=0$. This contradiction bounds $w_i$. Pass to limiting $w_i\ne0$ and use continuity to get the limiting translation equation on the whole arc. As in §3 each limiting image is a centered nondegenerate ellipse. Area convergence gives $\rho_i=O(a)$. Pass to convergent $\rho_i/a$. In the common normalization $\xi_i=z_i/a$ the limiting ellipses have distinct areas at every longitude on the compact arc.

**Step 2. Recover the polynomial coefficients by testing in angle.** Write $m(\xi)$ for the column of all monomials through degree four in two variables, and form
$$
 B(\phi)=\sum_i\int m(\xi_i)m(\xi_i)^t\,\frac{d\theta}{2\pi},
 \quad
 W_{i,\beta}(\theta,\phi)=
       e_\beta^t B(\phi)^{-1}m(\xi_i).
$$
Here $e_\beta$ selects a monomial. For an axis sample use $\xi_i=0$. The polynomial argument of [tracing §§5–7](tracing.md#5-proof-of-c) and uniform convergence give a uniformly bounded inverse on the arc. Also $B'$ is bounded. Indeed the $\phi$ derivative of each angular mean can be taken along $D_i$ since the mean of a $\theta$ derivative vanishes. $D_i\xi_i$ is uniformly bounded. For the transverse coefficients $g_{s,\beta}(\phi,t)$ from (4), Taylor expansion therefore gives
$$
 a^{|\beta|}g_{s,\beta}(\phi,t)=
 \sum_i\int W_{i,\beta}(\theta,\phi) g_s(x_i,t)\,\frac{d\theta}{2\pi}
       +O(a^5). \tag{8}
$$
The inverse cancels **all** other polynomial degrees before taking any limit.

**Step 3. Test with absolutely summable Fourier multipliers.** Use the same patch as in (4), with $y=T_t x_i$. Express $b_s$ on the destination section as a smooth function of $P=(b,b_T)$. The mean-value formula along the segment in these two coordinates gives
$$
 g_s(x_i,t)=d_{i,s,t}-A_{i,s,t}\,(d_{i,0,t},d_{i,T,t})^t .
 \tag{9}
$$
Here $A_{i,s,t}$ is a smooth bounded row depending on the starting and destination points, $\phi,t$, with uniformly bounded derivatives in its arguments. Shrink the patch so the whole segment lies in a product box of the inverse coordinates. All $t$ in (8)–(9) can be restricted to the small interval used there.

Multiply (8) by any fixed smooth test function of $(\phi,t)$ supported inside the arc and time interval. Inserting (9) leaves multipliers $h$ that are test functions times $W_{i,\beta}$, possibly also times entries of $A_{i,s,t}$. Extend by zero outside the arc. For each $t$ their four norms
$$
 \|h\|_2,\quad\|\partial_\theta h\|_2,\quad
 \|D_i h\|_2,\quad\|\partial_\theta D_i h\|_2
$$
are uniformly bounded. Indeed the point arguments are original or translated torus positions. $D_i$ differentiates them by the field-line equation. The scaled $D_i\xi_i$ remains bounded, and a subsequent $\theta$ derivative costs at most one factor of $\partial_\theta\xi_i$ at an original or translated argument. This factor is bounded in $L^2$ by (6) and the radius comparison. The matrix inverse depends only on $\phi$ and has bounded first derivative. Thus Parseval and Cauchy–Schwarz give
$$
 \sum_{m,n}|h_{mn}|\le C\left[
 \sum_{m,n}\frac{1}{(1+m^2)(1+(m\iota_i-n)^2)}\right]^{1/2}\le C'.
$$
The sum in $n$ is uniformly bounded for every real shift by comparison with the convergent inverse-square series. This estimate does not require an arithmetic bound on $\iota_i$.

Pair each such multiplier with its $d_{i,s',t}$ in flat angular measure. The absolute integral is at most $2C'\eta$. After integrating also in $t$, the right side of (8) against the test function is therefore $o(a^4)+O(a^5)$. Divide by $a^{|\beta|}$ and take the compact limit. All limiting coefficients $g_{s,\beta}$ through four would vanish as distributions in $(\phi,t)$, hence pointwise. This contradicts the chosen arc in §2. The same argument for an axis sample uses only longitude translations and the constant polynomial evaluation there. This proves (7).

The extra regularity in (6) is substantive for varying fields. A smooth disk for each individual configuration does not automatically give the same $C_\theta$ for an entire optimization sequence. Equations (3) and (7) use different hypotheses. The former needs filled cores but no angular derivative bound, while the latter uses three measured positions and (6).

