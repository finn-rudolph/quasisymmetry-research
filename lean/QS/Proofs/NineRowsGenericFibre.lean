module

public import QS.Statements.NineRowsGenericFibre
public import QS.Proofs.NineRowsGenericFibreAffine
public import QS.Proofs.NineRowsGenericFibreC1Rows
public import QS.Proofs.NineRowsGenericFibreSlope
public import QS.Proofs.NineRowsGenericFibreCollision
import QS.Proofs.NineRowsGenericFibreRechart
import QS.Proofs.NineRowsGenericFibreScale
import Mathlib.Tactic.FinCases

public section
namespace QS.NineRowsGenericFibreProof

open TStar TStar.Grading

/-- M165, Theorem 1, C2–C8. At normalized δ the nine C1 numerators
have no affine common zero over the generic position field. -/
theorem no_affine_stored_rows (k : Constants ℂ) (hd : k.dl = 1) (hf : k.hF ≠ 0)
    (F : Type) [Field F] (κ : PositionK →+* F) (a u v e : F) :
    (∀ i, Cert.eval (affineChart κ a u v e ∘ Cert.chartVal k) (storedRow i) = 0) → False := by
  intro hr
  obtain ⟨d,ha⟩ := exists_admissible k
  obtain ⟨E,field,hm⟩ := radial_model_of_affine k d F κ a u v e hr
  letI := field
  obtain ⟨m⟩ := hm
  obtain ⟨j,hj⟩ := m.some_unit
  obtain ⟨M,hM⟩ := m.rechart (j.castLE (by decide : 3≤5)) hj
  fin_cases j
  · exact exclude_collision k hd hf d ha M hM
  · exact exclude_slope k hd hf d M .u hM
  · exact exclude_slope k hd hf d M .v hM

private theorem map_packed_eval {A B : Type} [CommRing A] [CommRing B] (φ : A →+* B)
    (x : ℕ → A) (p : Cert.CPoly) : φ (Cert.eval x p) = Cert.eval (φ ∘ x) p := by
  have hm (m : ℕ) : φ (Cert.mono x m) = Cert.mono (φ ∘ x) m := by simp [Cert.mono, Function.comp_def]
  simp [Cert.eval,map_list_sum,List.map_map,Function.comp_def,hm]

theorem normalized_radical (k : Constants ℂ) (hd : k.dl = 1) (hf : k.hF ≠ 0) :
    (MvPolynomial.X 4 : Covered) ∈ (Ideal.span (Set.range (coveredRow k))).radical := by
  apply radical_of_affine_empty k
  intro F _ κ a u v e h
  apply no_affine_stored_rows k hd hf F κ a u v e
  intro i
  let φ := affineChart κ a u v e
  have hr := congrArg φ (stored_rows_at_one k hd i)
  change φ (Cert.eval (Cert.chartVal k) (storedRow i)) = φ (_ * chargedRow k i) at hr
  rwa [map_packed_eval,map_mul,h i,mul_zero] at hr

end QS.NineRowsGenericFibreProof

open QS.NineRowsGenericFibreProof in
public theorem QS.NineRowsGenericFibre.proof : QS.NineRowsGenericFibre := by
  intro k hk
  have hh := radical_of_normalized normalized_radical k hk
  exact ⟨hh, chart_contraction k hh, nine_le_J k⟩
