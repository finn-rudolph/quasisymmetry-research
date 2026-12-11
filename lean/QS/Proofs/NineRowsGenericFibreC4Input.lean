module

public import QS.Lib.NineRowsGenericFibreDirections
public import QS.Data.NineRowsGenericFibreClosedJets
public import QS.Defs.CertBranchJetAlgebra

/-! M165 C4. Elimination of one pivot coordinate gives a quotient of the
corrected local equations in three variables. Its dimension is seven at
each of the three centres in both directions. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.BranchRank ClosedJets
noncomputable section

inductive Centre
  | u
  | v
  | q
  deriving DecidableEq

def Centre.order : Centre → ℕ
  | .u | .v => 3
  | .q => 4

def Centre.lift {A : Type*} (b : Centre) (one pivot a s h : A) : Fin 5 → A :=
  match b with
  | .u => ![a,one,s,pivot,h]
  | .v => ![a,s,one,pivot,h]
  | .q => ![one,a,s,pivot,h]

def closedCertificate : Direction → Centre → Certificate
  | .d135,.u => D135U.cert
  | .d135,.v => D135V.cert
  | .d135,.q => D135Q.cert
  | .d123,.u => D123U.cert
  | .d123,.v => D123V.cert
  | .d123,.q => D123Q.cert

def thickCertificate : Direction → Centre → Certificate
  | .d135,.u => D135U.thick
  | .d135,.v => D135V.thick
  | .d135,.q => D135Q.thick
  | .d123,.u => D123U.thick
  | .d123,.v => D123V.thick
  | .d123,.q => D123Q.thick

def closedPivot : Direction → Centre → Place.Poly
  | .d135,.u => D135U.pivot
  | .d135,.v => D135V.pivot
  | .d135,.q => D135Q.pivot
  | .d123,.u => D123U.pivot
  | .d123,.v => D123V.pivot
  | .d123,.q => D123Q.pivot

-- The six matrices have twenty or thirty-five jet monomial columns.
set_option maxRecDepth 12000 in
set_option maxHeartbeats 1000000 in
theorem closed_checks (d : Direction) (b : Centre) : check (closedCertificate d b) = true := by
  cases d <;> cases b <;> decide +kernel

theorem closed_order (d : Direction) (b : Centre) : (closedCertificate d b).order = b.order := by
  cases d <;> cases b <;> rfl


end
end QS.NineRowsGenericFibreProof
