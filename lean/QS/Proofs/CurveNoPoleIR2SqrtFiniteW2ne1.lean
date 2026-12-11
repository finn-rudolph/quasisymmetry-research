module

public import QS.Proofs.CurveNoPoleICharts
import QS.Proofs.M155Alt1R2SqrtFiniteW2ne1TreeAccept
import QS.Proofs.M155Alt1R2SqrtFiniteW2ne1SeriesR0XiAccept
import QS.Proofs.M155Alt1R2SqrtFiniteW2ne1SeriesR1W12Accept
import QS.Proofs.M155Alt1R2SqrtFiniteW2ne1SeriesR2W21Accept
import QS.Proofs.M155Alt1R2SqrtFiniteW2ne1SeriesR3H04Accept
import QS.Proofs.M155Alt1R2SqrtFiniteW2ne1SeriesR4H13Accept
import QS.Proofs.M155Alt1R2SqrtFiniteW2ne1SeriesR5H22Accept
import QS.Proofs.M155Alt1R2SqrtFiniteW2ne1SeriesR6H31Accept
import QS.Proofs.M155Alt1R2SqrtFiniteW2ne1SeriesR7H40Accept
import QS.Proofs.M155Alt1R2SqrtFiniteW2ne1SeriesC3Accept
import QS.Proofs.M155Alt1R2SqrtFiniteW2ne1SeriesCvAccept
import QS.Proofs.M155Alt1R2SqrtFiniteW2ne1SeriesW11Accept
import QS.Proofs.M155Alt1R2SqrtFiniteW2ne1SeriesDaAccept
import QS.Lib.CertBranchEval

namespace QS.CurveNoPoleIProof
open Cert Cert.Place Cert.Data

private def rows : List SeriesCert :=
  [M155Alt1R2SqrtFiniteW2ne1SeriesR0Xi.cert,
   M155Alt1R2SqrtFiniteW2ne1SeriesR1W12.cert,
   M155Alt1R2SqrtFiniteW2ne1SeriesR2W21.cert,
   M155Alt1R2SqrtFiniteW2ne1SeriesR3H04.cert,
   M155Alt1R2SqrtFiniteW2ne1SeriesR4H13.cert,
   M155Alt1R2SqrtFiniteW2ne1SeriesR5H22.cert,
   M155Alt1R2SqrtFiniteW2ne1SeriesR6H31.cert,
   M155Alt1R2SqrtFiniteW2ne1SeriesR7H40.cert,
   M155Alt1R2SqrtFiniteW2ne1SeriesC3.cert,
   M155Alt1R2SqrtFiniteW2ne1SeriesCv.cert,
   M155Alt1R2SqrtFiniteW2ne1SeriesW11.cert,
   M155Alt1R2SqrtFiniteW2ne1SeriesDa.cert]

private theorem accepted : ∀ c ∈ rows, checkSeries .curve c = true := by
  simp only [rows, List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  exact ⟨M155Alt1R2SqrtFiniteW2ne1SeriesR0XiAccept.proof,
    M155Alt1R2SqrtFiniteW2ne1SeriesR1W12Accept.proof,
    M155Alt1R2SqrtFiniteW2ne1SeriesR2W21Accept.proof,
    M155Alt1R2SqrtFiniteW2ne1SeriesR3H04Accept.proof,
    M155Alt1R2SqrtFiniteW2ne1SeriesR4H13Accept.proof,
    M155Alt1R2SqrtFiniteW2ne1SeriesR5H22Accept.proof,
    M155Alt1R2SqrtFiniteW2ne1SeriesR6H31Accept.proof,
    M155Alt1R2SqrtFiniteW2ne1SeriesR7H40Accept.proof,
    M155Alt1R2SqrtFiniteW2ne1SeriesC3Accept.proof,
    M155Alt1R2SqrtFiniteW2ne1SeriesCvAccept.proof,
    M155Alt1R2SqrtFiniteW2ne1SeriesW11Accept.proof,
    M155Alt1R2SqrtFiniteW2ne1SeriesDaAccept.proof⟩

private theorem realized (p : SeriesPoint) (h : FiniteSolution .wallTwo p) :
    ∀ c ∈ rows, p.realizes c := by
  have row (c : Clearing) (hc : c ∈ clearings) (i : ℤ) (ps : List Place.Poly) :
      p.realizes (M155Alt1R2SqrtFiniteW2ne1Series.series
        (chartPolynomial M155Alt1R2SqrtFiniteW2ne1Series.images c.result) i ps) := by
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

public theorem exclude_wallTwo (p : SeriesPoint) (hp : FiniteSolution .wallTwo p) : False := by
  apply exclude_tree accepted M155Alt1R2SqrtFiniteW2ne1TreeAccept.proof rfl rfl p (realized p hp)
  change ∀ f ∈ [M155Alt1R2SqrtFiniteW2ne1Tree.p0, M155Alt1R2SqrtFiniteW2ne1Tree.p1, M155Alt1R2SqrtFiniteW2ne1Tree.p2], eval p.letters f ≠ 0
  simp only [List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  have hd : eval p.letters M155Alt1R2SqrtFiniteW2ne1Tree.p0 = p.letters 25 :=
    Branch.eval_coord p.letters 25
  have hw : eval p.letters M155Alt1R2SqrtFiniteW2ne1Tree.p1 = p.letters 16 :=
    Branch.eval_coord p.letters 16
  have hs : Branch.checkedMul (Branch.coord 16) (Branch.coord 16) =
      some [(1, 2*256^16)] := by decide +kernel
  have he := Branch.checkedMul_eval hs p.letters
  rw [Branch.eval_coord] at he
  have hh : eval p.letters M155Alt1R2SqrtFiniteW2ne1Tree.p2 = -1 + p.letters 16 ^ 2 := by
    change eval p.letters (addP [(-1,0)] [(1, 2*256^16)]) = _
    rw [eval_addP, Branch.eval_intTerm, he, sq]
    norm_num
  rw [hd,hw,hh]
  exact ⟨hp.guards.1, hp.guards.2.1, fun h => hp.guards.2.2 (by linear_combination h)⟩

end QS.CurveNoPoleIProof
