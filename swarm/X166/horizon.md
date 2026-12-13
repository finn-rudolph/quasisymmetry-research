# The pitch measure selected by many bounces

**X166 CLAIM.** The [finite-horizon objective](tip.md) and the [reversal estimate](precession.md) can favor different steps even when both are controlled by precession reversals. Here is a precise comparison in one limit. It also extends the mirror-point first variation to a growing number of bounces. This is a theorem about a specified guiding-center model under smoothness assumptions, not an extrapolation of the 32-bounce test to loss times.

The earlier [Labbate, Paul & Chambliss map, §2 and Appendix A (35)–(37)](https://arxiv.org/html/2609.01890v1) selects resonant increments at a rational return and estimates island widths. Below the variable of integration crossing the resonance is **pitch at a fixed launch surface**. I use the concentration of the squared geometric sum at large finite bounce count. The resulting inverse derivative is with respect to pitch. It is different from the radial shear of the return map.

## 1. Setup and claims

Use [the vacuum model](orbit.md#equations-and-internal-checks) with a smooth strength $B=B_0+\epsilon f$, $\epsilon>0$, $B_0=B_0(s,t)$, smooth $w$ of fixed nonzero sign and $f=\sum_{0<|k|\le K} f_k(s,t)e^{ik\phi}$ real with finite toroidal support. Strength has been divided by the **fixed** $b_*$. Let $q$ range over a compact interior pitch band with continuous probability density $\rho(q)$, $s_0$ a fixed interior launch radius in normalized flux. Use uniform toroidal angle at the left mirror. Fix the turning field $y(q)$ at that of the projected launch well. Require smooth simple left and right roots at all these $y$ in a neighborhood of $s_0$, connected by a single regular bounce, with all arcs in a compact subset of the annulus and one well. Use $\eta>0$ as in [orbit](orbit.md), $a_k,b_k,\Delta(q)$ as in [tip (1)](tip.md#1-formula-and-proof), and denote (3) there by $D_n^2$ for $n$ full bounces. Denote the RMS of actual launch-to-mirror displacements over the same pitches, angles and $2n$ events by $L_n$. $D_n$ acts on $f$, not on $\epsilon f$. Require also that the projected bounce and return section persist regularly for all starting $s$ in that neighborhood at **fixed** $y(q)$. Small enough $\eta$ suffices at regular zero-width wells. All functions in the derivation have enough derivatives, e.g. smooth data suffice.

**Fixed positive width.** Suppose for each retained $k>0$ there are finitely many solutions of $k\Delta(q)\in2\pi\mathbb Z$ on the band, all simple and interior. Assume the same regularity and two simple first returns as in [tip](tip.md), with no helical winding. Then
$$
 \lim_{n\to\infty}\frac{D_n^2}{n}
 = 2\pi\sum_{k>0}\ \sum_{q_i:\ k\Delta(q_i)\in2\pi\mathbb Z}
  \frac{\rho(q_i)|b_k(q_i)|^2}{|k\Delta'(q_i)|}.
 \tag{1}
$$
Along sequences $\epsilon\to0$, $n\to\infty$, $\epsilon n^2\to0$, the **same** limit holds for $L_n^2/(\epsilon^2 n)$. The count restriction is sufficient, not claimed necessary. It keeps the theorem on the short side of a possible nonlinear change of phase.

**Small width.** Use $A_1(u,q)$ and $Z_0(q)$ of [precession (1)–(4)](precession.md#1-a-bounded-angle-and-its-near-symmetry-limit) in dimensionless strength units. Let $A_{1,k}$ denote the complex coefficient in the label $u=\phi-t/w(s_0)$, and $Z_0'$ a pitch derivative. Suppose $Z_0$ has only finitely many simple interior zeros and no endpoint zeros. Put $H=n\eta$. Jointly as $\eta\to0$, $H\to\infty$,
$$
 \lim \frac{D_n^2}{H}
 = 4\pi\sum_{q_i:\ Z_0(q_i)=0}
      \frac{\rho(q_i)}{|Z_0'(q_i)|}\sum_{k>0}\frac{|A_{1,k}(q_i)|^2}{k}.
 \tag{2}
$$
For $\epsilon H^2\to0$ the same limit holds for $L_n^2/(\epsilon^2 H)$. The inner energy in (2) can vanish. The global obstruction to cancellation on a **band** does not imply any response at just one pitch.

In particular even at a single precession reversal where both scores are nonzero, (2) selects a weighted squared norm while the squared-angle asymptote selects $\langle|A_1|\rangle$. A single sinusoid of fixed angular amplitude has unchanged absolute mean at different $k$ but energy decreasing as $1/k$ here. This is a distinction between the model criteria, without a claim that arbitrary such amplitudes are independently realizable in physical equilibria. At finite width other resonances can contribute in (1). No large-$n$ asymptote by itself is a prescription for choosing an operating horizon.

## 2. Concentration in pitch

With $S_j(e^{ix})=\sum_{h=0}^{j-1}e^{ihx}$, its square modulus integrates to $2\pi j$ on a full period by orthogonality. Outside a fixed neighborhood of $2\pi\mathbb Z$ it is bounded independently of $j$. Thus $|S_j|^2/j$ converges in integration against continuous periodic tests to $2\pi$ times evaluation at zero. For each fixed $k$ in (1), split the pitch band into disjoint neighborhoods on which $k\Delta$ is invertible near the relevant multiple of $2\pi$, and their complement. Changing variables on these neighborhoods gives
$$
 I_j=\int |S_j(e^{ik\Delta})|^2 |b_k|^2\rho\,dq
   =2\pi j\sum_i\frac{\rho(q_i)|b_k(q_i)|^2}{|k\Delta'(q_i)|}+o(j).
$$
The complement contributes $O(1)$. The repeated full-bounce terms of [tip (3)](tip.md#1-formula-and-proof) contribute $\sum_{j=0}^{n-1}(I_j+I_{j+1})/n$. Their leading contribution is proportional to $n$, since $\sum(2j+1)=n^2$. The separate half-bounce terms contribute $O(1)$ and the cross terms $O(\sqrt n)$ by Cauchy–Schwarz. This proves (1) for $D_n$. The proof also gives an $O(\sqrt j)$ norm bound for either single-event linear response after $j\ge1$ cycles. If $b_k$ vanishes at every associated resonance, smoothness cancels the denominator in $|S_j b_k|\le2|b_k|/|1-e^{ik\Delta}|$. In that case all these single-event norms stay bounded.

## 3. Shrinking the phase per bounce

Let $w=w(s_0)$ here and write $B_{0,s}=\partial_s B_0$. Smooth return times at $\eta=0$ allow expansions in $\eta$ uniformly with pitch and starting-flux derivatives. On the projected orbit, conservation of momentum gives $s-s_0=\eta\xi/(w B_0)+O(\eta^2)$. Integrate $\dot t$ over the full bounce with zero net change in $t$. This gives
$$
 w\Delta=-\eta\int\left[\frac{\partial_s w}{w}\xi^2+
 \left(\xi^2/B_0+1/(2y)\right) B_{0,s}\right]d\tau+O(\eta^2),
$$
where the integral can now use the zero-width solution. On that solution each leg has $d\tau=|dt|/(|w| B_0\sqrt{1-B_0/y})$. The integrals are the projected action and the derivative term of [precession (4)](precession.md#radial-derivative-and-label-convention), each times $2/|w|$ with the indicated signs. The same substitution in the momentum response at $\phi=(t-t_-)/w$, with $t_-$ the initial left root, yields
$$
 d_\eta=\Delta/\eta\ \longrightarrow\ d=\frac{2 Z_0}{w|w|},\qquad
 B_{k,\eta}=b_k/\eta\ \longrightarrow\
       \frac{2}{|w|}e^{-ik t_-/w} A_{1,k}.
 \tag{3}
$$
The half-bounce amplitude is $O(\eta)$ uniformly. Notice the sign of $w$ in $d$.

For small $\eta$, only $k\Delta=0$ can occur for this finite list of harmonics. The simple zeros persist and tend to those of $d$. A fixed small interval in $x=k d_\eta(q)$ at each zero has inverse with uniformly bounded derivative, and the transformed densities with $|B_{k,\eta}|^2$ are uniformly continuous there as a family. At one such interval
$$
 \frac{\eta^2}{j\eta}|S_j(e^{i\eta x})|^2
    =\frac{\eta}{j}|S_j(e^{i\eta x})|^2 .
$$
It has integral $2\pi$ over $[-\pi/\eta,\pi/\eta]$. Outside $|x|<\delta$ in this range the integral is at most $C/(j\eta\delta)$ by $|S_j|\le C/(\eta|x|)$. Thus on any sequence $j\eta\to\infty$, $I_j/(j\eta)$ tends to the corresponding sum of $2\pi\rho|B_{k,0}|^2/|k d'|$ at the zeros. The complement is $O(1/(j\eta))$ after normalization. For all $j$ we have $I_j\le Cj\eta$, using the same integral near the zeros and $\min(j\eta,C)^2$ on the complement. Consequently the contributions of $j\eta$ below any fixed cutoff are negligible on division of the averaged sum by $n\eta$. For the rest, use the preceding convergence and $\sum(2j+1)=n^2$ as in §2. The half-bounce and cross terms are negligible. Equation (3) gives exactly the coefficient $4\pi$ of (2). This argument does not exchange two uncontrolled limits.

## 4. Control of the actual displacements

Take $\sigma=1$ for (1), $\sigma=\eta$ for (2), and $T=n\sigma\ge1$. The goal is
$$
 |L_n-\epsilon D_n|\le C\epsilon^2 T^{5/2}
 \quad\text{when}\quad \epsilon T^2\le c
 \tag{4}
$$
for a sufficiently small fixed $c$. All norms in this proof are RMS over initial pitch and phase. Estimates of map derivatives hold uniformly on a fixed slightly larger compact set of starting fluxes at the given turning fields.

Parameterize a **left** mirror by $(s,\phi)$ at fixed $y=y(q)$, solving for the root in $t$ near the chosen branch. On this section take the map to the next left mirror, lifting the toroidal angle by its actual increment. The compact regularity assumptions give a smooth map by ODE dependence and transverse crossings. At $\epsilon=0$ it is $(s,\phi+\Delta(s,q))$ by symmetry. At $\eta=0$ for **all** sufficiently small $\epsilon$ it is the identity, since the orbit follows one field line and retraces it, and the radial increment to either tip vanishes. The equations in $(s,t,\phi,\xi)$ are smooth at this limit even though using $p$ as a coordinate would be singular. Taylor expansion in $\epsilon$ and the extra vanishing at $\eta=0$ yield
$$
 \begin{aligned}
 s_{j+1}&=s_j+\epsilon F(s_j,\phi_j,q)+O(\epsilon^2\sigma),\\
 \phi_{j+1}&=\phi_j+\Delta(s_j,q)+O(\epsilon\sigma).
 \end{aligned}
$$
The displacement from that left mirror to the right mirror has the same first line with $F$ replaced by $F_R$. The $C^1$ sizes of $F,F_R,\Delta$ are $O(\sigma)$. This follows in the small-width case by integrating the $\eta$ derivative, including after two $\epsilon$ derivatives as needed. The Fourier series of $F,F_R$ at $s_0$ are exactly the full- and half-bounce responses in [tip (1)](tip.md#1-formula-and-proof). Here $F$ denotes an increment, distinct from the flux primitive in [orbit](orbit.md).

Pointwise $|s_j-s_0|\le C\epsilon j\sigma$ as long as all returns stay in the neighborhood. Taking $c$ small justifies all the returns inductively. Set $U=\max_{j\le n}\|s_j-s_0\|_2$. The angular difference from $\phi_0+j\Delta(s_0,q)$ in the lift has RMS at most $C T(U+\epsilon)$ by summing the angular equation. If a fixed field-line label is used instead, the initial angle may also differ by $O(\epsilon)$ from its projected value, already covered by this bound. For $w$ of fixed sign and uniform label on a full toroidal-turn cell, projected mirror phase is uniform for each pitch.

Replace $F$ in the first equation by its unperturbed evaluation at $s_0$ and $\phi_0+j\Delta(s_0,q)$. Summing the errors by the triangle inequality costs at most $C\epsilon T^2(U+\epsilon)$ in RMS, for every partial sum. By §§2–3 the retained linear part has RMS at most $C\epsilon\sqrt T$ for every partial sum. Thus
$$
 U\le C\epsilon\sqrt T + C\epsilon T^2 (U+\epsilon).
$$
Absorb the $U$ term on the right to get $U\le C'\epsilon\sqrt T$. Substituting back gives $O(\epsilon^2 T^{5/2})$ RMS error on every left return, also on each right mirror by one extra half-bounce increment with the same estimates. Averaging squares of these errors over the $2n$ mirrors and using the reverse triangle inequality proves (4). Since $D_n/\sqrt T$ stays bounded, (4) proves both claimed limits for $L_n$.

## 5. Scope and an implementation warning

At strictly positive limiting coefficient this gives RMS of order $\epsilon\sqrt T$ in the given joint regime. This **does not require random diffusion**. A shrinking set of pitches has coherent responses of order $T$ in the linearization, enough to give the stated mean square. A fixed pitch grid which never hits a resonance can miss the leading term entirely. A grid giving positive point mass to an exact resonance can overstate it. Near a simple resonance the natural width in pitch is of order $1/(n|k\Delta'|)$. A practical rule should find these regions and refine the whole integrand, including the rapidly varying phase. The finite-horizon formula is still the one to evaluate when this width is not small. It also works when the derivative at a crossing is small or zero, though the convergence formulas above then need new hypotheses.

These arguments do not cover a sequence with fixed nonzero perturbation and unbounded time, endpoints or tangencies in (1)–(2), noncompact wells, or passage to an infinite Fourier tail at the same time. They make no statement that the launches in [orbit](orbit.md) lie in an asymptotic regime. They explain why a reversal estimate can be useful for one integral while losing control of another.

## 6. A finite-duration limit with cheap inputs

When $\eta\to0$, $n\eta\to T\in(0,\infty)$, the geometric sum for each retained harmonic becomes a Riemann integral,
$$
 \eta S_j(e^{ik\Delta})\ \sim\ \int_0^{j\eta}e^{ikdv}\,dv .
$$
Here the statement means uniform **absolute** error tending to zero, also at zeros of the integral. This follows from (3) and uniform continuity on the compact time interval. The separate half-bounce amplitude vanishes uniformly. Consequently
$$
 D_n^2\longrightarrow
 \frac{8}{w^2}\int \rho(q)\sum_{k>0} |A_{1,k}(q)|^2
 \frac{2[1-\operatorname{sinc}(kdT)]}{(kd)^2}\,dq ,
 \qquad \operatorname{sinc} x=\sin(x)/x .
$$
The scalar filter is the mean over $0\le v\le T$ of the squared modulus of the integral up to $v$, and takes value $T^2/3$ at $kd=0$. This statement needs no simplicity condition on the zeros. The [local comparator](phase.md) keeps the discrete sampling and first-order small-width inputs before taking the time-continuum limit.

## 7. Checks at fixed exposure

**Numerical CLAIM**, float64. [Script](horizon_check.py), [base](horizon_check.txt), [fine](horizon_check_fine.txt). On the starting fields at $s=.50$, use seven heights including the projected precession reversal and both sides of it. Use the full off-target polynomials in $\sqrt s$ for $f$. Compare the one-bounce integrals with formula (3), and the finite-count all-tip mean square at each pitch with the prediction in §6. Divide $\eta$ by $l=1,8,64,512$ and use $n=16l$, hence the fixed exposures $T=1.20525$ and $10.22315$ in QA0 and QH0. The phase comparison uses **signed** $\Delta/\eta$ including negative $w$ in QH0. The full response compares the complex coefficient vector $b_k/\eta$ including the initial phase. The table gives relative norms over the seven pitches, also over positive harmonics in the middle two columns.

| Fine | Advance | Full coefficient | Twice half coefficient against full limit | All-tip squared score |
|---|---:|---:|---:|---:|
| QA0, $l=1$ | $5.18\,10^{-4}$ | .339 | .276 | .0417 |
| QA0, $l=512$ | $1.94\,10^{-8}$ | .000773 | .000550 | .0000824 |
| QH0, $l=1$ | $5.38\,10^{-4}$ | .0724 | .0524 | .0414 |
| QH0, $l=512$ | $2.94\,10^{-8}$ | .000142 | .000103 | .0000819 |

On both grids and both fields the four discrepancies decreased on each subdivision. These are checks of the width expansion and finite-duration limit at selected pitches. They are not estimates of the slope in the **large** exposure limit, or a test that a finite perturbation can be followed linearly through 8,192 bounces. They use the cached inputs of [redesign](redesign.md#replay).

~~~sh
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/horizon_check.py
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/horizon_check.py --grid fine --half 960
~~~
