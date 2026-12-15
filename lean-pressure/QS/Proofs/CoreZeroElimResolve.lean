module

public import QS.Proofs.CoreZeroElimShear
import QS.Lib.FrenetCross
import QS.Lib.Vector3
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Tactic.Module
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Reconstruct the full differential from the three components after solving the two highest slots. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {X : VF} {x : E3} {f r t χ : F}

def mag (b : Background) := times (sq b)⁻¹ (covector b.B)
def res (b : Background) (X : VF) (f : F) :=
  Weighted (covector (N b)) (act (N b) f) X +
  Weighted (covector (L b)) (act (L b) f) X +
  Weighted (mag b) (act b.B f) X

theorem naturalMag (b : Background) : Equivariant b (mag b) :=
  ((rotB b).up (by decide : 1 ≤ 12)).flat.times
    ((((rotB b).dot (rotB b)).inv (sq_unit b)).up (by decide))

theorem Plane.bMag (s : Plane b x) (X : VF) :
    applyTo (mag b) X x = (↑(inner ℝ (X x) (T b x)) : ℂ) * (↑(speed b x) : ℂ)⁻¹ := by
  change (↑(inner ℝ (b.B x) (b.B x)) : ℂ)⁻¹ * ↑(inner ℝ (b.B x) (X x)) = _
  rw [← s.speedT,real_inner_smul_left,real_inner_smul_right,s.TT,mul_one,
    real_inner_smul_left,real_inner_comm (X x)]
  have m : (↑(speed b x) : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (speed_ne s)
  push_cast
  rw [mul_inv_rev,← mul_assoc _ _ (↑(inner ℝ (X x) (T b x)) : ℂ),
    mul_assoc _ _ (↑(speed b x) : ℂ),inv_mul_cancel₀ m]
  ring

theorem act_res (b : Background) (X : VF) (f : F) :
    Same b (act X f) (res b X f) := by
  filter_upwards [plane b] with x hx z
  simp only [res,Weighted,Pi.add_apply,Pi.mul_apply,fixed,hx.bMag,act,D]
  conv_lhs => rw [hx.resolve (X x),map_add,map_add,map_smul,map_smul,map_smul]
  simp only [applyTo,covector,Function.comp_apply,flat_eq,real_inner_comm (X x),
    Complex.real_smul]
  rw [← hx.speedT,map_smul,Complex.real_smul]
  have m : (↑(speed b x) : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (speed_ne hx)
  rw [mul_assoc (↑(inner ℝ (X x) (T b x)) : ℂ),inv_mul_cancel_left₀ m]
  ring

structure Partial (b : Background) (χ r t : F) : Prop where
  normal : Span b χ (act (N b) χ - t)
  side : Span b χ (act (L b) χ - fixed ii*t)
  time : Span b χ (act b.B χ + r)

theorem Partial.gradient (h : Partial b χ r t) :
    ∃ γ, Equivariant b γ ∧ GradientRow b (ep b) (alpha b) γ χ r t := by
  obtain ⟨a,sa,ha⟩ := h.normal
  obtain ⟨d,sd,hd⟩ := h.side
  obtain ⟨g,sg,hg⟩ := h.time
  have n := ((rotN b).up (by decide : 2 ≤ 12)).flat
  have l := ((rotL b).up (by decide : 2 ≤ 12)).flat
  have m := naturalMag b
  refine ⟨_,((n.times sa).add (l.times sd)).add (m.times sg),?_⟩
  intro X sx
  apply (Cong.of_same (act_res b X χ)).trans
  have j := ((ha.mul (n.sm.applyTo sx)).add (hd.mul (l.sm.applyTo sx))).add
    (hg.mul (m.sm.applyTo sx))
  unfold Cong
  convert j using 1
  funext z x
  simp only [res,Weighted,applyTo,ep,alpha,mag,times,Pi.add_apply,Pi.mul_apply,
    Pi.sub_apply,fixed,add_apply,smul_apply,smul_eq_mul,Pi.neg_apply]
  ring

end
end QS.CoreZero.Elim
