module

public import QS.Defs.CertPlaceMeaning
public import QS.Lib.CertPlaceArithmetic
import QS.Lib.CertChart
import QS.Lib.CertTwistedSubstitution
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Ring

/-! The exponent vector represented by a code and the linearity of Laurent normalization. -/

public section
namespace QS.Cert.Place

open MvPolynomial
noncomputable section

@[expose] def codeExps (n m : ℕ) : Fin n →₀ ℕ := Finsupp.equivFunOnFinite.symm fun i => digit m i
@[expose] def polyLetters (n : ℕ) (j : ℕ) : MvPolynomial (Fin n) ℚ :=
  if h : j < n then X ⟨j,h⟩ else 1

theorem mono_polyLetters (n m : ℕ) : mono (polyLetters n) m = monomial (codeExps n m) 1 := by
  classical
  rw [mono_eq_prod _ (le_max_left m n), monomial_eq, map_one, one_mul,
    Finsupp.prod_fintype _ _ (by simp)]
  rw [Finset.prod_of_injOn (fun i : Fin n => i.val) (s := Finset.univ)
    (t := Finset.range (max m n))]
  · exact Fin.val_injective.injOn
  · intro i _; exact Finset.mem_range.mpr (i.isLt.trans_le (le_max_right ..))
  · intro i hi h
    have hn : ¬ i < n := fun hn => h ⟨⟨i,hn⟩, by simp, rfl⟩
    simp [polyLetters, hn]
  · intro i _; simp [polyLetters, codeExps]

theorem ordinary_as_qeval {n : ℕ} {p : Poly} (h : p.valid n = true) :
    p.ordinary n = p.qeval (polyLetters n) := by
  have hs : Branch.inScope n p.num = true := (Bool.and_eq_true_iff.mp h).2
  unfold Poly.ordinary Poly.qeval eval
  congr 1
  congr 1
  apply List.map_congr_left
  intro t ht
  rw [mono_eq_prod_of_lt _ (termsFit_spec hs t ht).2.1,
    mono_eq_prod_of_lt _ (termsFit_spec hs t ht).2.1]
  congr 1
  apply Finset.prod_congr rfl
  intro i hi
  simp [polyLetters, Finset.mem_range.mp hi]

theorem weight_code (ws : List ℤ) (m : ℕ) :
    Finsupp.weight ws.get (codeExps ws.length m) = Branch.weight ws m := by
  rw [Finsupp.weight_eq_sum]
  change (∑ i : Fin ws.length, digit m i.val • ws.get i) = _
  induction ws generalizing m with
  | nil => simp [Branch.weight]
  | cons w ws ih =>
    change (∑ i : Fin (ws.length+1), digit m i.val • (w :: ws).get i) = _
    rw [Fin.sum_univ_succ]
    change _ + _ = w * ↑(m % 256) + Branch.weight ws (m / 256)
    rw [← ih]
    simp [digit_succ, digit_zero, nsmul_eq_mul, mul_comm]

private theorem digits_ext {n m k : ℕ} (hm : m < 256^n) (hk : k < 256^n)
    (hd : ∀ i < n, digit m i = digit k i) : m = k := by
  induction n generalizing m k with
  | zero => simp at hm hk; omega
  | succ n ih =>
    rw [pow_succ] at hm hk
    have he := ih (Nat.div_lt_of_lt_mul (by simpa [Nat.mul_comm] using hm))
      (Nat.div_lt_of_lt_mul (by simpa [Nat.mul_comm] using hk))
      (fun i hi => by rw [← digit_succ, ← digit_succ]; exact hd _ (by omega))
    have h0 := hd 0 (by omega)
    simp only [digit_zero] at h0
    omega

theorem codeExps_inj {n m k : ℕ} (hm : m < 256^n) (hk : k < 256^n)
    (he : codeExps n m = codeExps n k) : m = k :=
  digits_ext hm hk (fun i hi => congrArg (fun a : Fin n →₀ ℕ => a ⟨i,hi⟩) he)

@[expose] def normalizedExps {n : ℕ} (ps : Pairs) (a : Fin n →₀ ℕ) : Fin n →₀ ℕ :=
  Finsupp.equivFunOnFinite.symm fun i : Fin n =>
    match (ps ++ ps.map Prod.swap).lookup i.val with
    | some j => if h : j < n then a i - a ⟨j,h⟩ else a i
    | none => a i

@[expose] def normalLinear {n : ℕ} (ps : Pairs) : MvPolynomial (Fin n) ℚ →ₗ[ℚ] MvPolynomial (Fin n) ℚ :=
  Finsupp.lsum ℚ (fun a => monomial (normalizedExps ps a)) ∘ₗ
    (AddMonoidAlgebra.coeffLinearEquiv ℚ).toLinearMap

theorem normalForm_add {n : ℕ} (ps : Pairs) (p q : MvPolynomial (Fin n) ℚ) :
    normalForm ps (p + q) = normalForm ps p + normalForm ps q :=
  (normalLinear ps).map_add p q

theorem normalForm_C_mul {n : ℕ} (ps : Pairs) (c : ℚ) (p : MvPolynomial (Fin n) ℚ) :
    normalForm ps (C c * p) = C c * normalForm ps p := by
  rw [C_mul', C_mul']
  exact (normalLinear ps).map_smul c p

theorem normalForm_monomial {n : ℕ} (ps : Pairs) (a : Fin n →₀ ℕ) (r : ℚ) :
    normalForm ps (monomial a r) = monomial (normalizedExps ps a) r :=
  sum_monomial_eq (map_zero _)

end
end QS.Cert.Place
