module

public import QS.Proofs.ZeroMomentCore

/-! The physical derivation of X156/moments at a zero primitive Hessian (lane M216, companion 09):
the steps still open, as named lemmas with exact statements.

All take the full hypotheses of 09 (`Setting`); those about one parametrization also take a
one-turn magnetic parametrization `η` of the core (`IsAxisParam`) and the core value `lam` of
`λ = (curl B)·B/|B|²` (constant on `Γ`, proved in `Setting.exists_current`). Notation along `η`:
`k` the curvature, `w = k²`, `x = k'/k`, `y = τ - lam/2` (`wf`, `xf`, `yf`), `T = B/|B|`,
`V = T × D_T T` (`= kL` on `Γ`), `W = N/k` (`normalField` spatially), `ν = 1/w`.

* `trace_core`: X156 (3) on `Γ`, `4E' = Vλ` along `η` for `E = x² + y² + w/4`.
* `binormal_transport`, `normal_transport`, `first_transport`: `T(Vλ)`, `T(Wλ)`, `T(V(Vλ))`
  vanish on `Γ` (X156 lines 111–119).
* `second_transport`: `T(W(Vλ)) = m' V(Vλ)` along `η` for `m' = 2y/w`, i.e. `T(Z(Vλ)) = 0`.
* `frame_core`: the transverse derivative of `B` on `Γ` in the Frenet frame (X156 lines 55–69).
* `exists_quartic`: the fourth Taylor term of `Ψ` in `u = k a₁`, `v = b₁/k + m u` has constant
  coefficients (X156 lines 174–178).
* `first_moment`, `second_moment`: the two equations X156 (8), from (4), (6), (7). -/

public section

namespace QS.ZeroMoment

open scoped ContDiff

