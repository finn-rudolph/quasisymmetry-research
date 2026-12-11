module

public import QS.Statements.CertCurveCoeffSound
public import QS.Statements.CertBranchSound
import QS.Proofs.CertCurveCoeffSound
import QS.Proofs.CertBranchSound
import Mathlib.Tactic.NormNum

/-! The semantic interface between M155's finite coefficient windows and its finite trees. -/

@[expose] public section
namespace QS.CurveNoPoleIProof

open Cert Cert.Place

structure SeriesPoint where
  letters : ℕ → ℂ
  inputs : ℕ → LaurentSeries ℂ
  speed : LaurentSeries ℂ

def SeriesPoint.realizes (p : SeriesPoint) (c : SeriesCert) : Prop :=
  (∀ i w, c.inputs[i]? = some w → HasCoefficients p.letters w (p.inputs i)) ∧
  curveValue p.letters p.inputs p.speed c.speed = p.speed ∧
  curveValue p.letters p.inputs p.speed c.residual = 0

private theorem expected_den {c : SeriesCert} (hc : checkSeries .curve c = true)
    {q : Place.Poly} (hq : q ∈ c.expected) : 0 < q.den := by
  simp only [checkSeries, Id.run] at hc
  split at hc <;> try contradiction
  split at hc <;> try contradiction
  rename_i h
  simp only [Bool.or_eq_true, not_or, Bool.not_eq_true', Bool.not_eq_false] at h
  have hv := List.all_eq_true.mp h.2 q hq
  exact of_decide_eq_true (Bool.and_eq_true_iff.mp hv).1

theorem SeriesPoint.numerators {p : SeriesPoint} {c : SeriesCert} (hc : checkSeries .curve c = true)
    (hp : p.realizes c) : ∀ f ∈ c.expected.map Place.Poly.num, eval p.letters f = 0 := by
  intro f hf
  obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hf
  obtain ⟨i,hi⟩ := List.mem_iff_getElem?.mp hq
  have he := ((CertCurveCoeffSound.proof c p.letters p.inputs p.speed hp.1 hp.2.1).1 hc).2 i q hi
  rw [hp.2.2, HahnSeries.coeff_zero] at he
  have hd : (q.den : ℂ) ≠ 0 := by exact_mod_cast (expected_den hc hq).ne'
  exact (div_eq_zero_iff.mp he.symm).resolve_right hd

/-- The equations of each complete M155 finite tree are the actual numerators
of the expected lists in the corresponding twelve series certificates. -/
theorem exclude_tree {rows : List SeriesCert} {tree : Branch.Certificate}
    (hrows : ∀ c ∈ rows, checkSeries .curve c = true)
    (hcheck : Branch.check tree = true)
    (heq : tree.equations = rows.flatMap (fun c => c.expected.map Place.Poly.num))
    (ht : tree.target = none) (p : SeriesPoint)
    (hp : ∀ c ∈ rows, p.realizes c) (hn : ∀ f ∈ tree.nonzero, eval p.letters f ≠ 0) : False := by
  have hz (f : CPoly) (hf : f ∈ tree.equations) : eval p.letters f = 0 := by
    rw [heq] at hf
    obtain ⟨c,hc,hf'⟩ := List.mem_flatMap.mp hf
    exact (p.numerators (hrows c hc) (hp c hc)) f hf'
  have h := CertBranchSound.proof tree hcheck ℂ p.letters hz hn
  simp only [ht] at h

end QS.CurveNoPoleIProof
