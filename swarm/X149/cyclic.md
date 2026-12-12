# Weak cyclic fields without reflection, including an exponential bound without a cutoff

**CLAIM for review.** This extends [weak.md](weak.md). Two new
issues are the possible mean drift of a nonreversible cell and the
fact that the chosen torus need not have the cell symmetry of the
field.

## 1. Result and setting

In the same coordinates $q=(x,y)=(n(R-1),nz)$, $t=n\phi$,
$h=1+\delta x$, $\delta=1/n\to0^+$, $a\to0^+$, consider a
vacuum potential
$$
      n\chi=t+a v(q,t),\qquad
      \Delta_q v+\delta h^{-1} v_x+h^{-2}v_{tt}=0,
$$
where $v$ is $2\pi$ periodic in $t$ and uniformly bounded on
a fixed transverse open set times the time circle. Suppose the
selected solid torus stays in a compact subset in these scaled
coordinates, the field is tangent to its boundary, and its
$t=0$ section is a closed disk $D$ converging in $C^2$ to a
smooth bounded Jordan domain $D_*$. Use a subsequence with
smooth convergence $v\to v_*$ on compact sets and
$\partial_t v_*$ not identically zero over $D_*$. The smooth
compactness follows from interior elliptic estimates. No assumption
is made on the return transform, on the presence of a mean mode,
or on the symmetry of $v$ apart from periodicity.

If there is a QP trace $F=f(\chi)$ along such a sequence, then

1. $D_*$ is circular and $v_*$ is radial in $q$ about its center
   over the disk. For all large indices the actual selected
   solid is carried onto itself by rotation through $2\pi/n$.
2. Necessarily $\liminf a\log n>0$. Thus even with arbitrarily
   many modes the bend must be exponentially small in $1/a$.
3. With any fixed upper bound $K$ on the longitudinal frequencies
   of $v$, such a sequence is impossible at **every** relative rate.

These are sequential statements under the specified compactness
and nondegeneracy assumptions. We first prove 1, then use one
normalization for 2 and 3.

## 2. Drift, circular limit and cell invariance

Positive angular speed holds for large indices. Use (1) of
[weak.md](weak.md) for the flow. The one-cell map $P$ in the
scaled section preserves the positive density
$(1+a v_t(q,0))/h$ by conservation of magnetic flux, and
$P^n(D)=D$. Thus the union of $P^j(D)$ for $0\le j<n$ is
invariant and has bounded area. For $v_0=\langle v\rangle_t$,
the uniform cell expansion gives
$$
 P(q)=q+2\pi a h^2\nabla v_0(q)+O(a^2),\qquad
 v_0(Pq)-v_0(q)=2\pi a h^2|\nabla v_0(q)|^2+O(a^2).
$$
Integrate the second identity on the invariant union with the
preserved density. It follows that
$\int_D |\nabla v_0|^2=O(a)$. Thus the limiting mean mode is
constant on $D_*$.

The stress estimate of [stress.md](stress.md) gives
$\delta=O(a^3)$. Use $F$ at fixed $\tau=t+a v(q(t),t)$ along
lines starting at $t=0$, and
$T=\langle 1/F\rangle_\tau$ over any fixed potential-time
interval of length $2\pi$. Here lines can be continued a little
before and after the cell. The QP trace makes both observables
constant in starting point on $\partial D$. At first order we get
$\partial_t v_*$ constant on $\partial D_*$ at each time. For
$T$, setting $h=1$ at $O(\delta)$ cost gives
$$
   \frac{T-1}{a^2}\to
           \big\langle v_{*,t}^2+|\nabla v_*|^2\big\rangle_t.   \tag{1}
$$
Indeed for $h=1$ let $t_-,t_+$ be the physical times at the two
specified potential times, and $\Delta v$ the endpoint difference.
The straight exact formula is
$$
 T=1+\frac{a^2}{2\pi}\int_{t_-}^{t_+}
     \frac{v_t^2+|\nabla v|^2}{1+a v_t}\,dt-\frac{a}{\pi}\Delta v .
                                                                    \tag{2}
