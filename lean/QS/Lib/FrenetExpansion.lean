module

public import QS.Data.FrenetJetExpansion
public import QS.Lib.FrenetRows
public import QS.Lib.CertRegularDerivative
import QS.Lib.CertTwistedSubstitution
import Mathlib.Tactic.IntervalCases

/-! Integer polynomials for four times the two twisted Frenet jets. The
derivative table uses only the actual derivation at the field-valued point. -/

@[expose] public section
namespace QS.TStar.Frenet.Expansion
open Cert Cert.Place Cert.ChartRowCert

def jet (b : Bool) (n : ℕ) := if b then dJet n else cJet n

noncomputable def step (b : Bool) (n : ℕ) : Bool := Id.run do
  let some d := coeffDerivative [] derivatives ⟨jet b n,1⟩ | return false
  return d.den == 1 && checkSum [([(1,0)],d.num),
    (if b then spinShift else negP spinShift,jet b n),([(-1,0)],jet b (n+1))]

private theorem steps (b : Bool) (n : ℕ) (hn : n < 6) : step b n = true := by
  cases b <;> interval_cases n <;> decide +kernel

variable {F : Type} [Field F] [Algebra ℂ F] [CharZero F]

def Motion (δ : Derivation ℂ F F) (x : ℕ → F) : Prop :=
  (∀ j ≥ derivatives.length, δ (x j) = 0) ∧
  ∀ j u, derivatives[j]? = some (some u) → 0 < u.den ∧ δ (x j) = u.value x

theorem jet_step (δ : Derivation ℂ F F) (x : ℕ → F) (hm : Motion δ x)
    (b : Bool) (n : ℕ) (hn : n < 6) :
    eval x (jet b (n+1)) = δ (eval x (jet b n)) +
      (if b then eval x spinShift else -(eval x spinShift)) * eval x (jet b n) := by
  have hs := steps b n hn
  unfold step at hs
  split at hs
  · rename_i d hd
    obtain ⟨hden,hcheck⟩ := Bool.and_eq_true_iff.mp hs
    have h := (coeffDerivative_spec δ x (ps := []) (by simp) (by simp) hm.1 hm.2
      (show 0 < (⟨jet b n,1⟩ : Cert.Place.Poly).den from Nat.zero_lt_one) hd).2
    simp only [Cert.Place.Poly.value,beq_iff_eq.mp hden,Nat.cast_one,div_one] at h
    have e := checkSum_sound x _ hcheck
    cases b <;> simp [h,eval_negP,mono_zero] at e ⊢ <;> linear_combination -e
  · contradiction

/-- Raw slot i has numerator `image i` after multiplying by
`den i * t^(off i)`. The normalized jets carry the uniform denominator four. -/
def den (i : ℕ) : ℕ := if i < 20 then 1 else 4
def off (i : ℕ) : ℕ := if i = 2 ∨ i = 6 ∨ (20 ≤ i ∧ i % 2 = 1) then 1 else 0

noncomputable def image : ℕ → CPoly
  | 0 | 1 | 2 | 3 => Branch.one
  | 4 => Branch.coord 0
  | 5 => addP (Branch.coord 2) [(1,256^6+1)]
  | 6 => addP (Branch.coord 2) [(-1,256^6+1)]
  | 7 => Branch.coord 5
  | i+8 =>
    if i < 12 then Branch.coord (19+i) else
      let j := i-12
      if j%2 = 0 then shiftP 1 1 (cJet (j/2)) else dJet (j/2)

noncomputable def rel (i : ℕ) : CPoly := if i < 34 then addP [(den i,off i+256^(31+i))] (negP (image i)) else []

def ambient (x v : ℕ → F) (j : ℕ) : F := if j < 31 then x j else v (j-31)

private theorem image_bound (i : ℕ) (hi : i < 34) : (image i).all (fun t => t.2 < 256^31) = true := by
  interval_cases i <;> decide +kernel

theorem rel_vanish (x v : ℕ → F) (h : ∀ i < 34, eval x (image i) = (den i : F)*x 0^(off i)*v i)
    (i : ℕ) : eval (ambient x v) (rel i) = 0 := by
  by_cases hi : i < 34
  swap
  · simp [rel,hi]
  let y := ambient x v
  have hb : digit (off i) (31+i) < 255 := by
    unfold off; split <;> simp [digit_eq_zero_of_lt_pow (m := 1) (i := 31+i) (by
      exact lt_of_lt_of_le (by decide : 1 < 256^31) (Nat.pow_le_pow_right (by decide) (by omega))),digit_zero_left]
  have ha : mono y (off i) = x 0^(off i) := by
    unfold off; split
    · rw [pow_one,show mono y 1 = y 0 from mono_unit y 0]; rfl
    · rw [pow_zero,mono_zero]
  have he := eval_eq_of_bound y x 31 (image i) (fun j hj => if_pos hj) (image_bound i hi)
  change eval y (rel i) = _
  simp only [rel,hi,ite_true,eval_addP,eval_negP,eval_cons,eval_nil,Int.cast_natCast,add_zero,
    mono_add_unit y _ _ hb,he,h i hi,ha]
  rw [show y (31+i) = v i by simp [y,ambient]]
  ring

end QS.TStar.Frenet.Expansion
