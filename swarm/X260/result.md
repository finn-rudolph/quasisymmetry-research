# X260 · Coefficient bounds in the slow branch of 28

## Status

**Proved in Lean, internally checked.** The common support bounds requested in the [brief](BRIEF.md)
hold on the actual chart of both specified places, in both dimensions.
There are no new admissions, GAPs or proposed changes of frozen statements.
No generator or large certificate was needed.

**Statement 28 remains open.** Its five inherited admissions in
[Projection](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean)
are outside this lane. None is used to prove the bounds. Their remaining
inputs are described below. The ordinary branch, witnesses, frozen files
and existing data are unchanged.

## Entry point

Import [IndependentClockSupportApplication](../../lean-pressure/QS/Lib/IndependentClockSupportApplication.lean).
In namespace `QS.ClockExclusion.Site` with `open Support`, use

```lean
obtain ⟨f,p,hp,M,mf,mc,a,c,g⟩ := Support.charts h.place h.speeds h.rank
```

Here `h : ChartAt ep`. If X255's chart is already fixed, use
`have g : Support.Given c ep := ⟨hp,h.speeds,h.rank⟩`.
All theorems work with the same chart. Use the same witnesses for both
polarizations and the free equation. Only `place`, `speeds` and `rank` from `ChartAt` are needed.
The scalar inclusion is
`incl a = a.j.comp p.ι`, and `Support.scalar` maps M to the series ring.
In this namespace qualify the latter to distinguish `Site.scalar`.

For natural i, k and integer n write α = i/a.e and s = n/a.b.
`Expansion.entry x i n k` is the kth derivative in log t at zero for
Z^α t^s. We use H = Zt, S = s + (R−1)α, R = ep.speed and T = ep.spin.
No logarithmic coefficient was thrown away.

| Result | What it supplies |
| --- | --- |
| `g.negative`, `g.zero` | All three slots 4, 5, 12 vanish at n < 0 and also at n = 0 for i > 0. |
| `g.jets` | Slots 4 through 18 minus their scalar `anchor` are supported on `allowed`, i.e. s ≥ 3/5 except at half speed, where s ≥ 1/2 and equality requires i = 0. The anchors are 1, 1−R, zero for higher speed derivatives and (−R)^j T for spin jet j. |
| `g.below`, `g.zero_speed` | Stronger test at 0 < s < 1. A nonzero term requires either R = 1, T ≠ 0, s = 3/5 or R = 1/2, T = 0, S = 1/2. When T = 0 the speed slot U vanishes throughout this interval. |
| `g.column hi`, `g.no_cross` | For i > 0 and n = a.b, no two jet deviations contribute to a product. Use `Near.read_mul`, `Leading.read`, `Leading.spin_read` for the rate and log shift with the same probe. |
| `g.tilt_before`, `g.tilt_one` | X−1 vanishes below s = 1. At s = 1, X has only i = a.e, k = 0, with value 2T/(u.N(2−R)). The formula includes i = 0 even at half speed. |
| `g.chi`, `g.mRem` | The two profile equations in M. Only the former is needed for the rank test. |
| `g.row_one` | In any of Q,C,M,N, read the free face with X unfixed, both borderline slices, and the direct source. The direct source is log-independent. `rawValue c` is the scalar initial value of each actual slot after paying its own clock pole. |
| `direct_free`, `direct_first`, `direct_second`, `direct_cubic`, `direct_other` | The only direct sources at s = 1 are at α = 1, 2, 3, 4 respectively, the last including both cubic slots. |
| `no_border`, `g.first_border`, `g.second_border` | No borderline terms in Q,C. In M,N these terms are single log-independent contributions at α = 2, 3 with explicit factors including the tilt correction. Supply actual amplitudes from `f.first_pair`, `f.second_pair` or use `first_modes c`, `second_modes c` for support alone. |

## Proof and departures