$$
To derive it integrate $1/(1+a v_t)$ in physical time, use
$t_+-t_-=2\pi-a\Delta v$, and integrate $v_t$ by the chain
rule as in [stress.md](stress.md). Since the displacement of $q$
over this interval is $2\pi a\nabla v_0(q_0)+O(a^2)$,
$\Delta v/a\to0$ by the limiting mean result. This proves (1).
For general smooth input $\Delta v$ vanishes at $a=0$ identically,
so $\Delta v/a$ in the divided map extends smoothly even for
nearby inputs with nonzero drift.

The weighted boundary condition in [weak.md §2](weak.md) now
holds with both sine and cosine coefficients and possibly an
infinite sum. The mean contributes nothing to (1). Smooth
convergence of the series with derivatives justifies termwise
boundary differentiation of the weighted squares, which are the
squares of the original unnormalized derivatives. The moving-plane
proof applies unchanged since there is at least one active
coefficient and each active coefficient gives the same strict
sign at a hypothetical contact. This gives the circular radial
limit.

Select one nonzero frequency and sine or cosine component of the
limiting first-order waveform, with nonzero radial derivative
on the circle as in [weak.md §2](weak.md). Its corresponding
coefficient for $(F-1)/(2a)$ at fixed $\tau$ has radial derivative
bounded away from zero on a common annulus. Both $\partial D$ and
$P(\partial D)$ are levels of the **same** scalar function on that
annulus. Indeed the field is periodic in cell time. For the second
curve one measures the waveform relative to the next cell origin
and QP still makes it independent of starting point. There is no
assumption yet that the two level values agree. The curves are
radial graphs near the same circle. If the values differed, strict
radial monotonicity would nest them strictly, impossible by flux
preservation. Hence $P(D)=D$, proving the cell invariance. The same
argument and estimates apply with any shifted time origin, since
the one-cell excursion is $O(a)$.

## 3. Estimates and normalization

We will use uniform analyticity in the real scaled variables. To
see it directly, locally the scaled Euclidean chart is obtained
from $(x,y,t)$ by
$$
       ((n+x)\cos((t-t_0)/n)-n,\ (n+x)\sin((t-t_0)/n),\ y).
$$
It has uniformly bounded analytic extension near a bounded real
point with $t$ near $t_0$, and a uniformly nonsingular derivative
there. In the resulting Cartesian variables $v$ is harmonic on
balls of a fixed small radius inside the prescribed collar.
The Poisson formula on these balls gives a uniformly bounded
holomorphic extension to smaller complex balls (the kernel
denominator stays away from zero). This gives uniform analyticity
on compact subsets in $(q,t)$. The cell ODE and potential-time
inversion have uniform analytic extension on a slightly smaller
neighborhood by analytic ODE dependence and $a\to0$.
In particular the selected temporal coefficient in §2 is analytic
in initial position there, uniformly bounded after division
since $\delta/a=O(a^2)$. By the radial derivative bound and the
implicit function theorem the actual section graphs are uniformly
analytic in their angle. Explicitly a uniform bound on the second
derivatives in a fixed complex neighborhood and a uniform positive
lower bound on the real radial derivative allow the implicit
solutions on disks of fixed radius by contraction. This also
applies after small changes of center and time origin.

Center the section to kill the first harmonic as in
[weak.md §3](weak.md), writing it $r=r_0+\rho(\theta)$,
$h=1+\delta(c+x)$ in the shifted coordinates. On a fixed larger
disk times the time circle solve the straight Laplace equation
for the same lateral Dirichlet data as $v$. The replacement costs
$O(\delta)$ in smooth norms on smaller compact subsets, since the
source difference is $O(\delta)$ and a quadratic radial barrier
bounds the inverse with zero boundary values. Write the solution
as $V(r,t)+W(r,\theta,t)$ with $V$ the angular mean. In nonzero
angular mode $m>0$ its oscillatory part has form
$$
   W_m(r,t)=\sum_{k\in\mathbb Z} w_{km} L_{|k|,m}(r)e^{ikt},
   \qquad L_{0,m}=(r/r_0)^m,\quad
   L_{k,m}= I_m(kr)/I_m(kr_0)\quad (k>0).
$$
Negative angular frequencies are given by conjugation of the
corresponding functions. Define
$$
 \|w_m\|_1^2=\sum_k(1+k^2)|w_{km}|^2,\qquad
 E=\max\{\delta/a^2,\sup_{m>0}|\rho_m|,\sup_{m>0}\|w_m\|_1\}.
