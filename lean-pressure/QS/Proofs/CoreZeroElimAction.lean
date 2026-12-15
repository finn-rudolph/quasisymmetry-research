module

public import QS.Proofs.CoreZeroElimExpansion
public import QS.Proofs.CoreZeroElimMagnetic
import QS.Proofs.CoreVariationSecond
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

/-! Exact derivative of a moving component and the two magnetic equations. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {k : ℕ} {X Y : VF} {A : V}

def imageB (b : Background) (A : V) : V := fun z x => fderiv ℝ b.B x (A z x)

theorem dotLin (Y : VF) (x : E3) : IsLinearMap ℝ (fun w : E3 => inner ℝ (Y x) w) :=
  ⟨fun _ _ => inner_add_right ..,fun _ _ => real_inner_smul_right ..⟩

theorem gradLin (b : Background) (Y : VF) (x : E3) :
    IsLinearMap ℝ (fun w : E3 => inner ℝ (Y x) (fderiv ℝ b.B x w)) := by
  constructor
  · intro u v
    rw [map_add,inner_add_right]
  intro a u
  rw [map_smul,real_inner_smul_right,smul_eq_mul]

theorem Rot.left (p : Rot b k Y) (h : 2 ≤ k) :
    Lin b k 0 (dotF (left b) Y) :=
  linLeft (w := fun x w => inner ℝ (Y x) w) (dotLin Y) h
    (p.dot ((rotN b).up h)) (p.dot ((rotL b).up h))

theorem Rot.right (p : Rot b k Y) (h : 3 ≤ k) :
    Lin b k 0 (dotF (right b) Y) :=
  linRight (w := fun x w => inner ℝ (Y x) w) (dotLin Y) h
    (p.dot ((rotB b).up (by omega))) (p.dot ((rotN b).up (by omega)))
    (p.dot ((rotL b).up (by omega)))

theorem dn (b : Background) : Rot b 3 (D (N b) b.B) :=
  (rotN b).dir ((rotB b).up (by decide)) (by decide)
theorem dl (b : Background) : Rot b 3 (D (L b) b.B) :=
  (rotL b).dir ((rotB b).up (by decide)) (by decide)

theorem Rot.leftB (p : Rot b k Y) (h : 3 ≤ k) :
    Lin b k 0 (dotF (imageB b (Elim.left b)) Y) :=
  linLeft (w := fun x w => inner ℝ (Y x) (fderiv ℝ b.B x w)) (gradLin b Y) (by omega)
    (p.dot ((dn b).up h)) (p.dot ((dl b).up h))

theorem Rot.rightB (p : Rot b k Y) (h : 3 ≤ k) :
    Lin b k 0 (dotF (imageB b (Elim.right b)) Y) :=
  linRight (w := fun x w => inner ℝ (Y x) (fderiv ℝ b.B x w)) (gradLin b Y) h
    (p.dot ((rotGrad b).up (by omega))) (p.dot ((dn b).up h)) (p.dot ((dl b).up h))

theorem dot_dir (p : VSm b A) (s : Sm b Y) (X : VF) :
    Same b (act X (dotF A Y)) (dotF (move X A) Y + dotF A (D X Y)) := by
  filter_upwards [p,s] with x hx sx z
  have k := (hx z).differentiableAt (by simp)
  have h := sx.differentiableAt (by simp)
  change fderiv ℝ (liftR (fun y => inner ℝ (Y y) (A z y))) x (X x) = _
  rw [dir_lift (h.inner ℝ k)]
  simp only [dotF,rc,Pi.add_apply,move,D,dot,fderiv_inner_apply ℝ h k,Complex.ofReal_add]

theorem move_left (b : Background) (Y : VF) :
    Same b (dotF (move b.B (left b)) Y)
      (dotF (imageB b (Elim.left b)) Y + dotF (right b) Y -
        fixed (proj Y b.K * (pair b)⁻¹)*phi b) := by
  filter_upwards [plane b] with x h z
  simp only [Pi.sub_apply,Pi.mul_apply,phi_eq b h]
  simp only [left,right,variations,move,imageB,dotF,rc,dot,D,(setting b).fderiv_varU_field _ _ h.1,
    inner_sub_right,inner_add_right,real_inner_smul_right,fixed,pair,proj,Pi.mul_apply,
    Pi.inv_apply,Pi.add_apply,liftR,angularPairing,div_eq_mul_inv]
  push_cast
  ring

theorem move_right (b : Background) (Y : VF) :
    Same b (dotF (move b.B (right b)) Y)
      (-dotF (imageB b (Elim.right b)) Y - act Y (phi b)) := by
  have r : Same b (act Y (phi b)) (fun z x =>
      ↑(inner ℝ (Y x) (gradient (raw b z) x))) := by
    apply ((raw_eq b).dir _).trans
    filter_upwards [plane b] with x h z
    have w : DifferentiableAt ℝ (raw b z) x :=
      (((setting b).varu_smooth _ _).contDiffAt
        ((setting b).isOpen.mem_nhds h.1)).differentiableAt (by simp)
    change fderiv ℝ (liftR (raw b z)) x _ = _
    rw [dir_lift w,fderiv_eq_inner_gradient,real_inner_comm]
  filter_upwards [plane b,r] with x h d z
  simp only [right,variations,move,imageB,dotF,rc,dot,D,(setting b).fderiv_varV_field _ _ h.1,
    Pi.sub_apply,d z,Pi.neg_apply,inner_sub_right,inner_neg_right,
    Complex.ofReal_sub,Complex.ofReal_neg,raw]

theorem lin_move_left (s : Rot b 3 Y) : Lin b 3 0 (dotF (move b.B (left b)) Y) :=
  (((s.leftB le_rfl).add (s.right le_rfl)).sub
    ((Lin.var .u).mul ((s.dot ((rotK b).up (by decide))).mul
      (((naturalPair b).inv (unitPair b)).up (by decide))))).eq (move_left b _).symm

theorem lin_dd_left (s : Rot b 2 Y) : Lin b 3 0 (dd b (dotF (left b) Y)) :=
  ((lin_move_left (s.up (by decide))).add
    ((((rotB b).up (by decide)).dir s (by decide)).left (by decide))).eq
      (dot_dir (leftVSm b) s.sm b.B).symm

end
end QS.CoreZero.Elim
