module

public import QS.Lib.DirectionalJets
public import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.ContDiff.Operations

/-! A differential polynomial can be repeatedly differentiated by giving the derivative
of each letter. A letter may stand for a mixed derivative of a field or profile. -/

@[expose] public section

namespace QS.DirectionalJets

inductive JetPoly (α : Type*) where
  | coeff (c : ℚ)
  | atom (i : α)
  | add (a b : JetPoly α)
  | mul (a b : JetPoly α)
  | neg (a : JetPoly α)

namespace JetPoly

variable {α : Type*}

instance : Add (JetPoly α) := ⟨.add⟩
instance : Mul (JetPoly α) := ⟨.mul⟩
instance : Neg (JetPoly α) := ⟨.neg⟩
instance : Sub (JetPoly α) := ⟨fun a b => a + -b⟩
instance (n : ℕ) : OfNat (JetPoly α) n := ⟨.coeff n⟩

def value {F : Type*} [Field F] [CharZero F] (x : α → F) : JetPoly α → F
  | .coeff c => c
  | .atom i => x i
  | .add a b => value x a + value x b
  | .mul a b => value x a * value x b
  | .neg a => -value x a

section
variable {R : Type*} [Field R] [CharZero R] (x : α → R)
@[simp] theorem value_add (a b : JetPoly α) : (a+b).value x = a.value x + b.value x := rfl
@[simp] theorem value_mul (a b : JetPoly α) : (a*b).value x = a.value x * b.value x := rfl
@[simp] theorem value_sub (a b : JetPoly α) : (a-b).value x = a.value x - b.value x := (sub_eq_add_neg ..).symm
@[simp] theorem value_neg (a : JetPoly α) : (-a).value x = -a.value x := rfl
@[simp] theorem value_nat (n : ℕ) : (OfNat.ofNat n : JetPoly α).value x = (n : R) := Rat.cast_natCast n
end

def diff (shift : α → JetPoly α) : JetPoly α → JetPoly α
  | .coeff _ => 0
  | .atom i => shift i
  | .add a b => diff shift a + diff shift b
  | .mul a b => diff shift a * b + a * diff shift b
  | .neg a => -diff shift a

@[simp] theorem diff_add (σ : α → JetPoly α) (a b : JetPoly α) : (a+b).diff σ = a.diff σ + b.diff σ := rfl
@[simp] theorem diff_mul (σ : α → JetPoly α) (a b : JetPoly α) : (a*b).diff σ = a.diff σ * b + a * b.diff σ := rfl
@[simp] theorem diff_neg (σ : α → JetPoly α) (a : JetPoly α) : (-a).diff σ = -(a.diff σ) := rfl
@[simp] theorem diff_sub (σ : α → JetPoly α) (a b : JetPoly α) : (a-b).diff σ = a.diff σ - b.diff σ := rfl

open scoped ContDiff Topology

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [RCLike F]
variable {x : E} {A : α → E → F}

noncomputable def evalFun (A : α → E → F) (e : JetPoly α) (y : E) := e.value (fun i => A i y)

theorem hasDerivAt {A : α → ℝ → F} {x : ℝ} {shift : α → JetPoly α}
    (hA : ∀ i, HasDerivAt (A i) ((shift i).value (fun j => A j x)) x) (e : JetPoly α) :
    HasDerivAt (evalFun A e) ((diff shift e).value (fun j => A j x)) x := by
  induction e with
  | coeff c =>
    change HasDerivAt (fun _ => (c : F)) ((0 : ℚ) : F) x
    simpa using hasDerivAt_const x (c : F)
  | atom i => exact hA i
  | add a b ha hb => exact ha.add hb
  | mul a b ha hb => exact ha.mul hb
  | neg a ha => exact ha.neg

theorem smooth (hA : ∀ i, ContDiffAt ℝ ∞ (A i) x) (e : JetPoly α) :
    ContDiffAt ℝ ∞ (evalFun A e) x := by
  induction e with
  | coeff => exact contDiffAt_const
  | atom i => exact hA i
  | add _ _ ha hb => exact ha.add hb
  | mul _ _ ha hb => exact ha.mul hb
  | neg _ ha => exact ha.neg

/-- Only eventual differentiability of the finitely many letters of the expression is
needed. The derivative laws then hold as germs, so they may be differentiated again. -/
theorem dir_eval {v : E} {shift : α → JetPoly α}
    (hd : ∀ i, ContDiffAt ℝ ∞ (A i) x)
    (hshift : ∀ i, dir v (A i) =ᶠ[nhds x] evalFun A (shift i)) (e : JetPoly α) :
    dir v (evalFun A e) =ᶠ[nhds x] evalFun A (diff shift e) := by
  have reg (a : JetPoly α) : ∀ᶠ y in nhds x, DifferentiableAt ℝ (evalFun A a) y :=
    (((smooth hd a).of_le (m := 1) (by simp)).eventually (by simp)).mono fun _ hy => hy.differentiableAt (by simp)
  induction e with
  | coeff c => exact Filter.Eventually.of_forall (fun y => by
      change fderiv ℝ (fun _ : E => (c : F)) y v = ((0 : ℚ) : F)
      simp)
  | atom i => exact hshift i
  | add a b ha hb =>
    filter_upwards [reg a,reg b,ha,hb] with y hda hdb ea eb
    change fderiv ℝ (fun z => evalFun A a z + evalFun A b z) y v = _ + _
    rw [fderiv_fun_add hda hdb]
    exact congrArg₂ (· + ·) ea eb
  | neg a ha =>
    filter_upwards [ha] with y ea
    change fderiv ℝ (fun z => -evalFun A a z) y v = -_
    simp only [fderiv_fun_neg,ContinuousLinearMap.neg_apply]
    exact congrArg Neg.neg ea
  | mul a b ha hb =>
    filter_upwards [reg a,reg b,ha,hb] with y hda hdb ea eb
    change fderiv ℝ (fun z => evalFun A a z * evalFun A b z) y v = _ * _ + _ * _
    rw [fderiv_fun_mul hda hdb]
    simp only [ContinuousLinearMap.add_apply,ContinuousLinearMap.smul_apply,smul_eq_mul]
    change evalFun A a y * dir v (evalFun A b) y + evalFun A b y * dir v (evalFun A a) y = _ * _ + _ * _
    rw [ea,eb]
    unfold evalFun
    ring

theorem word_eval {δ : Type*} (v : δ → E) (shift : δ → α → JetPoly α)
    (hd : ∀ i, ContDiffAt ℝ ∞ (A i) x)
    (hs : ∀ d i, dir (v d) (A i) =ᶠ[nhds x] evalFun A (shift d i)) (ds : List δ) (e : JetPoly α) :
    word (ds.map v) (evalFun A e) =ᶠ[nhds x] evalFun A (ds.foldr (fun d a => diff (shift d) a) e) := by
  induction ds with
  | nil => exact Filter.EventuallyEq.rfl
  | cons d ds ih => exact (dir_congr ih (v d)).trans (dir_eval hd (hs d) _)

end JetPoly
end QS.DirectionalJets
