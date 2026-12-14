module

public import QS.Defs.SingularOrbit

/-! Lane M215, companion 07. The relative flatness estimate of X162/geometry §2 ("Relative flatness
at a singular Hessian") for one function.

In an orbit product `X` with Hamiltonian projection `B/F = q ∂_v + Z`, `q ≠ 0` on the disk and
`D(Z/q)(0)` of square zero, a smooth function `f` on `U` with `df(B) = 0` and zero action mean
pulls back to `f̃ = f ∘ X` with `(∂_v + V · ∂_z) f̃ = 0`, `V = Z/q`, `V(0) = 0`, `DV(0)` nilpotent,
and `∫₀^{2π} f̃(v, z) dv = 0`. The jet induction of X162 then bounds every jet of `f̃` by every power
of `|V|`, and `|V| ≤ C |dΨ|` by the Hamiltonian equation `ι_Z ω = -dP`. -/

public section

namespace QS.SingularDefect

open Set
open scoped ContDiff

/-- **Relative flatness of a transported mean-zero function** (X162/geometry §2, "Relative
flatness at a singular Hessian", the jet induction `a_j ≤ C_j (|V| a_{j+1} + Σ_{i<j} a_i)`).
Open: the analytic core of 07. -/
theorem relative_bound_of_product {U : Set E3} {B : E3 → E3} {Φ : ℝ → E3 → E3} {K : E3 → E3}
    {Ψ : E3 → ℝ} {x : E3} {X : ℝ × ℝ × ℝ → E3} {q j : ℝ × ℝ → ℝ} {Z : ℝ × ℝ → ℝ × ℝ}
    (hU : IsOpen U) (hB : ContDiffOn ℝ ∞ B U) (hB0 : ∀ y ∈ U, B y ≠ 0)
    (hΦ : IsFreeCircleAction U Φ K) (hΨ : IsActionPrimitive U B K Ψ)
    (hX : IsOrbitProduct U Φ x X) (hP : HasHamiltonianProjection B K Ψ X q j Z)
    (hq : ∀ z ∈ orbitDisk, q z ≠ 0)
    (hnil : ∀ v : ℝ × ℝ, fderiv ℝ (fun z => (q z)⁻¹ • Z z) (0, 0)
      (fderiv ℝ (fun z => (q z)⁻¹ • Z z) (0, 0) v) = 0)
    {f : E3 → ℝ} (hf : ContDiffOn ℝ ∞ f U) (htr : ∀ y ∈ U, fderiv ℝ f y (B y) = 0)
    (hmean : ∀ y ∈ U, actionMean Φ f y = 0) :
    ∀ m n : ℕ, ∃ W : Set E3, IsOpen W ∧ Set.range (fun v => Φ v x) ⊆ W ∧ W ⊆ U ∧
      ∃ C : ℝ, 0 < C ∧ ∀ y ∈ W, ‖iteratedFDeriv ℝ m f y‖ ≤ C * ‖fderiv ℝ Ψ y‖ ^ n := sorry

end QS.SingularDefect
