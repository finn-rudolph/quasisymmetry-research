# 28. Four rows exclude early transport with an independent clock

**Exact source.** [Companion 28](../../rounds/R24/formalization/companions.md#the-definite-disk),
[f7336e11](../../knowledge/graph/f7336e11.md),
[dd58d814](../../knowledge/graph/dd58d814.md),
[X161 theorem, lines 9–35](../../swarm/X161/theorem.md#L9),
[rows, lines 1–52](../../swarm/X161/rows.md#L1),
[slopes](../../swarm/X161/slopes.md), [growing](../../swarm/X161/growing.md),
[slow](../../swarm/X161/slow.md), [matrix, lines 1–142](../../swarm/X161/matrix.md#L1)
and [review](../../swarm/X161/REVIEW.md#verdicts).
The extension to both dimensions and both pairs uses X165's
[fast spin](../../swarm/X165/high_spin.md),
[common projection](../../swarm/X165/projection.md),
[opposite amplitude](../../swarm/X165/endpoint.md),
[second pair](../../swarm/X165/second.md)
and [review, §§2–3](../../swarm/X165/REVIEW_1.md#2-curvature-infinity).

> With independent k and ξ the four rows $Q_2,C_{32},Q_3,C_{43}$ exclude **both** early pairs.

## Theorem

Take the [real data and clocks of 27](IndependentClockDimension.md#data-for-27-and-28).
At any one real Taylor center $s$ suppose Riccati holds and
$$
                       Q_2=C_{32}=Q_3=C_{43}=0 .
$$
If either early pair is active there, the curvature series $k$ is
algebraic over $\mathbb C(\xi)$ and over $\mathbb C(u)$.
Equivalently, if $k$ is algebraically independent of either clock,
both early pairs vanish at $s$. The oscillator laws then give zero
Taylor series for all four of their phases.

Use the full [reconstruction of 19](PressureRows.md#reconstruction-and-equations).
A first pair changes $Q_2$ and the solved displacement used later.
A second pair adds $-b_{22}/2$ to $C_{32}$ and
$2p_d a_{22}+3n b_{22}$ to $Q_3$ at fixed earlier input. Retain both
cubic indices when allowed. Together they add $(3a_{33}-a_{31})/5$
to $C_{43}$ computed with all earlier changes. Quartics are free
subject to the same selection rule. They first enter one step later.

The equations include all arclength derivatives at $s$. Neither
$C_{42}$ nor $Q_4$ is required. There is no hypothesis about field
dimension, poles of tilt, spatial closure, phase return or the sign
or nonvanishing of any pressure coefficient.

## Witnesses

Both examples have analytic data on $\mathbb R$ with $n>0$,
nonconstant curvature and Riccati plus the four row identities
throughout. At zero the curvature is algebraic over both clocks.

* At $gn=1$ there are data with $\mathrm{pp}>0$, pairs $(1,1)$
  and $(3,1)$ active everywhere and $(2,2),(3,3)$ absent. Each of
  $C_{42},Q_4$ is nonzero somewhere. Use the
  [X165 specialization](../../swarm/X165/examples.md#how-far-the-four-rows-go)
  at $A^2=5308912/2419885$ with its index-one cubic.
* At $gn=1/2$ there are data with $\mathrm{pp}=0$,
  $\mathrm{pp2}\ne0$, $G_c=0$ throughout, the quadratic pair active
  everywhere and both quartic pairs of squared amplitude one.
  Use the [active quadratic of 29′](PressureP5Rigidity.md#active-quadratic) from
  [X164](../../swarm/X164/controls.md#the-two-tests-on-one-conic).
  Here the denominator excludes the first and both cubic pairs.

The independent example in [27](IndependentClockDimension.md#witnesses)
tests Riccati and simultaneous transport before imposing the four rows.
