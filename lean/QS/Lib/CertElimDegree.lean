module

public import QS.Lib.CertElimUniversal
public import Mathlib.RingTheory.Polynomial.Resultant.Basic
import Mathlib.Algebra.BigOperators.Fin

public section
namespace QS.Cert

/-- Each permutation uses one entry of every Sylvester column, even if its formal top is zero. -/
theorem degreeOf_resultant {σ : Type} (i : σ) (f g : Polynomial (MvPolynomial σ ℤ)) (m n F G : ℕ)
    (hf : ∀ k, (f.coeff k).degreeOf i ≤ F) (hg : ∀ k, (g.coeff k).degreeOf i ≤ G) :
    (f.resultant g m n).degreeOf i ≤ n*F + m*G := by
  classical
  rw [Polynomial.resultant, Matrix.det_apply]
  apply (MvPolynomial.degreeOf_sum_le ..).trans (Finset.sup_le _)
  intro π _
  have hsign (u : ℤˣ) (P : MvPolynomial σ ℤ) : (u • P).degreeOf i = P.degreeOf i := by
    rcases Int.units_eq_one_or u with rfl | rfl <;> simp [Units.smul_def]
  rw [hsign]
  apply (MvPolynomial.degreeOf_prod_le ..).trans
      (le_trans (Finset.sum_le_sum (g := fun j : Fin (m+n) => Fin.addCases (fun _ : Fin m => G) (fun _ : Fin n => F) j) _) _)
  all_goals first
    | intro j _; induction j using Fin.addCases with
      | left j =>
        simp only [Polynomial.sylvester, Matrix.of_apply, Fin.addCases_left]
        split <;> simp [hg]
      | right j =>
        simp only [Polynomial.sylvester, Matrix.of_apply, Fin.addCases_right]
        split <;> simp [hf]
    | simp [Fin.sum_univ_add, add_comm]

theorem formalU_terms_degree (r : ℕ) (qs : List CPoly) (i : Fin r) (k : ℕ) :
    ((formalU (qs.map (termsPoly r digit))).coeff k).degreeOf i ≤ (degsOf r qs).getD i 0 := by
  rw [formalU_coeff]
  by_cases hk : k < qs.length
  · simp [List.getD, hk]
    exact termsPoly_degree _ _ _ _ _ ((degsOf_spec r qs).2 i i.isLt _ (List.getElem_mem hk))
  · simp [List.getD, List.getElem?_eq_none (by simpa using hk : (qs.map (termsPoly r digit)).length ≤ k)]

end QS.Cert
