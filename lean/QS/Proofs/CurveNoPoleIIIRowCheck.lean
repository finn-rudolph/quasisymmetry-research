module

public import QS.Data.M155Alt3FiniteTreePart0
public import QS.Proofs.ChartNormalizedJets
public import QS.Lib.PolynomialSubstitution
public import QS.Proofs.CertAUpperChecks
public import QS.Data.CertA1

/-! Compare M155's true-jet source polynomials with the ordinary chart rows.
All denominators use the common Laurent monomial B of the certified jet recurrence. -/

@[expose] public section
namespace QS.CurveNoPoleIIIProof
open Cert Cert.ChartJet Cert.Place Cert.Data ChartCalc
noncomputable section

inductive Row where
  | r0xi | r1w12 | r2w21 | r3h04 | r4h13 | r5h22 | r6h31 | r7h40 | c3 | cv | w11 | da
  deriving DecidableEq

def Row.clearing : Row → Clearing
  | .r0xi => M155ClearingR0Xi.cert
  | .r1w12 => M155ClearingR1W12.cert
  | .r2w21 => M155ClearingR2W21.cert
  | .r3h04 => M155ClearingR3H04.cert
  | .r4h13 => M155ClearingR4H13.cert
  | .r5h22 => M155ClearingR5H22.cert
  | .r6h31 => M155ClearingR6H31.cert
  | .r7h40 => M155ClearingR7H40.cert
  | .c3 => M155ClearingC3.cert
  | .cv => M155ClearingCv.cert
  | .w11 => M155ClearingW11.cert
  | .da => M155ClearingDa.cert

def Row.series : Row → SeriesCert
  | .r0xi => M155Alt3FiniteSeriesR0Xi.cert
  | .r1w12 => M155Alt3FiniteSeriesR1W12.cert
  | .r2w21 => M155Alt3FiniteSeriesR2W21.cert
  | .r3h04 => M155Alt3FiniteSeriesR3H04.cert
  | .r4h13 => M155Alt3FiniteSeriesR4H13.cert
  | .r5h22 => M155Alt3FiniteSeriesR5H22.cert
  | .r6h31 => M155Alt3FiniteSeriesR6H31.cert
  | .r7h40 => M155Alt3FiniteSeriesR7H40.cert
  | .c3 => M155Alt3FiniteSeriesC3.cert
  | .cv => M155Alt3FiniteSeriesCv.cert
  | .w11 => M155Alt3FiniteSeriesW11.cert
  | .da => M155Alt3FiniteSeriesDa.cert

def sixthBarred : CPoly :=
  addP (derivD B 4 comps s5) (shiftP 512 (B + 256^5) s5)

def baseExpr (i : ℕ) : ChartCalc.Expr :=
  if i < 7 then .var i else if i < 10 then .invVar (i-7) else .var (i-3)

def daExpr : ChartCalc.Expr := .add (.var 8) (.neg (.add (.pow (.var 3) 2)
  (.mul (.rat 2) (.mul (.var 7) (.mul (.var 0) (.var 1))))))

def packedLetter (i : ℕ) : Option Frac :=
  if i < 24 then (baseExpr i).compile B
  else match i with
  | 25 => daExpr.compile B
  | 26 => some ⟨r1, r1Den, 0⟩
  | 27 => some ⟨s1, s1Den, 0⟩
  | 28 => some ⟨r2, r2Den, 1⟩
  | 29 => some ⟨s2, s2Den, 1⟩
  | 30 => some ⟨r3, r3Den, 2⟩
  | 31 => some ⟨s3, s3Den, 2⟩
  | 32 => some ⟨r4, r4Den, 3⟩
  | 33 => some ⟨s4, s4Den, 3⟩
  | 34 => some ⟨r5, r5Den, 4⟩
  | 35 => some ⟨s5, s5Den, 4⟩
  | 36 => some ⟨r6, r6Den, 5⟩
  | 37 => some ⟨sixthBarred, 512*s5Den, 5⟩
  | _ => none

def Row.chartFraction : Row → Frac
  | .r0xi => ⟨A1.X0, 64, 4⟩
  | .r1w12 => ⟨Upper.row1Packed, 1024, 4⟩
  | .r2w21 => ⟨Upper.row2Packed, 1024, 4⟩
  | .r3h04 => ⟨A1.X3, 196608, 4⟩
  | .r4h13 => ⟨A1.X4, 49152, 4⟩
  | .r5h22 => ⟨Upper.X5, 32768, 4⟩
  | .r6h31 => ⟨Upper.X6, 49152, 4⟩
  | .r7h40 => ⟨Upper.X7, 196608, 4⟩
  | _ => ⟨[],1,0⟩

def Row.compare (r : Row) : Bool :=
  let f := ChartCalc.Expr.raw .var 38 r.clearing.source.num r.clearing.source.den
  match f.specialize B packedLetter with
  | none => false
  | some g => ((g.add B r.chartFraction.neg).map (·.num.isEmpty)).getD false

end
end QS.CurveNoPoleIIIProof
