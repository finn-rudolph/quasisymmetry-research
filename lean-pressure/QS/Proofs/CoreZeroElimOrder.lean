module

public import QS.Proofs.CoreZeroElimDomain
import QS.Lib.Vector3
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Differentiation of a row never differentiates the fit parameters. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {A : Pair} {a : C} {f g : F} {n m : ℕ} {X : VF}

def Smooth (b : Background) (f : F) : Prop :=
  ∀ᶠ x in 𝓝ˢ b.Γ, ∀ z, ContDiffAt ℝ ∞ (f z) x

def Inputs (b : Background) (A : Pair) : Prop :=
  ∀ᶠ x in 𝓝ˢ b.Γ, ∀ z, ContDiffAt ℝ ∞ (A.1 z) x ∧ ContDiffAt ℝ ∞ (A.2 z) x

theorem input (b : Background) : Inputs b (variations b) := by
  have h : Setting b.region b.B b.K b.p := setting_of_coreData b.fill b.core
  filter_upwards [h.isOpen.mem_nhdsSet.mpr (show b.Γ ⊆ b.region from
    core_subset_positive b.fill b.core)] with x hx z
  exact ⟨(h.varU_smooth _ _).contDiffAt (h.isOpen.mem_nhds hx),
    (h.varV_smooth _ _).contDiffAt (h.isOpen.mem_nhds hx)⟩

theorem inputR (b : Background) : Inputs b (rigid b) := by
  filter_upwards [smoothK b] with x hx z
  have h := hx.sub (contDiff_rot (fitOrigin b.K z) (fitAxis b.K z)).contDiffAt
  exact ⟨h,h⟩

theorem Smooth.sub (h : Smooth b f) (k : Smooth b g) : Smooth b (f-g) := by
  filter_upwards [h,k] with x hx kx z
  exact (hx z).sub (kx z)

theorem Smooth.add (h : Smooth b f) (k : Smooth b g) : Smooth b (f+g) := by
  filter_upwards [h,k] with x hx kx z
  exact (hx z).add (kx z)

theorem Smooth.mul (h : Smooth b f) (s : Sm b a) : Smooth b (fixed a*f) := by
  filter_upwards [h,s] with x hx sx z
  exact sx.mul (hx z)

theorem Smooth.dir (h : Smooth b f) (s : Sm b X) : Smooth b (act X f) := by
  filter_upwards [h,s] with x hx sx z
  exact ((hx z).fderiv_right (m := ∞) (by simp)).clm_apply sx

theorem Smooth.eq (h : Smooth b f) (e : Same b f g) : Smooth b g := by
  filter_upwards [h,near e] with x hx ex z
  exact (hx z).congr_of_eventuallyEq (ex.mono fun _ q => (q z).symm)

theorem Inputs.pds_sm (s : Inputs b A) (l : List (Fin 3)) (k : Fin 3 ⊕ Fin 3) :
    ∀ᶠ x in 𝓝ˢ b.Γ, ∀ z, ContDiffAt ℝ ∞ (pds l (pairComp (A.1 z) (A.2 z) k)) x := by
  induction l with
  | nil =>
    filter_upwards [s] with x hx z
    cases k with
    | inl i => exact contDiffAt_euclidean.mp (hx z).1 i
    | inr i => exact contDiffAt_euclidean.mp (hx z).2 i
  | cons i l ih =>
    filter_upwards [ih] with x hx z
    exact ((hx z).fderiv_right (m := ∞) (by simp)).clm_apply contDiffAt_const

theorem Order.sm (h : Order b A n f) (s : Inputs b A) : Smooth b f := by
  induction h with
  | zero => exact Eventually.of_forall fun _ _ => contDiffAt_const
  | jet l k _ =>
    filter_upwards [s.pds_sm l k] with x hx z
    exact Complex.ofRealCLM.contDiff.contDiffAt.comp x (hx z)
  | sub _ _ u v => exact u.sub v
  | mul _ t u => exact u.mul t
  | eq _ e u => exact u.eq e

theorem Order.up (h : Order b A n f) (p : n ≤ m) : Order b A m f := by
  induction h with
  | zero => exact .zero
  | jet l k t => exact .jet l k (t.trans p)
  | sub _ _ u v => exact u.sub v
  | mul _ t u => exact u.mul t
  | eq _ e u => exact u.eq e

theorem Order.neg (h : Order b A n f) : Order b A n (-f) := by
  simpa only [zero_sub] using (Order.zero.sub h)

theorem Order.add (h : Order b A n f) (k : Order b A n g) : Order b A n (f+g) := by
  simpa only [sub_neg_eq_add] using h.sub k.neg

theorem Same.dir (h : Same b f g) (Y : VF) : Same b (act Y f) (act Y g) := by
  filter_upwards [near h] with x hx z
  have e : f z =ᶠ[𝓝 x] g z := hx.mono fun _ q => q z
  exact DFunLike.congr_fun e.fderiv_eq _

theorem dir_lift {f : RF} {x : E3} (h : DifferentiableAt ℝ f x) (v : E3) :
    fderiv ℝ (liftR f) x v = ↑(fderiv ℝ f x v) := by
  change fderiv ℝ (Complex.ofRealCLM ∘ f) x v = _
  rw [fderiv_comp x Complex.ofRealCLM.differentiableAt h,ContinuousLinearMap.fderiv]
  rfl

theorem Order.pd (h : Order b A n f) (s : Inputs b A) (i : Fin 3) :
    Order b A (n+1) (act (unit i) f) := by
  induction h with
  | zero =>
    apply Order.zero.eq
    exact Eventually.of_forall fun _ _ => by simp [act,D]
  | jet l k p =>
    apply (Order.jet (i::l) k (by simp [p])).eq
    filter_upwards [s.pds_sm l k] with x hx z
    exact (dir_lift ((hx z).differentiableAt (by simp)) _).symm
  | sub hf hg u v =>
    apply (u.sub v).eq
    filter_upwards [hf.sm s,hg.sm s] with x hx kx z
    simp only [act,D,Pi.sub_apply,fderiv_sub ((hx z).differentiableAt (by simp))
      ((kx z).differentiableAt (by simp)),sub_apply]
  | mul hf t u =>
    apply ((u.mul t).add ((hf.up (Nat.le_succ _)).mul (t.dir (Sm.unit i)))).eq
    filter_upwards [hf.sm s,t] with x hx kx z
    simp only [act,D,Pi.add_apply,Pi.mul_apply,fixed,fderiv_mul (kx.differentiableAt (by simp))
      ((hx z).differentiableAt (by simp)),add_apply,smul_apply,smul_eq_mul]
    ring
  | eq _ e u => exact u.eq (e.dir _)

theorem Order.dir (h : Order b A n f) (s : Inputs b A) (d : Sm b X) :
    Order b A (n+1) (act X f) := by
  have e (i : Fin 3) := (h.pd s i).mul (d.coord i).complex
  apply (((e 0).add (e 1)).add (e 2)).eq
  refine Eventually.of_forall fun x z => ?_
  change _ = fderiv ℝ (f z) x (X x)
  conv_rhs => rw [E3.eq_sum_single (X x),map_add,map_add,map_smul,map_smul,map_smul]
  simp only [Complex.real_smul,Pi.add_apply,Pi.mul_apply]
  rfl

end
end QS.CoreZero.Elim
