module

public import QS.Proofs.CertBranchRank_witness
public import QS.Proofs.CertBranchRankSound
public import QS.Lib.CertBranchRankCoordinates
import Mathlib.Tactic.FinCases

/-! Generic-position four-jets at the two conic branch points, M165 C5. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.BranchRank Cert.BranchRank.Examples
noncomputable section

inductive SlopeCentre | u | v
  deriving DecidableEq

def branchJets : SlopeCentre → List Jet | .u => U.jets | .v => V.jets

def branchCert : SlopeCentre → Fin 4 → Certificate
  | .u => ![U.cert0,U.cert1,U.cert2,U.cert3]
  | .v => ![V.cert0,V.cert1,V.cert2,V.cert3]

def fourJetLengths : Fin 4 → ℕ := ![17,10,16,17]

theorem branch_checks (b : SlopeCentre) (p : Fin 4) : check (branchCert b p) = true := by
  obtain ⟨u0,u1,u2,u3,v0,v1,v2,v3,_⟩ := CertBranchRank_witness.proof
  cases b <;> fin_cases p
  exacts [u0,u1,u2,u3,v0,v1,v2,v3]

theorem branch_jet_lower (b : SlopeCentre) (p : Fin 4) (K : Type) [Field K] [CharZero K] (x : ℕ → K) :
    fourJetLengths p ≤ Module.finrank K (JetRing K 4 ⧸ jetIdeal x 4 (branchCert b p).generators) := by
  let c := branchCert b p
  have h := (CertBranchRankSound.proof c (branch_checks b p)).2.2 K x
  have hc : c.order = 4 := by cases b <;> fin_cases p <;> rfl
  have hr : fourJetLengths p + c.rank = 35 := by cases b <;> fin_cases p <;> rfl
  have hn : (c.order+3).choose 3 = fourJetLengths p + c.rank := (congrArg (fun n : ℕ => (n+3).choose 3) hc).trans hr.symm
  rw [hn] at h
  have H := Nat.le_of_add_le_add_right h
  cases b <;> fin_cases p <;> exact H

theorem branch_jet_generic (b : SlopeCentre) (p : Fin 4) :
    let K := FractionRing (MvPolynomial (Fin 16) ℚ)
    Module.finrank K (JetRing K 4 ⧸ jetIdeal (genericPoint 16) 4 (branchCert b p).generators) = fourJetLengths p := by
  let c := branchCert b p
  have h := (CertBranchRankSound.proof c (branch_checks b p)).2.1
  have hc : c.order = 4 := by cases b <;> fin_cases p <;> rfl
  have hn : c.point.length = 16 := by cases b <;> fin_cases p <;> rfl
  have hr : fourJetLengths p + c.rank = 35 := by cases b <;> fin_cases p <;> rfl
  have hs : (c.order+3).choose 3 = fourJetLengths p + c.rank := (congrArg (fun n : ℕ => (n+3).choose 3) hc).trans hr.symm
  rw [hs] at h
  have H := Nat.add_right_cancel h
  cases b <;> fin_cases p <;> exact H

/-- Multiplication by h identifies the dimension used by the boundary
with the difference between the whole quotient and its quotient modulo h. -/
theorem branch_h_length {K A : Type} [Field K] [CommRing A] [Algebra K A] [Module.Finite K A]
    (h : A) (hA : 17 ≤ Module.finrank K A) (hh : Module.finrank K (A ⧸ Ideal.span {h}) ≤ 10) :
    7 ≤ Module.finrank K (Ideal.span {h} : Ideal A) := by
  have he := ((Ideal.span {h}).restrictScalars K).finrank_quotient_add_finrank
  change Module.finrank K (A ⧸ Ideal.span {h}) + Module.finrank K (Ideal.span {h} : Ideal A) = _ at he
  omega

end
end QS.NineRowsGenericFibreProof
