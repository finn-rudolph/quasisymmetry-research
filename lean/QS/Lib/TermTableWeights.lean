module

public import QS.Defs.TStarTerms
public import QS.Lib.PolynomialWeightFiltration

/-! Apply a word-by-word weight bound to any substitution into a polynomial ring. -/

public section
namespace QS.TStar.TermTable
open MvPolynomial

theorem hasWeightBound_eval {σ R : Type*} [CommRing R] [Algebra ℚ R] (T : TermTable)
    (S : AddSubmonoid ℤ) (w : σ → ℤ) (g : Fin 24 → ℤ) (n : ℤ)
    (v : Fin 24 → MvPolynomial σ R) (hv : ∀ i, HasWeightBound w S (g i) (v i))
    (h : ∀ l ∈ T.chunks, ∀ t ∈ l, n - ((factors t.2).map g).sum ∈ S) :
    HasWeightBound w S n (T.eval v) := by
  unfold TermTable.eval TermTable.numerator
  rw [MvPolynomial.algebraMap_apply, ← zero_add n]
  apply (HasWeightBound.C w S _).mul
  apply HasWeightBound.list_sum
  intro l hl
  apply HasWeightBound.list_sum
  rintro ⟨c, t⟩ ht
  have hc : HasWeightBound w S 0 ((c : ℤ) : MvPolynomial σ R) := by
    simpa using HasWeightBound.C w S (c : R)
  apply (hc.mul (HasWeightBound.list_prod (factors t) v g hv)).mono
  simpa using h l hl (c, t) ht

end QS.TStar.TermTable
