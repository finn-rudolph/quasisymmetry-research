# 25E. Early transport at a dependent Taylor center

**Exact source.** [M329, NL2a §2](../../swarm/M329/NL2a.md), splitting
[X313, 25E](../../swarm/X313/statements/ClockAndCubicP5.md#25e--dependent-early-pair),
[review of the P5 boundary](../../swarm/X313/REVIEW.md#check-of-the-p5-boundary),
[cba99382](../../knowledge/graph/cba99382.md) and
[X164, review items 3–6](../../swarm/X164/REVIEW.md#L73).

> (1,1) and (3,3) inactive at s, `taylorAt pD s = 0`, `taylorAt Yc s = 0`

## Theorem

Use [24's real Taylor data](ActiveClockField.md#real-taylor-data-for-24-and-25)
on any open neighborhood $J$ of a real center $s$. This includes the selection rule
through degree four with $B_{03}=0$, $g>0$ and either sign of $n\ne0$.
Write $z=l-s$, $D=d/dl$ and $\widehat f$ for the formal Taylor series at $s$ in
$\mathbb C((z))$. A pair is active at $s$ when $a_{jm}(s)^2+b_{jm}(s)^2>0$.
Assume the following at this one center.

* The Riccati residual and $Q_2,C_{32},Q_3,C_{42},C_{43},Q_4$ of
  [19](PressureRows.md#reconstruction-and-equations) have zero Taylor series.
* At least one of $(1,1)$ and $(2,2)$ is active.
* $\widehat k$ is algebraic over $\mathbb C(u)$ with $u=\exp(i(s+z)/g)$.

Then $(1,1)$ and $(3,3)$ are inactive at $s$, so both their phases vanish
there. The early activity must therefore be at $(2,2)$. Also
$$
 \widehat{p_d}=\widehat Y=0,\qquad
 p_d=Dk/k-n\sigma,\quad Y=\tau-I_2+n/k^2 .
$$
The conclusions concern the original data at $s$, including when
$Dk(s)=0$. No convergence is assumed. The quartics remain free under
the selection rule. [25F](ConicCubicFrequency.md) excludes $(3,1)$
once a type 1 conic is known on an interval.

## Witness

Use [25's analytic P5 example](ClockCurveExclusion.md#witness), with
$gn=1/2$, $n>0$, $\mathrm{pp}=0$, $\mathrm{pp2}\ne0$, active quadratic
and both quartics of squared amplitude one. At any center,
$\widehat k^2=A+\sqrt{A^2-1}(u+u^{-1})/2$, so the dependence holds.
At $s=0$ the cosine coefficient of the quadratic vanishes but the sine coefficient
is nonzero.
