module

public import QS.Proofs.CoreZeroElimSlots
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

/-! The Cartesian contractions agree with iterated constant directions at the evaluation point. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {x : E3} {f g : C} {a : Slot} {l : Word}

def step (a : Slot) (x : E3) (f : C) : C := fun y =>
  a 0 x * D (unit 0) f y + a 1 x * D (unit 1) f y + a 2 x * D (unit 2) f y

def frozen (x : E3) : Word → C → C
  | [], f => f
  | a::l, f => step a x (frozen x l f)

theorem atStep (s : ContDiffAt ℝ ∞ f x) (a : Slot) (y : E3) : ContDiffAt ℝ ∞ (step a y f) x := by
  have h (i : Fin 3) : ContDiffAt ℝ ∞ (fun w => a i y * D (unit i) f w) x :=
    contDiffAt_const.mul ((s.fderiv_right (m := ∞) (by simp)).clm_apply contDiffAt_const)
  exact ((h 0).add (h 1)).add (h 2)

theorem atFrozen (s : ContDiffAt ℝ ∞ f x) (l : Word) (y : E3) :
    ContDiffAt ℝ ∞ (frozen y l f) x := by
  induction l with
  | nil => exact s
  | cons _ _ ih => exact atStep ih _ _

theorem dConst (s : ContDiffAt ℝ ∞ f x) (i j : Fin 3) :
    D (unit i) (D (unit j) f) x = D (unit j) (D (unit i) f) x := by
  have d (i : Fin 3) : ContDiffAt ℝ ∞ (unit i) x := contDiffAt_const
  apply sub_eq_zero.mp
  rw [commute (d i) (d j) s]
  have z (i : Fin 3) : fderiv ℝ (unit i) x = 0 := fderiv_const_apply _
  simp [CoreZero.bracket,D,z]

theorem stepD (s : ContDiffAt ℝ ∞ f x) (a : Slot) (y : E3) (i : Fin 3) :
    D (unit i) (step a y f) x = step a y (D (unit i) f) x := by
  let h (j) : C := fun w => a j y * D (unit j) f w
  have q (j : Fin 3) : ContDiffAt ℝ ∞ (D (unit j) f) x :=
    (s.fderiv_right (m := ∞) (by simp)).clm_apply contDiffAt_const
  have d (j) : DifferentiableAt ℝ (h j) x :=
    (contDiffAt_const.mul (q j)).differentiableAt (by simp)
  have k (j) : fderiv ℝ (h j) x (unit i x) = a j y * D (unit j) (D (unit i) f) x := by
    rw [← dConst s]
    have e := diff_mul (f := fun _ => a j y) (differentiableAt_const _)
      ((q j).differentiableAt (by simp)) (unit i x)
    simp only [fderiv_const_apply,zero_apply,mul_zero,add_zero] at e
    exact e
  change fderiv ℝ (h 0 + h 1 + h 2) x (unit i x) = _
  rw [fderiv_add ((d 0).add (d 1)) (d 2),fderiv_add (d 0) (d 1),add_apply,add_apply,k,k,k]
  rfl

theorem frozenD (s : ∀ᶠ y in 𝓝 x, ContDiffAt ℝ ∞ f y) (l : Word) (w : E3) (i : Fin 3) :
    D (unit i) (frozen w l f) =ᶠ[𝓝 x] frozen w l (D (unit i) f) := by
  induction l with
  | nil => exact EventuallyEq.rfl
  | cons a l ih =>
    filter_upwards [s,ih.eventuallyEq_nhds] with y hy ey
    rw [frozen,stepD (atFrozen hy _ _),frozen]
    simp only [step,D,ey.fderiv_eq]

theorem fr_eval {u : F} (z : E3) (s : ∀ᶠ y in 𝓝 x, ContDiffAt ℝ ∞ (u z) y) (l : Word) :
    fr l u z x = frozen x l (u z) x := by
  induction l generalizing u with
  | nil => rfl
  | cons a l ih =>
    have k (i : Fin 3) : fr l (act (unit i) u) z x = D (unit i) (frozen x l (u z)) x := by
      have h : ∀ᶠ y in 𝓝 x, ContDiffAt ℝ ∞ (act (unit i) u z) y :=
        s.mono fun _ p => (p.fderiv_right (m := ∞) (by simp)).clm_apply contDiffAt_const
      exact (ih h).trans (frozenD s l x i).eq_of_nhds.symm
    simp only [fr,bySlot,Pi.add_apply,Pi.mul_apply,k,frozen,step,fixed]

theorem step_basis (X : VF) (x : E3) (f : C) :
    step (basis X) x f = along (X x) f := by
  funext y
  unfold along
  conv_rhs => rw [E3.eq_sum_single (X x),map_add,map_add,map_smul,map_smul,map_smul]
  simp only [Complex.real_smul]
  rfl

theorem step_y (b : Background) (x : E3) (f : C) :
    step (yo b) x f = (fun _ => -Complex.I) * along (L b x) f := by
  rw [← step_basis]
  funext y
  simp only [yo,step,mult,Pi.mul_apply,Pi.neg_apply,ii]
  ring

theorem step_z (b : Background) (x : E3) (f : C) :
    step (zo b) x f = dzeta (N b x) (L b x) f := by
  funext y
  rw [dzeta,← step_basis,← step_basis]
  simp only [step,zo,yo,mult,Pi.mul_apply,Pi.neg_apply,ii,Pi.add_apply]
  ring

theorem frozen_eq (e : f =ᶠ[𝓝 x] g) (l : Word) : frozen x l f =ᶠ[𝓝 x] frozen x l g := by
  induction l with
  | nil => exact e
  | cons a l ih =>
    filter_upwards [ih.eventuallyEq_nhds] with y ey
    simp only [frozen,step,D,ey.fderiv_eq]

theorem frozen_append (x : E3) (l r : Word) (f : C) :
    frozen x (l ++ r) f = frozen x l (frozen x r f) := by
  induction l with
  | nil => rfl
  | cons _ _ ih => rw [List.cons_append,frozen,frozen,ih]

theorem frozen_y (b : Background) (n : ℕ) (s : ∀ᶠ y in 𝓝 x, ContDiffAt ℝ ∞ f y) :
    frozen x (List.replicate n (yo b)) f =ᶠ[𝓝 x]
      (fun _ => (-Complex.I)^n) * (along (L b x))^[n] f ∧
    ∀ᶠ y in 𝓝 x, ContDiffAt ℝ ∞ ((along (L b x))^[n] f) y := by
  induction n with
  | zero => exact ⟨Eventually.of_forall fun _ => by simp [frozen],s⟩
  | succ n ih =>
    rw [List.replicate_succ,frozen,step_y,Function.iterate_succ_apply']
    constructor
    · filter_upwards [ih.1.eventuallyEq_nhds,ih.2] with y ey sy
      rw [Pi.mul_apply,Pi.mul_apply,along,ey.fderiv_eq,along,diff_mul (differentiableAt_const _)
        (sy.differentiableAt (by simp)),fderiv_const_apply,zero_apply,pow_succ]
      ring
    filter_upwards [ih.2] with y sy
    exact (sy.fderiv_right (m := ∞) (by simp)).clm_apply contDiffAt_const

theorem frozen_z (b : Background) (x : E3) (n : ℕ) (f : C) :
    frozen x (List.replicate n (zo b)) f = (dzeta (N b x) (L b x))^[n] f := by
  induction n with
  | zero => rfl
  | succ n ih => rw [List.replicate_succ,frozen,step_z,ih,Function.iterate_succ_apply']

end
end QS.CoreZero.Elim
