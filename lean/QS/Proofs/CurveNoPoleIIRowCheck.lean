module

public import QS.Proofs.CurveNoPoleIIBarredJet
public import QS.Proofs.ChartNormalizedJets
public import QS.Proofs.CertAUpperSound
public import QS.Lib.PolynomialSubstitution
public import QS.Defs.CertPlacePoly

@[expose] public section
namespace QS.CurveNoPoleIIProof
open ChartCalc Cert Cert.ChartJet

noncomputable section

def baseExpr (i : ℕ) : Expr :=
  if i < 7 then .var i else if i < 10 then .invVar (i-7) else .var (i-3)

def jetArg : ℕ → Option Frac
  | 0 => some ⟨r1,r1Den,0⟩ | 1 => some ⟨s1,s1Den,0⟩
  | 2 => some ⟨r2,r2Den,1⟩ | 3 => some ⟨s2,s2Den,1⟩
  | 4 => some ⟨r3,r3Den,2⟩ | 5 => some ⟨s3,s3Den,2⟩
  | 6 => some ⟨r4,r4Den,3⟩ | 7 => some ⟨s4,s4Den,3⟩
  | 8 => some ⟨r5,r5Den,4⟩ | 9 => some ⟨s5,s5Den,4⟩
  | 10 => some ⟨r6,r6Den,5⟩ | 11 => some ⟨sixthBarred,sixthDen,5⟩
  | _ => none

def rowArg (r : Frac) (i : ℕ) : Option Frac :=
  if i < 24 then (baseExpr i).compile B else if i < 26 then some (Frac.constant 0)
  else if i = 38 then some r else jetArg (i-26)

def rowCheck (r : Frac) (p : Cert.Place.Poly) : Bool :=
  let error := (Expr.raw .var 38 p.num p.den).add (Expr.var 38).neg
  match error.specialize B (rowArg r) with
  | some f => f.num.isEmpty
  | none => false

def numeratorCheck (e : Expr) (p : CPoly) : Bool :=
  match e.compile 0 with
  | some q => q.den == 1 && q.depth == 0 && isNil (addP q.num (negP p))
  | none => false

def factoredCheck (r : Frac) (e : Expr) (d : ℕ) : Bool :=
  let error := e.add (((Expr.rat d).mul (.var 38)).neg)
  match error.specialize B (rowArg r) with
  | some f => f.num.isEmpty
  | none => false

end
end QS.CurveNoPoleIIProof