$$
Then $0<E\to0$, and for fixed positive $C,c_0$,
$$
             |\rho_m|+|w_{km}|\le C e^{-c_0 m},
       \qquad |w_{km}|\le C e^{-c_0 (m+|k|)}.               \tag{3}
$$
For $W$ this uses uniform interior analyticity of the straight
harmonic replacement. As before $W,\rho$ are $O(E^{3/4})$ in
any fixed smooth norm on a sufficiently small radial collar.
For the radial growth estimate with varying $k$, the positive
regular solution has
$$
       0\le L'_{|k|,m}/L_{|k|,m}\le m/r+|k|.
$$
Indeed its logarithmic derivative solves
$u'=k^2+m^2/r^2-u/r-u^2$, and $m/r+|k|$ is an upper solution
dominating near zero by the regular series. Derivatives of
higher order on an annulus cost fixed powers of $m+|k|+1$
by the radial equation. This proves the interpolation assertion
using (3).

Use the straight maps $\mathcal P=(F-1)/(2a)$ at fixed $\tau$,
$\mathcal Q=(T-1)/a^2$, and also the divided return error
$$
 \mathcal R=
   (|q(2\pi)|-r_0-\rho(\arg q(2\pi)))/a
$$
for the graph starting at $r_0+\rho(\theta)$. Take the fixed
interval for $T$ starting at $\tau=a V(r_0,0)$ and hold this
choice fixed during linearization. All maps extend smoothly to
$a=0$ by (2) and the identity return at $a=0$. For the radial
straight references the return is identity for all nearby radii.
In fact the radial stream function
$\int_0^r s(1+a V_t(s,t))\,ds$ has time derivative $-a rV_r$
by the vacuum equation, and is strictly increasing in $r$.
Thus radial reference outputs have no nonzero angular modes.

Denote first variations at the radial reference, applied to
$(W,\rho)$, by $P_m,Q_m,R_m$ in mode $m>0$. As in
[weak.md (4)](weak.md) and by the exact cell invariance,
$$
 \begin{split}
  P_m &= O(E^{3/2}+\delta/a),\\
  Q_m+\mathbf1_{m=1}r_0\delta/a^2
      &=O(E^{3/2}+(a+\|\rho\|_\infty+\delta)\delta/a^2),\\
  R_m &=O(E^{3/2}+\delta).                                 \tag{4}
 \end{split}
$$
For the middle estimate the zeroth order metric contribution to
$T$ is again $h(q_0)^2$, and the difference after removing it is
$O(a\delta)$ by smooth dependence. For the last, changing the
metric in the flow costs $O(a\delta)$ before division. The
uniform Taylor bounds use finitely many smooth derivatives on the
collar, also for the graph in the return map. Divisibility by $a$
for the endpoint difference in (2) and the return error follows
by integrating the $a$ derivative from zero, so it holds also for
the data derivatives in the Taylor bounds.

## 4. Normalized mode estimates

Select a maximizing mode $m$, taking $m=1$ if the metric term
realizes $E$. Normalize its coefficients by $E$, writing
$A=\rho_m/E$ and $w_k=w_{km}/E$. Reuse $W_m$ for the normalized
variation. Then $|A|,\|w\|_1\le1$, and at least one of these
bounds is attained unless $m=1$ and $\delta/a^2=E$.

Use (6) and (7) of [weak.md](weak.md) for $Y$ and $P_m/E$ with
this $W_m$, and denote by $I$ the right hand side of (8) there.
These expressions at fixed $t$ and $\tau$ require no reflection.
In addition
$$
 R_m/E=(Y(2\pi)-A)/a,\qquad
 Q_m/E=I-\frac{(2+a^2 H(0))V_r(r_0,0)}{2\pi L(0)}R_m/E ,
 \quad H=(V_t^2+V_r^2)/L.                                  \tag{5}
$$
The first formula uses the unperturbed return to the same angle.
For the second, in (2) the reference endpoints are $0,2\pi$.
The variation of $\Delta v$ is
$V_r(r_0,0)(Y(2\pi)-A)/L(0)$, since $W_m$ has the same value
at the endpoints, and that of $t_+-t_-$ is $-a$ times this.
The endpoint contribution in the integral uses the same $H(0)$
at both ends. This gives (5). In particular (4) implies
$$
  P_m/E=o(1),\quad (Y(2\pi)-A)/a=o(1),\quad
           I+\mathbf1_{m=1}r_0\delta/(a^2 E)=o(1).           \tag{6}
