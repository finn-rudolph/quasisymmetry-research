module

public import QS.Proofs.CoreZeroElimTurn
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

/-! Rotation covariance through normalization, products and derivatives. Each spatial derivative uses one additional jet of the frozen error. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {n : ℕ} {X Y : VF} {a : RF} {f : C}

theorem Vec.applyC {A : V} {p : Pair} {E : Form} (q : Vec b p n A) (s : Sm b E) :
    Order b p n (fun z x => E x (A z x)) := by
  have k (i) := (q i).mul (a := fun x => E x (unit i x))
    (s.mono fun _ h => h.clm_apply contDiffAt_const)
  apply (((k 0).add (k 1)).add (k 2)).eq
  refine Eventually.of_forall fun x z => ?_
  conv_rhs => dsimp only; rw [E3.eq_sum_single (A z x),map_add,map_add,map_smul,map_smul,map_smul]
  simp only [Pi.add_apply,Pi.mul_apply,fixed,cn,unit,Complex.real_smul,mul_comm]

theorem Natural.dir (p : Natural b n f) (q : Rot b n X) (e : 1 ≤ n) :
    Natural b (n+1) (D X f) := by
  refine ⟨p.sm.dir q.sm,?_⟩
  have t := (q.bracket e).applyC p.sm.diff
  apply ((p.rate.dir (inputR b) q.sm).add (t.up (Nat.le_succ _))).eq
  filter_upwards [smoothK b,p.sm,q.sm] with x kx sx qx z
  exact (sub_eq_iff_eq_add'.mp (commute kx qx sx)).symm

theorem Natural.real_rate (p : Natural b n (liftR a)) (s : Sm b a) :
    Error b n (rc (fixed (D b.K a))) := by
  apply p.rate.eq
  filter_upwards [s] with x hx z
  exact dir_lift (hx.differentiableAt (by simp)) _

theorem Rot.scale (p : Rot b n X) (s : Sm b a) (q : Natural b n (liftR a)) :
    Rot b n (a • X) := by
  refine ⟨s.scale p.sm,?_⟩
  apply ((p.rate.smul s).add ((q.real_rate s).smul p.sm)).eq
  filter_upwards [p.sm,s] with x hx ax z
  change a x • (D b.K X x - spinMap b z (X x)) + D b.K a x • X x =
    fderiv ℝ (fun y => a y • X y) x (b.K x) - spinMap b z (a x • X x)
  simp only [D, fderiv_fun_smul (ax.differentiableAt (by simp)) (hx.differentiableAt (by simp)),
    add_apply,smul_apply,ContinuousLinearMap.smulRight_apply,map_smul]
  module

theorem Natural.sqrt (s : Sm b f) (e : UnitAt b f) (q : Natural b n (f*f)) :
    Natural b n f := by
  have u : UnitAt b (f+f) := by
    intro x hx
    rw [Pi.add_apply,← two_mul]
    exact mul_ne_zero (by norm_num) (e x hx)
  refine ⟨s,(q.rate.mul ((s.add s).inv u)).eq ?_⟩
  filter_upwards [s.df,u.near (s.add s)] with x hx ux z
  change ((f+f) x)⁻¹ * fderiv ℝ (f*f) x _ = _
  rw [diff_mul hx hx,← add_mul]
  exact inv_mul_cancel_left₀ ux _

theorem Rot.normalize (p : Rot b n X) (e : ∀ x ∈ b.Γ, X x ≠ 0) :
    Rot b n (fun x => ‖X x‖⁻¹ • X x) := by
  let u := fun x => ‖X x‖
  have k : ∀ᶠ x in 𝓝ˢ b.Γ, X x ≠ 0 := eventually_nhdsSet_iff_forall.mpr fun x hx =>
    (core p.sm hx).continuousAt.eventually_ne (e x hx)
  have s : Sm b u := (p.sm.and k).mono fun _ h => h.1.norm ℝ h.2
  have t : Sm b (u⁻¹) := (s.and k).mono fun _ h => h.1.inv (norm_ne_zero_iff.mpr h.2)
  have v : UnitAt b (liftR u) := fun x hx =>
    Complex.ofReal_ne_zero.mpr (norm_ne_zero_iff.mpr (e x hx))
  have w : Natural b n (liftR u*liftR u) := (p.dot p).eq (Eventually.of_forall fun x => by
    simp [liftR,CoreZero.dot,u,pow_two])
  apply p.scale t
  apply ((Natural.sqrt s.complex v w).inv v).eq
  exact Eventually.of_forall fun _ => by simp [liftR]

theorem Rot.cross (p : Rot b n X) (q : Rot b n Y) : Rot b n (fun x => QS.cross (X x) (Y x)) := by
  have a : Sm b (Frame.sk ∘ Y) :=
    q.sm.mono fun x t => Frame.sk.contDiff.contDiffAt.comp x t
  have c : Sm b (Frame.sk ∘ X) :=
    p.sm.mono fun x t => Frame.sk.contDiff.contDiffAt.comp x t
  refine ⟨p.sm.cross q.sm,((q.rate.apply c).sub (p.rate.apply a)).eq ?_⟩
  filter_upwards [p.sm,q.sm] with x hx hy z
  have d : D b.K (fun y => QS.cross (X y) (Y y)) x =
      QS.cross (D b.K X x) (Y x) + QS.cross (X x) (D b.K Y x) := by
    have t := hx.differentiableAt (by simp)
    rw [D,show (fun y => QS.cross (X y) (Y y)) = (fun y => (Frame.sk ∘ X) y (Y y)) from
      funext fun _ => (Frame.sk_eq _ _).symm]
    rw [fderiv_clm_apply (Frame.sk.differentiableAt.comp x t) (hy.differentiableAt (by simp)),
      fderiv_comp x Frame.sk.differentiableAt t,ContinuousLinearMap.fderiv]
    simp [Frame.sk_eq,D,add_comm]
  simp only [turned,Pi.sub_apply,Function.comp_apply,Frame.sk_eq,spin_eq,d]
  rw [cross_swap (Y x),sub_neg_eq_add,cross_sub_right',cross_sub_left',
    cross_cross_eq_left,cross_cross_eq,cross_cross_eq]
  simp only [real_inner_comm (Y x) (X x),real_inner_comm (fitAxis b.K z) (X x),
    real_inner_comm (Y x) (fitAxis b.K z)]
  module

end
end QS.CoreZero.Elim
