module

public import QS.Lib.CertWeightedBand
import Mathlib.Tactic.FinCases

public section
namespace QS.Cert.Place

open MvPolynomial

theorem weighted_spec (c : Weighted) (h : checkWeighted c = true) :
    let f := normalForm c.inverses (c.source.ordinary c.weights.length)
    weightedTotalDegree' c.weights.get f = (c.degree : WithBot ℤ) ∧
    weightedHomogeneousComponent c.weights.get c.degree f = c.form.ordinary c.weights.length := by
  simp only [checkWeighted, Bool.and_eq_true, Bool.not_eq_true'] at h
  obtain ⟨⟨hp,hn⟩,hb⟩ := h
  obtain ⟨hu,he⟩ := band_spec hp hb
  have hq := ((Bool.and_eq_true_iff.mp (show checkBand _ _ _ (_,_) = true from hb)).1)
  exact ⟨degree_of_band hu he (ordinary_ne_zero (Bool.and_eq_true_iff.mp hq).2 hn), he⟩

private theorem chart_normal (p : TStar.Grading.Universal) :
    normalForm [(0,7),(1,8),(2,9)] p = TStar.Grading.laurentNormal p := by
  unfold normalForm TStar.Grading.laurentNormal
  apply Finset.sum_congr rfl
  intro a _
  congr 2
  apply congrArg Finsupp.equivFunOnFinite.symm
  funext i
  fin_cases i <;> rfl

theorem chartWeighted_spec (ws : List ℤ) (p : Poly) (d : ℤ) (q : Poly) (h : chartWeights ws p d q = true) :
    TStar.Grading.weightedLeadingForm (fun i => ws[i.val]?.getD 0) (p.ordinary 24) = q.ordinary 24 := by
  simp only [chartWeights, Bool.and_eq_true, beq_iff_eq] at h
  let ps : Pairs := [(0,7),(1,8),(2,9)]
  have gen (n : ℕ) (hn : ws.length = n) :
      let w := fun i : Fin n => ws[i.val]?.getD 0
      let f := normalForm ps (p.ordinary n)
      weightedTotalDegree' w f = (d : WithBot ℤ) ∧ weightedHomogeneousComponent w d f = q.ordinary n := by
    subst n
    dsimp only
    rw [show (fun i : Fin ws.length => ws[i.val]?.getD 0) = ws.get by funext i; simp [List.get_eq_getElem]]
    exact weighted_spec ⟨ws,ps,p,d,q⟩ h.2
  obtain ⟨hd,he⟩ := gen 24 h.1
  change weightedTotalDegree' _ (normalForm [(0,7),(1,8),(2,9)] _) = _ at hd
  unfold TStar.Grading.weightedLeadingForm
  rw [← chart_normal]
  dsimp only
  rw [hd]
  exact he

end QS.Cert.Place
