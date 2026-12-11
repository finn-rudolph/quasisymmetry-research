module

public import QS.Proofs.CurveNoPoleICharts
import QS.Proofs.M155Alt1R2FiniteTreeAccept
import QS.Proofs.M155Alt1R2FiniteSeriesR0XiAccept
import QS.Proofs.M155Alt1R2FiniteSeriesR1W12Accept
import QS.Proofs.M155Alt1R2FiniteSeriesR2W21Accept
import QS.Proofs.M155Alt1R2FiniteSeriesR3H04Accept
import QS.Proofs.M155Alt1R2FiniteSeriesR4H13Accept
import QS.Proofs.M155Alt1R2FiniteSeriesR5H22Accept
import QS.Proofs.M155Alt1R2FiniteSeriesR6H31Accept
import QS.Proofs.M155Alt1R2FiniteSeriesR7H40Accept
import QS.Proofs.M155Alt1R2FiniteSeriesC3Accept
import QS.Proofs.M155Alt1R2FiniteSeriesCvAccept
import QS.Proofs.M155Alt1R2FiniteSeriesW11Accept
import QS.Proofs.M155Alt1R2FiniteSeriesDaAccept
import QS.Lib.CertBranchEval

namespace QS.CurveNoPoleIProof
open Cert Cert.Place Cert.Data

private def rows : List SeriesCert :=
  [M155Alt1R2FiniteSeriesR0Xi.cert,
   M155Alt1R2FiniteSeriesR1W12.cert,
   M155Alt1R2FiniteSeriesR2W21.cert,
   M155Alt1R2FiniteSeriesR3H04.cert,
   M155Alt1R2FiniteSeriesR4H13.cert,
   M155Alt1R2FiniteSeriesR5H22.cert,
   M155Alt1R2FiniteSeriesR6H31.cert,
   M155Alt1R2FiniteSeriesR7H40.cert,
   M155Alt1R2FiniteSeriesC3.cert,
   M155Alt1R2FiniteSeriesCv.cert,
   M155Alt1R2FiniteSeriesW11.cert,
   M155Alt1R2FiniteSeriesDa.cert]

private theorem accepted : ∀ c ∈ rows, checkSeries .curve c = true := by
  simp only [rows, List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  exact ⟨M155Alt1R2FiniteSeriesR0XiAccept.proof,
    M155Alt1R2FiniteSeriesR1W12Accept.proof,
    M155Alt1R2FiniteSeriesR2W21Accept.proof,
    M155Alt1R2FiniteSeriesR3H04Accept.proof,
    M155Alt1R2FiniteSeriesR4H13Accept.proof,
    M155Alt1R2FiniteSeriesR5H22Accept.proof,
    M155Alt1R2FiniteSeriesR6H31Accept.proof,
    M155Alt1R2FiniteSeriesR7H40Accept.proof,
    M155Alt1R2FiniteSeriesC3Accept.proof,
    M155Alt1R2FiniteSeriesCvAccept.proof,
    M155Alt1R2FiniteSeriesW11Accept.proof,
    M155Alt1R2FiniteSeriesDaAccept.proof⟩

private theorem realized (p : SeriesPoint) (h : FiniteSolution .boundedTwo p) :
    ∀ c ∈ rows, p.realizes c := by
  have row (c : Clearing) (hc : c ∈ clearings) (i : ℤ) (ps : List Place.Poly) :
      p.realizes (M155Alt1R2FiniteSeries.series
        (chartPolynomial M155Alt1R2FiniteSeries.images c.result) i ps) := by
    exact ⟨h.windows, h.speed, h.residual c hc⟩
  simp only [rows, List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  exact ⟨row _ (List.getElem_mem (l := clearings) (n := 0) (by decide)) _ _,
    row _ (List.getElem_mem (l := clearings) (n := 1) (by decide)) _ _,
    row _ (List.getElem_mem (l := clearings) (n := 2) (by decide)) _ _,
    row _ (List.getElem_mem (l := clearings) (n := 3) (by decide)) _ _,
    row _ (List.getElem_mem (l := clearings) (n := 4) (by decide)) _ _,
    row _ (List.getElem_mem (l := clearings) (n := 5) (by decide)) _ _,
    row _ (List.getElem_mem (l := clearings) (n := 6) (by decide)) _ _,
    row _ (List.getElem_mem (l := clearings) (n := 7) (by decide)) _ _,
    row _ (List.getElem_mem (l := clearings) (n := 8) (by decide)) _ _,
    row _ (List.getElem_mem (l := clearings) (n := 9) (by decide)) _ _,
    row _ (List.getElem_mem (l := clearings) (n := 10) (by decide)) _ _,
    row _ (List.getElem_mem (l := clearings) (n := 11) (by decide)) _ _⟩

public theorem exclude_boundedTwo (p : SeriesPoint) (hp : FiniteSolution .boundedTwo p) : False := by
  apply exclude_tree accepted M155Alt1R2FiniteTreeAccept.proof rfl rfl p (realized p hp)
  change ∀ f ∈ [M155Alt1R2FiniteTree.p0], eval p.letters f ≠ 0
  simp only [List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  have hd : eval p.letters M155Alt1R2FiniteTree.p0 = p.letters 10 :=
    Branch.eval_coord p.letters 10
  rw [hd]
  exact hp.guards.1

end QS.CurveNoPoleIProof
