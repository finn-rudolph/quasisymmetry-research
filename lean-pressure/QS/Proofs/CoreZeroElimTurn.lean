module

public import QS.Proofs.CoreZeroElimVector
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
import Mathlib.Tactic.Abel

/-! Rotation covariance of differentiation in an equivariant moving direction. The comparison skew map never varies with x. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

def spinMap (b : Background) (z : E3) := Frame.sk (fitAxis b.K z)
def turned (b : Background) (X : VF) : V :=
  fun z => D b.K X - (spinMap b z) ∘ X

structure Rot (b : Background) (n : ℕ) (X : VF) : Prop where
  sm : Sm b X
  rate : Vec b (rigid b) n (turned b X)

variable {b : Background} {n m : ℕ} {X Y : VF} {x z : E3}

theorem spin_eq (b : Background) (z v : E3) : spinMap b z v = cross (fitAxis b.K z) v :=
  Frame.sk_eq _ _

theorem skew (b : Background) (z u v : E3) :
    inner ℝ (spinMap b z u) v = -inner ℝ u (spinMap b z v) := by
  rw [spin_eq,spin_eq,inner_cross_eq,real_inner_comm _ u,inner_cross_eq,cross_swap v u,inner_neg_right,neg_neg]

theorem turned_sm (s : Sm b X) : VSm b (turned b X) := by
  filter_upwards [s,s.dir (smoothK b)] with x hx dx z
  exact dx.sub ((spinMap b z).contDiff.contDiffAt.comp x hx)

theorem loss (s : Sm b X) :
    Vec b (rigid b) 1 (fun z => D X b.K - (spinMap b z) ∘ X) := by
  have h := inputR b
  apply ((aLeft b (rigid b)).act h (h.mono fun _ k z => (k z).1) s).eq
  filter_upwards [smoothK b] with x hx z
  change fderiv ℝ (b.K-rotationField _ _) x _ = _ - _
  rw [fderiv_sub (hx.differentiableAt (by simp)) (differentiableAt_rot _ _ _),
    sub_apply,fderiv_rot_apply]
  exact congrArg (_ - ·) (spin_eq b z _).symm

theorem rotB (b : Background) : Rot b 1 b.B := by
  have h : Setting b.region b.B b.K b.p := setting_of_coreData b.fill b.core
  apply Rot.mk (smoothB b)
  apply (loss (smoothB b)).eq
  filter_upwards [h.isOpen.mem_nhdsSet.mpr (show b.Γ ⊆ b.region from
    core_subset_positive b.fill b.core)] with x hx z
  exact congrArg (· - spinMap b z (b.B x)) (h.fderiv_generator_field hx)

theorem rotK (b : Background) : Rot b 1 b.K := ⟨smoothK b,loss (smoothK b)⟩

theorem Rot.up (p : Rot b n X) (e : n ≤ m) : Rot b m X := ⟨p.sm,p.rate.up e⟩

theorem Rot.bracket (p : Rot b n X) (h : 1 ≤ n) :
    Vec b (rigid b) n (fixed (CoreZero.bracket b.K X)) := by
  apply (p.rate.sub ((loss p.sm).up h)).eq
  exact Eventually.of_forall fun _ _ => sub_sub_sub_cancel_right _ _ _

theorem d_d {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] {f : E3 → E} (Z : VF)
    (p : ContDiffAt ℝ ∞ X x) (q : ContDiffAt ℝ ∞ f x) :
    D Z (D X f) x = fderiv ℝ (fderiv ℝ f) x (Z x) (X x) + D (D Z X) f x := by
  unfold D
  rw [fderiv_clm_apply ((q.fderiv_right (m := 1) (by simp)).differentiableAt (by simp))
    (p.differentiableAt (by simp))]
  simp [add_comm]

theorem commute {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] {f : E3 → E}
    (p : ContDiffAt ℝ ∞ X x) (q : ContDiffAt ℝ ∞ Y x) (s : ContDiffAt ℝ ∞ f x) :
    D X (D Y f) x - D Y (D X f) x = D (CoreZero.bracket X Y) f x := by
  rw [d_d X q s,d_d Y p s,s.isSymmSndFDerivAt (by simp) (X x) (Y x)]
  simp [CoreZero.bracket,D]

theorem Rot.dir (p : Rot b n X) (q : Rot b n Y) (h : 1 ≤ n) :
    Rot b (n+1) (D X Y) := by
  refine ⟨q.sm.dir p.sm,?_⟩
  have H := q.rate.act (inputR _) (turned_sm q.sm) p.sm
  have J := ((p.bracket h).apply q.sm.diff).up (Nat.le_succ _)
  apply (H.add J).eq
  filter_upwards [p.sm,q.sm,smoothK b,q.sm.dir (smoothK b)] with x px qx kx dx z
  have w := commute kx px qx
  change D X (D b.K Y - (spinMap b z) ∘ Y) x + D (CoreZero.bracket b.K X) Y x =
    D b.K (D X Y) x - spinMap b z (D X Y x)
  rw [← w]
  have t := qx.differentiableAt (by simp)
  have e : D X (D b.K Y - (spinMap b z) ∘ Y) x =
      D X (D b.K Y) x - spinMap b z (D X Y x) := by
    rw [D,fderiv_sub (dx.differentiableAt (by simp)) ((spinMap b z).differentiableAt.comp x t),
      fderiv_comp x (spinMap b z).differentiableAt t,ContinuousLinearMap.fderiv]
    rfl
  rw [e]
  abel

theorem Rot.dot (p : Rot b n X) (q : Rot b n Y) : Natural b n (liftR (CoreZero.dot X Y)) := by
  have s := p.sm.dot q.sm
  refine ⟨s.complex,((p.rate.dot q.sm).add (q.rate.dot p.sm)).eq ?_⟩
  filter_upwards [p.sm,q.sm,s] with x hx hy hs z
  change _ = fderiv ℝ (liftR (CoreZero.dot X Y)) x _
  rw [dir_lift (hs.differentiableAt (by simp))]
  unfold CoreZero.dot
  simp only [Pi.add_apply,rc,turned,D,Function.comp_apply,Pi.sub_apply,
    inner_sub_right,fderiv_inner_apply ℝ (hx.differentiableAt (by simp))
      (hy.differentiableAt (by simp))]
  rw [real_inner_comm _ (Y x),real_inner_comm _ (Y x),skew]
  push_cast
  ring

end
end QS.CoreZero.Elim
