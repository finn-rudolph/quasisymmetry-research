# X151 · Can spatial closure force a circular pressure axis?

Astra persistent, in the repository, 5 hours, cores 12–15, 2 GB locally
(`SW_MEM_GB=2`), cluster available. Follow [LANE](../../rules/LANE.md)
and [COMMON](../../rules/COMMON.md). M178 is preparing a separate numerical
closure checker. Your priority is original geometric and conceptual work.

## Question

For [R22 Question 1](../../OPEN_QUESTIONS.md#L25) with nonconstant pressure,
settle the **real, spatially closed** version of
[(R6_p)](../../knowledge/graph/c94dfb8a.md). Use [X28 Theorem B](../X28/theorem.md)
on the particular, toroidally independent, zero-mean $\beta$ branch.
Take $B_0=\eta=1$, $I_0=0$, arclength $s$, and constant helical transform
per unit length $\nu\ne0$. Allow all real profile constants, including
$p_\psi(0)=0$. Do not require reflection symmetry.

Let a smooth embedded closed unit-speed curve in $\mathbb R^3$ have length
$L$, curvature $k>0$, torsion $\tau$, tangent $T$ and periodic tilt $\sigma$.
Require the Riccati equation
$$
\sigma'+\nu(1+\sigma^2+k^{-4})+2(\tau-I_2)k^{-2}=0
$$
and the ten identities on the **whole period**, with one common choice
of constants, in [X28 H3–H6](../X28/higher_order_reduction.md)
and [X87 notation](../X87/exporter.md),
$$
(Q_2,\quad C_{32},Q_3,\quad C_{42},C_{43},Q_4,\quad
C_{52},C_{53},C_{54},Q_5)=0.
$$
Must $k$ be constant? A theorem for immersed
axes or analytic axes would also be useful. For intrinsic inputs require
both Frenet frame return and $\int_0^L T\,ds=0$. A shorter period of the
coefficients need not itself close in space.

## What matters

* [X85](../../knowledge/graph/121e6f10.md) forces constant torsion and tilt
  on a constant-curvature arc already at level 5. A closed helix is a circle.
  For analytic Euclidean full-profile tubes with a nondegenerate elliptic
  axis on this branch, constancy on an arc suffices by
  [X82](../../knowledge/graph/256043c4.md). Keep this implication conditional
  on coverage. Smooth propagation, degenerate cores and homogeneous
  $\beta$ modes on closed lines still matter for the full question.
* [S6 §7.2](../../rounds/R22/strategy/strategy.tex#L354) suggests integral
  identities combining several rows. On real varying-curvature orbits the
  upper constant matrices have ranks [six](../X85/level5_structure.md)
  and [seven](../X87/level6.md) along the orbit. The periodic integrating
  factor in H6 requires zero mean tilt. S6 is under review by Q5.
  Choose your own route.
* The [first test](BRIEF_NOTES.md) turns spatial closure into a moment in
  total curvature. It rules out spatial closure after any number of periods
  for [X31's unique frequency-separated level-5 point](../X31/fourth_complete_theorem.md)
  ($\nu=2\omega$, $A\simeq1.10478$). X31's three closed M23 controls
  with $P_q=T_q=0$ pass level 4 and fail level 5.
  [Both explicit moving families](../X31/result.md) fail level 6.

Aim for a proof or a verified moving closed solution of the ten rows.
The latter would defeat this finite obstruction. An actual equilibrium
would still need higher orders and existence. If the full argument stalls,
seek a condition that excludes a new class of closed candidates or a
specific example showing which proposed implication fails. Distinguish
an intrinsic periodic orbit with net displacement from a closed example.

Started 2026-12-12 22:52 workstation time. Finish by 2026-12-13 03:52.
