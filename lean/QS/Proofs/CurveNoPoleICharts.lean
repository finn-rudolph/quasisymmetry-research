module

public import QS.Proofs.CurveNoPoleIFinite
public import QS.Data.M155Alt1R1FiniteSeries
public import QS.Data.M155Alt1R2FiniteSeries
public import QS.Data.M155Alt1R43SqrtFiniteSeries
public import QS.Data.M155Alt1R2SqrtFiniteW2ne1Series
public import QS.Data.M155Alt1R2SqrtFiniteW0p1Series
public import QS.Data.M155Alt1R2SqrtFiniteW0m1Series
public import QS.Data.M155ClearingR0Xi
public import QS.Data.M155ClearingR1W12
public import QS.Data.M155ClearingR2W21
public import QS.Data.M155ClearingR3H04
public import QS.Data.M155ClearingR4H13
public import QS.Data.M155ClearingR5H22
public import QS.Data.M155ClearingR6H31
public import QS.Data.M155ClearingR7H40
public import QS.Data.M155ClearingC3
public import QS.Data.M155ClearingCv
public import QS.Data.M155ClearingW11
public import QS.Data.M155ClearingDa

/-! Common residuals and input conditions in the six finite charts of M155. -/

@[expose] public section
namespace QS.CurveNoPoleIProof

open Cert Cert.Place Cert.Data

inductive FiniteChart
  | boundedOne | boundedTwo | wallFourThirds | wallTwo | wallPlus | wallMinus
  deriving DecidableEq

namespace FiniteChart

def windows : FiniteChart → List Window
  | .boundedOne => M155Alt1R1FiniteSeries.inputs
  | .boundedTwo => M155Alt1R2FiniteSeries.inputs
  | .wallFourThirds => M155Alt1R43SqrtFiniteSeries.inputs
  | .wallTwo => M155Alt1R2SqrtFiniteW2ne1Series.inputs
  | .wallPlus => M155Alt1R2SqrtFiniteW0p1Series.inputs
  | .wallMinus => M155Alt1R2SqrtFiniteW0m1Series.inputs

def speed : FiniteChart → Expr
  | .boundedOne => M155Alt1R1FiniteSeries.speed
  | .boundedTwo => M155Alt1R2FiniteSeries.speed
  | .wallFourThirds => M155Alt1R43SqrtFiniteSeries.speed
  | .wallTwo => M155Alt1R2SqrtFiniteW2ne1Series.speed
  | .wallPlus => M155Alt1R2SqrtFiniteW0p1Series.speed
  | .wallMinus => M155Alt1R2SqrtFiniteW0m1Series.speed

def images : FiniteChart → List Expr
  | .boundedOne => M155Alt1R1FiniteSeries.images
  | .boundedTwo => M155Alt1R2FiniteSeries.images
  | .wallFourThirds => M155Alt1R43SqrtFiniteSeries.images
  | .wallTwo => M155Alt1R2SqrtFiniteW2ne1Series.images
  | .wallPlus => M155Alt1R2SqrtFiniteW0p1Series.images
  | .wallMinus => M155Alt1R2SqrtFiniteW0m1Series.images

def deltaSlot : FiniteChart → ℕ
  | .boundedOne | .boundedTwo => 10
  | .wallFourThirds | .wallTwo => 25
  | .wallPlus | .wallMinus => 72

def Guards (ch : FiniteChart) (x : ℕ → ℂ) : Prop :=
  x ch.deltaSlot ≠ 0 ∧ match ch with
    | .wallFourThirds => x 16 ≠ 0
    | .wallTwo => x 16 ≠ 0 ∧ x 16 ^ 2 ≠ 1
    | _ => True

end FiniteChart

def clearings : List Clearing :=
  [M155ClearingR0Xi.cert,
   M155ClearingR1W12.cert,
   M155ClearingR2W21.cert,
   M155ClearingR3H04.cert,
   M155ClearingR4H13.cert,
   M155ClearingR5H22.cert,
   M155ClearingR6H31.cert,
   M155ClearingR7H40.cert,
   M155ClearingC3.cert,
   M155ClearingCv.cert,
   M155ClearingW11.cert,
   M155ClearingDa.cert]

structure FiniteSolution (ch : FiniteChart) (p : SeriesPoint) : Prop where
  windows : ∀ i w, ch.windows[i]? = some w → HasCoefficients p.letters w (p.inputs i)
  speed : curveValue p.letters p.inputs p.speed ch.speed = p.speed
  residual : ∀ c ∈ clearings,
    curveValue p.letters p.inputs p.speed (chartPolynomial ch.images c.result) = 0
  guards : ch.Guards p.letters

theorem FiniteSolution.row {ch : FiniteChart} {p : SeriesPoint} (hp : FiniteSolution ch p)
    {c : Clearing} (hc : c ∈ clearings) {sc : SeriesCert}
    (hi : sc.inputs = ch.windows) (hs : sc.speed = ch.speed)
    (hr : sc.residual = chartPolynomial ch.images c.result) : p.realizes sc := by
  rw [SeriesPoint.realizes, hi, hs, hr]
  exact ⟨hp.windows, hp.speed, hp.residual c hc⟩

end QS.CurveNoPoleIProof
