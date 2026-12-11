module

public import QS.Lib.ChartExpressions
public import QS.Lib.RegularPlaceResidue
import Mathlib.RingTheory.Derivation.Basic
import Mathlib.Tactic.Ring

/-! Terms containing enough small factors disappear in a valuation quotient.
The cutoff is a valuation, allowing two small parameters of different orders. -/
@[expose] public section
namespace QS.TStar

variable {F : Type} [Field F] {ν : AddValuation F (WithTop ℤ)}

def cutoffIdeal (ν : AddValuation F (WithTop ℤ)) (v : WithTop ℤ) : Ideal (valRing ν) where
  carrier := {x | v ≤ ν (x : F)}
  zero_mem' := by simp
  add_mem' := fun ha hb => ν.map_le_add ha hb
  smul_mem' := by
    intro c a ha
    change _ ≤ ν ((c : F)*(a : F))
    rw [ν.map_mul]
    exact ha.trans (le_add_of_nonneg_left ((mem_valRing _ _).mp c.2))

noncomputable abbrev cutMap (ν : AddValuation F (WithTop ℤ)) (v : WithTop ℤ) :=
  Ideal.Quotient.mk (cutoffIdeal ν v)

theorem cut_zero_iff (v : WithTop ℤ) (f : valRing ν) : cutMap ν v f = 0 ↔ v ≤ ν (f : F) :=
  Ideal.Quotient.eq_zero_iff_mem

variable [Algebra ℂ F]

theorem deriv_preserves_cut (hp : IsPlace ν) {δ : Derivation ℂ F F} (hr : IsDRegular ν δ) (f : F) :
    ν f ≤ ν (δ f) := by
  obtain ⟨z,hz⟩ := hp.normalized
  simpa using ((isDRegular_iff_hasShift_zero hz δ).mp hr) f

theorem cut_derivation (hp : IsPlace ν) {δ : Derivation ℂ F F} (hr : IsDRegular ν δ) (v : WithTop ℤ) :
    ∃ D : Derivation ℤ _ _, ∀ f, D (cutMap ν v f) = cutMap ν v (derivValRing δ hr f) := by
  let f := (cutMap ν v).toIntAlgHom
  have surj : Function.Surjective f := Ideal.Quotient.mk_surjective
  have h (a : valRing ν) (ha : f a = 0) : f (derivValRing δ hr a) = 0 :=
    (cut_zero_iff ..).mpr (((cut_zero_iff ..).mp ha).trans (deriv_preserves_cut hp hr a))
  exact ⟨Derivation.liftOfSurjective surj (d := derivValRing δ hr) h,Derivation.liftOfSurjective_apply surj h⟩

namespace WeightedCut
open Cert

def degree (w : ℕ → Bool) (i : ℕ) : ℕ → ℕ → ℕ
  | 0, _ => 0
  | k+1, m => (if w i then m%256 else 0) + degree w (i+1) k (m/256)

def low (w : ℕ → Bool) (k n : ℕ) (p : CPoly) : CPoly :=
  p.filter fun t => degree w 0 k t.2 < n

private theorem mono_bound (w : ℕ → Bool) (u : ℕ → valRing ν) {v : WithTop ℤ}
    (hw : ∀ i, w i = true → v ≤ ν (u i : F)) (i k m : ℕ) :
    degree w i k m • v ≤ ν (mono (fun j => (u (i+j) : F)) m) := by
  induction k generalizing i m with
  | zero =>
    change 0 • v ≤ _
    rw [zero_smul]
    have he : ((mono (fun j => u (i+j)) m : valRing ν) : F) = mono (fun j => (u (i+j) : F)) m := by simp [mono]
    rw [← he]; exact (mem_valRing _ _).mp (mono (fun j => u (i+j)) m).2
  | succ k ih =>
    rw [degree,add_nsmul,ChartCalc.Expr.mono_uncons,ν.map_mul,ν.map_pow]
    simp only [Nat.add_zero]
    apply add_le_add
    · cases hi : w i
      · simp only [Bool.false_eq_true,ite_false,zero_smul]; exact nsmul_nonneg ((mem_valRing _ _).mp (u i).2) _
      · exact nsmul_le_nsmul_right (hw i hi) _
    · have he : (fun j => (u (i+(j+1)) : F)) = fun j => (u (i+1+j) : F) := by
        funext j; rw [show i+(j+1) = i+1+j by omega]
      rw [he]
      apply ih

theorem low_spec (w : ℕ → Bool) (u : ℕ → valRing ν) {v : WithTop ℤ} (hv : 0 ≤ v)
    (hw : ∀ i, w i = true → v ≤ ν (u i : F)) (k n : ℕ) (p : CPoly) :
    let q := cutMap ν (n • v)
    eval (fun j => q (u j)) (low w k n p) = eval (fun j => q (u j)) p := by
  let q := cutMap ν (n • v)
  induction p with
  | nil => rfl
  | cons t p ih =>
    obtain ⟨a,m⟩ := t
    dsimp only at ih ⊢
    by_cases he : degree w 0 k m < n
    · simpa [low,he,eval_cons] using congrArg (fun b => (a : _) * mono (fun j => q (u j)) m + b) ih
    · have hb := (nsmul_le_nsmul_left hv (le_of_not_gt he)).trans (mono_bound w u hw 0 k m)
      have hz : q (mono u m) = 0 := (cut_zero_iff ..).mpr (by simpa [mono] using hb)
      have hm : mono (fun j => q (u j)) m = 0 := by simpa [mono] using hz
      simpa [low,he,eval_cons,hm,q] using ih

end WeightedCut
end QS.TStar
