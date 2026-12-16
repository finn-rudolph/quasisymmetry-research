# X265 · Signed residual for companion 20

**Proved** `QS.ParticularAlg.Fast.Branch.Signed.signed_lift` in
[Selection](../../lean-pressure/QS/Proofs/AlgFastBranchSelection.lean)
at `a762d6365d9be5655094f35101dcbae9e04b4865`. The stronger conclusion
has **m = 0** for either sign. No new admissions, mathematical GAPs,
frozen edits or proposed changes to statements.

## Proof and normalization

In the namespace above, [NRow.source](../../lean-pressure/QS/Proofs/AlgSignedLiftSource.lean)
uses X224's `Rows.Bridge.source_germ` from X218's arclength identity.
The polynomial `NRow.full` is `Face.rowN` minus `Lift.remainder`. Its
value is exactly $360 C_{43}^{\rm part}$ in the Laurent germ field,
with the third modes deleted and the first two degrees particular.
The auxiliary profiles at 31–34 and strengths at 44–47 are retained.

The shortcut over [X153 S](../X153/boundary.md#a-regular-chart-and-a-second-row)
is to change coordinates only where a norm factor is missing.
Give $k,X$ weight one, $k^{-1}$ and parameters weight zero and jet
$i$ weight $i+1$. Write $H=1-t^2$ and let $w$ be the total weight.
All powers of $k$ and $k^{-1}$ in the input are even. Extract $c^w$
by normalizing the jets and replacing $(ck)^2$ by $YH$ and $k^{-2}$
by $\ell$.

* With a positive curvature power $k^{2K}$, use $\ell k^2=1$ once.
  The remaining multiplier is $c^{7-w}Y(YH)^{K-1}$.
* Without a positive curvature power, terms of weight at most five
  use $c^{5-w}\ell Y$.
* For weights six and seven without a positive curvature power use
  [companion 21's two half jets](../../lean-pressure/QS/Lib/ParticularPlacePair.lean)
  of $(p+jT)/2$ and $(p-jT)/2$. The [kernel check](../../lean-pressure/QS/Proofs/AlgSignedLiftBands.lean)
  verifies the guards, bounds and presence of both signs in every
  collected term. If their counts are $r,q$, one pair supplies $H$.
  Since $\ell YH=c^2$, the multiplier becomes
  $c^{7-w}(1+t)^{r-1}(1-t)^{q-1}$.

Each case keeps the inverse-curvature factor $\ell^{[k^{-1}]/2}$
where $[k^{-1}]$ denotes its input exponent. The [term identity](../../lean-pressure/QS/Proofs/AlgSignedLiftTerms.lean)
cancels $c^2$ in the germ field, using $p\ne0$. There is no inversion
of $1+t$, $1-t$ or $H$ in this lift. The original chart supplies
$k\ne0$, $G\ne0$ and the regular derivation via the two acceleration
equations. [NRow.polynomial_val](../../lean-pressure/QS/Proofs/AlgSignedLift.lean)
identifies the resulting horizon element with $360\ell Yc^5 C_{43}^{\rm part}$.
`NRow.lifted` divides by the scalar 360. The proof needs no new generated
tables or expansion of the normalized jets in the chart coordinates.

## Input for the star and secondary recurrences

Import [QS.Proofs.AlgSignedLiftSection](../../lean-pressure/QS/Proofs/AlgSignedLiftSection.lean)
directly. Its imports precede StarTests and Secondary. For a path
`p`, use `p.n_equation (by rw [g.t]; norm_num)` with a star or side
hypothesis `g`. The series `p.nSeries` is the [formula](../../lean-pressure/QS/Proofs/AlgSignedLift.lean)
at $c=\ell=0$ with the factor 360 retained. Only weight seven and
zero inverse-curvature exponent can survive. The [jets](../../lean-pressure/QS/Proofs/AlgSignedLiftJets.lean)
start at $R_0=Q_0=1$, and with $L=a-bt$ they satisfy
$$
 R_{i+1}=(\delta+a-b+iL)R_i,\qquad Q_{i+1}=(\delta+a+b+iL)Q_i.
$$
The normalized half jets are $(1+t)R_i/2$ and $(1-t)Q_i/2$.
`Path.nSeries_eq` gives the image of the polynomial. `Path.n_equation`
recovers $(\delta+7a-5bt)\mathcal N=0$ from the arbitrary clearing
exponent in `Path.test`. Only this recovery uses $1+\chi(t)\ne0$.
Here $\delta$ multiplies coefficient $n$ by $n$. At the star,
`Path.n_before_star` proves vanishing below index ten. Index ten
is the resonance at source order five and is left free.

## Verification

Cached targeted checks passed on the revision above. The build finished
with 7,901 Lake jobs including cache hits. [Axiom checks](axioms.txt)
include the scratch input and output.

```sh
SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X265 lake build QS.Proofs.AlgFastBranchSelection QS.Proofs.AlgSignedLiftSection QS.Proofs.AlgFastBranchFinish
SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X265 lake lean scratch/X265_Axioms.lean
```

`NRow.bands` uses only `propext`. The remaining new roots,
`signed_lift` and its consumer `path` use only `propext`,
`Classical.choice` and `Quot.sound`. The downstream `select` and
`construct` still report `sorryAx`. On this branch the inherited
obligations are `Path.mixed_products`, `Path.axis_products`,
`TiltCurve.quadratic`, `Path.middle_series`, `Path.right_coefficients`
and the eleven [principal tests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
The combined audit remains with ORCH.
