module

public import QS.Proofs.CoreZeroElimMotion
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

/-! The natural direction class is closed under differentiating a slot, with the cost of one spatial derivative. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {a c d : Slot} {f g : C} {n m : ℕ} {X Y : VF}

def Alike (b : Background) (a c : Slot) :=
  ∀ᶠ x in 𝓝ˢ b.Γ, ∀ i, a i x = c i x

inductive Good (b : Background) (n : ℕ) : Slot → Prop
  | real {X : VF} (s : Rot b n X) : Good b n (basis X)
  | add {a c : Slot} (s : Good b n a) (t : Good b n c) : Good b n (a+c)
  | scale {a : Slot} {k : C} (s : Good b n a) (t : Natural b n k) : Good b n (mult k a)
  | eq {a c : Slot} (s : Good b n a) (t : Alike b a c) : Good b n c

theorem Good.sub (s : Good b n a) (t : Good b n c) : Good b n (a-c) := by
  apply (s.add (t.scale (Natural.const (-1)))).eq
  exact Eventually.of_forall fun x i => by simp [mult,sub_eq_add_neg]

theorem Good.sm (s : Good b n a) : SlotSm b a := by
  induction s with
  | real s => exact .basis s.sm
  | add _ _ h k => exact h.add k
  | scale _ t h => exact h.mult t.sm
  | eq _ t h =>
    intro i
    filter_upwards [h i,near t] with x hx tx
    exact hx.congr_of_eventuallyEq (tx.mono fun _ p => (p i).symm)

theorem Good.up (s : Good b n a) (e : n ≤ m) : Good b m a := by
  induction s with
  | real s => exact .real (s.up e)
  | add _ _ h k => exact h.add k
  | scale _ t h => exact h.scale (t.up e)
  | eq _ t h => exact h.eq t

theorem Good.y (b : Background) : Good b 2 (yo b) :=
  (Good.real (rotL b)).scale (Natural.const (-Complex.I))

theorem Good.z (b : Background) : Good b 2 (zo b) :=
  ((Good.real (rotN b)).add (Good.y b)).scale (Natural.const _)

theorem Natural.coef (s : Natural b n f) (t : Good b n a) (e : 1 ≤ n) :
    Natural b (n+1) (coef a f) := by
  induction t with
  | real t =>
    rw [Elim.coef,op_basis]
    exact s.dir t e
  | add _ _ u v =>
    rw [Elim.coef,op_add]
    exact u.add v
  | scale _ p u =>
    rw [Elim.coef,op_mult]
    exact (p.up (Nat.le_succ _)).mul u
  | eq _ p u => exact u.eq (p.mono fun _ h => by simp only [Elim.coef,op,bySlot,fixed,
      Pi.mul_apply,Pi.add_apply,h])

theorem Good.realSlot (p : Rot b n Y) (t : Good b n a) (e : 1 ≤ n) :
    Good b (n+1) (changeSlot a (basis Y)) := by
  induction t with
  | @real X t =>
    apply (Good.real (t.dir p e)).eq
    filter_upwards [p.sm] with x hx i
    rw [changeSlot,coef,op_basis]
    have k : DifferentiableAt ℝ (comp Y i) x :=
      (contDiffAt_euclidean.mp hx i).differentiableAt (by simp)
    change ↑(fderiv ℝ Y x (X x) i) = fderiv ℝ (liftR (comp Y i)) x (X x)
    rw [dir_lift k]
    exact congrArg Complex.ofReal (fderiv_component (hx.differentiableAt (by simp)) i _).symm
  | add _ _ u v =>
    apply (u.add v).eq
    exact Eventually.of_forall fun x i => by simp only [changeSlot,coef,op_add,Pi.add_apply]
  | scale _ p u =>
    apply (u.scale (p.up (Nat.le_succ _))).eq
    exact Eventually.of_forall fun x i => by simp only [changeSlot,coef,op_mult,mult,
      Pi.mul_apply,fixed]
  | eq _ p u =>
    apply u.eq
    filter_upwards [p] with x hx i
    simp only [changeSlot,coef,op,bySlot,fixed,Pi.mul_apply,Pi.add_apply,hx]

theorem Good.change (s : Good b n a) (t : Good b n c) (e : 1 ≤ n) :
    Good b (n+1) (changeSlot a c) := by
  induction t with
  | real p => exact realSlot p s e
  | @add u v p q h k =>
    apply (h.add k).eq
    have r (i) := op_plus (b := b) (u := fixed (u i)) (v := fixed (v i))
      ((p.sm i).mono fun _ t _ => t) ((q.sm i).mono fun _ t _ => t) a
    filter_upwards [eventually_all.mpr r] with x hx i
    exact (hx i 0).symm
  | @scale u k p q h =>
    apply ((h.scale (q.up (Nat.le_succ _))).add
      ((p.up (Nat.le_succ _)).scale (q.coef s e))).eq
    have r (i) := op_mul (u := fixed (u i)) q.sm ((p.sm i).mono fun _ t _ => t) a
    filter_upwards [eventually_all.mpr r] with x hx i
    exact (hx i 0).symm
  | @eq u v _ q h =>
    apply h.eq
    have r (i) : Same b (op a (fixed (u i))) (op a (fixed (v i))) :=
      (show Same b (fixed (u i)) (fixed (v i)) from q.mono fun _ t _ => t i).op a
    exact (eventually_all.mpr r).mono fun _ t i => t i 0

end
end QS.CoreZero.Elim
