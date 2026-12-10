module

public import QS.Statements.ChartIdentities
import QS.Proofs.ChartField
import QS.Proofs.ChartRowIdentities
import QS.Proofs.AxisData_lemmas
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp

public section

namespace QS

open TStar ChartRows
open scoped ContDiff

theorem ChartIdentities.proof : ChartIdentities := by
  intro K Kb g gb Q Qb a b k _ _ _ _ hQ hQb hL hδ _ hn hC
  let P := curveChartPoint K Kb g Q Qb
  have hpos (r) (hr : r ∈ Set.Ioo a b) (j : Fin 3) : P r (position j) ≠ 0 := by
    obtain ⟨h1,h2,h3,h4⟩ := hn r hr
    fin_cases j <;> simp [P, curveChartPoint, chartPoint, position, h1, h2, h3, h4]
  have field (r) (hr : r ∈ Set.Ioo a b) (φ : ChartRing →ₐ[ℂ] ℂ) (hφ : IsChartPoint φ (P r)) (i : Coord) :
      HasDerivAt (fun r => P r i) (φ (D k (coord i))) r := by
    obtain ⟨h1,h2,h3,h4⟩ := hn r hr
    obtain ⟨hK,hKb,hg,_⟩ := hL r hr
    exact curveChartPoint_hasDerivAt hr hQ hQb hK hKb hg (hδ r hr) h1 h2 h3 h4 (hC r hr).1 (hC r hr).2 hφ i
  intro s hs φ hφ
  refine ⟨field s hs φ hφ, ?_⟩
  intro hR j
  have flow (r) (hr : r ∈ Set.Ioo a b) (i : Coord) :
      HasDerivAt (fun r => P r i) ((fieldExpr i).evalWith (alphabet (P r) k) (fun _ => 0)) r := by
    obtain ⟨ev, hv⟩ := isChartPoint_exists (hpos r hr)
    rw [eval_fieldExpr_at_point hv]
    exact field r hr ev hv i
  have logQ (r) (hr : r ∈ Set.Ioo a b) : HasDerivAt Q (Q r * alphabet (P r) k 4) r := by
    have hd := ((hQ.contDiffAt (isOpen_Ioo.mem_nhds hr)).differentiableAt (by simp)).hasDerivAt
    convert hd using 1
    change Q r * (deriv Q r / Q r) = _
    field_simp [(hn r hr).2.2.1]
  have logQb (r) (hr : r ∈ Set.Ioo a b) : HasDerivAt Qb (Qb r * alphabet (P r) k 5) r := by
    have hd := ((hQb.contDiffAt (isOpen_Ioo.mem_nhds hr)).differentiableAt (by simp)).hasDerivAt
    convert hd using 1
    change Qb r * (deriv Qb r / Qb r) = _
    field_simp [(hn r hr).2.2.2]
  apply four_rows_of_normalized_jets (Q := fun n => iteratedDeriv n Q s) (Qb := fun n => iteratedDeriv n Qb s)
    (K := K s) (Kb := Kb s) (g := g s) (gb := gb s) (p := P s) _ (hδ s hs)
    (hn s hs).1 (hn s hs).2.1 _ hφ _ j
  · simp only [P, curveChartPoint, iteratedDeriv_zero, iteratedDeriv_one,
      show iteratedDeriv 2 Q = deriv (deriv Q) by rw [iteratedDeriv_succ, iteratedDeriv_one],
      show iteratedDeriv 2 Qb = deriv (deriv Qb) by rw [iteratedDeriv_succ, iteratedDeriv_one]]
  · intro b n
    cases b
    · simpa only [Bool.false_eq_true, ite_false, iteratedDeriv_zero] using
        iteratedDeriv_eq_jetExpr isOpen_Ioo k flow hpos false logQ n s hs
    · simpa only [ite_true, iteratedDeriv_zero] using
        iteratedDeriv_eq_jetExpr isOpen_Ioo k flow hpos true logQb n s hs
  · intro i
    obtain ⟨h0,h1,h2,h3⟩ := hR s hs
    fin_cases i
    · exact h0
    · exact h1
    · exact h2
    · exact h3

end QS
