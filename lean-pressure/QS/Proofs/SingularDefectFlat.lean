module

public import QS.Defs.CoreAction
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
public import Mathlib.Analysis.Calculus.ContDiff.Defs

/-! Lane M215, companion 07. The two analytic lemmas behind the relative flatness estimate of
X162/geometry §2 ("Relative flatness at a singular Hessian"). Both are general analysis, with no
magnetic data: they are the remaining open steps of 07.

* `jet_flat_of_transport`: on the solid cylinder `ℝ × D`, a smooth function `g`, `2π`-periodic
  and of zero mean in the longitude `v`, with `(∂_v + V(z) · ∂_z) g = 0`, `V(0) = 0` and
  `DV(0)² = 0`, has every derivative bounded by every power of `|V(z)|` near `z = 0`. This is the
  jet induction `a_j ≤ C_j (|V| a_{j+1} + Σ_{i<j} a_i)` of X162, with the zero-mean primitive
  `T h(v) = (1/2π) ∫₀^{2π} s h(v + s) ds` (so `g = -V_k T[∂_k g]`), the nilpotent slot actions
  `L_j(0)` of `DV(0)` on `j`-jets, and the inverse of `1 + L_j(z) T` near `z = 0`.
* `iteratedFDeriv_le_of_product`: derivatives of `f` at `X(v, z)` are bounded by derivatives of
  `f ∘ X` at `(v, z)` up to the same order, uniformly in `v` and near `z = 0` (Faà di Bruno through
  local inverses of `X`, whose derivatives are bounded on the compact `[0, 2π] × closed disk`). -/

public section

namespace QS.SingularDefect

open Set
open scoped ContDiff

/-- **Jet flatness for the transport equation on a solid cylinder** (X162/geometry §2, the jet
induction). Open: the analytic core of 07. -/
theorem jet_flat_of_transport {g : ℝ × ℝ × ℝ → ℝ} {V : ℝ × ℝ → ℝ × ℝ}
    (hg : ContDiffOn ℝ ∞ g solidCover) (hV : ContDiffOn ℝ ∞ V orbitDisk)
    (hV0 : V (0, 0) = 0) (hnil : ∀ w : ℝ × ℝ, fderiv ℝ V (0, 0) (fderiv ℝ V (0, 0) w) = 0)
    (hper : ∀ v : ℝ, ∀ z ∈ orbitDisk, g (v + 2 * Real.pi, z) = g (v, z))
    (hmean : ∀ z ∈ orbitDisk, ∫ v in (0 : ℝ)..2 * Real.pi, g (v, z) = 0)
    (htr : ∀ u ∈ solidCover, fderiv ℝ g u ((1 : ℝ), V u.2) = 0) :
    ∀ m n : ℕ, ∃ r : ℝ, 0 < r ∧ ∃ C : ℝ, ∀ v : ℝ, ∀ z : ℝ × ℝ, ‖z‖ < r →
      ‖iteratedFDeriv ℝ m g (v, z)‖ ≤ C * ‖V z‖ ^ n := sorry

/-- **Derivatives through an orbit product.** Open: a Faà di Bruno bound through the local
inverses of `X`, uniform by periodicity in `v` and compactness of a closed subdisk. -/
theorem iteratedFDeriv_le_of_product {U : Set E3} {Φ : ℝ → E3 → E3} {K : E3 → E3} {x : E3}
    {X : ℝ × ℝ × ℝ → E3} (hU : IsOpen U) (hΦ : IsFreeCircleAction U Φ K)
    (hX : IsOrbitProduct U Φ x X) {f : E3 → ℝ} (hf : ContDiffOn ℝ ∞ f U) (m : ℕ) :
    ∃ r : ℝ, 0 < r ∧ ∃ C : ℝ, ∀ v : ℝ, ∀ z : ℝ × ℝ, ‖z‖ < r →
      ‖iteratedFDeriv ℝ m f (X (v, z))‖ ≤
        C * ∑ k ∈ Finset.range (m + 1), ‖iteratedFDeriv ℝ k (f ∘ X) (v, z)‖ := sorry

end QS.SingularDefect
