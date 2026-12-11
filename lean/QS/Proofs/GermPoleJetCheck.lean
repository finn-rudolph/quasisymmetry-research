module

public import QS.Data.GermPoleSourceF
public import QS.Data.GermPoleSourceW
public import QS.Data.GermPoleSourceR1
public import QS.Data.GermPoleSourceR2
public import QS.Proofs.ChartNormalizedJets
public import QS.Proofs.ChartRowW12Division
public import QS.Proofs.ChartRowW21Division

/-! Specialize the source polynomials to the packed, recursively certified chart jets.
Both polarized rows carry their actual power of t, including its extra factor in R2. -/

@[expose] public section
namespace QS.GermPole

open ChartCalc Cert Cert.ChartJet
noncomputable section

def packedJet : Bool → ℕ → Option Frac
  | false, 1 => some ⟨r1, r1Den, 0⟩ | true, 1 => some ⟨s1, s1Den, 0⟩
  | false, 2 => some ⟨r2, r2Den, 1⟩ | true, 2 => some ⟨s2, s2Den, 1⟩
  | false, 3 => some ⟨r3, r3Den, 2⟩ | true, 3 => some ⟨s3, s3Den, 2⟩
  | false, 4 => some ⟨r4, r4Den, 3⟩ | true, 4 => some ⟨s4, s4Den, 3⟩
  | false, 5 => some ⟨r5, r5Den, 4⟩ | true, 5 => some ⟨s5, s5Den, 4⟩
  | _, _ => none

def jetSide (i : ℕ) : Bool := i % 2 == 1
def jetLevel (i : ℕ) := (i-18)/2+1
def baseSlot (i : ℕ) := if i < 4 then i else i+3

def packedArg (i : ℕ) : Option Frac :=
  if i < 18 then some (.letter (baseSlot i))
  else if i < 28 then do
    let p ← packedJet (jetSide i) (jetLevel i)
    (.letter (if jetSide i then 2 else 1) : Frac).mul p
  else if i = 28 then some ⟨A1.X1, 1024, 4⟩
  else if i = 29 then some ⟨ChartRowCert.X2, 1024, 4⟩
  else none

inductive Source | F | W | R1 | R2 deriving DecidableEq, Inhabited
def Source.expr : Source → Expr
  | .F => Data.sourceF | .W => Data.sourceW | .R1 => Data.sourceR1 | .R2 => Data.sourceR2

def Source.error (a : Source) : Expr :=
  match a with
  | .F | .W => a.expr
  | .R1 => .add a.expr (.neg (.mul (.var 0) (.var 28)))
  | .R2 => .add a.expr (.neg (.mul (.pow (.var 0) 2) (.var 29)))

def Source.check (a : Source) : Bool :=
  match a.error.specialize ChartJet.B packedArg with
  | some p => p.num.isEmpty
  | none => false

end
end QS.GermPole
