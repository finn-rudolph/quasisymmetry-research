module

public import QS.Proofs.FlatFrontierFixedDerive
public import QS.Proofs.FlatFrontierRowModel
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Tactic.FinCases

/-! E2b, the six homogeneous columns. At fixed frequency, differentiating
Pu and applying the periodic inverse once more suffices for Xu. The
resulting second loss is harmless for b_r² ψ ≥ 1. -/

public section

namespace QS.FlatFixed

open Set Filter Topology Meridian FlatCollar FrontierStrip FrontierRows
open scoped ContDiff

theorem Est.divide {P : Budget} {f : Field} (hf : Est P f) (z : ℂ) :
    Est P (fun y => f y / z) := by
  refine (hf.mul (SmoothPeriod.const z⁻¹) one_pos one_pos).replace ?_
  exact Eventually.of_forall fun _ _ => div_eq_inv_mul _ _

theorem Est.dot_six {P : Budget} {u a : Plane → RowU} {ε L : ℝ} (hε : 0 < ε) (hL : 0 < L)
    (hu : ∀ i, Est P (fun y => u y i)) (ha : SmoothPeriod ε L a) :
    Est P (fun y => a y ⬝ᵥ u y) := by
  have H (i) : Est P (fun y => a y i * u y i) := by
    have hc : SmoothPeriod ε L (fun y => a y i) :=
      ⟨fun y hy => contDiffAt_pi.mp (ha.smooth y hy) i,fun y hy => congrFun (ha.step y hy) i⟩
    exact (hu i).mul hc hε hL
  have hb := (H 0).add ((H 1).add ((H 2).add ((H 3).add ((H 4).add (H 5)))))
  refine hb.replace (Eventually.of_forall fun ψ m => ?_)
  simp [dotProduct,Fin.sum_univ_succ]

variable {d : FlatCollar} (hv : d.Valid)
    {ε₀ ε : ℝ} {G : E3 → E3} {n : ℤ} (hn : n ≠ 0)
    {P : Budget} (H : System ε₀ d.L P d.active (fields d G n))

include hv hn H

theorem six_est (i : Fin 6) : Est (loss (loss P)) (fun y => d.obsU G n y i) := by
  have hd := H.d.2.lose.lose
  have hm := H.e.2.lose.lose.replace
    (((projects (hv.regular.smooth_d (smooth_v hv)) n).P hv hn).proj.symm)
  have hc : SmoothPeriod d.ε d.L (value d (fun x => d.frame.ℓ x / d.frame.ρ x^2) * D n) :=
    (reg_value hv le_rfl (hv.regular.smooth_ell.div (hv.regular.smooth_rho.pow 2)
      (fun _ hx => pow_ne_zero 2 (hv.regular.rho_pos hx).ne'))).mul (SmoothPeriod.const _)
  have hs := H.xu.sub (hd.mul hc hv.width hv.length)
  fin_cases i
  · exact H.y.2.lose.lose
  · exact hd.divide (modeRoot n)
  · exact H.v.2.lose.divide (modeRoot n)
  · refine (hm.divide (modeRoot n ^ 2)).replace (Eventually.of_forall fun ψ m => ?_)
    simp [obsU,adv,scale,rot,D,value,omega,scaleT,chartT,dm,Complex.real_smul]
  · exact hs.divide (modeRoot n ^ 3)
  · exact H.source.1.2.lose.divide (modeRoot n)

theorem homogeneous_est {k : ℤ × ℤ} {θ γ : Plane → ℝ} {W : Model}
    (hw : FrontierRows.Valid W d ε₀ ε G k θ γ) :
    Est (loss (loss P)) (fun y => W.rows.A 6 n y ⬝ᵥ d.obsU G n y) := by
  refine Est.dot_six hw.width.1 hv.length (six_est hv hn H) ?_
  have hp := freq_disk hn
  refine ⟨?_,?_⟩
  · intro y hy
    exact (contDiffAt_const (c := modeRoot n ^ deg 6)).smul (((hw.a 6).smooth _ hp y hy).comp y
      (contDiffAt_const.prodMk contDiffAt_id))
  · intro y hy
    exact congrArg (modeRoot n ^ deg 6 • ·) ((hw.a 6).step _ hp y hy)

end QS.FlatFixed