variable {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {A₀ Ψ₀ σ : ℝ}

/-- X156 (3) restricted to the core: `4E' = Vλ`, since `Δξ` vanishes there. Open. -/
theorem trace_core (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) {η : ℝ → E3} {P : ℝ}
    (hη : IsAxisParam Γ B η P) {lam : ℝ} (hlam : ∀ x ∈ Γ, parallelCurrentCoeff B x = lam)
    (l : ℝ) :
    4 * deriv (fun l => Moments.r (xf η) (yf η lam) l + wf η l / 4) l =
      Moments.Vlambda B (η l) := sorry

/-- `T(Vλ) = [T, V]λ + V(Tλ) = 0` on the core, as `[T, V] = O₂` and `Tλ = O₃`. Open. -/
theorem binormal_transport (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) :
    ∀ x ∈ Γ, fderiv ℝ (Moments.Vlambda B) x (B x) = 0 := sorry

/-- `T(Wλ) = -Tλ + 2νy Vλ + W(Tλ) = 0` on the core, by `[W, T] = T - 2νyV + O₂`. Open. -/
theorem normal_transport (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) :
    ∀ x ∈ Γ, fderiv ℝ (fun z => fderiv ℝ (parallelCurrentCoeff B) z (normalField B z)) x
      (B x) = 0 := sorry

/-- `T(V(Vλ)) = 0` on the core: `[T, V] = O₂` and `T(Vλ) = O₂`. Open. -/
theorem first_transport (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) :
    ∀ x ∈ Γ, fderiv ℝ (fun z => fderiv ℝ (Moments.Vlambda B) z (Moments.V B z)) x (B x) = 0 :=
  sorry

/-- `T(W(Vλ)) = m' V(Vλ)` on the core for `m' = 2νy`, i.e. `T(Z(Vλ)) = 0` for `Z = W - mV`:
`[T, Z] = -T` and `T(Vλ) = O₂` there. Open. -/
theorem second_transport (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) {η : ℝ → E3} {P : ℝ}
    (hη : IsAxisParam Γ B η P) {lam : ℝ} (hlam : ∀ x ∈ Γ, parallelCurrentCoeff B x = lam)
    (l : ℝ) :
    fderiv ℝ (fun z => fderiv ℝ (Moments.Vlambda B) z (normalField B z)) (η l) (B (η l)) =
      2 * yf η lam l / wf η l * fderiv ℝ (Moments.Vlambda B) (η l) (Moments.V B (η l)) := sorry

/-- The transverse derivative of `B` on the core in the Frenet frame `(N, L)` of `η`, X156
lines 55–69: the matrix of `DT` on normal vectors is `[[-x, -τ], [λ₀ - τ, x]]` (columns `N, L`)
and `DB = DT` there up to multiples of `T`. Open. -/
theorem frame_core (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) {η : ℝ → E3} {P : ℝ}
    (hη : IsAxisParam Γ B η P) {lam : ℝ} (hlam : ∀ x ∈ Γ, parallelCurrentCoeff B x = lam)
    (l : ℝ) :
    inner ℝ (fderiv ℝ B (η l) (Frenet.normal η l)) (Frenet.normal η l) = -xf η l ∧
    inner ℝ (fderiv ℝ B (η l) (Frenet.normal η l)) (Frenet.binormal η l) =
      lam - Frenet.torsion η l ∧
    inner ℝ (fderiv ℝ B (η l) (Frenet.binormal η l)) (Frenet.normal η l) =
      -Frenet.torsion η l ∧
    inner ℝ (fderiv ℝ B (η l) (Frenet.binormal η l)) (Frenet.binormal η l) = xf η l := sorry

/-- `BΨ = 0` and the vanishing of the jets below four transport the quartic with the conserved
`u = k a₁`, `v = b₁/k + m u`. Open. -/
theorem exists_quartic (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) {η : ℝ → E3} {P : ℝ}
    (hη : IsAxisParam Γ B η P) {lam : ℝ} (hlam : ∀ x ∈ Γ, parallelCurrentCoeff B x = lam)
    {m : ℝ → ℝ} (hm : ∀ l, HasDerivAt m (2 * yf η lam l / wf η l) l) :
    ∃ a₄ b₄ c₄ d₄ e₄ : ℝ, Moments.HasQuartic Ψ η m a₄ b₄ c₄ d₄ e₄ := sorry

/-- X156 (8), first row: `4(VE)' = V²λ + VΔξ`, `VE = -2S'` and (7). Open. -/
theorem first_moment (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) {η : ℝ → E3} {P : ℝ}
    (hη : IsAxisParam Γ B η P) {lam : ℝ} (hlam : ∀ x ∈ Γ, parallelCurrentCoeff B x = lam)
    {E : ℝ} (hE : ∀ l, Moments.r (xf η) (yf η lam) l = E - wf η l / 4)
    {m : ℝ → ℝ} (hm : ∀ l, HasDerivAt m (2 * yf η lam l / wf η l) l)
    {a₄ b₄ c₄ d₄ e₄ : ℝ} (hQ : Moments.HasQuartic Ψ η m a₄ b₄ c₄ d₄ e₄) (l : ℝ) :
    deriv (deriv (Moments.S E (xf η) (yf η lam))) l =
      wf η l * (3 / A₀ * c₄ + 2 * (3 / A₀ * d₄) * m l +
        3 / A₀ * e₄ * (m l ^ 2 + (wf η l)⁻¹ ^ 2)) -
      fderiv ℝ (Moments.Vlambda B) (η l) (Moments.V B (η l)) / 8 := sorry

/-- X156 (8), second row: `4(ZE)' = ZVλ + ZΔξ`, `ZE = WE - mVE` with (6), and (7). Open. -/
theorem second_moment (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) {η : ℝ → E3} {P : ℝ}
    (hη : IsAxisParam Γ B η P) {lam : ℝ} (hlam : ∀ x ∈ Γ, parallelCurrentCoeff B x = lam)
    {γ : ℝ} (hγ : ∀ x ∈ Γ, fderiv ℝ (parallelCurrentCoeff B) x (normalField B x) = γ)
    {E : ℝ} (hE : ∀ l, Moments.r (xf η) (yf η lam) l = E - wf η l / 4)
    {m : ℝ → ℝ} (hm : ∀ l, HasDerivAt m (2 * yf η lam l / wf η l) l)
    {a₄ b₄ c₄ d₄ e₄ : ℝ} (hQ : Moments.HasQuartic Ψ η m a₄ b₄ c₄ d₄ e₄) (l : ℝ) :
    deriv (Moments.T E (2 * E ^ 2 - lam ^ 2 * E / 2) lam (lam - γ / 2) (wf η) (xf η)
        (yf η lam) m) l =
      wf η l * (3 / A₀ * b₄ + 2 * (3 / A₀ * c₄) * m l +
        3 / A₀ * d₄ * (m l ^ 2 + (wf η l)⁻¹ ^ 2)) -
      fderiv ℝ (Moments.Vlambda B) (η l) (Moments.W η l - m l • Moments.V B (η l)) / 8 := sorry

end QS.ZeroMoment
