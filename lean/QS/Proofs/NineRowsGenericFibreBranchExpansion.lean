module

public import QS.Proofs.NineRowsGenericFibreBranchProgram
import QS.Lib.CertSum
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases

/-! Termwise reading of the two fourth-order slope substitutions. The
upper thirteen profile bytes are copied without expansion. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place Cert.BranchRank TStar.Grading
noncomputable section

theorem mono_split_prefix {A : Type} [CommMonoid A] (x : ℕ → A) (n m : ℕ) :
    mono x m = (∏ j : Fin n, x j ^ digit m j) * mono (fun j => x (j+n)) (m/256^n) := by
  induction n generalizing x m with
  | zero => simp
  | succ n ih =>
    rw [ChartCalc.Expr.mono_uncons x m,ih (fun j => x (j+1)) (m/256),Fin.prod_univ_succ]
    simp only [Fin.val_zero,Fin.val_succ,digit_succ,digit_zero,Nat.div_div_eq_div_mul,
      pow_succ',Nat.add_assoc,mul_assoc]

def branchTau {A : Type} [CommMonoid A] (x : ℕ → A) := x 3*x 4*x 5

def branchLetters {A : Type} [CommMonoid A] (b : SlopeCentre) (x : ℕ → A) (e : A) : ℕ → A
  | 0 => x 3
  | 1 => x 4
  | 2 => x 5
  | 3 => branchTau x ^ 4 * x 0
  | 4 => match b with | .u => 1 | .v => branchTau x ^ 4 * x 1
  | 5 => match b with | .u => branchTau x ^ 4 * x 1 | .v => 1
  | 6 => branchTau x ^ 4 * e
  | 7 => 1
  | n+8 => x (n+6)

def branchHom {A : Type} [CommMonoid A] (x : ℕ → A) := (branchTau x ^ 4 * branchTau x ^ 4)*x 2

def branchPosFactor {A : Type} [CommMonoid A] (b : SlopeCentre) (i : Fin 9) (x : ℕ → A) (m : ℕ) :=
  x 3^(digit m 0+positionShift b i m)*x 4^(digit m 1+positionShift b i m)*x 5^(digit m 2+positionShift b i m)*
  mono (fun j => x (j+6)) (m/256^8)

theorem branch_term_value {A : Type} [CommMonoid A] (b : SlopeCentre) (i : Fin 9) (x : ℕ → A) (e : A) (m : ℕ) :
    mono (branchLetters b x e) m * branchHom x ^ localH i m =
      (x 0^digit m 3 * x 1^otherExponent b m * x 2^localH i m * e^digit m 6) * branchPosFactor b i x m := by
  rw [mono_split_prefix _ 8]
  cases b <;> simp [Fin.prod_univ_succ,branchLetters,branchHom,branchPosFactor,positionShift,branchOrd,
    branchTau,otherExponent,Nat.mul_add,pow_add,pow_mul,mul_pow] <;> ac_rfl

theorem branch_low_value {A : Type} [CommMonoid A] (b : SlopeCentre) (i : Fin 9) (x : ℕ → A) (m : ℕ)
    (h : branchCodeFits b i m = true) :
    mono x (branchCode b i m) = (x 0^digit m 3*x 1^otherExponent b m*x 2^localH i m)*branchPosFactor b i x m := by
  obtain ⟨hb,hx⟩ := Bool.and_eq_true_iff.mp h
  have he (j : Fin 6) : digit (branchLowCode b i m) j = branchExps b i m (j.castLE (by decide)) :=
    beq_iff_eq.mp (List.all_eq_true.mp hx j (List.mem_finRange j))
  rw [branchCode,mono_append_code _ _ _ _ (of_decide_eq_true hb),mono_fin _ (of_decide_eq_true hb : branchLowCode b i m < 256^6)]
  simp only [he,Fin.prod_univ_succ,Fin.val_zero,Fin.val_succ,Fin.coe_castLE,branchExps]
  unfold branchPosFactor
  ac_rfl

theorem branch_term_small {A : Type} [CommMonoid A] (b : SlopeCentre) (i : Fin 9) (x : ℕ → A) (e : A)
    (t : ℤ × ℕ) (ht : t ∈ storedRow i) (h : branchOrd b i t.2 ≤ 4) :
    mono (branchLetters b x e) t.2 * branchHom x^localH i t.2 = mono x (branchCode b i t.2)*e^digit t.2 6 := by
  have H := List.all_eq_true.mp (branch_code_fits b i) t ht
  simp only [if_pos h] at H
  rw [branch_term_value,branch_low_value b i x _ H]
  ac_rfl

theorem branch_term_large {A : Type} [CommRing A] (b : SlopeCentre) (i : Fin 9) (x : ℕ → A) (e : A)
    (M : Ideal A) (hM : M^5=⊥) (hx : ∀ j < 3, x j ∈ M) (he : e ∈ M)
    (m : ℕ) (hm : 4 < branchOrd b i m) :
    mono (branchLetters b x e) m * branchHom x^localH i m = 0 := by
  have h1 := Ideal.pow_mem_pow (hx 0 (by decide)) (digit m 3)
  have h2 := Ideal.pow_mem_pow (hx 1 (by decide)) (otherExponent b m)
  have h3 := Ideal.pow_mem_pow (hx 2 (by decide)) (localH i m)
  have h4 := Ideal.pow_mem_pow he (digit m 6)
  have h := Ideal.mul_mem_mul (Ideal.mul_mem_mul (Ideal.mul_mem_mul h1 h2) h3) h4
  rw [← pow_add,← pow_add,← pow_add] at h
  have hz := Ideal.pow_le_pow_right (show 5≤branchOrd b i m from hm) h
  rw [hM,Ideal.mem_bot] at hz
  rw [branch_term_value,hz,zero_mul]

end
end QS.NineRowsGenericFibreProof
