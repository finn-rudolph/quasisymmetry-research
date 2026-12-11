module

public import QS.Statements.M155Alt3FiniteTreeAccept
public import QS.Defs.CertPlaceMeaning
import QS.Proofs.M155Alt3FiniteTreeAccept
import QS.Proofs.CertBranchSound
import QS.Proofs.CertCurveCoeffSound
import QS.Lib.CertBranchEval
import QS.Proofs.M155Alt3FiniteSeriesR0XiAccept
import QS.Proofs.M155Alt3FiniteSeriesR1W12Accept
import QS.Proofs.M155Alt3FiniteSeriesR2W21Accept
import QS.Proofs.M155Alt3FiniteSeriesR3H04Accept
import QS.Proofs.M155Alt3FiniteSeriesR4H13Accept
import QS.Proofs.M155Alt3FiniteSeriesR5H22Accept
import QS.Proofs.M155Alt3FiniteSeriesR6H31Accept
import QS.Proofs.M155Alt3FiniteSeriesR7H40Accept
import QS.Proofs.M155Alt3FiniteSeriesC3Accept
import QS.Proofs.M155Alt3FiniteSeriesCvAccept
import QS.Proofs.M155Alt3FiniteSeriesW11Accept
import QS.Proofs.M155Alt3FiniteSeriesDaAccept

/-! The common Laurent point of the twelve accepted coefficient windows gives a point
of M155's finite tree, which has no such point with δ and X₀ nonzero. -/

@[expose] public section
namespace QS.CurveNoPoleIIIProof

open Cert Cert.Place Cert.Data

noncomputable section

/-- The tree concatenates exactly these numerator lists, in this order. -/
def finiteRows : List SeriesCert :=
  [M155Alt3FiniteSeriesR0Xi.cert,
   M155Alt3FiniteSeriesR1W12.cert,
   M155Alt3FiniteSeriesR2W21.cert,
   M155Alt3FiniteSeriesR3H04.cert,
   M155Alt3FiniteSeriesR4H13.cert,
   M155Alt3FiniteSeriesR5H22.cert,
   M155Alt3FiniteSeriesR6H31.cert,
   M155Alt3FiniteSeriesR7H40.cert,
   M155Alt3FiniteSeriesC3.cert,
   M155Alt3FiniteSeriesCv.cert,
   M155Alt3FiniteSeriesW11.cert,
   M155Alt3FiniteSeriesDa.cert]

private theorem accepted {c : SeriesCert} (hc : c ∈ finiteRows) : checkSeries .curve c = true := by
  simp only [finiteRows, List.mem_cons, List.not_mem_nil, or_false] at hc
  rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact M155Alt3FiniteSeriesR0XiAccept.proof
  · exact M155Alt3FiniteSeriesR1W12Accept.proof
  · exact M155Alt3FiniteSeriesR2W21Accept.proof
  · exact M155Alt3FiniteSeriesR3H04Accept.proof
  · exact M155Alt3FiniteSeriesR4H13Accept.proof
  · exact M155Alt3FiniteSeriesR5H22Accept.proof
  · exact M155Alt3FiniteSeriesR6H31Accept.proof
  · exact M155Alt3FiniteSeriesR7H40Accept.proof
  · exact M155Alt3FiniteSeriesC3Accept.proof
  · exact M155Alt3FiniteSeriesCvAccept.proof
  · exact M155Alt3FiniteSeriesW11Accept.proof
  · exact M155Alt3FiniteSeriesDaAccept.proof

private theorem numerator_zero {c : SeriesCert} (hc : checkSeries .curve c = true)
    {x : ℕ → ℂ} {a : ℕ → LaurentSeries ℂ} {v : LaurentSeries ℂ}
    (hw : ∀ i w, c.inputs[i]? = some w → HasCoefficients x w (a i))
    (hv : curveValue x a v c.speed = v) (hz : curveValue x a v c.residual = 0)
    {p : Poly} (hp : p ∈ c.expected) : Cert.eval x p.num = 0 := by
  obtain ⟨i, hi⟩ := List.mem_iff_getElem?.mp hp
  have h := ((CertCurveCoeffSound.proof c x a v hw hv).1 hc).2 i p hi
  rw [hz, HahnSeries.coeff_zero] at h
  have hall : c.expected.all (·.valid c.arity) = true := by
    by_contra! hbad
    cases he : c.compute .curve <;> simp [checkSeries, he, hbad] at hc
  have hd := List.all_eq_true.mp hall p hp
  simp only [Poly.valid, Bool.and_eq_true, decide_eq_true_eq] at hd
  have hdn : (p.den : ℂ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hd.1)
  exact (div_eq_zero_iff.mp h.symm).resolve_right hdn

theorem finite_contradiction (x : ℕ → ℂ) (a : ℕ → LaurentSeries ℂ) (v : LaurentSeries ℂ)
    (hw : ∀ i w, M155Alt3FiniteSeries.inputs[i]? = some w → HasCoefficients x w (a i))
    (hv : curveValue x a v M155Alt3FiniteSeries.speed = v)
    (hz : ∀ c ∈ finiteRows, curveValue x a v c.residual = 0)
    (hdl : x 21 ≠ 0) (hX : x 0 ≠ 0) : False := by
  apply CertBranchSound.proof M155Alt3FiniteTree.cert M155Alt3FiniteTreeAccept.proof ℂ x
  · intro f hf
    change f ∈ (finiteRows.map fun c => c.expected.map Poly.num).flatten at hf
    obtain ⟨s, hs, hf⟩ := List.mem_flatten.mp hf
    obtain ⟨c, hc, rfl⟩ := List.mem_map.mp hs
    obtain ⟨p, hp, rfl⟩ := List.mem_map.mp hf
    have hshape : c.inputs = M155Alt3FiniteSeries.inputs ∧ c.speed = M155Alt3FiniteSeries.speed := by
      simp only [finiteRows, List.mem_cons, List.not_mem_nil, or_false] at hc
      rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> exact ⟨rfl, rfl⟩
    exact numerator_zero (accepted hc) (hshape.1 ▸ hw) (hshape.2 ▸ hv) (hz c hc) hp
  · intro g hg
    change g ∈ [M155Alt3FiniteTree.p0, M155Alt3FiniteTree.p1] at hg
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hg
    rcases hg with rfl | rfl
    · change Cert.eval x (Branch.coord 21) ≠ 0
      simpa only [Branch.eval_coord] using hdl
    · change Cert.eval x (Branch.coord 0) ≠ 0
      simpa only [Branch.eval_coord] using hX

end
end QS.CurveNoPoleIIIProof
