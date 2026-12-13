# When a pitch-band score is comparable to a symmetry error

**X166 CLAIM, pending review.** This strengthens [response §§5–7](response.md#5-reoptimization-in-compact-disk-classes). There are two questions of conditioning.

1. On an approximately symmetric torus, when can a symmetry error be detected by local radial drift, even with infinitely many toroidal frequencies?
2. What if a sequence of optimized fields has some axial ripple and first-order error, both of which can compensate higher coefficients on a selected radius?

For the first, a half-derivative strength norm controls and is controlled by the drift under the restrictions below, up to a poloidal truncation term. The second admits a **three-radius** comparison. It needs regularity and a smallness condition on the error relative to the well depth. It does **not** require any member of the sequence to be exactly QS to first order. All estimates concern the specific [local model and pitch band](response.md#1-statements), without finite orbit width. The constants have not been computed.

## 1. A finite-radius comparison

Use target $(1,N)$ and variables $t,\phi,w$ of [response](response.md). The field period number $P$ can be 1, or we can use $P$-fold symmetry with $P\mid N$ so that $k\in P\mathbb Z$ in the $e^{i(mt+k\phi)}$ series. Take a fixed compact transform set with $0<\inf |w|\le\sup|w|<\infty$. Write
$$
 b=b_a(1+\epsilon[V(t)+f(t,\phi)]),\qquad \Pi f=0,\quad b_a>0,\quad 0<\epsilon\le\epsilon_0,
$$
with $\|V+\cos t\|_{C^4}\le\eta$. Here $\Pi$ averages in $\phi$ at fixed $t$. All dimensionless smallness thresholds can depend on the fixed transform set, the interior band, $P$ and the integer poloidal bandwidth $J\ge1$. Put
$$
 \|f\|_*^2=\sum_{k\ne0,m}|k||f_{mk}|^2,\qquad
 f_J=\sum_{|m|\le J,k\ne0} f_{mk}e^{i(mt+k\phi)}.
$$
Use normalized Lebesgue measure on angles. The Sobolev norm $H^8$ uses Fourier weights $(1+m^2+k^2)^8$ in its **square**. The following are sufficient hypotheses, with no claim to minimal regularity.

**Proposition.** For sufficiently small $\epsilon_0,\eta,\|f\|_{H^8}$ there is one turning interval in each cell for every line label in the band, with $P_b\asymp\sqrt\epsilon$. Uniformly,
$$
 \left| D_{\rm cond}-D_{\rm lin}/\sqrt{P_{b,s}}\right|
 \le C\epsilon\|f\|_{C^2}^2
 \le C'\epsilon\|f\|_{H^8}\|f\|_2 ,
 \tag{1}
$$
where $P_{b,s}$ is the band probability in the projected field. This estimate also holds assuming just small $C^2$ size for the first inequality. For the next conclusion suppose
$$
 d w\notin 2P\mathbb Z\setminus\{0\},\qquad 1\le d\le 2J-1 .
 \tag{2}
$$
Then
$$
 c\|f_J\|_* - C\|f-f_J\|_{C^1}
 \ \le\ \frac{\sqrt{|w|}}{\epsilon}\,D_{\rm cond}
 \ \le\ C\big(\|f_J\|_*+\|f-f_J\|_{C^1}\big) .
 \tag{3}
$$
For a pure poloidal parity in $f_J$, only the even $d$ in (2) matter. Condition (2) is a **single-radius** restriction, stricter than the one needed in §3. In (1) a large cancellation can ruin relative accuracy. In (3) with negligible tail, taking $\|f\|_{H^8}$ small controls relative accuracy too. Near a zero or low resonance of $w$, do not use this as a uniform estimate.

### Proof of (1)

Let $Y(q)=\min V+q(\max V-\min V)$, $y=b_a(1+\epsilon Y)$, and evaluate along $\phi=u+t/w$. Write $\mathcal B=1+\epsilon(V+f)$ and $Z^2=(Y-V-f)/(1+\epsilon Y)$. All formulas involving $V,f$ below are on this line. On the turning interval set
$$
 \tau_f=\int\frac{dt}{\mathcal B Z},\quad
 \gamma_f=\int \frac{1-\mathcal B/(2(1+\epsilon Y))}{\mathcal B^2 Z}
                 \partial_\phi f\,dt,\qquad \rho=(1+\epsilon Y)^{-2}.
$$
In [response (4)–(5)](response.md#2-exact-integral-in-this-model) one has $T=\tau_f/(b_a\sqrt\epsilon)$, $C_b=\sqrt\epsilon\,\gamma_f/b_a$. For $\|\cdot\|$ in $d q\,du/(2\pi)$ on the band,
$$
 D_{\rm cond}=\frac{\epsilon}{|w|}\left\|
 \frac{\sqrt{\rho}\,\gamma_f}
      {\sqrt{\tau_f}\,(\int\rho\tau_f\,d q\,du/(2\pi))^{1/2}}\right\|.
 \tag{4}
$$
Define the linear operator $L=L(\epsilon,V,w)$ by using $f=0$ in the interval, $\mathcal B,Z,\tau_f$, retaining $\partial_\phi f$ in the numerator of (4). Include the factor $1/|w|$ but omit $\epsilon$. Thus $\epsilon\|L f\|=D_{\rm lin}/\sqrt{P_{b,s}}$. The expression is regular at $\epsilon=0$.

Because the band is strictly interior, the two cosine roots are uniformly separated, simple and away from the seam. The signs on the complementary regions and derivative bounds near these roots persist. Both roots change from the projected roots by at most $C\|f\|_{C^0}$. Change integration variable by the affine map from $[-1,1]$ to each interval. After dividing $Z^2$ by $1-s^2$ in that variable the result stays bounded away from zero, and changes by at most $C\|f\|_{C^1}$. Indeed the difference before division vanishes at both ends and its first derivative is bounded by $C\|f\|_{C^1}$. Divide by the nearer boundary distance using the mean value theorem. This emphasizes why no small divisor from a moving endpoint occurs. The remaining measure $(1-s^2)^{-1/2}ds$ is integrable. Thus $\tau_f$ is bounded above and below positively and differs from $\tau_0$ by $O(\|f\|_{C^1})$. Formula (5) of response gives the stated probability scale. In $\gamma_f$, the change in the argument of $\partial_\phi f$ costs at most $C\|f\|_{C^2}\|f\|_{C^0}$, while the weight change costs at most $C\|f\|_{C^1}^2$. The same estimates apply to the normalized integrand. This proves the first inequality of (1). For the second, Fourier Cauchy–Schwarz gives $\|f\|_{C^2}\le C\|f\|_{H^4}$ in two dimensions and $\|f\|_{H^4}^2\le\|f\|_2\|f\|_{H^8}$.

## 2. Uniform injectivity and proof of (3)

For $|m|\le J$ the squared norm of $L f_J$ is a sum over $k\ne0$ of
$$
 \frac{k^2}{w^2}\int_{q_-}^{q_+} A(q)
 \left|\int_{\alpha(q)}^{\beta(q)}
    W(t,q)e^{ikt/w}F_k(t)\,dt\right|^2 dq,\qquad
 F_k(t)=\sum_{|m|\le J} f_{mk} e^{imt}.
 \tag{5}
$$
Here $\alpha,\beta$ are the two roots for $V=Y$, $W=(1-\mathcal B_s/(2(1+\epsilon Y)))/(\mathcal B_s^2 Z_0)$ uses $f=0$, and $A=\rho/(\tau_0\int\rho\tau_0 dq)>0$. The quantities $A$, $W\sqrt{(t-\alpha)(\beta-t)}$ are bounded above and below positively, with their first derivatives uniformly bounded. To see this use the affine interval and smooth division as in §1, now also in $q$, using the simple roots and the $C^4$ bound. The roots have uniformly bounded first and second derivatives with $\alpha'<-c<0<c<\beta'$.

For high $|k|$, put $\omega=|k/w|$ and $\varsigma=\operatorname{sgn}(k/w)$. The inner integral has expansion
$$
 \sqrt{\frac{\pi}{\omega}}\left[
  e^{i\varsigma(\omega\alpha+\pi/4)}a_-(q)F_k(\alpha)
  + e^{i\varsigma(\omega\beta-\pi/4)}a_+(q)F_k(\beta)
 \right]+O(\omega^{-1})\|F_k\|_2,
$$
where $a_\pm$ are the values at the corresponding ends of $W$ times the square root of distance to that end. This follows from [response §6](response.md#6-a-cheaper-asymptotic-diagnostic-with-one-power-of-frequency) by the same half-line subtraction at each end. The error is uniform since all derivative estimates on $F_k$ up to fixed order are bounded by constants times its norm for fixed $J$. After squaring and multiplying by $\omega$, the cross term integrated in $q$ is $O(\omega^{-1})\|F_k\|_2^2$ by integration by parts using $\beta'-\alpha'>2c$. The nonoscillatory term is
$$
 \pi\int A(q)\big(a_-^2|F_k(\alpha)|^2+a_+^2|F_k(\beta)|^2\big)\,dq .
$$
It is comparable to $\|F_k\|_2^2$. Already the image of $\beta$ contains a fixed nondegenerate interval, and in this finite-dimensional space the norm restricted to it has a strictly positive minimum on the unit sphere. This proves the uniform comparison for high $|k|$ **without (2)**.

For the remaining finite set of $k$, first take $V=-\cos t$ and $\epsilon=0$. The kernel reduces to [response §3](response.md#3-proof-of-3). Two different $m,m'$ could have equal absolute frequencies only if $(m+m')w=-2k$, ruled out by (2) since $0<|m+m'|\le 2J-1$. Analyticity in the limiting turning angle and independence of the cosines prove injectivity. The matrices are continuous in $w$ and in the other data by the fixed-interval substitution. Compactness of the $w$ set, followed by sufficiently small $\eta,\epsilon_0$, gives comparison for the finite low part as well. In particular
$$
 c\|f_J\|_* \le \sqrt{|w|}\|L f_J\| \le C\|f_J\|_* .
$$
The remainder has $\|L(f-f_J)\|\le C\|f-f_J\|_{C^1}$. Use (1), $\|f\|_2\le\|f_J\|_*+\|f-f_J\|_{C^1}$ and absorb the small multiple of $\|f_J\|_*$ to prove (3).


## 3. Three radii separate more than one

Take a family with compact closure in the smooth [regular Cartesian disk](core.md#statement) data, with fixed units and orientations, common radius interval and target $(1,N)$. The limits are regular disks. Initially no equilibrium restriction is needed. At the axis assume on this closure
$$
 b_a=\Pi b(0)>0,\quad \Pi b=b_a-h r\cos t+O(r^2),\quad h>0,
 \quad w_0\ne0,\qquad \ell w_0\notin P\mathbb Z\quad(\ell=1,2,3).
 \tag{6}
$$
Align the first harmonic by a constant rotation of $t$ on each disk. This constrains the **projection**, leaving the off-line terms free. Take three fixed distinct $x_i>0$, $r_i=a x_i$, and write $g=(1-\Pi)b$. Assume only on the three measured radii
$$
 \|g(r_i)\|_{H^8}\le \delta h r_i
 \tag{7}
$$
with a sufficiently small fixed $\delta$. The scale is the first symmetric amplitude rather than total field. In particular the normalized ripple and its angular derivatives must be controlled relative to that amplitude. A table of peak Fourier coefficients alone cannot verify (7).

**Proposition.** For sufficiently small $a>0$, with uniform constants,
$$
 c\,\mathcal S_a-C a^5
 \ \le\ \left(\sum_i D_{\rm cond}(r_i)^2\right)^{1/2}
 \ \le\ C\,(\mathcal S_a+a^5),\qquad
 \mathcal S_a^2=\sum_i\|g(r_i)\|_*^2 .
 \tag{8}
$$
One can use positive constant weights or divide each strength by its mean after changing constants. The same comparison holds with $D_{\rm lin}/\sqrt{P_{b,s}}$. No exact agreement on the axis or at linear order is required. Relative accuracy of this linear score in the combined norm improves as $\delta\to0$ if $\mathcal S_a\gg a^5$.

**Proof.** Use §1 with $\epsilon_i=h r_i/b_a$ and $V_i=(\Pi b(r_i)-b_a)/(h r_i)$. Write the ordinary Taylor expansion in the regular disk as
$$
 g(r_i)=\sum_{j=0}^4 x_i^j u_j+O_{H^8}(a^5),\qquad u_j=a^j g_j .
$$
Each $u_j$ has poloidal frequencies in $M_j=\{-j,-j+2,\ldots,j\}$ and no $k=0$. Thus
$$
 \mathcal S_a=\left(\sum_i\left\|\sum_j x_i^j u_j\right\|_*^2\right)^{1/2}
      +O(a^5)
 \asymp \left(\sum_j\|u_j\|_*^2\right)^{1/2}\quad\text{up to additive }O(a^5).
$$
Indeed at each $m$ there are at most three powers, in steps of two, and the corresponding columns on three positive $x_i$ are independent by the ordinary Vandermonde determinant in $x_i^2$.

For $L_i=L(\epsilon_i,V_i,w(r_i))$ I claim the norm of the stacked vectors $L_i\sum_j x_i^j u_j$ is uniformly comparable to $(\sum_j\|u_j\|_*^2)^{1/2}$. For high $|k|$ this already follows from §2 with $J=4$ and the last Vandermonde calculation, **without** (2). For finite low $|k|$ pass to a limiting disk with $a=0$. The three operators now have the same cosine kernel and $w_0$. For fixed $k$, group the poloidal indices by equal $|m+k/w_0|$. Zero response in the limiting stack implies, by [the analytic kernel test](response.md#7-resonances-field-periods-and-conditioning), that for each group $G$,
$$
 \sum_{m\in G}\sum_{j:\,m\in M_j} x_i^j (u_j)_{mk}=0,\qquad i=1,2,3 .
 \tag{9}
$$
Each singleton group gives independent columns. For a pair of distinct members, $0<|m+m'|\le7$ and $(m+m')w_0=-2k$. Even sums through 6 and odd sums 1 and 3 are excluded by (6). Up to simultaneous sign and interchange the only possible pairs are
$$
 (1,4),\quad(2,3),\quad(3,4),
$$
with corresponding sets of powers $\{1,3,4\}$, $\{2,4,3\}$, $\{3,4\}$. Each has at most three terms with distinct exponents. Their evaluation on three distinct positive radii has full column rank. Divide by the lowest power, differentiate, and use Rolle's theorem since a nonzero two-term sum has at most one positive root. Hence every coefficient vanishes. This proves injectivity of the limiting stack. Compactness and continuity give a uniform lower bound on every finite low-frequency block. The upper bound is immediate in those blocks.

Now use (1) at each radius with $f_i=g(r_i)/(h r_i)$. The combined absolute error in replacing conditional drift by the linear prediction is at most $C\delta\mathcal S_a$. The extra factors $1/b_a$ from $\epsilon_i f_i=g(r_i)/b_a$ are uniformly harmless. Each Taylor remainder costs at most $O(a^5)$ by the $C^1$ bound for $L_i$. Absorption at small enough $\delta$ proves (8).

## 4. A design-family consequence

If the compact disk closure consists of **vacuum equilibria** then (6) and (7) imply
$$
 \max_i D_{\rm cond}(a x_i)\ge c_1 a^4,\qquad
 \max_i D_b(a x_i)\ge c_2 a^{4+1/4}.
 \tag{10}
$$
The same holds for the corresponding linear predictions. In fact the norm of the tuple $(g_0,\ldots,g_4)$ has a strictly positive minimum on this closure. A zero would give $E=o(r^4)$ in that limit, impossible in vacuum at $w_0\ne0$ by [core §3](core.md#3-fourth-order-and-the-first-cases-at-fifth-order). Weighting by $a^j$ for $a\le1$ gives at least $a^4$ times this positive minimum. Apply (8), its Vandermonde proof and the probability estimate of §1. This also works in any compact scalar-pressure class where the same fourth-order exclusion holds at every limit.

Condition (7) is satisfied eventually in a sequence where the off-line axial term is $o(a)$ in $H^8$ and the off-line first-order coefficient tends to zero in the same norm. In particular the hypotheses of [response §5](response.md#5-reoptimization-in-compact-disk-classes) are covered. Here the first-order error need only be small enough, and an axial error is allowed on the scale of the well depth. In a compact smooth class, even an axial $L^2$ bound $O(a^{1+\gamma})$ with $\gamma>0$ suffices for the axial requirement, by interpolation against a uniform $H^s$ bound with $s>8(1+\gamma)/\gamma$. These conclusions do not follow from compactness of the ambient harmonic fields alone.

**Significance and limits.** A single-radius linear response at mixed poloidal parity can lose a pair at, for example, $w_0=2/5$ and $P=1$. Equations (8)–(9) separate the pair with three flux fractions under a disk assumption. This argument connects a simple statistic to an actual bounce observable and then to the no-go result. It does not make the statistic a good discriminator among closely competing candidates. The equivalence constants may be very poor, the limiting regime very small, and the model omits other orbit physics. The poloidal bandwidth requirement in the fixed-torus comparison and the uniform Taylor hypothesis in the three-radius comparison prevent high poloidal modes from being hidden in an unrestricted tail.


## 5. How poor can the constants be?

**Internal exact and numerical checks.** [conditioning.py](conditioning.py) enumerates the possible collision pairs in (9) and factors all required determinants over rational polynomials. It then computes a float64 stress test, with [base](conditioning.txt) and [refined](conditioning_fine.txt) results. Use the cosine limit (6) of response at $q\in[0.15,0.85]$, $\phi$ frequencies $k=P,2P,\ldots,32P$. For each $k$ divide the response of a unit input by $\sqrt{|k|}$ and multiply by $2 b_c\sqrt{|w_0|}$. The remaining operator takes power-normalized harmonic coefficients into conditional RMS, using the probability weight proportional to $L_d(1)$ in $dq$. For the three-sample version take the domain norm over the three **actual angular vectors** at $x_i=\sqrt{0.25},\sqrt{0.6},\sqrt{0.9}$, QR-orthogonalizing the monomial columns. This removes any artificial cost of inverting the radial interpolation.

The table reports maximum singular value over minimum singular value across the indicated blocks. The full column uses $|m|\le4$, the even column just its even indices, the stack allows all 15 jet coefficients through degree four. Use $t=2\arcsin(\sqrt q\sin z)$ in $L_d$ to evaluate by a smooth cosine integral. The two checks use 256 and 384 pitch nodes and 640 and 960 inner nodes.

| $w_0$ | $P$ | Full on one radius | Even on one radius | Three-radius stack |
|---:|---:|---:|---:|---:|
| 0.42 | 2 | 461 | 57 | 363 |
| −2.76 | 4 | $2.82\,10^8$ | 98 | $7.15\,10^4$ |
| 0.4 | 1 | singular | 165 | 283 |
| 0.4 | 2 | 405 | 39 | 181 |
| $2/3$ | 1 | singular | singular | singular |

The singular cases have exact witnesses. At $w_0=2/5,k=1$ the pair $-4,-1$ cancels on one radius with opposite coefficients. At $w_0=2/3,k=2$ the pair $-4,-2$ at the same degree four cancels on all radii. Numerical singular values near roundoff alone would not decide this. The numbers refer to unrestricted angular coefficient vectors, not just those realizable in MHD. The large spread away from exact degeneracy is a concrete warning against treating norm equivalence as evidence for minimizing the half-derivative statistic alone.

~~~sh
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/conditioning.py
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/conditioning.py --fine
~~~