$$

First suppose the normalized $W_m$ has temporal cutoff $N$ with
$a(m+N)\to0$, allowing tails negligible in each fixed smooth
norm along the reference line. This includes a fixed cutoff
when $am\to0$. It also includes any subsequence with
$a\log n\to0$ in claim 2. Indeed (3) gives
$m\le C(1+\log(1/E))$ and one can take
$N=\lceil C_1(1+\log(1/E))\rceil$ for a large fixed $C_1$.
The discarded tails, after division by $E$, are negligible by
(3) and the radial growth estimate. Here $\log(1/E)\le\log n$
since $E\ge\delta/a^2$.

On the reference line $r(t)=r_0+O(a)$, the following differences
are $o(1)$ in $L^2(dt)$ as stated in (7).
$$
 W_m(r(t),t)-W_m(r_0,t),\quad
 W_{m,t}(r(t),t)-W_{m,t}(r_0,t),\quad
 \frac{W_{m,r}(r(t),t)-W_{m,r}(r_0,t)}{m}.                 \tag{7}
$$
To verify this without losing a factor from summing modes, expand
the radial factors in powers of $r(t)-r_0$. Their order-$j$
Taylor coefficients are bounded by
$C [C'(m+|k|)]^j$ and those of their derivatives by the same
times $C(m+|k|)$. For example rescale the radial equation by
$m+|k|$ on a complex disk of radius $c/(m+|k|)$ around $r_0$.
The initial value and scaled derivative are bounded by §3 and
the rescaled first-order system is uniformly bounded, giving
these estimates by Cauchy's formula. Use Parseval for each $j$
before multiplying by $(r(t)-r_0)^j$. For the last estimate use
$(m+|k|)/m\le1+|k|$ and $\|w\|_1\le1$. The positive powers
are then bounded by a geometric series of ratio $C a(m+N)=o(1)$.

Equation (6) in [weak.md](weak.md) gives $Y=A+o(1)$ uniformly,
since $W_{m,r}=O(m)$ in $L^2$ and the coefficient of $Y$ is
$O(a)$. In the same equation integrate over the cell, divide
by $2\pi a m$, and use the middle estimate of (6) above.
The mean of $V_{rr}(r_0,t)$ vanishes since the radial harmonic
mean mode is constant. Hence by (7)
$$
        w_0/r_0=o(1).
$$
Equation (7) in [weak.md](weak.md) and the first estimate of
(6) now give
$$
    \partial_t W_m(r_0,t)+A V_{rt}(r_0,t)=o(1)
                        \quad\text{in } L^2(dt).
$$
Therefore $W_m(r_0,t)+A V_r(r_0,t)\to0$ in temporal $H^1$.
The initial-radius radial derivative divided by $m$ is a
uniformly bounded multiplier from this $H^1$ space to $L^2$,
again by §3.

If $m=1$, $A=0$ by centering, so $\|w\|_1=o(1)$ and $I=o(1)$
by (7) and the expression (8) of [weak.md](weak.md). The last
equation of (6) then contradicts maximality. For $m\ge2$, take
a subsequence with $A\to A_*$, necessarily nonzero. If $m$ is
fixed, the limit of $I$ is
$$
 A_* \sum_{k\ge1}
   (|(V_{k,c}^*)'(r_*)|^2+|(V_{k,s}^*)'(r_*)|^2)
                          (\lambda_{k,1}-\lambda_{k,m}),
$$
where $V_{k,c}^*,V_{k,s}^*$ are the real cosine and sine
coefficients of the radial limit and
$\lambda_{k,m}=k I_m'(kr_*)/I_m(kr_*)$. This follows by the
same substitution as in [weak.md §5](weak.md) using (7).
It is nonzero by the strict Wronskian inequality there.
If $m\to\infty$ divide $I$ by $m$ first. The limit is given
by replacing the last parentheses by $-1/r_*$, since for fixed
$k$ the normalized logarithmic derivative tends to $1/r_*$ by
the Bessel series. Passage to the sum is justified by the uniform
multiplier estimate and smooth convergence of $V$. Both conclusions
contradict (6). This proves claim 2, and leaves $am$ bounded
away from zero for claim 3.

## 5. Fixed cutoff when $am$ does not tend to zero

We may arrange a convenient initial time **before** choosing
the maximizing mode. For each time shift $s$ in the cell take
the corresponding actual section, recenter, and solve the same
straight comparison problem in §3 in its centered disk. The
centers, mean radii, and radial comparison functions depend
continuously on $s$ by the implicit function theorem and the
Dirichlet problem. The sections are all $O(a)$ from the initial
one in $C^1$ by the cell flow. Thus the radial derivative of
the shifted comparison potential at its mean radius and shifted
time zero converges uniformly in $s$ to
$\partial_r v_*(r_*,s)$. This last function has zero mean and
is nonzero, so the derivative for each large index vanishes
for some shift. Choose that shift, and pass to a convergent
subsequence of shifts. The same normalizations and estimates
then hold and $V_r(r_0,0)=0$ exactly.

With fixed $K$ and $am$ bounded away from zero, necessarily
$m\to\infty$. Thus $\delta/a^2$ does not attain $E$, and the
normalized data have a nonzero limit after a subsequence.
For high modes the waveform error in (6) decays faster than
any inverse power of $m$. To see this, in the first line of
(4) the metric error $O(\delta/a)$ actually holds in each fixed
$C^p$ of initial angle, by smooth dependence on the metric
and the uniform smooth bounds in §3. Its mode is therefore
$O_p((\delta/a)m^{-p})$. The Taylor term after division by $E$
is $O(E^{1/2})$ and (3) applies to the maximizing mode.

For $am/r_0\to\mu_0\in(0,\infty)$ equations (9)–(11) of
[weak.md §5](weak.md) apply with
$D(t)=\int_0^t\partial_r v_*(r_*,v)\,dv$ in the shifted
limit. It is a nonconstant real trigonometric polynomial.
Here $Q$ can be any complex trigonometric polynomial, including
a constant. In (11) its **largest** Fourier index, even if
nonpositive, still gives a unique highest term when added to
three times the positive degree of $H$. If $Q$ vanishes
identically, (9) forces the initial displacement to vanish too.
Thus this case remains impossible.

For $\mu=am/r_0\to\infty$, use [weak.md §6](weak.md) with
the following details of the rescaling. The reference function
$D_a(t)=(r(t)-r_0)/a$ has zero constant and linear terms by the
shift. Among its Taylor coefficients $d_j$, $2\le j\le2K+1$,
at least one has nonzero limit, since a nonzero trigonometric
polynomial of degree $K$ cannot vanish through order $2K$.
Set
$$
 \sigma=\left(\max_{2\le j\le2K+1}|\mu d_j|^{1/j}\right)^{-1},
 \qquad
 N_* = \max\left\{\frac{|A|}{\mu\sigma},
       \max_{0\le j\le2K}|b_j|\sigma^j\right\},
$$
where $b_j$ are the Taylor coefficients of
$\sum_{k=-K}^K w_k e^{ikt}$. The temporal coefficients are
controlled by these Taylor coefficients by the full Vandermonde
matrix. Now $\mu\sigma^{2K+1}=O(1)$,
$\sigma\ge c\mu^{-1/2}$, $m\sigma^2\to\infty$ and
$\max |w_k|/N_*\le C\sigma^{-2K}$. The scaled excursion
converges along a subsequence to a polynomial $H$ of degree
at least two. The normalized trace tends to a polynomial $Q$ of
degree at most $2K$, with $Q$ and the normalized initial
displacement not both zero. In the Bessel factor argument of
[weak.md (13)](weak.md) use terms through degree $K$ in $k^2/m$
including $k=0$. The remainder after normalization is bounded
by $C m^{-K-1}\sigma^{-2K}=o(1)$ and all positive powers still
give the factor $(m\sigma^2)^{-p}$ times bounded scaled
derivatives. Therefore (13) and the following limit to (10)
hold unchanged, with the superpolynomial waveform error above.
Equation (11) is impossible by degree as before. This proves
claim 3.

## Scope

No claim here applies to arbitrary variation of the cell size
or loss of a fixed collar in the scaled chart. At unbounded
longitudinal cutoff, very small bending with $a\log n$ bounded
away from zero survives the estimates. In particular the
exponential bound alone is not a nonexistence theorem in that
regime.
