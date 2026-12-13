# The first forbidden strength coefficient also drives local bounce motion

**X166 CLAIM.** In a fixed smooth Boozer disk that is already QS through first order, low-order nonresonance prevents the first symmetry-breaking coefficient from averaging away at **every** interior pitch. Consequently the R22 vacuum obstruction bounds the order of vanishing of a physically defined radial drift in the [local orbit model](drift.md). This direction does **not** follow from the upper bound in drift (1). An integral operator and its restricted injectivity are needed.

A related proposal for finite-radius designs is the response score in §4. It weights groups of modes coherently. The physical scope is local mirror motion at zero orbit width and the magnetic radial drift evaluated on that motion. No loss, collisional transport or stability implication is proved.

**Antecedent.** [Rodríguez & Mackenbach, JPP 89, 905890521 (2023), App. B, (B2)–(B7) and (E5)](https://www.cambridge.org/core/journals/journal-of-plasma-physics/article/trappedparticle-precession-and-modes-in-quasisymmetric-stellarators-and-tokamaks-a-nearaxis-perspective/7E9CFB3C4C7DE910F43F3D1AB023C7EB) already derive the leading radial drift when the breaking term is $r^2 B_{20}(\phi)$. They propose a maximum-derivative measure with the transform denominator. In (6) below this case has $j=2$, only $m=0$. The extension considered here permits **all** poloidal terms at the first breaking order. I ask whether cancellations can remove that order from an entire pitch band, then connect the answer to the finite-order obstruction. A mean over a pitch interval also treats high frequencies differently from a worst-pitch bound. No claim of priority for drift optimization is intended.

## 1. Statements

Take [the regular Cartesian disk of core.md](core.md#statement), with $r=\sqrt{2\psi}$, target $(1,N)$, $w(r)=\iota(r)-N$ and $w_0\ne0$. Assume
$$
 b=b_c-r h\cos t+O(r^2),\qquad
 t=\theta-N\phi-\chi_0,\qquad b_c,h>0,
 \tag{1}
$$
with constant $\chi_0$. This is a nonzero, correctly wound first-order strength and constant strength on axis. Let $\Pi$ be flat Fourier projection on $n=mN$ with the convention $e^{i(m\theta-n\phi)}$. Suppose
$$
 (1-\Pi)b=r^j\beta(t,\phi)+O(r^{j+1}),\qquad j\ge2,\quad \beta\ne0.
$$
Write $b_s(t)=\Pi b$, with radius implicit. Parameterize a band of trapped states by the turning strength $y=1/\lambda$ and a fractional well height $q$,
$$
 y(q)=\min b_s+q(\max b_s-\min b_s),\qquad
 q\in[q_-,q_+]\subset (0,1),\qquad q_-<q_+ .
$$
The limits in $q$ are fixed. For small $r$ all these wells are simple. Denote their probability in the isotropic shell ensemble of [drift §1](drift.md#1-an-inexpensive-pitch-weight) by $P_b$. Let $D_b^2$ be their contribution to $\mathcal D^2$ and $D_{\rm cond}=D_b/\sqrt{P_b}$ their conditional RMS. Assume
$$
 \ell w_0\notin\mathbb Z\qquad(1\le\ell\le j-1).
 \tag{2}
$$
Then, with strictly positive constants specific to the field and band,
$$
 P_b\sim c_0 r^{1/2},\qquad
 D_{\rm cond}\sim c_1 r^j,\qquad D_b\sim c_2 r^{j+1/4}.
 \tag{3}
$$
Thus $D_{\rm cond}$ and the two-term $E$ have the **same first order of vanishing** here, without any claim of an order-one ratio.

**Consequence for vacuum.** Assume (1) and exclude only the first three return resonances, i.e. (2) for $\ell=1,2,3$. By the [particular P5 deduction](core.md#3-fourth-order-and-the-first-cases-at-fifth-order) a vacuum disk must have some $2\le j\le4$. Thus $D_{\rm cond}$ cannot be $o(r^4)$ even though exact omnigenity is a different condition from exact QS. The same conclusion holds for the noncircular or non-QA cases excluded at degree four there in scalar-pressure MHD. In these statements $b_c,h$ and the equilibrium are fixed, the wells get shallow, the band moves with the well, and $g$ measures **toroidal flux per radian** drift divided by $m_*u_{\rm speed}^2/e_*$. A physical particle with a fixed finite orbit width need not remain in such a shrinking core.

## 2. Exact integral in this model

On a given field line write $\phi=u+t/w$, with $u$ its toroidal phase at $t=0$. Averages over $u$ use normalized Lebesgue measure on a full $2\pi$. In this note $u$ is an angle, not particle speed. Denote the strength in these coordinates by $B(t,u)=b(t,u+t/w)$, where $b$ on the right is in the $(t,\phi)$ variables. At fixed $t$, $\partial_u B=K b$. On the interval $[t_-,t_+]$ between the two roots $B=y$ surrounding zero put $z=\sqrt{1-B/y}$ and define
$$
 T=\int_{t_-}^{t_+}\frac{dt}{Bz},\qquad
 J=\int_{t_-}^{t_+}\frac{z}{B}\,dt,\qquad
 C_b=\int_{t_-}^{t_+}\frac{1-B/(2y)}{B^2 z}\,\partial_u B\,dt.
 \tag{4}
$$
These integrals represent a half bounce with common arclength factor $|G+\iota I|/|w|$ removed. The turning points are simple and the numerator $z$ vanishes there, so differentiating $J$ gives $\partial_u J=-C_b$. This follows by the integrable inverse-square-root endpoint behavior, or by a change to fixed endpoints. The Clebsch label $\alpha=\theta-\iota\phi=\chi_0-wu$ gives $\partial_\alpha J=C_b/w$. By [drift (2)](drift.md#2-derivation-and-physical-scope) the dimensionless average is
$$
 \bar g=\frac{C_b}{w T}.
$$
This also follows from the standard action derivative and bounce-time relation in [Velasco et al., Eq. (6)](https://arxiv.org/pdf/2306.17506#page=9).

The angular Jacobian from $(t,u)$ to $(\theta,\phi)$ is one. A single cell $-\pi\le t\le\pi$ suffices for the band, since its endpoints are inaccessible and all relevant intervals are interior. Summing the two signs in $d\xi/2$ gives $B\,dy/(2z y^2)$, whereas the flux weight is $1/B^2$. Thus, with $\overline{v^2}$ the **flat** angular mean of $1/b^2$,
$$
 P_b=\frac{1}{4\pi\overline{v^2}}\int_{y_-}^{y_+}
               \langle T\rangle_u\,\frac{dy}{y^2},\qquad
 D_b^2=\frac{1}{4\pi w^2\overline{v^2}}\int_{y_-}^{y_+}
               \left\langle\frac{C_b^2}{T}\right\rangle_u\frac{dy}{y^2}.
 \tag{5}
$$
For a well with several branches or turns crossing the cell this particular single-interval formula requires adjustment. The upper bound in drift (1) does not need that assumption.

## 3. Proof of (3)

Let $d=d(q)=\arccos(1-2q)$ and $L_d(F)=\int_{-d}^d F(t)(\cos t-\cos d)^{-1/2}\,dt$. Uniformly on the compact band, $t_\pm=\pm d+O(r)$ and
$$
 \begin{aligned}
 T &= (r h b_c)^{-1/2}\,[L_d(1)+O(r)],\\
 \bar g &= \frac{r^j}{2b_c w_0}
 \left[\frac{L_d\big(\partial_\phi\beta(t,u+t/w_0)\big)}{L_d(1)}+O(r)\right].
 \end{aligned}
 \tag{6}
$$
Here $\partial_\phi$ acts at fixed $t$. Indeed $(y-B)/r=h(\cos t-\cos d)+O(r)$ smoothly, with two simple roots bounded away from $0,\pm\pi$. The extrema of $b_s$ also depend smoothly on radius after removing the constant and dividing by $r$, by nondegeneracy of the limiting cosine. There is one well per cell for the band by the signs away from the two roots and the derivative there. In (4) change $t$ affinely from $[-1,1]$ to the actual interval. The rescaled $z^2/r$ factors as $1-s^2$ times a smooth strictly positive function in the affine variable $s$ up to both endpoints, by smooth division at simple zeros. This supplies uniform Taylor expansions for the integrals after removing the explicit powers of $r$, including derivatives in $u,q$. Substitution gives (6).

The probability density in $q$ from (5), divided by $\sqrt r$, tends to $\sqrt{h/b_c}\,L_d(1)/(2\pi)$, strictly positive throughout the band. It remains to prove that the numerator in (6) is not identically zero there.

**No simultaneous cancellation.** Smoothness in the Cartesian disk gives
$$
 \beta(t,\phi)=\sum_{k\ne0}e^{ik\phi}\!
          \sum_{m=-j,-j+2,\ldots,j} c_{mk} e^{imt}.
$$
The $k$ index is $mN-n$ before the phase shift. There is no bound on the number of $k$ needed, but at each $k$ there are at most $j+1$ poloidal terms. Choose one $k$ with a nonzero coefficient. In the $u$ Fourier coefficient of the numerator the integrand, apart from $ik$, has even part
$$
 F_k(t)=\sum_m c_{mk}\cos\!\big((m+k/w_0)t\big).
$$
The absolute frequencies are distinct. Equality for distinct $m,m'$ would give $k=-(m+m')w_0/2$, where $(m+m')/2$ is an integer of absolute value at most $j-1$ by parity. This contradicts $k\ne0$ or (2). The functions are linearly independent by the Vandermonde matrix of even derivatives at zero. This argument works for complex coefficients.

For analytic even $F_k$, $L_d(F_k)$ is real analytic on $0<d<\pi$. Indeed use $t=ds$ and divide $\cos(ds)-\cos d$ by $d^2(1-s^2)$, giving a positive analytic function through $s=\pm1$ and $d=0$. Locally in $d$ a common complex neighborhood exists by compactness in $s$ and the remaining weight $(1-s^2)^{-1/2}$ is integrable. If the first nonzero coefficient of $F_k$ is $c\,t^{2p}$, the leading term of $L_d(F_k)$ as $d\to0$ is
$$
 c\,d^{2p}\sqrt2\int_{-1}^1\frac{s^{2p}}{\sqrt{1-s^2}}\,ds\ne0
$$
for small positive $d$. Hence the integral cannot vanish on the whole band. This proves a strictly positive limiting squared norm in (6) and establishes (3).

**Limits.** A single pitch can lose the entire first-order contribution by cancellation. At a low resonance even a full band may annihilate a combination of the displayed angular modes when two absolute frequencies coincide. This is a failure of this linear test, not a construction of an equilibrium with that combination. The argument uses analyticity only for a finite sum at one $k$ and for the limiting cosine kernel. The equilibrium itself need only be smooth.


## 4. A quadratic score for finite-radius candidates

[Calculator and gradient conventions](use.md) · [worked example](example.txt) · [direct comparison on field paths](bounce.md) · [constrained redesign test](redesign.md).

Take the actual target waveform $b_s(t)$, transform and an interior band with simple wells as in (4). Choose the phase origin and seam so that one well per cell suffices and its endpoints stay away from the seam. Expand the off-target part with the same conventions as above,
$$
 b-b_s=\sum_{k\ne0,m}c_{mk}e^{i(mt+k\phi)} .
$$
This time the poloidal index is unrestricted. For a numerical Fourier table retain the signed or complex coefficients, including phase. Denote by $T_0(y)$ the integral $T$ in the target field and $\overline{v_s^2}$ the angular mean of $b_s^{-2}$. Define
$$
 W_{mk}(y)=\int_{t_{-,s}(y)}^{t_{+,s}(y)}
  \frac{1-b_s(t)/(2y)}{b_s(t)^2\sqrt{1-b_s(t)/y}}\,
            e^{i(m+k/w)t}\,dt .
$$
The proposed dimensionless score is
$$
 \boxed{\displaystyle
 D_{\rm lin}^2=
 \frac{1}{4\pi w^2\overline{v_s^2}}
 \int_{y_-}^{y_+}
 \sum_{k\ne0} k^2\left|\sum_m c_{mk} W_{mk}(y)\right|^2
 \frac{dy}{y^2 T_0(y)} .}
 \tag{7}
$$
For field period count $P$, a target $N$ divisible by $P$ and a table indexed by $n/P$, take $k=mN-n$ in full-turn units. If $b_s$ is even and the well centered at zero, $W$ is real. Otherwise retain the phases. For fixed $b_s,w$ this is a positive semidefinite quadratic form with separate blocks for each $k$. The square is **after** summing over $m$. With a factorization of each block, both the cost and its gradient with respect to the real and imaginary parts of $c$ are inexpensive. Rebuild the blocks when the target waveform or transform changes appreciably, especially for high modes.

**Proof and relation to prior work.** Introduce a scalar $\epsilon$ multiplying $b-b_s$ at fixed $b_s,w$. By simple roots on a compact band the same affine endpoint substitution as before gives smooth dependence in (4). At $\epsilon=0$, $\partial_u B=0$. Thus in the derivative of $C_b$ only the derivative of this factor contributes, integrated on the **unperturbed** interval. Parseval in $u$ now gives $D_b(\epsilon)^2=\epsilon^2D_{\rm lin}^2+O(\epsilon^3)$. Equivalently the RMS error in using $|\epsilon|D_{\rm lin}$ is $O(\epsilon^2)$ by the reverse triangle inequality applied to the weighted response. The constants can depend on gradients of the perturbation, well depths, root slopes and transform. This is a statement about the diagnostic as a function of inputs. It does not require that scaling the off-target harmonics alone give a physical family of equilibria. In the regime (1)–(3), (7) has the same leading coefficient as $D_b^2$ in (5) after squaring the RMS. First variation of the second invariant about an omnigenous field is a standard device. Compare [Calvo et al., *The effect of tangential drifts on neoclassical transport in stellarators close to omnigeneity*, (61)–(64)](https://arxiv.org/pdf/1610.06016#page=13). Here the $B$ dependence of the line element in Boozer coordinates is included, and the score uses the isotropic local sampling in (5).

**What it may catch.** A conventional quadratic sum of off-line strengths loses the relative signs of different $m$ at fixed $k$. The derivative norm also has no such orbit integral. Two terms with coefficients in the ratio $-W_{mk}(y)/W_{m'k}(y)$, for a nonzero denominator, cancel at that pitch even if their unsigned error is large. Reversing one sign makes them reinforce. This angular example illustrates the measurement, without asserting that any given pair of coefficients is realizable. The family test in [bounce.md](bounce.md) uses actual vacuum fields. In particular (7) neither prescribes exact QS nor gives an upper bound. A high harmonic can be small in amplitude but change the number of wells. The simple-root restriction and direct validation are essential. It is possible to optimize an inappropriate pitch band very well.

## 5. Reoptimization in compact disk classes

**Additional CLAIM.** Fix a family whose closure is compact in the smooth regular disk data of §1, in common units, on a common radial interval. Require all limits to remain regular equilibria satisfying (1) with $b_c,h>0$, the first three nonresonance conditions and the particular fourth-order exclusion from §1. Keep the same target, band and three distinct fixed fractions $s_i>0$ of flux. Then for all sufficiently small core radii $a$, uniformly in this family,
$$
 \max_i D_{\rm cond}(a\sqrt{s_i})\ge c a^4,\qquad
 \max_i D_b(a\sqrt{s_i})\ge c' a^{4+1/4}
$$
with positive constants. Compactness of actual **disk data** is a stronger condition than the ambient bounds in [tracing](tracing.md). This result does not apply just because a coil parameterization is finite.

To prove it, take a putative countersequence and a convergent subsequence of data, aligning the first-order phase continuously near the limit. The rescaled well argument in §3 gives, uniformly on this subsequence and the band,
$$
 \bar g(r,u,q)=r^2 F_2(u,q)+r^3F_3(u,q)+r^4 F_4(u,q)+O(r^5),
$$
with coefficients converging to those of the limit. Indeed $K b=O(r^2)$ and all post-substitution denominators after extracting the explicit powers are uniformly regular. The conditional probability density on $(u,q)$ is bounded above and below by positive constants, and $P_b$ is comparable to $\sqrt r$. Thus a violation along a sequence forces all three angular and pitch $L^2$ norms of $\bar g$ to be $o(a^4)$. Invert the fixed matrix with rows $(s_i,s_i^{3/2},s_i^2)$, nonsingular by the Vandermonde determinant. Then $a^j\|F_j\|=o(a^4)$ for $j=2,3,4$. All three limiting coefficients vanish. This contradicts the fixed-disk conclusion (3). The same argument works if uniform remainders and compactness of the finite jets with admissible limits are supplied directly.

Under these hypotheses, minimizing drift cannot remove the obstruction to all orders. The constants are unknown and the proof does not order candidate designs. For the first-order expansion of a non-QS design that already misses (1) this proof should not be used.


## 6. A cheaper asymptotic diagnostic with one power of frequency

**Further CLAIM.** In (3), for fixed $j$, band and nonresonant $w_0$, the squared leading coefficient of **conditional** drift is bounded above and below by positive multiples of
$$
 \frac{1}{b_c^2 |w_0|}\sum_{k\ne0}|k|\sum_m|c_{mk}|^2 .
 \tag{8}
$$
Here $c_{mk}$ are those of $\beta$ in §3. The constants can be uniform on compact sets of $w_0$ away from zero and the excluded resonances. In particular the comparison has **no toroidal cutoff**. This suggests testing the square root of
$$
 S_{1/2}^2=\sum_{m,n}|mN-n|\,|b_{mn}/B_{00}|^2
$$
as a very cheap intermediate statistic, with the transform factor when comparing conditional drift across transforms. One factor of absolute frequency lies between the zero powers of the flat strength energy and the two powers in the two-term energy. For the second, remember the reciprocal and normalization. At the first breaking degree those distinctions affect only a scale and sign. This comparison is one of norms, not a ranking theorem. The constants can be poor and (8) does not capture relative phases.

**Proof.** By (6) and the limiting pitch density, apart from positive constants and the prefactor $1/(4b_c^2 w_0^2)$, the squared coefficient is
$$
 \sum_{k\ne0} k^2 \int_{d_-}^{d_+}
 \left|\sum_m c_{mk}\,L_d(e^{i(m+k/w_0)t})\right|^2
 \frac{\sin d}{L_d(1)}\,dd.
$$
For bounded $|k|$, the §3 argument gives strict positive definiteness of each finite Gram matrix. This persists uniformly on the stated compact sets by continuity. For large $|k|$ put $\omega=|k/w_0|$ and, if needed, reverse $m$ since $L_d$ ignores the odd part. Uniformly on this interval and for the finite set of $m$,
$$
 L_d(e^{i(\omega+m)t})=
 \sqrt{\frac{\pi}{\omega\sin d}}\left[
    e^{i(\omega d-\pi/4)}e^{imd}
    +e^{-i(\omega d-\pi/4)}e^{-imd}\right]+O(\omega^{-1}).
$$
To see this directly, split off small fixed-width neighborhoods of the two endpoints by smooth cutoffs. At $t=d-s$ the amplitude is $s^{-1/2}$ times a smooth function with value $e^{imd}/\sqrt{\sin d}$ at zero. Subtract that value times $s^{-1/2}e^{-s}$ on the half-line. The remainder vanishes at zero and has uniformly integrable first derivative, hence an $O(\omega^{-1})$ transform by parts. The subtracted transform follows from $\int_0^\infty s^{-1/2}e^{-(1+i\omega)s}\,ds=\sqrt\pi(1+i\omega)^{-1/2}$. Treat the other endpoint with the opposite sign and integrate the middle by parts.

Write $F(d)=\sum_m c_{mk}e^{imd}$. After multiplication by $\omega$, the integral for that $k$ without $k^2$ tends, uniformly on the coefficient unit sphere, to
$$
 \pi\int_{d_-}^{d_+}\frac{|F(d)|^2+|F(-d)|^2}{L_d(1)}\,dd.
$$
The oscillating cross term goes to zero by integration by parts, uniformly since only finitely many $m$ occur. The last expression is uniformly positive by polynomial uniqueness on an interval and compactness in that fixed dimension. Multiplying back by $k^2/\omega=|w_0|\,|k|$ proves (8). No corresponding assertion is made for arbitrary variation in poloidal bandwidth at finite radius.


## 7. Resonances, field periods and conditioning

**Refinement of (8), CLAIM.** For *all* fixed $w_0\ne0$, the coefficient of order $j$ in conditional drift vanishes precisely if for every $k\ne0$ and each absolute frequency $\lambda$
$$
 \sum_{m:\,|m+k/w_0|=\lambda}c_{mk}=0.
$$
This is the proof of §3 after collecting equal cosines. There are at most two terms in each group. On this nullspace the conclusion $D_{\rm cond}=O(r^{j+1})$ follows from (6). It gives no prediction for the first nonzero power beyond it. In particular a varying $B_{20}$ as the **only** breaking term of degree two is detected for all $w_0\ne0$.

With $P$ field periods in the strength table and $P\mid N$, only $k\in P\mathbb Z$ occur. In §§1, 3, 6 one can thus weaken (2) for the response argument to $\ell w_0\notin P\mathbb Z$ for $1\le\ell\le j-1$. For vacuum the use of [core §3](core.md#3-fourth-order-and-the-first-cases-at-fifth-order) only needs $w_0\ne0$, so this also gives the fourth-order drift conclusion with the weaker restriction through $\ell=3$. It does not relax any condition needed separately for scalar-pressure disk exclusions.

There is a uniform version across a low resonance. Fix a compact transform set away from $w_0=0$. Near a given resonant value $w_*$, in (8) for each colliding pair $(m,m')$ at $k$ replace its two squared moduli by
$$
 |c_{mk}+c_{m'k}|^2+
 \left|m+m'+2k/w_0\right|^2\,|c_{mk}-c_{m'k}|^2 .
 \tag{9}
$$
Keep all other terms unchanged. The resulting expression is comparable above and below, with positive constants uniform near $w_*$, to the squared norm of the coefficient in (6) using the limiting conditional density. This is a statement about the linear response, independent of realization as an equilibrium.

**Proof.** Only finitely many $k$ can collide on that compact set. The high-frequency proof of §6 is already uniform. In a colliding pair set $\rho=(m-m')/2\ne0$, $a=(m+m')/2+k/w_0$. The two cosines have arguments $(\rho+a)t,(\rho-a)t$ up to sign. Their half sum and their difference divided by $2a$ extend analytically to $a=0$, giving $\cos(\rho t),-t\sin(\rho t)$. The corresponding coefficients are the sum and $a$ times the difference in (9), up to a fixed factor. Collect also the noncolliding cosines. At $w_*$ the functions are independent since exponential polynomials with distinct frequencies are independent even with linear polynomial amplitudes. For instance annihilate the other frequencies by products of $(d/dt-i\lambda)^2$, invertible on each remaining exponential times a polynomial of degree at most one. The zero frequency, if present, has only a constant. The analytic integral test of §3 again preserves independence. The Gram matrix after this change has positive minimum eigenvalue at $w_*$, hence on a small neighborhood by continuity. There are only finitely many low-frequency matrices. This proves the claim.

For a pair with opposite coefficients the response amplitude can therefore decrease linearly with detuning while the ordinary QS amplitude is unchanged. This observation is a reason to test **profile and transform variation** for an apparent minimum. It neither recommends tuning through a rational nor establishes the existence of such an equilibrium.

