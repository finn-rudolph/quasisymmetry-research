module

public import QS.Proofs.ZeroMomentCore
import QS.Proofs.MomentForcing
import QS.Proofs.MomentTransverseOmega
import QS.Proofs.MomentTransverseRows
import QS.Proofs.ZeroMomentTrace
import QS.Proofs.ZeroMomentFrenet
import Mathlib.Analysis.Calculus.Deriv.Basic

/-! The assembly of the two moment equations X156 (8) at a zero primitive Hessian (lane M251,
companion 09), upstream of `ZeroMomentPhysics`.

At `η l`, for the fixed oriented orthonormal frame `t = η'(l) = T`, `n = N` (held constant in
space), with `Σ_u D²ζ(u, u) = lapAccel B t n` and `Ω = omegaFrame B t n`:
* part (a), M242: `d(Σ_u D²ζ(u, u))(v)` is the quartic forcing for `v = V` and `v = Z = W - mV`
  (`MomentForcing.quartic_forcing_V`, `quartic_forcing_Z`);
* M243's link to M230's trace identity: `d(Σ_u D²ζ(u, u))(v) = dΩ(v) - d(Vλ)(v) - 3k⟨N, v⟩Vλ`
  (`fderiv_lapAccel_param`);
* part (b), M243: `dΩ(V) = -8S''`, `dΩ(Z) = -8𝒯'` (`transverse_first`, `transverse_second`);
* `Vλ = 0` at `η l` (`Vlambda_param_eq_zero`): by M230's `trace_identity` `4E' = Vλ`, and `E` is
  constant (`hE`).

This is M242's `first_moment_of_traceRest` / `second_moment_of_traceRest` with M243's rows, routed
around an import cycle: M242's `MomentForcingTrace` takes `Vλ = 0` from `binormal_current`
(`ZeroMomentTransport`), which imports `ZeroMomentPhysics`. Here `Vλ = 0` comes from the energy
hypothesis of the two rows, and `traceRest` is replaced by its rearranged form `lapAccel`; no module
of this file's import closure imports `ZeroMomentPhysics` or `ZeroMomentTransport`. -/

public section

namespace QS.ZeroMoment

open scoped ContDiff

variable {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {A₀ Ψ₀ σ : ℝ}

section Core

variable (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) {η : ℝ → E3} {P : ℝ}
  (hη : IsAxisParam Γ B η P) {lam : ℝ} (hlam : ∀ x ∈ Γ, parallelCurrentCoeff B x = lam)
include H hη hlam

/-- `Vλ = 0` at `η l` at constant energy: `4E' = Vλ` (M230's `trace_identity`) and `E' = 0`. -/
theorem Vlambda_param_eq_zero {E : ℝ} (hE : ∀ l, Moments.r (xf η) (yf η lam) l = E - wf η l / 4)
    (l : ℝ) : Moments.Vlambda B (η l) = 0 := by
  have h := trace_identity H hη hlam l
  have hconst : (fun l => Moments.r (xf η) (yf η lam) l + wf η l / 4) = fun _ => E := by
    funext l
    have := hE l
    linarith
  rw [hconst, deriv_const] at h
  linarith

/-- X156 (8), first row, at `η l`: the conclusion of `first_moment` (without its `hm`, unused). -/
theorem first_moment_assembled {E : ℝ}
    (hE : ∀ l, Moments.r (xf η) (yf η lam) l = E - wf η l / 4)
    {m : ℝ → ℝ} {a₄ b₄ c₄ d₄ e₄ : ℝ} (hQ : Moments.HasQuartic Ψ η m a₄ b₄ c₄ d₄ e₄) (l : ℝ) :
    deriv (deriv (Moments.S E (xf η) (yf η lam))) l =
      wf η l * (3 / A₀ * c₄ + 2 * (3 / A₀ * d₄) * m l +
        3 / A₀ * e₄ * (m l ^ 2 + (wf η l)⁻¹ ^ 2)) -
      fderiv ℝ (Moments.Vlambda B) (η l) (Moments.V B (η l)) / 8 := by
  have hs := H.contDiff_param hη
  have hu := hη.norm_deriv H.unit
  have hk := H.curvature_pos hη
  have ht := hu l
  have hn := Frenet3.norm_normal hk l
  have htn := Frenet3.inner_tangent_normal hs hu hk l
  have ha := MomentForcing.quartic_forcing_V H hη hQ l ht hn htn
  have hl := fderiv_lapAccel_param H hη l ht hn htn (Moments.V B (η l))
  have hb := transverse_first H hη hlam hE ht hn htn l
  have h0 := Vlambda_param_eq_zero H hη hlam hE l
  unfold lapAccel at hl
  rw [ha, hb, h0] at hl
  linarith

/-- X156 (8), second row, at `η l`: the conclusion of `second_moment`. -/
theorem second_moment_assembled
    {γ : ℝ} (hγ : ∀ x ∈ Γ, fderiv ℝ (parallelCurrentCoeff B) x (normalField B x) = γ)
    {E : ℝ} (hE : ∀ l, Moments.r (xf η) (yf η lam) l = E - wf η l / 4)
    {m : ℝ → ℝ} (hm : ∀ l, HasDerivAt m (2 * yf η lam l / wf η l) l)
    {a₄ b₄ c₄ d₄ e₄ : ℝ} (hQ : Moments.HasQuartic Ψ η m a₄ b₄ c₄ d₄ e₄) (l : ℝ) :
    deriv (Moments.T E (2 * E ^ 2 - lam ^ 2 * E / 2) lam (lam - γ / 2) (wf η) (xf η)
        (yf η lam) m) l =
      wf η l * (3 / A₀ * b₄ + 2 * (3 / A₀ * c₄) * m l +
        3 / A₀ * d₄ * (m l ^ 2 + (wf η l)⁻¹ ^ 2)) -
      fderiv ℝ (Moments.Vlambda B) (η l) (Moments.W η l - m l • Moments.V B (η l)) / 8 := by
  have hs := H.contDiff_param hη
  have hu := hη.norm_deriv H.unit
  have hk := H.curvature_pos hη
  have ht := hu l
  have hn := Frenet3.norm_normal hk l
  have htn := Frenet3.inner_tangent_normal hs hu hk l
  have ha := MomentForcing.quartic_forcing_Z H hη hQ l ht hn htn
  have hl := fderiv_lapAccel_param H hη l ht hn htn (Moments.W η l - m l • Moments.V B (η l))
  have hb := transverse_second H hη hlam hγ hE hm ht hn htn l
  have h0 := Vlambda_param_eq_zero H hη hlam hE l
  unfold lapAccel at hl
  rw [ha, hb, h0] at hl
  linarith

end Core

end QS.ZeroMoment
