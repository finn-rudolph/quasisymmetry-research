module

public import QS.Proofs.CoreZeroElimComponents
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

/-! Frame components of any linear functional of a variation. No denominator depends on the comparison. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {x : E3} {z : E3} {Y : VF} {k : ℕ}

def pull (A : V) (w : E3 → E3 → ℝ) : F := fun z x => ↑(w x (A z x))
def atY (w : E3 → E3 → ℝ) (Y : VF) : C := fun x => ↑(w x (Y x))
def uN (b : Background) := dotF (left b) (N b)
def vB (b : Background) := fixed (sq b)⁻¹ * dotF (right b) b.B

theorem Plane.vB (s : Plane b x) (z : E3) :
    Elim.vB b z x = -(sq b x)⁻¹ *
      (stretchB b (N b) b.B x * uN b z x + stretchB b (L b) b.B x * psi b z x) := by
  have a : inner ℝ (b.B x) (right b z x) =
      -fderiv ℝ (strengthSq b.B) x (left b z x) / 2 :=
    (setting b).inner_field_varV _ _ s.1
  rw [fderiv_strengthSq_apply' ((setting b).dB s.1),s.left_eq,map_add,map_smul,map_smul,
    inner_add_right,real_inner_smul_right,real_inner_smul_right] at a
  simp only [Elim.vB,Pi.mul_apply,fixed,Pi.inv_apply,dotF,rc,CoreZero.dot,a,
    stretchB,proj,liftR,D,uN,psi,show (variations b).1 = left b from rfl]
  push_cast
  ring

theorem tangent_eq (b : Background) : Same b (vB b) (tangent b) := by
  filter_upwards [plane b,un_eq b] with x hx e z
  rw [hx.vB,uN,e z]
  simp only [tangent,p₁,p₂,Pi.add_apply,Pi.mul_apply,Pi.neg_apply,Pi.inv_apply,fixed]
  ring

theorem left_exp {w : E3 → E3 → ℝ} (p : ∀ x, IsLinearMap ℝ (w x)) :
    Same b (pull (left b) w)
      (fixed (atY w (N b))*uN b + fixed (atY w (L b))*psi b) := by
  filter_upwards [plane b] with x hx z
  rw [pull,hx.left_eq,(p x).map_add,(p x).map_smul,(p x).map_smul]
  simp only [smul_eq_mul,Complex.ofReal_add,Complex.ofReal_mul,Pi.add_apply,Pi.mul_apply,fixed,
    atY,uN,dotF,rc,psi,dot,show (variations b).1 = left b from rfl]
  ring

theorem right_exp {w : E3 → E3 → ℝ} (p : ∀ x, IsLinearMap ℝ (w x)) :
    Same b (pull (right b) w)
      (fixed (atY w b.B)*tangent b + fixed (atY w (N b))*b.projected +
       fixed (atY w (L b))*eta b) := by
  filter_upwards [plane b,tangent_eq b] with x hx h z
  have m := hx.expand (right b z x)
  rw [real_inner_comm (b.B x) (right b z x),real_inner_comm (L b x) (right b z x)] at m
  rw [pull,m,(p x).map_add,(p x).map_add,(p x).map_smul,(p x).map_smul,(p x).map_smul]
  simp only [smul_eq_mul,Complex.ofReal_add,Complex.ofReal_mul,Pi.add_apply,Pi.mul_apply,
    fixed,atY,← h z,vB,Pi.inv_apply,dotF,rc,eta,dot,sq,liftR,Complex.ofReal_inv]
  have q : b.projected z x = ↑(inner ℝ (right b z x) (N b x)) := rfl
  rw [q]
  simp only [show (variations b).2 = right b from rfl]
  ring

theorem linUN (b : Background) : Lin b 2 0 (uN b) :=
  ((Lin.var .u).mul ((nc b).inv (c_unit b))).eq (un_eq b).symm

theorem linLeft {w : E3 → E3 → ℝ} (p : ∀ x, IsLinearMap ℝ (w x))
    (h : 2 ≤ k) (n : Natural b k (atY w (N b))) (l : Natural b k (atY w (L b))) :
    Lin b k 0 (pull (left b) w) :=
  ((((linUN b).up h).mul n).add ((Lin.var .z).mul l)).eq (left_exp p).symm

theorem linRight {w : E3 → E3 → ℝ} (p : ∀ x, IsLinearMap ℝ (w x))
    (h : 3 ≤ k) (t : Natural b k (atY w b.B)) (n : Natural b k (atY w (N b)))
    (l : Natural b k (atY w (L b))) :
    Lin b k 0 (pull (right b) w) :=
  (((((linTang b).up h).mul t).add ((Lin.var .v).mul n)).add
    ((Lin.var .w).mul l)).eq (right_exp p).symm

end
end QS.CoreZero.Elim
