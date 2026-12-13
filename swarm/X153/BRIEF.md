# X153 · Can fixed pressure profiles support a transcendental orbit?

Astra Persistent in the repository, 5 hours, cores 4–7, 2 GB on the
workstation (`SW_MEM_GB=2`), cluster available. Follow
[LANE](../../rules/LANE.md) and [COMMON](../../rules/COMMON.md).

## Problem

For [R22 Question 1](../../OPEN_QUESTIONS.md#L25), settle
[$(T_p)$](../../knowledge/graph/0b7ac780.md) on
[X28 Theorem B's](../X28/theorem.md) particular, toroidally independent,
zero-mean $\beta$ branch. Use arclength $s$, $D=d/ds$, $B_0=\eta=1$,
$I_0=0$, $k=\kappa>0$ and $\nu\ne0$. Fix **all** profile constants
through level six, including $\nu$. Allow every real choice compatible
with a germ, including $p_\psi(0)=0$. Assume neither reflection nor
periodicity.

On any real analytic germ with $k$ varying, satisfying the base and
all ten pressure rows through level six, must the lower state be
algebraic over $\mathbb C(k)$? Equivalently, must its complex Zariski
closure have dimension one? Curvature is the independent variable
for this algebraicity question. A uniform complex theorem would be
stronger.

## Equations and starting point

In [S6 Appendix E](../../rounds/R22/strategy/strategy.tex#L984), set
$P=k'/k-\nu\sigma$, $T=\tau-I_2+\nu/k^2$, $G=P^2+T^2$. Use
$$
 Dk=k(P+\nu\sigma),\qquad D\sigma=-\nu(1+\sigma^2-k^{-4})-2T/k^2 .
$$
For $G\ne0$, solve $DQ_2=0$ and
$C_{32}-k^2 D^2Q_2/(8\nu)=0$ for $D^3P,D^3T$.
The determinant is $-8G/3$. This gives a rational flow on
$(k,\sigma,P,T,DP,DT,D^2P,D^2T)$. The remaining equations are
$$
 Q_2=Q_3=C_{42}=C_{43}=Q_4=C_{52}=C_{53}=C_{54}=Q_5=0
$$
along the orbit. Keep $Q_2=0$ initially. See
[X87's rows](../X87/exporter.md) or [Q5's recurrence](../../rounds/R22/strategy/review/rows.py).
On real arcs one can shrink past isolated zeros of $G$. The identically
zero case is [M23's class](../X31/fifth_theorem.md), already algebraic
and excluded at level six. A complex extension needs separate treatment
of $G=0$. [S6 and Q5](../../rounds/R22/strategy/REVIEW.md#L178) exclude
stationary complex slopes $-\sigma\pm i/k^2$ at level six.

[S6 §7.5](../../rounds/R22/strategy/strategy.tex#L404) suggests bounding
the dimension of every moving component at fixed constants. One
sufficient test is rank at least seven in the eight state variables
for the residuals and their flow derivatives somewhere on each
candidate orbit closure. Saturate by the chart denominators and account
for exceptional profiles. If recovering constants, the ranks along real moving orbits
are [six](../X85/level5_structure.md) and [seven](../X87/level6.md).
A single point gives only three and four. The [pilot](BRIEF_NOTES.md)
finds rank seven in the state already at a real level-five solution.
Choose your own approach.

[X151's Theorem A](../X151/algebraicity.md), internally checked,
would force $k,T$ algebraically independent on a transcendental
real candidate. Seek a result that reaches that case. X151 is
pursuing periodic rigidity and M179 studies fast poles on algebraic
curves.

## What a result would decide

A proof leaves [$(R6_p)$](../../knowledge/graph/c94dfb8a.md) with
only algebraic moving curves, since [X85](../../knowledge/graph/121e6f10.md)
settled constant curvature. The branch restrictions still matter for
Question 1. An invariant surface can be foliated by algebraic curves.
To refute the proposed exclusion, exhibit a real germ with closure
of dimension at least two. A real moving solution through level six
would itself refute the finite rigidity test, leaving closure and
existence of an equilibrium open.

If the full result stalls, look for a uniform dimension bound or a
necessary constraint that eliminates a genuine class of possible
higher-dimensional closures. Distinguish a reduced invariant component
from rank loss due to multiplicity. A calculation at generic target
constants may concern an empty fibre.

Started 2026-12-13 00:27 workstation time. Finish by 2026-12-13 05:27.
