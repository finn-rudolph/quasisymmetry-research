module

public import QS.Proofs.ZeroMomentCore
import QS.Proofs.ZeroMomentBracketFlat
import QS.Proofs.ZeroMomentTrace

/-! The physical derivation of X156/moments at a zero primitive Hessian (lane M216, companion 09):
the steps still open, as named lemmas with exact statements, `bracket_second_order`
(proved by M229 in the `ZeroMomentBracket` modules) and `trace_core` (proved by M230 in the
`ZeroMomentTrace` modules).

All take the full hypotheses of 09 (`Setting`); those about one parametrization also take a
one-turn magnetic parametrization `η` of the core (`IsAxisParam`) and the core value `lam` of
`λ = (curl B)·B/|B|²` (constant on `Γ`, proved in `Setting.exists_current`). Notation along `η`:
`k` the curvature, `w = k²`, `x = k'/k`, `y = τ - lam/2` (`wf`, `xf`, `yf`), `T = B/|B|`,
`V = T × D_T T` (`= kL` on `Γ`), `W = N/k` (`normalField` spatially), `ν = 1/w`.

* `trace_core`: X156 (3) on `Γ`, `4E' = Vλ` along `η` for `E = x² + y² + w/4`, proved
  (`trace_identity`, `ZeroMomentTrace`). With `β = D_B B = ∇(F/2 + p)` and `ζ = ⟨β, B⟩ = BF/2`
  (cubic by 06), the frame sum of `D²ζ = 0` on `Γ` gives
  `d(tr (DB)² + |DB|²)(B) = 6k²x + Vλ`; on `Γ`, `tr (DB)² + |DB|² = 4E + 3w` and `w' = 2k²x`.
* `bracket_second_order`: `[T, V] = O₂`, proved (`Setting.bracket_flat`, `ZeroMomentBracketFlat`).
  From it `ZeroMomentSecondOrder` proves `T(Vλ) = O₂`, and `ZeroMomentCurrents` proves
  `first_transport` (`T(V(Vλ)) = 0`) and `second_transport` (`T(Z(Vλ)) = 0`) with the brackets
  `[B, V] = 0` and `[B, W] = -2B + (2y/w)V` on `Γ`.
* (`exists_quartic` is proved in `ZeroMomentQuartic` from the two jet lemmas of
  `ZeroMomentJets`.)
* `first_moment`, `second_moment`: the two equations X156 (8), from (4), (6), (7). -/

public section

namespace QS.ZeroMoment

open scoped ContDiff

variable {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {A₀ Ψ₀ σ : ℝ}

/-- X156 (3) restricted to the core: `4E' = Vλ`. Proved by M230 (`trace_identity`): the
second derivative of the cubic `⟨D_B B, B⟩ = BF/2` vanishes on `Γ`; its trace over the Frenet
frame is `4E' - Vλ`, by `D_B B = ∇(F/2 + p)`, `div B = 0` and the frame matrix of `DB`. -/
theorem trace_core (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) {η : ℝ → E3} {P : ℝ}
    (hη : IsAxisParam Γ B η P) {lam : ℝ} (hlam : ∀ x ∈ Γ, parallelCurrentCoeff B x = lam)
    (l : ℝ) :
    4 * deriv (fun l => Moments.r (xf η) (yf η lam) l + wf η l / 4) l =
      Moments.Vlambda B (η l) :=
  trace_identity H hη hlam l

/-- `[T, V] = O₂` (X156 line 75, "the frame gives `[T, V] = O₂`"): the first derivative of the
bracket `[T, V] = DV·T - DT·V` vanishes on the core. Its value there is zero
(`bracket_tangent`). Proved by M216's identity
`[T, V] = T × ∇ξ + ξ (T × ∇f) + T × (Dρ·T) - DT (T × ρ)` on `U` (`f = log |B|`, `ξ = Tf`,
`ρ = D_T T - ∇f = ∇p/|B|² - ξT`, `bracket_eq`), whose terms are flat to second order on `Γ`
because 06 makes `ξ` and `ρ` cubic (`Setting.bracket_flat`). No transverse frame expansion. -/
theorem bracket_second_order (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) :
    ∀ x ∈ Γ, fderiv ℝ (fun z => fderiv ℝ (Moments.V B) z (fieldTangent B z) -
      fderiv ℝ (fieldTangent B) z (Moments.V B z)) x = 0 :=
  fun _ hx => H.bracket_flat hx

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