The [entry module](../../lean-pressure/QS/Lib/IndependentClockSupportApplication.lean)
lists the proof modules in order. The induction follows
[X214](../X214/slow.md#logarithms-and-support) with the following details.

1. `Fits.product` sums over the actual Hahn supports inside each polynomial
   and Z coefficient. The predicate `before` allows arbitrary t orders above
   the current Z degree. `Given.negative` chooses a new lower bound at each
   degree using only X, U, T. The equations give every other jet.
2. `strip` accounts for the poles before reducing any row. `Regular.rows`
   uses the X−1 factors in the two borderline pieces of M. Direct checks in
   [Core](../../lean-pressure/QS/Lib/IndependentClockSupportCore.lean) against
   the frozen input polynomials at H = 0 and X = 1 retain free jets.
   In particular the cubic profile in M is an additive constant in the
   linearized problem.
3. `Leading.kernel` uses the actual variations of U,T. Spin jet two
   needs two higher log derivatives, so `descend` keeps both. The integer
   QC and QM minors are [factored here](../../lean-pressure/QS/Lib/IndependentClockSupportMinors.lean)
   and use X161's exclusions through `LowRank`. The extended test below
   one uses the same resultant for the remaining rational rates. No
   division by spin is needed at zero spin.
4. At full speed and zero spin, filter the t-constant terms by Z degree.
   The motion error raises that degree. Treat T², TV, TA, V² as independent
   first-order slots in Q and M, where V,A are the first two spin jets.
   This reuses the same linearization at twice the first possible spin
   degree. [Still.flat](../../lean-pressure/QS/Lib/IndependentClockSupportFlat.lean)
   supplies all hypotheses of `Square.Flat.vanish`, with no finite cutoff.
5. The positive-order induction removes tilt at all Z degrees before
   using the other rows at each successive clock index. At half speed,
   s = 1/2 forces α = 0. Two deviations can therefore meet at s = 1 only
   at Z degree zero. The tilt calculation at that degree uses its own
   stronger support and never invokes the positive-degree product test.

## Remaining comparisons

* `first_column` and `second_column` can specialize `g.row_one` at
  i = 2a.e and 3a.e, and at i = a.e for the free equation. Evaluate
  the filtered direct sources and free-face variations, include the two
  explicit borderline terms where applicable, normalize the integer
  rows and pass them to `Corner.Col.Logs`. For N retain the actual
  cubic profiles. The transported cubics start later in Z.
* `opposite_window` has the subunit support at R = 1, T² = −1,
  including the only possible exponent 3/5. The semigroup argument
  from order one to two, the two resonant comparisons and the opposite
  amplitude source are still needed.
* `half_window` has the zero constants, the restriction s = 1/2 + α/2
  for subunit spin, zero subunit speed and zero tilt correction at order
  one. The 3s−α induction through the doubled coefficient and extraction
  of both oscillator terms remain.
* `full_window` has no positive orders below one and the same zero
  tilt correction. It still needs the inhomogeneous order-one equations,
  exclusion of nonintegral orders between one and two, and log² comparison.


## Targeted checks

Lean revision `966dcec` on X260. Both commands passed. The build replays
the five inherited warnings in Projection listed above. The example
uses a `ChartAt` hypothesis, obtains the chart, extracts the actual Q
equation at Z²t and checks both oscillator lemmas. All 34 axiom queries
returned only permitted axioms. `Core.kernel_of_rows` uses `propext` and
`Quot.sound`. The others also use `Classical.choice`. No `sorryAx` appeared.
The pressure guide reserves the combined audit and comparator for ORCH.

```sh
SW_MEM_GB=4 swarm/sw lean-pressure X260 lake build QS.Lib.IndependentClockSupportApplication QS.Proofs.IndependentClockExclusionProjection QS.Tests.IndependentClockInterfaces
SW_MEM_GB=4 swarm/sw lean-pressure X260 lake lean scratch/X260.lean
```

I committed the named files directly. The `swarm/sw sync X260` wrapper
reported a read-only Git index lock on its internal add. Its escalation
request failed without a reason. The direct Git commands succeeded.

## Checked example

Save this block as `lean-pressure/scratch/X260.lean` for the second command.

```lean
module
import QS.Lib.IndependentClockSupportApplication
import QS.Proofs.IndependentClockExclusionProjection
namespace QS.ClockExclusion.Site
open Support
variable {u : Site} {ep : u.EndPoint}
open Cert RowLift

theorem check_support (h : ChartAt ep) :
    ∃ (f : u.Fibre) (p : f.Watch), p.Realizes ep ∧
      ∃ (M : Type) (_ : Field M) (_ : CharZero M) (a : p.Pair M)
        (c : Fibre.Watch.Chart a),
        (∀ i n, n < 0 → Quiet c i n) ∧ (∀ i, 0 < i → Quiet c i 0) ∧
        (∀ j, 4 ≤ j → j < 19 →
          Fits (allowed ep.speed a.b) (c.y j-Support.scalar (anchor a ep j))) ∧
        (∀ i k, Expansion.entry (c.y 4) i a.b k =
          if i = a.e ∧ k = 0 then tiltResponse a ep else 0) ∧
        (∀ k, Expansion.entry (eval (Harmonic.inputs c.y) (Fibre.face 2 jet_Q2_0))
          (2*a.e) a.b k +
          (if k = 0 then eval (rawValue c) (Harmonic.part Harmonic.first 2 2 jet_Q2_0)
            else 0) = 0) := by
  obtain ⟨f,p,hp,M,mf,mc,a,c,g⟩ := Support.charts h.place h.speeds h.rank
  have _ := g.mRem
  have _ := g.below (n := 1)
  have _ := g.zero_speed (n := 1)
  have _ := g.column (i := 3*a.e) (by have := a.ep;omega)
  have _ := g.row_one le_rfl Harmonic.n_support (3*a.e) 0
  have _ := direct_second Harmonic.n_support a.ep
  obtain ⟨A,B,hA,hB⟩ := second_modes c
  have _ := (g.second_border hA hB).2.read (3*a.e) 0
  obtain ⟨L,R,hL,hR⟩ := first_modes c
  have _ := (g.first_border hL hR).1.read (2*a.e) 0
  refine ⟨f,p,hp,M,mf,mc,a,c,g.negative,g.zero,g.jets,g.tilt_one,?_⟩
  intro k
  have he := g.row_one (by decide : (1:ℤ) ≤ 2) Harmonic.q_support (2*a.e) k
  have hq := c.equations.q
  rw [← c.tick] at hq
  obtain ⟨h₁,h₂⟩ := no_border Harmonic.q_support
  dsimp only at he
  rw [direct_first Harmonic.q_support a.ep,h₁,h₂,Fibre.Watch.Chart.t,hq,read_zero] at he
  have hz : Harmonic.row (c.φ f.tick*PowerSeries.X^a.e) (Harmonic.inputs c.y) 2 [] = 0 := rfl
  rw [hz,read_zero,add_zero,add_zero] at he
  exact he.symm
#print axioms check_support
#print axioms Support.charts
#print axioms Given.negative
#print axioms Given.constant
#print axioms Given.zero
#print axioms Given.gap
#print axioms Given.below
#print axioms Given.zero_speed
#print axioms Given.jets
#print axioms Given.column
#print axioms Given.no_cross
#print axioms Given.tilt_before
#print axioms Given.tilt_one
#print axioms Given.tilt_motion
#print axioms Given.chi
#print axioms Given.mRem
#print axioms Given.subunit
#print axioms Given.row_one
#print axioms Given.first_border
#print axioms Given.second_border
#print axioms Given.raw
#print axioms Regular.raw
#print axioms Leading.kernel
#print axioms Leading.spin_read
#print axioms Core.Kernel.below
#print axioms Core.kernel_of_rows
#print axioms Still.flat
#print axioms Still.twice
#print axioms direct_free
#print axioms direct_first
#print axioms direct_second
#print axioms direct_cubic
#print axioms direct_other
#print axioms no_border
end QS.ClockExclusion.Site
```
