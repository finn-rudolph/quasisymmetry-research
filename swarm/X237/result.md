# X237 · Compact velocities at the isotropic boundary

**Proved** [`QS.IndependentClock.Horizon.h1_velocities`](../../lean-pressure/QS/Lib/IndependentClockDimensionFiniteRing.lean#L101)
in commit `d59317a6c8dafc666a956caf2e255fb090043129`. The original signature is unchanged.
Both this lemma and its caller `h1_chart` use only `propext`, `Classical.choice` and `Quot.sound`.
No GAP found or frozen change proposed. I touched neither the witnesses nor any generator.

## Compact polar equations

Use [X153's tilt chart](../X153/horizon.md#chart-and-boundary) with the forced terms from
[X165 §1](../X165/norm.md#i-and-the-phase-zero). Write $k=x_0$, $Z=x_{43}$,
$G=u^2+v^2$, $c=1/x_4$, $y=24k^2Z$ and $w=k^2cy$.
The source's auxiliary variable is $(\Pi/n)w$. No profile is inverted.
Our normal ideal in the given subring is $N=(w,A,B,S,G,y,c)$.

The [scaling check](../../lean-pressure/QS/Lib/HorizonVelocityScale.lean)
uses X213's guard reduction `Shell.lower` once on the radial row and twice on the angular row.
For a term in one of these reduced rows, let $e=d-\mathrm{wt}$ with $d=2$ or $3$,
and let $p,r,j$ be its exponents of $k,k^{-1},Z$. X213 proves $e\ge0$.
I check with `decide +kernel` on the same rows that $p\le 2j+r+2\lfloor e/2\rfloor$.
Thus with $m=\lfloor e/2\rfloor$,
$$
 c^e k^p (k^{-1})^r Z^j =
 (y/24)^j (yG)^m c^{e-2m} (k^{-1})^{2j+r+2m-p}.
$$
Here $k^2c^2=yG$. The formula absorbs all apparent negative powers of inverse curvature.
Every term outside the principal part has $e>0$ or $j>0$, so it lies in $N$.
The [pivot comparisons](../../lean-pressure/QS/Lib/HorizonVelocityPivots.lean)
reuse X213's checked leading expressions. They prove that $2c^2x_{44}$ and $2c^3x_{45}$
differ from the two principal polynomials at unit tilt by elements of $N$.
Only the entire difference needs to lie in $N$, so this avoids expanding the remaining coefficients.

## Velocities and tangency

The [flow identities](../../lean-pressure/QS/Lib/HorizonVelocityFlow.lean)
give $Dc+1\in N$ and multiplicative laws for $c,y,w$ under $\delta=cD$.
In particular $\delta w=(4u-4-2a+Dc)w$.
The [coordinate tests](../../lean-pressure/QS/Lib/HorizonVelocityCoordinates.lean)
check all fifteen entries, including the four transported coordinates and both inverses involving $u$.
The elements of the subring whose first $\delta$ derivative again belongs to it form a subring.
The formula $\delta u=(Dc+a)u-bv$ belongs to this latter subring, giving the second derivative
without assuming that the original ring is stable.

The [normal identities](../../lean-pressure/QS/Lib/HorizonVelocityNormal.lean)
give $\delta G=2(Dc+a)G$ and express $2u$ times each of $\delta A,\delta B,\delta S$
as polynomial combinations of $A,B,S,G$, $Dc+1$ and the two pivot errors.
The [ideal arithmetic](../../lean-pressure/QS/Lib/HorizonVelocityChart.lean) keeps witnesses
in the original subring throughout. Both signs are covered without choosing a square root.
Cancellation needs $u\ne0$ and $u^{-1}$ in the ring. The additional hypothesis
$1+4u\ne0$ is unnecessary for this lemma. Its inverse is still a listed coordinate.

## Internal checks

The incremental package check passed on 15 December 2026 at 11:22 EST, exit 0.
I ran the following on the X237 worktree after the Lean commit and the notes update.

```sh
PYTHONUNBUFFERED=1 SW_MEM_GB=5 SW_TIMEOUT=3600 swarm/sw lean-pressure X237 check.sh
```

All 136 frozen hashes matched. There were zero forbidden hits, 13,120 successful build jobs
and 80,757 declarations in the axiom audit. None of the 145 declarations in the six new modules
uses `sorryAx`. The checker permits unfinished proofs elsewhere in the package.

The frozen `QS.IndependentClockDimension.proof` still depends on exactly two named lemmas
outside this assignment, [`Horizon.h1_section`](../../lean-pressure/QS/Lib/IndependentClockDimensionLocus.lean#L42)
for the fixed-section ideal memberships and [`Shell.ten_jets`](../../lean-pressure/QS/Lib/IndependentClockDimensionCurves.lean#L23)
for the moving projective directions. Neither enters the velocity proof.
The separate witness is unchanged.

The sandbox mounted the worktree index read-only. I committed named files directly with Git
on the assigned X237 branch and ran `swarm/sw sync X237` with a scratch copy of the updated index.
