# X153 · Launch recommendation

**Launch.** The fixed-profile tangent test attains its best possible
rank on a real moving orbit compatible through level five. One can
test the dimension argument before solving the level-six existence
problem. This addresses the transcendental case in R22, leaving
algebraic orbits and the hypotheses outside X28's branch.

**Closest work.** [X85](../X85/level5_structure.md) and
[X87](../X87/level6.md) recover upper constants along an orbit.
[S6 Appendix E](../../rounds/R22/strategy/strategy.tex#L984) gives the
eight-state flow. [Q5 13e](../../rounds/R22/strategy/REVIEW.md#L269)
checks the dimension criterion. [X88](../X88/proof.md) bounded
fixed-profile dimensions in vacuum. In pressure,
[X151 A](../X151/algebraicity.md) treats a polynomial relation between
curvature and torsion through level five, pending review. The new
target is the dimension at every compatible fixed profile, including
the case where curvature and torsion are algebraically independent.
This keeps the problem separate from X151's periodic work and
[M179's fast poles](../M179/result.md).

**First test, exact, internally checked.** Both scripts use Q5's
[rows](../../rounds/R22/strategy/review/rows.py). They differentiate
the unrestricted equations in the eight state variables with all
constants fixed. Only the nominal orbit is specialized to
[X31's family](../X31/pressure_new_family.md). For a row gradient $u$
along the orbit of a vector field $V$, the next gradient is
$Du+u\,\partial V$. The two implicit third-jet equations supply
$\partial V$.

* [Rational and quadratic arithmetic](brief/tangent.py) · [output](brief/tangent.txt).
  For $A=\omega=2,J=0,\nu=1$, at $k=1,P=\sqrt2$, the ranks of
  $dQ_2$ followed by $d(D^j Q_3)$ for $0\le j\le5$ are $1,\ldots,7$.
  The orbit tangent lies in the kernel identically. This example passes
  level four only.
* [Arb series](brief/level5.py) · [output](brief/level5.txt).
  On [X31's unique real level-five solution in that family](../X31/fourth_complete_theorem.md),
  take $k=1,k'>0$. Over the certified parameter box the determinant
  omitting $k$ for $Q_2,Q_3,C_{42},C_{43},Q_4,DQ_3,DC_{42}$ lies in
  $[0.29830693267431830738\pm8.02\cdot10^{-21}]$. Hence the flow
  direction is again the whole kernel. Existence uses X31's proof.
  The residual interval checks alone would not establish it.

Replay from the repository root.

```sh
export SW_MEM_GB=2 PYTHONDONTWRITEBYTECODE=1
swarm/sw run X153 swarm/X153/brief/tangent.py
swarm/sw run X153 swarm/X153/brief/level5.py
```

**Likely failure point.** Both examples fail level six. The pilot
proves local dimension one at these fixed-profile points only.
An exceptional profile or a nonreduced system could defeat the
Jacobian argument. At the generic point of an invariant closure,
over its function field, the span of all gradients through order $m$
stabilizes forever if unchanged at $m+1$, by the recurrence above
and the product rule. Starting at rank $r$, rank seven is therefore
reached by $7-r$ steps if ever. This reasoning requires an invariant
closure and generic rank. A stall at a single point has no such
meaning.

**Scope.** The brief keeps S6's question and prioritizes real orbits.
The pilot used characteristic zero on the regular chart. M23's
zero-quadrupole controls lie outside that chart. No census, cluster
run or inference about arbitrary level-six profiles was needed.
