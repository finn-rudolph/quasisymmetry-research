module

public import QS.Proofs.NineRowsGenericFibreClosedTies
import Mathlib.Tactic.FinCases

public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place Cert.BranchRank

set_option maxRecDepth 16000
-- Each check recomputes truncated substitutions in fourteen integer generators.
set_option maxHeartbeats 1500000

private theorem ties_d135_u (i : Fin 14) : closedTie .d135 .u i = true := by
  fin_cases i <;> decide +kernel

private theorem ties_d135_v (i : Fin 14) : closedTie .d135 .v i = true := by
  fin_cases i <;> decide +kernel

private theorem ties_d135_q (i : Fin 14) : closedTie .d135 .q i = true := by
  fin_cases i <;> decide +kernel

private theorem ties_d123_u (i : Fin 14) : closedTie .d123 .u i = true := by
  fin_cases i <;> decide +kernel

private theorem ties_d123_v (i : Fin 14) : closedTie .d123 .v i = true := by
  fin_cases i <;> decide +kernel

private theorem ties_d123_q (i : Fin 14) : closedTie .d123 .q i = true := by
  fin_cases i <;> decide +kernel

theorem closed_ties (d : Direction) (b : Centre) (i : Fin 14) : closedTie d b i = true := by
  cases d <;> cases b
  · exact ties_d135_u i
  · exact ties_d135_v i
  · exact ties_d135_q i
  · exact ties_d123_u i
  · exact ties_d123_v i
  · exact ties_d123_q i

theorem closed_full_vanish (d : Direction) (b : Centre) (K : Type) [Field K] [CharZero K]
    (i : Fin 14) : Cert.eval (closedImage d b K) (d.fullAt i) = 0 := by
  let π := Ideal.Quotient.mk (jetIdeal (fun _ => (0 : K)) b.order (closedCertificate d b).generators)
  have hm (m : ℕ) : π (mono (closedPoint d b K) m) = mono (closedImage d b K) m := by
    simp [mono,closedImage,π]
  have hp (p : CPoly) : π (Cert.eval (closedPoint d b K) p) = Cert.eval (closedImage d b K) p := by
    simp [Cert.eval,map_list_sum,List.map_map,Function.comp_def,hm]
  rw [← hp,closedTie_value d b i K (closed_ties d b i),Ideal.Quotient.eq_zero_iff_mem]
  have hlen : (closedCertificate d b).generators.length = 14 := by cases d <;> cases b <;> rfl
  have hi : i.val < (closedCertificate d b).generators.length := by rw [hlen]; exact i.isLt
  apply Ideal.subset_span
  refine ⟨closedJet d b i,?_,rfl⟩
  change closedJet d b i ∈ (closedCertificate d b).generators
  simpa only [closedJet,List.getD, List.getElem?_eq_getElem hi,Option.getD_some] using List.getElem_mem hi

end QS.NineRowsGenericFibreProof
