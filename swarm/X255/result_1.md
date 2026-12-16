# X255 · The common expansion for statement 28

## Status and remaining work

The common expansion is proved in Lean. No new admissions, GAPs or
proposed changes to frozen statements. Statement 28 as a whole remains
open. This lane supplies the common expansion to
[the five inherited comparisons](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean)
and adds no dependency on them.

* `first_column` and `second_column` still need the Z²t and Z³t forced
  equations, including the free equation where required.
* `opposite_window`, `half_window`, `full_window` still need the respective
  coefficient windows from these same data.

The next step in [X214's handoff](../X214/slow.md#logarithms-and-support)
is to prove the sharper support from the equations. In positive Z degree,
exclude negative t orders before any t truncation. For a first failure
use `c.differential` with the actual R, `c.speed_error hp` in degree zero
and the already controlled lower Z degrees. The pivot and homogeneous
minors, the full-speed zero-spin hypotheses of `Square.Flat` and the
column and window extractions remain separate. `Expansion.support`
alone does not assert nonnegative t exponents.

## Consumer

Import [IndependentClockExpansionApplication](../../lean-pressure/QS/Lib/IndependentClockExpansionApplication.lean)
alongside [Projection](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean).
In namespace `QS.ClockExclusion.Site` start from `h : ChartAt e` and use

```lean
obtain ⟨f,p,hp,M,mf,mc,a,⟨c⟩⟩ := expansion h.place
```

If the fibre and watch are already fixed, use
`obtain ⟨M,mf,mc,a,⟨c⟩⟩ := p.charts` with that same `p`. The construction
works for every prescribed watch of every slow fibre. Keep these witnesses
for all the comparisons, including the free equation and both amplitudes.

* `a.e` and `a.b` are positive with `a.e ∣ a.b`. Write e′, b for these integers.
  `c.φ` embeds the entire first valuation ring into
  `Expansion.World M = PowerSeries (Polynomial (LaurentSeries M))`.
  The variables are Z^(1/e′), log t, t^(1/b), respectively.
  The scalar map is `a.j.comp p.ι`. Use `c.scalar`, `c.tick`, `c.back`,
  `c.param` for constants, t, t⁻¹, H = Zt.
* `c.initial` identifies the constant Z coefficient of every mapped
  element with the specified reduction expanded by `a.ψ`, without logs.
  `a.regular` preserves every second specialization. The two exact order
  formulas are `c.curvature_order` and `a.clock_order`, for nonzero inputs.
  `a.derivative` identifies clock differentiation on all first residues.
* `c.y` is exactly `f.dataAt c.φ`. Use `c.equations` for both jet chains,
  Riccati and all four rows. `c.chain` applies to any element.
  `c.limits hp` gives the starting triple (1, 1−R, spin) in slots 4, 5, 12
  with R = `a.j (p.ι e.speed)`. `c.speed_error hp` gives zero initial value
  for X−U−R. Apply `Begins.read` to these assertions to read nonpositive t
  powers and all positive log derivatives in Z degree zero.
* `c.first hp` and `c.second hp` evaluate the selected amplitudes.
  `f.cubics c.φ`, `f.data_profile c.φ` and the loss lemmas
  `f.first_leading c.φ`, `f.second_leading c.φ`, `f.second_source c.φ`
  work on the same image. Rewrite the orientation with `hp.1`.
* `Expansion.entry x i n k` is the kth log derivative at zero of
  [Z^(i/e′) t^(n/b)]x. `Expansion.support x i` supplies both a lower Laurent
  bound and a finite log tail for degree i. `c.differential R x i n k`
  gives the diagonal n/b + (R−1)i/e′, the shift k ↦ k+1, and the full
  product with X−U−R. No uniform lower t bound over all i is assumed.

## Argument and departures from the source

[X162 §2](../X162/fields.md#2-existence-and-differentiation-of-places)
can guide a fresh choice of places. Here the endpoint has already been
selected. The following construction keeps it and covers both dimensions.

1. [Lattice](../../lean-pressure/QS/Lib/IndependentClockExpansionLattice.lean)
   applies the existing primitive element, uniformizer and Euler estimates
   at an arbitrary given place of a finite extension. At a parameter z of
   order one use Δ = e′z∂z. [Bound](../../lean-pressure/QS/Lib/IndependentClockExpansionBound.lean)
   proves the rising order bound for the binomial operators by commuting Δ
   through them. [Series](../../lean-pressure/QS/Lib/IndependentClockExpansionSeries.lean)
   divides the ith output by πⁱ and reduces. Adjoining one root of the
   inverse of the surviving coefficient of z normalizes z exactly.
   [Order](../../lean-pressure/QS/Lib/IndependentClockExpansionOrder.lean)
   recovers all orders after all substitutions by comparing two powers
   of equal order in the valuation ring.
2. [Residue](../../lean-pressure/QS/Lib/IndependentClockExpansionResidue.lean)
   lifts independent residues to bound the residue degree.
   [First](../../lean-pressure/QS/Lib/IndependentClockExpansionFirst.lean)
   applies this over the invariants of the prescribed residue derivation
   together with t. [Second](../../lean-pressure/QS/Lib/IndependentClockExpansionSecond.lean)
   extends the chosen clock order across the first normalizing root,
   transports the residue inclusion, expands by the same construction
   and aligns denominators. [Chart](../../lean-pressure/QS/Lib/IndependentClockExpansionChart.lean)
   combines the two maps.
3. [Generators](../../lean-pressure/QS/Lib/IndependentClockExpansionGenerators.lean)
   uses separability on the discrepancy of two derivations, after clearing
   powers of H to reach the fraction field. This reduces the chain rule
   to scalars, t, H and, only in dimension three, X. It avoids differentiating
   normalizing roots. In dimension two the uncorrected map suffices.
4. In dimension three [Tilt](../../lean-pressure/QS/Lib/IndependentClockExpansionTilt.lean)
   uses the bounded extension of X∂X for binomial Taylor substitution.
   Work directly with the displacement of X in positive H order.
   At H degree α the linear equation has operator
   δ + α(X₀−U₀) − 2X₀ with δ = t∂t + ∂log.
   [Solve](../../lean-pressure/QS/Lib/IndependentClockExpansionSolve.lean)
   uses `LogLift.lattice` with a common lower Laurent bound at that degree.
   [Riccati](../../lean-pressure/QS/Lib/IndependentClockExpansionRiccati.lean)
   verifies that the remaining terms use only lower degrees.
   [Straighten](../../lean-pressure/QS/Lib/IndependentClockExpansionStraighten.lean)
   proves the chain rule. [End](../../lean-pressure/QS/Lib/IndependentClockExpansionEnd.lean)
   multiplies H-degree α by t^α and subtracts one from the speed.

## Internal checks

Code revision `a31a518` on X255, based on swarm at `0a5ad63`.
Both targeted commands exited 0. No warnings in the new modules. The
five inherited `sorry` warnings in Projection are as listed above. All
25 checks below printed exactly `propext`, `Classical.choice`, `Quot.sound`.
The example uses `ChartAt.place` with both pairs on one chart and tests
the actual rows and source lemmas. The pressure guide reserves a combined
audit and comparator for the orchestrator.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X255 lake build QS.Lib.IndependentClockExpansionApplication QS.Proofs.IndependentClockExclusionProjection
SW_MEM_GB=5 swarm/sw lean-pressure X255 lake lean scratch/X255.lean
```

The second command used the following `lean-pressure/scratch/X255.lean`.

```lean
module

import QS.Lib.IndependentClockExpansionApplication
import QS.Proofs.IndependentClockExclusionProjection

namespace QS.ClockExclusion.Site

variable {u : Site} {e : u.EndPoint}

theorem check_expansion (h : ChartAt e) :
    ∃ (f : u.Fibre) (p : f.Watch), p.Realizes e ∧
      ∃ (M : Type) (_ : Field M) (_ : CharZero M) (a : p.Pair M)
        (c : Fibre.Watch.Chart a),
        Harmonic.System c.D (c.φ f.tick) (c.φ (Fibre.param u)) c.y ∧
        Fibre.Watch.Chart.Begins (c.y 4) 1 ∧
        Fibre.Watch.Chart.Begins (c.y 5) (1-a.j (p.ι e.speed)) ∧
        Fibre.Watch.Chart.Begins (c.y 12) (a.j (p.ι e.spin)) ∧
        (∀ A B, u.Polar e.rev 1 A B →
          c.y 19 = c.φ (Fibre.baseMap u A)*c.φ f.back) ∧
        (∀ A B, ¬u.present 1 1 → u.Polar e.rev 2 A B →
          c.y 19 = 0 ∧ c.y 21 = c.φ (Fibre.baseMap u A)*c.φ f.back^2) := by
  obtain ⟨f,p,hp,M,mf,mc,a,⟨c⟩⟩ := expansion h.place
  obtain ⟨hx,hv,ht⟩ := c.limits hp
  have _ := f.cubics c.φ
  have _ := c.equations.q
  have _ := c.equations.c
  have _ := c.equations.m
  have _ := c.equations.n
  have _ := c.differential (a.j (p.ι e.speed)) (c.y 4) a.e a.b 0
  refine ⟨f,p,hp,M,mf,mc,a,c,f.system_of_map c.φ c.D c.chain,hx,hv,ht,?_,?_⟩
  · intro A B h1
    have _ := f.first_leading c.φ (hp.1 ▸ h1 : u.Polar f.r 1 A B)
    rw [c.scalar,c.back]
    exact (c.first hp h1).1
  intro A B ha h2
  have _ := f.second_leading c.φ (hp.1 ▸ h2 : u.Polar f.r 2 A B)
  have _ := f.second_source c.φ (hp.1 ▸ h2 : u.Polar f.r 2 A B)
  rw [c.scalar,c.back]
  exact ⟨(c.second hp ha h2).1.1,(c.second hp ha h2).2.1⟩

#print axioms check_expansion
#print axioms first_series
#print axioms Fibre.transfer
#print axioms Fibre.scale_tilt
#print axioms Expansion.solve
#print axioms Expansion.riccati
#print axioms Expansion.rescale_motion
#print axioms expansion
#print axioms Fibre.Watch.pair
#print axioms Fibre.Watch.Pair.derivative
#print axioms Fibre.Watch.Pair.Straight.chain
#print axioms Fibre.Watch.Chart.equations
#print axioms Fibre.Watch.Chart.injective
#print axioms Fibre.Watch.Chart.residue
#print axioms Fibre.Watch.Chart.limits
#print axioms Fibre.Watch.Chart.back
#print axioms Fibre.Watch.Chart.first
#print axioms Fibre.Watch.Chart.second
#print axioms Fibre.Watch.Pair.clock_order
#print axioms Fibre.Watch.Chart.curvature_order
#print axioms Fibre.Watch.Chart.Begins.read
#print axioms Fibre.Watch.Chart.speed_error
#print axioms Fibre.Watch.Chart.differential
#print axioms Expansion.support
#print axioms Expansion.entry_motion

end QS.ClockExclusion.Site
```

I committed the named files directly with the approved Git commands.
`swarm/sw sync X255` updated the lane timestamp, but its redundant
`git add` reported a read-only index lock in the sandbox. Approval for
running the sync wrapper outside the sandbox was unavailable.
