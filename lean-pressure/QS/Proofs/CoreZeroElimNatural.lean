module

public import QS.Proofs.CoreZeroElimBounds
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Analysis.Calculus.FDeriv.CompCLM

/-! Covariance calculus with a finite budget of derivatives of K. There is no inverse of any function except a unit along the entire core. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {n m : ℕ} {f g : C} {X : VF}

/-- Naturality as needed here. Derivatives through n of the departure
of K from any frozen fit pay for the angular derivative of the scalar. -/
structure Natural (b : Background) (n : ℕ) (f : C) : Prop where
  sm : Sm b f
  rate : Error b n (fixed (D b.K f))

abbrev Regular (b : Background) := Natural b 12

def UnitAt (b : Background) (f : C) := ∀ x ∈ b.Γ, f x ≠ 0
def Vanishes (b : Background) (f : C) := ∀ x ∈ b.Γ, f x = 0

theorem UnitAt.near (p : UnitAt b f) (s : Sm b f) :
    ∀ᶠ x in 𝓝ˢ b.Γ, f x ≠ 0 :=
  eventually_nhdsSet_iff_forall.mpr fun x hx =>
    (core s hx).continuousAt.eventually_ne (p x hx)

theorem UnitAt.mul (p : UnitAt b f) (q : UnitAt b g) : UnitAt b (f*g) :=
  fun x hx => mul_ne_zero (p x hx) (q x hx)

theorem UnitAt.inv (p : UnitAt b f) : UnitAt b (f⁻¹) :=
  fun x hx => inv_ne_zero (p x hx)

theorem Sm.df (s : Sm b f) : ∀ᶠ x in 𝓝ˢ b.Γ, DifferentiableAt ℝ f x :=
  s.mono fun _ h => h.differentiableAt (by simp)

theorem diff_mul {x : E3} (p : DifferentiableAt ℝ f x) (q : DifferentiableAt ℝ g x) (u) :
    fderiv ℝ (f*g) x u = f x * fderiv ℝ g x u + g x * fderiv ℝ f x u := by
  rw [fderiv_mul p q]
  simp

namespace Natural

theorem up (p : Natural b n f) (e : n ≤ m) : Natural b m f :=
  ⟨p.sm,p.rate.up e⟩

theorem const (a : ℂ) : Natural b n (fun _ => a) := by
  refine ⟨Sm.cnst _,Order.zero.eq ?_⟩
  exact Eventually.of_forall fun _ _ => by simp [D,fixed]

theorem zero : Natural b n 0 := const 0
theorem one : Natural b n 1 := const 1
theorem i : Natural b n (fun _ => Complex.I) := const _

theorem add (p : Natural b n f) (q : Natural b n g) : Natural b n (f+g) := by
  refine ⟨p.sm.add q.sm,(p.rate.add q.rate).eq ?_⟩
  filter_upwards [p.sm.df,q.sm.df] with x hx kx z
  simp only [fixed,D,Pi.add_apply,fderiv_add hx kx,add_apply]

theorem sub (p : Natural b n f) (q : Natural b n g) : Natural b n (f-g) := by
  refine ⟨p.sm.sub q.sm,(p.rate.sub q.rate).eq ?_⟩
  filter_upwards [p.sm.df,q.sm.df] with x hx kx z
  simp only [fixed,D,Pi.sub_apply,fderiv_sub hx kx,sub_apply]

theorem neg (p : Natural b n f) : Natural b n (-f) := by
  simpa only [zero_sub] using zero.sub p

theorem mul (p : Natural b n f) (q : Natural b n g) : Natural b n (f*g) := by
  refine ⟨p.sm.mul q.sm,((q.rate.mul p.sm).add (p.rate.mul q.sm)).eq ?_⟩
  filter_upwards [p.sm.df,q.sm.df] with x hx kx z
  exact (diff_mul hx kx _).symm

theorem inv (p : Natural b n f) (e : UnitAt b f) : Natural b n (f⁻¹) := by
  have s := p.sm.inv e
  refine ⟨s,((p.rate.mul (s.mul s)).neg).eq ?_⟩
  filter_upwards [p.sm.df,s.df,near (e.near p.sm)] with x hx kx ne z
  have h : f*f⁻¹ =ᶠ[𝓝 x] fun _ => (1 : ℂ) := ne.mono fun _ q => mul_inv_cancel₀ q
  have k := diff_mul hx kx (b.K x)
  rw [h.fderiv_eq,fderiv_const_apply,zero_apply,Pi.inv_apply] at k
  change -((f x)⁻¹ * (f x)⁻¹ * fderiv ℝ f x (b.K x)) = fderiv ℝ (f⁻¹) x (b.K x)
  have nz := ne.self_of_nhds
  apply mul_left_cancel₀ nz
  have e := eq_neg_of_add_eq_zero_left k.symm
  rw [e, mul_neg, ← mul_assoc, ← mul_assoc, mul_inv_cancel₀ nz, one_mul]

theorem eq (p : Natural b n f) (e : f =ᶠ[𝓝ˢ b.Γ] g) : Natural b n g := by
  constructor
  · filter_upwards [p.sm,near e] with x hx ex
    exact hx.congr_of_eventuallyEq (show f =ᶠ[𝓝 x] g from ex).symm
  exact p.rate.eq ((show Same b (fixed f) (fixed g) from e.mono fun _ t _ => t).dir _)

end Natural

/-- A one-form also varies in its test slot. -/
def lie (b : Background) (w : Form) (u x : E3) :=
  fderiv ℝ w x (b.K x) u + w x (fderiv ℝ b.K x u)

structure Equivariant (b : Background) (w : Form) : Prop where
  sm : Sm b w
  rate : ∀ u, Error b 12 (fixed (lie b w u))

variable {w v : Form}

def times (a : C) (w : Form) : Form := fun x => a x • w x

theorem Sm.times (p : Sm b f) (q : Sm b w) : Sm b (times f w) :=
  (p.and q).mono fun _ t => t.1.smul t.2

theorem Equivariant.add (p : Equivariant b w) (q : Equivariant b v) :
    Equivariant b (w+v) := by
  refine ⟨p.sm.add q.sm,fun u => ((p.rate u).add (q.rate u)).eq ?_⟩
  filter_upwards [p.sm,q.sm] with x hx kx z
  simp only [fixed,lie,Pi.add_apply,fderiv_add (hx.differentiableAt (by simp))
    (kx.differentiableAt (by simp)),add_apply]
  ring

theorem Equivariant.times (p : Equivariant b w) (q : Regular b f) :
    Equivariant b (times f w) := by
  refine ⟨q.sm.times p.sm,fun u => (((p.rate u).mul q.sm).add
    (q.rate.mul (a := fun x => w x u) (p.sm.mono fun _ h => h.clm_apply contDiffAt_const))).eq ?_⟩
  filter_upwards [p.sm,q.sm.df] with x hx kx z
  unfold Elim.times
  simp only [fixed,lie,Pi.add_apply,Pi.mul_apply,D,
    fderiv_fun_smul kx (hx.differentiableAt (by simp)),add_apply,smul_apply,smul_eq_mul,
    ContinuousLinearMap.smulRight_apply]
  ring

end
end QS.CoreZero.Elim
