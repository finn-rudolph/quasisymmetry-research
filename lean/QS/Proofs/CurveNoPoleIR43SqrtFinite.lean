module

public import QS.Proofs.CurveNoPoleICharts
import QS.Proofs.M155Alt1R43SqrtFiniteTreeAccept
import QS.Proofs.M155Alt1R43SqrtFiniteSeriesR0XiAccept
import QS.Proofs.M155Alt1R43SqrtFiniteSeriesR1W12Accept
import QS.Proofs.M155Alt1R43SqrtFiniteSeriesR2W21Accept
import QS.Proofs.M155Alt1R43SqrtFiniteSeriesR3H04Accept
import QS.Proofs.M155Alt1R43SqrtFiniteSeriesR4H13Accept
import QS.Proofs.M155Alt1R43SqrtFiniteSeriesR5H22Accept
import QS.Proofs.M155Alt1R43SqrtFiniteSeriesR6H31Accept
import QS.Proofs.M155Alt1R43SqrtFiniteSeriesR7H40Accept
import QS.Proofs.M155Alt1R43SqrtFiniteSeriesC3Accept
import QS.Proofs.M155Alt1R43SqrtFiniteSeriesCvAccept
import QS.Proofs.M155Alt1R43SqrtFiniteSeriesW11Accept
import QS.Proofs.M155Alt1R43SqrtFiniteSeriesDaAccept
import QS.Lib.CertBranchEval

namespace QS.CurveNoPoleIProof
open Cert Cert.Place Cert.Data

private def rows : List SeriesCert :=
  [M155Alt1R43SqrtFiniteSeriesR0Xi.cert,
   M155Alt1R43SqrtFiniteSeriesR1W12.cert,
   M155Alt1R43SqrtFiniteSeriesR2W21.cert,
   M155Alt1R43SqrtFiniteSeriesR3H04.cert,
   M155Alt1R43SqrtFiniteSeriesR4H13.cert,
   M155Alt1R43SqrtFiniteSeriesR5H22.cert,
   M155Alt1R43SqrtFiniteSeriesR6H31.cert,
   M155Alt1R43SqrtFiniteSeriesR7H40.cert,
   M155Alt1R43SqrtFiniteSeriesC3.cert,
   M155Alt1R43SqrtFiniteSeriesCv.cert,
   M155Alt1R43SqrtFiniteSeriesW11.cert,
   M155Alt1R43SqrtFiniteSeriesDa.cert]

private theorem accepted : ∀ c ∈ rows, checkSeries .curve c = true := by
  simp only [rows, List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  exact ⟨M155Alt1R43SqrtFiniteSeriesR0XiAccept.proof,
    M155Alt1R43SqrtFiniteSeriesR1W12Accept.proof,
    M155Alt1R43SqrtFiniteSeriesR2W21Accept.proof,
    M155Alt1R43SqrtFiniteSeriesR3H04Accept.proof,
    M155Alt1R43SqrtFiniteSeriesR4H13Accept.proof,
    M155Alt1R43SqrtFiniteSeriesR5H22Accept.proof,
    M155Alt1R43SqrtFiniteSeriesR6H31Accept.proof,
    M155Alt1R43SqrtFiniteSeriesR7H40Accept.proof,
    M155Alt1R43SqrtFiniteSeriesC3Accept.proof,
    M155Alt1R43SqrtFiniteSeriesCvAccept.proof,
    M155Alt1R43SqrtFiniteSeriesW11Accept.proof,
    M155Alt1R43SqrtFiniteSeriesDaAccept.proof⟩

private theorem realized (p : SeriesPoint) (h : FiniteSolution .wallFourThirds p) :
    ∀ c ∈ rows, p.realizes c := by
  have row (c : Clearing) (hc : c ∈ clearings) (i : ℤ) (ps : List Place.Poly) :
      p.realizes (M155Alt1R43SqrtFiniteSeries.series
        (chartPolynomial M155Alt1R43SqrtFiniteSeries.images c.result) i ps) := by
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

public theorem exclude_wallFourThirds (p : SeriesPoint) (hp : FiniteSolution .wallFourThirds p) : False := by
  apply exclude_tree accepted M155Alt1R43SqrtFiniteTreeAccept.proof rfl rfl p (realized p hp)
  change ∀ f ∈ [M155Alt1R43SqrtFiniteTree.p0, M155Alt1R43SqrtFiniteTree.p1], eval p.letters f ≠ 0
  simp only [List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  have hd : eval p.letters M155Alt1R43SqrtFiniteTree.p0 = p.letters 25 :=
    Branch.eval_coord p.letters 25
  have hw : eval p.letters M155Alt1R43SqrtFiniteTree.p1 = p.letters 16 :=
    Branch.eval_coord p.letters 16
  rw [hd,hw]
  exact hp.guards

end QS.CurveNoPoleIProof
