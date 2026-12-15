module

public import QS.Proofs.CoreZeroElimAction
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

/-! Moving magnetic equations with explicit background coefficients in all four columns. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable (b : Background)

def shift (Y X : VF) := proj (D b.B Y) X + stretchB b X Y
def flow (Y X : VF) := proj (D b.B Y) X - stretchB b X Y

def off₁ := shift b (grad b) (N b) * (c b)⁻¹ - proj (grad b) b.K * (pair b)⁻¹ +
  proj (grad b) b.B * p₁ b
def off₂ := shift b (grad b) (L b) + proj (grad b) b.B * p₂ b

def driftV (Y : VF) :=
  fixed (flow b Y b.B)*tangent b + fixed (flow b Y (N b))*b.projected +
    fixed (flow b Y (L b))*eta b

variable {b} {X Y : VF}

theorem Rot.shift (s : Rot b 2 Y) (t : Rot b 2 X) : Natural b 3 (shift b Y X) :=
  ((((rotB b).up (by decide)).dir s (by decide)).dot (t.up (by decide))).add
    ((s.up (by decide)).dot (t.dir ((rotB b).up (by decide)) (by decide)))

theorem Rot.flow (s : Rot b 2 Y) (t : Rot b 2 X) : Natural b 3 (flow b Y X) :=
  ((((rotB b).up (by decide)).dir s (by decide)).dot (t.up (by decide))).sub
    ((s.up (by decide)).dot (t.dir ((rotB b).up (by decide)) (by decide)))

theorem natOff₁ (b : Background) : Natural b 3 (off₁ b) := by
  have g := rotGrad b
  exact (((g.shift (rotN b)).mul (((nc b).inv (c_unit b)).up (by decide))).sub
    (((g.dot ((rotK b).up (by decide))).mul
      (((naturalPair b).inv (unitPair b)).up (by decide))).up (by decide))).add
    (((g.dot ((rotB b).up (by decide))).up (by decide)).mul (naturalP₁ b))

theorem natOff₂ (b : Background) : Natural b 3 (off₂ b) :=
  ((rotGrad b).shift (rotL b)).add
    ((((rotGrad b).dot ((rotB b).up (by decide))).up (by decide)).mul (naturalP₂ b))

theorem linDrift (s : Rot b 2 Y) : Lin b 3 0 (driftV b Y) :=
  (((linTang b).mul (s.flow ((rotB b).up (by decide)))).add
    ((Lin.var .v).mul (s.flow (rotN b)))).add ((Lin.var .w).mul (s.flow (rotL b)))

theorem dotR (b : Background) (Y : VF) :
    Same b (dotF (right b) Y)
      (fixed (proj Y b.B)*tangent b + fixed (proj Y (N b))*b.projected +
        fixed (proj Y (L b))*eta b) :=
  right_exp (w := fun x w => inner ℝ (Y x) w) (dotLin Y)

theorem motionV (b : Background) {Y : VF} (s : Sm b Y) :
    Same b (dd b (dotF (right b) Y) + act Y (phi b)) (driftV b Y) := by
  have e := (dot_dir (rightVSm b) (Y := Y) s b.B).trans
    ((move_right b Y).add (Same.refl _))
  have k := right_exp (b := b) (w := fun x w => inner ℝ (Y x) (fderiv ℝ b.B x w))
    (gradLin b Y)
  apply (e.add (Same.refl _)).trans
  filter_upwards [dotR b (D b.B Y),k] with x hx kx z
  have kx' := kx z
  change dotF (imageB b (right b)) Y z x =
    (fixed (stretchB b b.B Y)*tangent b + fixed (stretchB b (N b) Y)*b.projected +
      fixed (stretchB b (L b) Y)*eta b) z x at kx'
  simp only [driftV,flow,Pi.add_apply,Pi.sub_apply,Pi.neg_apply,hx z,kx',
    Pi.mul_apply,fixed]
  ring

theorem magV (b : Background) : Lin b 3 0 (dd b b.projected + xx b (phi b)) :=
  (linDrift (rotN b)).eq ((((v_same b).dir b.B).add (Same.refl _)).trans
    (motionV b (rotN b).sm)).symm

theorem magW (b : Background) : Lin b 3 0 (dd b (eta b) + yy b (phi b)) :=
  (linDrift (rotL b)).eq (motionV b (rotL b).sm).symm

theorem magU (b : Background) : Lin b 3 0 (dd b (phi b)) := lin_dd_left (rotGrad b)
theorem magZ (b : Background) : Lin b 3 0 (dd b (psi b)) := lin_dd_left (rotL b)

theorem Dphi (b : Background) :
    Same b (dd b (phi b)) (fixed (c b)*b.projected +
      fixed (off₁ b)*phi b + fixed (off₂ b)*psi b) := by
  let Y := grad b
  have e := (dot_dir (leftVSm b) (rotGrad b).sm b.B).trans
    ((move_left b Y).add (Same.refl _))
  have k : Same b (dotF (imageB b (left b)) Y)
      (fixed (stretchB b (N b) Y)*uN b + fixed (stretchB b (L b) Y)*psi b) :=
    left_exp (w := fun x w => inner ℝ (Y x) (fderiv ℝ b.B x w)) (gradLin b Y)
  have g : Same b (dotF (left b) (D b.B Y))
      (fixed (proj (D b.B Y) (N b))*uN b + fixed (proj (D b.B Y) (L b))*psi b) :=
    left_exp (w := fun x w => inner ℝ (D b.B Y x) w) (dotLin _)
  apply e.trans
  filter_upwards [k,g,dotR b Y,un_eq b,plane b] with x hx px vx tx sx z
  have h : proj Y (L b) x = 0 := Complex.ofReal_eq_zero.mpr sx.gradL
  have tx' : uN b z x = (fixed (c b)⁻¹ * phi b) z x := tx z
  have h₀ : proj Y (N b) x = c b x := rfl
  simp only [Pi.sub_apply,Pi.add_apply,hx z,px z,vx z,Pi.mul_apply,tx',off₁,off₂,shift,
    tangent,fixed,show grad b = Y from rfl,h,h₀]
  ring

end
end QS.CoreZero.Elim
