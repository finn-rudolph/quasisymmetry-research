module

public import QS.Proofs.ZeroJoinEstimates
import QS.Proofs.PropagateFlat
import QS.Proofs.ZeroJoinTorus
import QS.Proofs.ZeroJoinSlab
import QS.Proofs.ZeroJoinAverage
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! Lane M250, companion 34 (`statements/ZeroPairingJoin.md`). Smoothness of X155's rotational
reference scalar `ψ(x) = (2π)⁻¹ ∫₀^{2π} Ψ(Rot_u x) du` (§1, first display: "On a fixed small
rotation-invariant collar define ψ ..."). The rotation `(x, u) ↦ Rot_u x` is jointly smooth, so
`ψ` is smooth wherever all rotation orbits stay in the domain of `Ψ`, in particular on the open
collar `thickening r S` when `cthickening r S ⊆ V`. This makes `B_* = (R × ∇ψ + A(ψ) R)/ρ²`
available. On a rotation-invariant open set where `⟨∇Ψ, v⟩` is `L`-Lipschitz,
`‖dΨ - dψ‖ ≤ 2π L` (`norm_fderiv_sub_orbitMean_le`), with no second derivatives. Inputs of the
open `zeroJoin_fixed_mode`, not used by the proof of 34. -/

public section

namespace QS

open Set Metric
open scoped ContDiff

/-- The rotation is jointly smooth in the point and the angle. -/
theorem contDiff_rotatePoint_uncurry (o e : E3) :
    ContDiff ℝ ∞ fun q : E3 × ℝ => rotatePoint o e q.2 q.1 := by
  unfold rotatePoint rotateVector
  have hc : ContDiff ℝ ∞ fun y : E3 => cross e y := by
    have : (fun y : E3 => cross e y) = fun y => crossLeftCLM e y := by
      funext y; rw [crossLeftCLM_apply]
    rw [this]; exact (crossLeftCLM e).contDiff
  have h1 : ContDiff ℝ ∞ fun q : E3 × ℝ => q.1 - o := contDiff_fst.sub contDiff_const
  have hcos : ContDiff ℝ ∞ fun q : E3 × ℝ => Real.cos q.2 := Real.contDiff_cos.comp contDiff_snd
  have hsin : ContDiff ℝ ∞ fun q : E3 × ℝ => Real.sin q.2 := Real.contDiff_sin.comp contDiff_snd
  exact contDiff_const.add (((hcos.smul h1).add (hsin.smul (hc.comp h1))).add
    (((contDiff_const.sub hcos).mul (h1.inner ℝ contDiff_const)).smul contDiff_const))

/-- **The rotation average is smooth** where all rotation orbits stay in the domain of `Ψ`. -/
theorem contDiffOn_orbitMean {o e : E3} {Ψ : E3 → ℝ} {V U : Set E3} (hΨ : ContDiffOn ℝ ∞ Ψ V)
    (hU : IsOpen U) (horb : ∀ x ∈ U, ∀ u, rotatePoint o e u x ∈ V) :
    ContDiffOn ℝ ∞ (orbitMean o e Ψ) U := by
  have hf : ContDiffOn ℝ ∞ (Function.uncurry fun x u => Ψ (rotatePoint o e u x))
      (U ×ˢ uIcc 0 (2 * Real.pi)) :=
    hΨ.comp (contDiff_rotatePoint_uncurry o e).contDiffOn fun q hq => horb q.1 hq.1 q.2
  have hint := hf.parametric_intervalIntegral (μ := MeasureTheory.volume) hU
  exact hint.const_smul ((2 * Real.pi)⁻¹ : ℝ) |>.congr fun x _ => by
    simp only [orbitMean, smul_eq_mul]

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

/-- **`ψ` is smooth on every collar inside the band.** -/
theorem ZeroJoinSetting.contDiffOn_orbitMean_collar
    (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) {r : ℝ}
    (hr : cthickening r (leaf V s t₀) ⊆ V) :
    ContDiffOn ℝ ∞ (orbitMean o e Ψ) (thickening r (leaf V s t₀)) := by
  have hSinv : ∀ x ∈ leaf V s t₀, ∀ φ, rotatePoint o e φ x ∈ leaf V s t₀ :=
    rotatePoint_mem_leaf h.action.action h.unit h.action.label_invariant
      (eqOn_of_matchesRotationToAllOrders h.flat)
  exact contDiffOn_orbitMean h.action.primitive.smooth isOpen_thickening fun x hx u =>
    hr (thickening_subset_cthickening r _ (rotatePoint_mem_thickening h.unit hSinv hx u))

/-- **`∇ψ` is close to `∇Ψ`** (first order of "angular integration bounds `Ψ - ψ` ... also after
any fixed number of derivatives"). On an open rotation-invariant `W ⊆ V` where
`g = ⟨∇Ψ, v⟩` is `L`-Lipschitz, `‖dΨ - dψ‖ ≤ 2π L`. With (1), `L = O(F^{1-τ})`. -/
theorem ZeroJoinSetting.norm_fderiv_sub_orbitMean_le
    (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) {W : Set E3} (hW : IsOpen W)
    (hWV : W ⊆ V) (hWinv : ∀ y ∈ W, ∀ u, rotatePoint o e u y ∈ W) {L : ℝ} (hL0 : 0 ≤ L)
    (hL : ∀ y ∈ W, ∀ z ∈ W,
      |inner ℝ (gradient Ψ y) ((K - rotationField o e) y) -
        inner ℝ (gradient Ψ z) ((K - rotationField o e) z)| ≤ L * ‖y - z‖)
    {x : E3} (hx : x ∈ W) :
    ‖fderiv ℝ Ψ x - fderiv ℝ (orbitMean o e Ψ) x‖ ≤ 2 * Real.pi * L := by
  have hΨd : DifferentiableAt ℝ Ψ x :=
    (h.action.primitive.smooth.contDiffAt (h.band.label.isOpen.mem_nhds (hWV hx))).differentiableAt
      (by simp)
  have hψ : ContDiffOn ℝ ∞ (orbitMean o e Ψ) W :=
    contDiffOn_orbitMean h.action.primitive.smooth hW fun y hy u => hWV (hWinv y hy u)
  have hψd : DifferentiableAt ℝ (orbitMean o e Ψ) x :=
    (hψ.contDiffAt (hW.mem_nhds hx)).differentiableAt (by simp)
  rw [← fderiv_sub hΨd hψd]
  refine norm_fderiv_le_of_lip' ℝ (by positivity) ?_
  filter_upwards [hW.mem_nhds hx] with y hy
  have H := h.abs_sub_orbitMean_sub_le (x := y) (y := x) (fun u => hWV (hWinv y hy u))
    (fun u => hWV (hWinv x hx u)) (L := L) fun t => by
      have := hL _ (hWinv y hy t) _ (hWinv x hx t)
      rwa [← dist_eq_norm, dist_rotatePoint h.unit, dist_eq_norm] at this
  rw [Real.norm_eq_abs]
  calc |(Ψ y - orbitMean o e Ψ y) - (Ψ x - orbitMean o e Ψ x)| ≤ 2 * Real.pi * (L * ‖y - x‖) := H
    _ = 2 * Real.pi * L * ‖y - x‖ := by ring

end QS
