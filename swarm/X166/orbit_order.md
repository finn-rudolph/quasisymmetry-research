# The fixed-disk obstruction can survive finite normalized orbit width

**X166 CLAIM**, a consequence in the [vacuum guiding-center model](orbit.md#equations-and-internal-checks). The result concerns the change of toroidal flux between two mirrors a full bounce apart. It does not require that a physical guiding center stay on one flux surface during that bounce. It also does not imply loss, diffusive transport or growth over successive bounces.

## Statement

Fix a smooth vacuum Boozer disk satisfying [response (1)](response.md#1-statements), with first off-line strength coefficient $\beta$ at degree $j\ge2$ and $\ell w_0\notin\mathbb Z$ for $1\le\ell<j$. Put $b_*=b_c$, $H=h/b_c$, $\psi_c=a^2/2$ and $s=\psi/\psi_c$, so the disk radius variable is $r=a\sqrt s$. Hold $0<s_0<1$ and a nontrivial compact band $[q_-,q_+]\subset(0,1)$ fixed. Use dimensionless variables and the helical origin from [orbit (1)](orbit.md#equations-and-internal-checks), with **no** electric field. Start at $s_0$ at the left mirror of the well in [response §2](response.md#2-exact-integral-in-this-model) at fractional turning height $q$ in the projected strength. Use $u=\phi-t/w(s_0)$ at launch. Let $\Delta s$ be the signed change from launch to the **second subsequent** zero of $\xi$, passing the opposite mirror once.

Set $\lambda=\sqrt a\,\eta$ in this note only. Here $\lambda$ denotes a scaled orbit width, not the pitch parameter of [drift](drift.md). There are $a_0,\lambda_0,c,C>0$ depending on the fixed field, band and launch radius such that for $0<a<a_0$, $0<\lambda\le\lambda_0$ both mirrors exist in the same well and
$$
 \boxed{\qquad
 c\,\lambda a^{j-1}\ \le\
 \Big(\int_{q_-}^{q_+}\langle|\Delta s|^2\rangle_u\,dq/(q_+-q_-)\Big)^{1/2}
 \ \le\ C\,\lambda a^{j-1} .
 \qquad} \tag{1}
$$
Any probability density bounded above and positively below in these variables works after changing the constants.

Exclude the first three resonances and use the [R22 particular vacuum P5 deduction](core.md). Then $j\le4$. In particular the one-bounce RMS in (1) cannot be $o(a^3)$ at fixed small positive $\lambda$. The RMS in **physical** flux per radian cannot be $o(a^5)$ in that scaling. At fixed positive $\eta$ the normalized RMS cannot be $o(a^{7/2})$. The two limits differ. The ratio $m_*v_0/(e_* G)$ is $\eta b_* a^2/(2G^2)$. Keeping $\lambda$ fixed lets this ratio decrease proportionally to $a^{3/2}$, so the physical gyroradius decreases faster than the core radius. It allows a **nonvanishing** excursion in $s$ *within* one bounce. A fixed energetic particle on a shrinking core is outside this statement.

## Proof

On a fixed closed $s$ interval around $s_0$ in $(0,1)$, with $B=b/b_c$,
$$
 B=1+a f(s,t)+O(a^2),\quad f=-H\sqrt s\cos t,\qquad
 B_\phi=a^j s^{j/2}\partial_\phi\beta(t,\phi)/b_c+O(a^{j+1})
$$
smoothly including derivatives. Longitude differentiation is at fixed helical angle. $w=w_0+O(a^2)$ and the turning field $y=1+a f(s_0,d)+O(a^2)$ with $d=\arccos(1-2q)$. The initial angles tend to $t=-d$, $\phi=u-d/w_0$ with errors $O(a)$ by uniform simple roots. Set $\zeta=\sqrt a\,\tau$, $v=\xi/\sqrt a$. Since $A=\xi^2/B+1/(2y)=1/2+O(a)$ for bounded $v$, the first four equations of [orbit (1)](orbit.md#equations-and-internal-checks) have the smooth limit
$$
 \phi'=v,\qquad
 t'=w_0 v+\tfrac12\lambda f_s,\qquad
 s'=-\tfrac12\lambda f_t,\qquad
 v'=-\tfrac12 w_0 f_t .
 \tag{2}
$$
The prime is in $\zeta$. The RHS errors are uniformly $O(a)$ for bounded $\lambda$ and bounded $v$.

At $\lambda=0$ one has $s=s_0$, $\phi=u+t/w_0$ and
$$
 v^2=H\sqrt{s_0}(\cos t-\cos d).
$$
The trajectory starts at rest on the left, visits $+d$ and returns to $-d$, with simple zeros of $v$ at these events. The period is uniformly bounded on the compact band. Between the three zeros and outside arbitrarily small fixed neighborhoods the speed has a uniform positive lower bound in magnitude. Near the zeros its derivative has a uniform nonzero sign on each such neighborhood. Hence the orbit, including these first two return times, persists with $O(a)$ errors relative to (2) for every sufficiently small $\lambda$, by bounded-time ODE dependence and simple crossings, uniformly in $q,u$. In particular it stays inside the prescribed $s$ interval and away from the adjacent well boundaries. The return in $v$ need not be an extremum in $t$.

Write $(s_\lambda,t_\lambda,\phi_\lambda,v_\lambda)$ for (2)'s solution with the limiting launch data. In this system $s_\lambda=s_0+\lambda v_\lambda/w_0$, so both subsequent zeros are at $s_0$. If $\lambda$ is fixed positive, $s_\lambda$ does vary away from the tips. For the original system use the **exact** momentum identity [orbit (2)](orbit.md#equations-and-internal-checks). Since $w$ stays bounded away from zero, division by the mean of $w$ between the initial and final fluxes gives
$$
 \frac{\Delta s}{\lambda a^{j-1}}
 =\frac1{2 b_c w_0}\int_0^{\zeta_2(\lambda)}
 s_\lambda^{j/2}\partial_\phi\beta(t_\lambda,\phi_\lambda)\,d\zeta+O(a).
 \tag{3}
$$
Here $\zeta_2(\lambda)$ is the second return time in (2). The remainder is uniform down to arbitrarily small positive $\lambda$ because the momentum equation has a factor $\eta$ before any expansion. An estimate from ordinary ODE dependence on position alone would lose this property.

The limiting signal on the right of (3) is continuous in $\lambda$ uniformly over the launch set. At zero it is
$$
 \frac{s_0^{j/2}}{b_c w_0 |w_0|\sqrt{H\sqrt{s_0}}}
 \int_{-d}^d \frac{\partial_\phi\beta(t,u+t/w_0)}
                      {\sqrt{\cos t-\cos d}}\,dt .
$$
By [the cosine and Abel transform argument](response.md#3-proof-of-3) this has strictly positive $L^2$ norm across the band. Continuity supplies upper and strictly positive lower bounds on that norm at all sufficiently small $\lambda$. The uniform remainder proves (1).

## An inexpensive limit for further tests

In $X=\sqrt{s}\cos t$, $Y=\sqrt{s}\sin t$, (2) takes the polynomial form
$$
 X'=-w_0 vY,\qquad Y'=w_0 vX-\lambda H/4,\qquad
 v'=-w_0 HY/2,\qquad \phi'=v.
$$
It preserves $v^2-HX$ and $w_0(X^2+Y^2)-\lambda v$. Thus the leading response for nonzero width could be built by one scalar orbit integration per $q$ at fixed $s_0,\lambda$, followed by a linear Fourier calculation using (3). In particular the trajectory apart from the additive offset in $\phi$ is independent of $u$. At a fixed harmonic $k$ the response involves only the finitely many poloidal coefficients of $\beta$ and integrals of $s_\lambda^{j/2}e^{i(mt_\lambda+k(\phi_\lambda-u))}$. This provides a way to check the small-width condition of the proof for each target.

On any connected interval of $\lambda$ containing zero where these limiting orbits stay in a compact regular annulus with uniformly simple first and second returns for the full band, the leading RMS of (3) can vanish at most at isolated widths. Indeed choose a pitch and a nonzero Fourier coefficient in $u$ of the signal at $\lambda=0$, possible by the preceding proof. This coefficient for the same pitch is analytic in $\lambda$ throughout the indicated interval by analytic ODE dependence, simple event times, and the finite sum at that $k$. It cannot vanish on a set with an interior accumulation point. A vanishing RMS would force it to vanish by continuity in pitch. No uniform distance from those possible zeros is supplied.

