module

public import QS.Defs.CoreAction

/-! Lane M208, companion 05. The step of the extension across the axis that remains open.

It is a statement about smooth flows near a periodic orbit, independent of the equilibrium.
`QS.CoreActionExtension.proof` is derived from it and the frozen 04: the ratio primitive
(`CoreActionRatio`), the pairing across the core from this lemma (`CoreActionPeriod`), the slice
theorem (`CoreActionSlice`), the extended generator and action (`CoreActionExtend`) and the
primitive across the core (`CoreActionPrimitive`) are proved. See `swarm/M208/result.md`.

* `exists_smooth_period` (X162/geometry §2, paragraph at L76; X162/REVIEW 2a third bullet):
  near a periodic orbit `c` of a smooth field `V`, with least period `T₀`, along which a
  `V`-invariant function has a noncritical point, if every orbit off `c` is periodic with least
  period `T y` depending continuously on `y` and orbits starting near `c` stay near it, then `T`
  extends smoothly across `c` with value `T₀` on it. Source route: the return map on a section at the noncritical point has finite order
  `|M|`; its derivative has positive determinant and fixes the nonzero covector `dF`, hence is
  the identity; by averaging the iterates the return map is the identity, so `|M| = 1` and the
  period is the smooth one-turn time. -/

public section

namespace QS.CoreAction

open scoped ContDiff

/-- **Open (H1b-dyn).** The period of the orbits near a periodic orbit of a smooth field in
`E3` extends smoothly across it, with the least period of the orbit on it, when all nearby orbits
`Θ · y` are periodic with a continuous least period `T y`, orbits starting near the periodic
orbit stay near it, and a first integral `F` is noncritical somewhere on it. Used for
`exists_core_pairing_extension` (`CoreActionPeriod`) with `V = K/A`, `F = |B|²`, `T = 2π|A(s)|`,
`Θ t y = Φ (t/A(s y)) y` and `c(t) = γ(t/F₀)`. -/
theorem exists_smooth_period :
    ∀ (N : Set E3) (V : E3 → E3) (F T : E3 → ℝ) (Θ : ℝ → E3 → E3) (c : ℝ → E3) (T₀ : ℝ),
      IsOpen N → ContDiffOn ℝ ∞ V N → ContDiffOn ℝ ∞ F N → 0 < T₀ →
      (∀ t, HasDerivAt c (V (c t)) t) → Function.Periodic c T₀ → Set.InjOn c (Set.Ico 0 T₀) →
      Set.range c ⊆ N →
      (∀ y ∈ N, fderiv ℝ F y (V y) = 0) → (∃ x ∈ Set.range c, fderiv ℝ F x ≠ 0) →
      ContinuousOn T (N \ Set.range c) →
      (∀ y ∈ N \ Set.range c, 0 < T y ∧ Θ 0 y = y ∧
        (∀ t, Θ t y ∈ N \ Set.range c ∧ HasDerivAt (fun t => Θ t y) (V (Θ t y)) t) ∧
        ∀ t, Θ t y = y ↔ ∃ k : ℤ, t = k * T y) →
      (∀ W : Set E3, IsOpen W → Set.range c ⊆ W → ∃ W' : Set E3, IsOpen W' ∧
        Set.range c ⊆ W' ∧ ∀ y ∈ W' ∩ N, y ∉ Set.range c → ∀ t, Θ t y ∈ W) →
      ∃ (N' : Set E3) (T' : E3 → ℝ), IsOpen N' ∧ Set.range c ⊆ N' ∧ N' ⊆ N ∧
        ContDiffOn ℝ ∞ T' N' ∧ (∀ y ∈ N' \ Set.range c, T' y = T y) ∧
        ∀ x ∈ Set.range c, T' x = T₀ := sorry

end QS.CoreAction
