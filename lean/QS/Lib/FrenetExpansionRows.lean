module

public import QS.Lib.FrenetExpansion
public import QS.Data.JetRowsW5

@[expose] public section
namespace QS.TStar.Frenet.Expansion
open Cert Cert.ChartRowCert

/-- In the unit frame the factor converting W₂₁ to the weight of W₁₂ is t
(raw slot 4). Thus both polarized rows have integral t powers. -/
noncomputable def mixedRaw (difference : Bool) : CPoly :=
  addP (if difference then negP JetRows.W12 else JetRows.W12) (shiftP 1 (256^4) JetRows.W21)

theorem mixedRaw_zero {F : Type} [Field F] (v : ℕ → F)
    (h₁ : eval v JetRows.W12 = 0) (h₂ : eval v JetRows.W21 = 0) (b : Bool) :
    eval v (mixedRaw b) = 0 := by
  have h := eval_shift_checked v (256^4) JetRows.W21 (by decide +kernel)
  cases b <;> simp only [mixedRaw,Bool.false_eq_true,ite_false,ite_true,eval_addP,eval_negP,h,h₁,h₂,mul_zero,neg_zero,zero_add]

/-- The checked expansion is a necessary equation at any zero of the raw row. -/
theorem expanded_zero {F : Type} [Field F] [Algebra ℂ F] [CharZero F]
    (x v : ℕ → F) (h : ∀ i < 34, eval x (image i) = (den i : F)*x 0^(off i)*v i)
    (raw out : CPoly) (cs : List (CPoly × ℕ)) (D S : ℕ)
    (hw : divisionCheck 31 D S 1 0 Expansion.rel raw out cs = true)
    (hb : out.all (fun t => t.2 < 256^31) = true) (hz : eval v raw = 0) : eval x out = 0 := by
  have e := division_sound (Expansion.ambient x v) (rel_vanish x v h) hw
  rw [show (fun i => Expansion.ambient x v (31+i)) = v by funext i; simp [Expansion.ambient],
    hz, mul_zero, mono_zero, Int.cast_one, one_mul, one_mul] at e
  exact (eval_eq_of_bound _ x _ _ (fun j hj => if_pos hj) hb).symm.trans e.symm

end QS.TStar.Frenet.Expansion
