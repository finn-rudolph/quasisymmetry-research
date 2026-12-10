module

public import QS.Defs.CertLowDegreeIrred
public import Mathlib.Algebra.Polynomial.FieldDivision
import QS.Lib.CertChart
import QS.Lib.CertTwistedSubstitution
import QS.Lib.CertModTools

public section
namespace QS.Cert
open Polynomial

@[expose] noncomputable def oneLetterPoly (q : CPoly) : Polynomial ℤ :=
  (q.map fun t => Polynomial.monomial t.2 t.1).sum

theorem oneLetterPoly_map {R : Type} [CommRing R] {q : CPoly} (hs : Branch.inScope 1 q = true) :
    (oneLetterPoly q).map (Int.castRingHom R) = Cert.eval (fun _ => (X : Polynomial R)) q := by
  have hb : ∀ t ∈ q, t.2 < 256 := fun t ht => (Place.termsFit_spec hs t ht).2.1
  clear hs
  induction q with
  | nil => simp [oneLetterPoly]
  | cons t q ih =>
    have ht := hb t List.mem_cons_self
    have hmono := mono_eq_prod_of_lt (fun _ => (X : Polynomial R)) (N := 1) (by simpa using ht : t.2 < 256^1)
    simp only [oneLetterPoly, List.map_cons, List.sum_cons, Polynomial.map_add, map_monomial]
    rw [← show _ = (q.map fun t => Polynomial.monomial t.2 t.1).sum from (rfl : oneLetterPoly q = _),
      ih (fun u hu => hb u (.tail _ hu)), eval_cons, hmono]
    simp [digit_zero, Nat.mod_eq_of_lt ht, ← C_mul_X_pow_eq_monomial]

theorem oneLetterPoly_evalAt {q : CPoly} (hs : Branch.inScope 1 q = true) (a : ℕ) :
    (oneLetterPoly q).eval (a : ℤ) = evalAt [a] q := by
  have hb : ∀ t ∈ q, t.2 < 256 := fun t ht => (Place.termsFit_spec hs t ht).2.1
  clear hs
  induction q with
  | nil => simp [oneLetterPoly, evalAt]
  | cons t q ih =>
    change Polynomial.eval _ (monomial t.2 t.1 + oneLetterPoly q) =
      t.1 * (monoAt [a] t.2 : ℤ) + evalAt [a] q
    rw [eval_add, eval_monomial, ih (fun u hu => hb u (.tail _ hu))]
    simp [monoAt, Nat.mod_eq_of_lt (hb t List.mem_cons_self)]

private theorem before_last {q : CPoly} {t : ℤ × ℕ} {lo lim : ℕ}
    (hs : Branch.termsFit lim lo (q ++ [t]) = true) : ∀ u ∈ q, u.2 < t.2 := by
  induction q generalizing lo with
  | nil => simp
  | cons v q ih =>
    obtain ⟨c,m⟩ := v
    simp only [List.cons_append, Branch.termsFit, Bool.and_eq_true] at hs
    intro u hu
    rcases List.mem_cons.mp hu with rfl | hu
    · exact (Place.termsFit_spec hs.2 t (by simp)).1
    · exact ih hs.2 _ hu

private theorem coeff_zero_of_above {q : CPoly} {k : ℕ} (h : ∀ t ∈ q, t.2 < k) :
    (oneLetterPoly q).coeff k = 0 := by
  induction q with
  | nil => simp [oneLetterPoly]
  | cons t q ih =>
    change (monomial t.2 t.1 + oneLetterPoly q).coeff k = _
    rw [coeff_add, coeff_monomial_apply, ite_eq_right (h t List.mem_cons_self).ne, ih (fun u hu => h u (.tail _ hu)), zero_add]

theorem oneLetterPoly_last {q : CPoly} {lc : ℤ} {d : ℕ} (hs : Branch.inScope 1 q = true)
    (hh : q.getLast? = some (lc,d)) :
    (oneLetterPoly q).natDegree = d ∧ (oneLetterPoly q).leadingCoeff = lc := by
  obtain ⟨s, rfl⟩ := List.getLast?_eq_some_iff.mp hh
  have hb := before_last hs
  have hn := (Place.termsFit_spec hs (lc,d) (by simp)).2.2
  have hc : (oneLetterPoly (s ++ [(lc,d)])).coeff d = lc := by
    simp [oneLetterPoly]
    exact coeff_zero_of_above hb
  have hd : (oneLetterPoly (s ++ [(lc,d)])).natDegree = d := by
    apply natDegree_eq_of_le_of_coeff_ne_zero _ (by rwa [hc])
    apply natDegree_le_iff_coeff_eq_zero.mpr
    intro k hk
    apply coeff_zero_of_above
    intro t ht
    rcases List.mem_append.mp ht with h | h
    · exact (hb t h).trans hk
    · simpa [List.mem_singleton.mp h] using hk
  exact ⟨hd, by rwa [leadingCoeff, hd]⟩

end QS.Cert
