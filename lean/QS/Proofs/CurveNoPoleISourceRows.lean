module

public import QS.Proofs.CurveNoPoleICharts
public import QS.Data.CurveNoPoleIJetS6
public import QS.Proofs.GermPoleJetCheck
public import QS.Proofs.CertAUpperChecks
public import QS.Proofs.CertA1
public import QS.Data.CertA1
public import QS.Lib.PolynomialSubstitution
public import QS.Defs.TStarRows8

/-! Polynomial comparison between the eight true-jet sources and the packed
numerators of all eight frozen specialized chart rows. -/

@[expose] public section
namespace QS.CurveNoPoleIProof.SourceRow
open Cert Cert.Place Cert.ChartJet TStar ChartCalc
noncomputable section

def certificate : Fin 8 → Clearing :=
  ![Cert.Data.M155ClearingR0Xi.cert,Cert.Data.M155ClearingR1W12.cert,
    Cert.Data.M155ClearingR2W21.cert,Cert.Data.M155ClearingR3H04.cert,
    Cert.Data.M155ClearingR4H13.cert,Cert.Data.M155ClearingR5H22.cert,
    Cert.Data.M155ClearingR6H31.cert,Cert.Data.M155ClearingR7H40.cert]

def rowNum : Fin 8 → CPoly := ![A1.X0,A1.X1,ChartRowCert.X2,A1.X3,A1.X4,Upper.X5,Upper.X6,Upper.X7]
def rowDen : Fin 8 → ℕ := ![64,1024,1024,196608,49152,32768,49152,196608]

def arg (i : ℕ) : Option Frac :=
  if i < 7 then some (.letter i) else if i < 10 then (ChartCalc.Expr.invVar (i-7)).compile B
  else if i < 24 then some (.letter (i-3)) else if i < 26 then none
  else if i = 36 then some ⟨r6,r6Den,5⟩ else if i = 37 then some ⟨s6,s6Den,5⟩
  else if i < 36 then GermPole.packedJet (i%2 == 1) ((i-26)/2+1) else none

def sourceExpr (i : Fin 8) : ChartCalc.Expr :=
  let p := (certificate i).source
  .raw .var 38 p.num p.den

def target (i : Fin 8) : Frac := ⟨rowNum i,rowDen i,4⟩

def compare (i : Fin 8) : Bool := Id.run do
  let some p := (sourceExpr i).specialize B arg | return false
  let some q := p.add B (target i).neg | return false
  return q.num.isEmpty

end
end QS.CurveNoPoleIProof.SourceRow
