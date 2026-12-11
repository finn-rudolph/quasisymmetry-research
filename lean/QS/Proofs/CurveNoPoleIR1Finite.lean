module

public import QS.Proofs.CurveNoPoleICharts
import QS.Proofs.CurveNoPoleIR1TreeCheck
import QS.Proofs.M155Alt1R1FiniteSeriesR0XiAccept
import QS.Proofs.M155Alt1R1FiniteSeriesR1W12Accept
import QS.Proofs.M155Alt1R1FiniteSeriesR2W21Accept
import QS.Proofs.M155Alt1R1FiniteSeriesR3H04Accept
import QS.Proofs.M155Alt1R1FiniteSeriesR4H13Accept
import QS.Proofs.M155Alt1R1FiniteSeriesR5H22Accept
import QS.Proofs.M155Alt1R1FiniteSeriesR6H31Accept
import QS.Proofs.M155Alt1R1FiniteSeriesR7H40Accept
import QS.Proofs.M155Alt1R1FiniteSeriesC3Accept
import QS.Proofs.M155Alt1R1FiniteSeriesCvAccept
import QS.Proofs.M155Alt1R1FiniteSeriesW11Accept
import QS.Proofs.M155Alt1R1FiniteSeriesDaAccept
import QS.Lib.CertBranchEval

namespace QS.CurveNoPoleIProof
open Cert Cert.Place Cert.Data

private def rows : List SeriesCert :=
  [M155Alt1R1FiniteSeriesR0Xi.cert,
   M155Alt1R1FiniteSeriesR1W12.cert,
   M155Alt1R1FiniteSeriesR2W21.cert,
   M155Alt1R1FiniteSeriesR3H04.cert,
   M155Alt1R1FiniteSeriesR4H13.cert,
   M155Alt1R1FiniteSeriesR5H22.cert,
   M155Alt1R1FiniteSeriesR6H31.cert,
   M155Alt1R1FiniteSeriesR7H40.cert,
   M155Alt1R1FiniteSeriesC3.cert,
   M155Alt1R1FiniteSeriesCv.cert,
   M155Alt1R1FiniteSeriesW11.cert,
   M155Alt1R1FiniteSeriesDa.cert]

private theorem accepted : ∀ c ∈ rows, checkSeries .curve c = true := by
  simp only [rows, List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  exact ⟨M155Alt1R1FiniteSeriesR0XiAccept.proof,
    M155Alt1R1FiniteSeriesR1W12Accept.proof,
    M155Alt1R1FiniteSeriesR2W21Accept.proof,
    M155Alt1R1FiniteSeriesR3H04Accept.proof,
    M155Alt1R1FiniteSeriesR4H13Accept.proof,
    M155Alt1R1FiniteSeriesR5H22Accept.proof,
    M155Alt1R1FiniteSeriesR6H31Accept.proof,
    M155Alt1R1FiniteSeriesR7H40Accept.proof,
    M155Alt1R1FiniteSeriesC3Accept.proof,
    M155Alt1R1FiniteSeriesCvAccept.proof,
    M155Alt1R1FiniteSeriesW11Accept.proof,
    M155Alt1R1FiniteSeriesDaAccept.proof⟩

private theorem realized (p : SeriesPoint) (h : FiniteSolution .boundedOne p) :
    ∀ c ∈ rows, p.realizes c := by
  have row (c : Clearing) (hc : c ∈ clearings) (i : ℤ) (ps : List Place.Poly) :
      p.realizes (M155Alt1R1FiniteSeries.series
        (chartPolynomial M155Alt1R1FiniteSeries.images c.result) i ps) := by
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

public theorem exclude_boundedOne (p : SeriesPoint) (hp : FiniteSolution .boundedOne p) : False := by
  apply exclude_tree accepted r1_tree_check rfl rfl p (realized p hp)
  change ∀ f ∈ [R1Tree.p0], eval p.letters f ≠ 0
  simp only [List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  have hd : eval p.letters R1Tree.p0 = p.letters 10 :=
    Branch.eval_coord p.letters 10
  rw [hd]
  exact hp.guards.1

end QS.CurveNoPoleIProof
