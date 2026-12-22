# 26′. The first cubic on a smooth interval

**Exact source.** [M329, NL2a §4](../../swarm/M329/NL2a.md),
[X313, 26′](../../swarm/X313/statements/ClockAndCubicP5.md#26--cubic-first-on-a-smooth-interval),
[review of the cubic case](../../swarm/X313/REVIEW.md#check-of-the-p5-boundary),
[X158, Theorem T](../../swarm/X158/theorem.md#L66) and [ad58b373](../../knowledge/graph/ad58b373.md).

> On the common connected interval assume P5 and particular degrees one and two. If a cubic is active somewhere, $k$ moves and there is a nonempty open subinterval with $Dk\ne0$ of type 2 with nonzero $(3,1)$ wave. The $(3,3)$ pair is zero throughout the original interval.

## Theorem

Use the [smooth real arclength data and selection rule of 29′](PressureP5Rigidity.md#interval-data)
on a nonempty connected open interval $J$, possibly the real line. Impose
[P5](ParticularAlgebraicity.md#arclength-data), allowing every permitted
quartic. Both phases in each of $(1,1),(2,2)$ vanish identically on $J$.
Assume that at some $s\in J$ at least one cubic pair has
$a_{3m}(s)^2+b_{3m}(s)^2>0$, $m\in\{1,3\}$.

Then $k$ is nonconstant on $J$ and $(3,3)$ vanishes throughout $J$.
There is a nonempty connected open subinterval $S\subseteq J$ with
$Dk\ne0$ everywhere on $S$, on which the same data have
[conic type 2 with its allowed lower wave](ThirdSpeedExclusion.md#conics-and-lower-waves-d1-and-d2).
In particular, for constants $A>1$, $\omega=n/2$, $U^2+V^2>0$,
$$
 a_{31}+i b_{31}=(U+iV)(k^2-A-i kDk/\omega)
 \quad\text{on } S.
$$
This pair has positive squared amplitude throughout $J$ by transport.
The subinterval need not contain the point used to detect activity.

## Witnesses

The following data on $\mathbb R$ satisfy the selection rule.

* [X158 S](../../swarm/X158/sharpness.md#existence-and-uniqueness-at-p5)
  gives moving analytic P5 data with $n>0$, $gn=1$,
  $\mathrm{pp}>0$, particular degrees one and two, and just
  the index-one cubic active among the cubic pairs. The particular
  residual is the nonconstant function $a_{31}/5$. Here
  $\omega>0$, $U=0$, $V=b_C>0$, $B_{03}=0$ and $l_0=0$.
  One may take $J=\mathbb R$ and $S=(0,\pi/(2\omega))$.
  The data are smooth across both endpoint turns.
* At P4 one may retain the same lower data and take
  $a_{jm}+i b_{jm}=e^{imnl}$ in both cubic and both quartic slots.
  All four pairs then have squared amplitude one throughout. Cubics
  first enter at P5 and quartics at P6, so both cubics can be active
  under P4. This shows why P5 is needed.
