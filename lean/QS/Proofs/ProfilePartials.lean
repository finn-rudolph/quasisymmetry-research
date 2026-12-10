module

public import QS.Defs.Profile
import Mathlib.Analysis.Calculus.ContDiff.FTaylorSeries
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.FDeriv.Mul

/-! Zeroth and first partials in the profile coordinates. -/

public section

namespace QS

theorem partialFG_zero_zero (f : ℝ × ℝ → ℝ) (p : ℝ × ℝ) :
    partialFG f 0 0 p = f p := iteratedFDeriv_zero_apply _

theorem partialFG_one_zero (f : ℝ × ℝ → ℝ) (p : ℝ × ℝ) :
    partialFG f 1 0 p = fderiv ℝ f p (1, 0) := by
  unfold partialFG
  exact iteratedFDeriv_one_apply _

theorem partialFG_zero_one (f : ℝ × ℝ → ℝ) (p : ℝ × ℝ) :
    partialFG f 0 1 p = fderiv ℝ f p (0, 1) := by
  unfold partialFG
  exact iteratedFDeriv_one_apply _

theorem fderiv_apply_partialFG (f : ℝ × ℝ → ℝ) (p v : ℝ × ℝ) :
    fderiv ℝ f p v = v.1 * partialFG f 1 0 p + v.2 * partialFG f 0 1 p := by
  rw [partialFG_one_zero, partialFG_zero_one]
  have he : v = v.1 • ((1 : ℝ), (0 : ℝ)) + v.2 • ((0 : ℝ), (1 : ℝ)) := by ext <;> simp
  calc
    _ = fderiv ℝ f p (v.1 • ((1 : ℝ), (0 : ℝ)) + v.2 • ((0 : ℝ), (1 : ℝ))) := congrArg _ he
    _ = _ := by rw [map_add, map_smul, map_smul]; rfl

theorem fderiv_logProfile_apply {w : ℝ × ℝ → ℝ} {p : ℝ × ℝ}
    (hw : DifferentiableAt ℝ w p) (hw₀ : w (1, 0) ≠ 0) (hp : w p ≠ 0) (v : ℝ × ℝ) :
    fderiv ℝ (logProfile w) p v = fderiv ℝ w p v / w p := by
  have he : logProfile w = Real.log ∘ fun q => w q * (w (1, 0))⁻¹ := by
    ext q
    simp [logProfile, div_eq_mul_inv]
  have hd := (Real.hasDerivAt_log (mul_ne_zero hp (inv_ne_zero hw₀))).comp_hasFDerivAt p
    (hw.hasFDerivAt.mul_const (w (1, 0))⁻¹)
  rw [he, hd.fderiv]
  simp [div_eq_mul_inv, mul_comm, mul_assoc, hw₀]

end QS
