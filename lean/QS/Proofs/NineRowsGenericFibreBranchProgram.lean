module

public import QS.Proofs.NineRowsGenericFibreC5
public import QS.Proofs.NineRowsGenericFibreTop
public import QS.Lib.NineRowsGenericFibreMixedJets
public import QS.Data.NineRowsGenericFibreBranchPivots
import Mathlib.Tactic.FinCases

/-! M165 C5 from the nine packed C1 rows. The position product is tau=tcd.
The chart substitutes tau^4 times the three local coordinates a,s,eta
and tau^8 times h. The other velocity slope is fixed to one. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading Cert Cert.Place Cert.BranchRank
noncomputable section

def branchPivot : SlopeCentre → Jet | .u => BranchPivots.pivotU | .v => BranchPivots.pivotV
def otherExponent (b : SlopeCentre) (m : ℕ) := digit m (match b with | .u => 5 | .v => 4)
def localH (i : Fin 9) (m : ℕ) := velocityTarget i-packedVelocity m
def branchOrd (b : SlopeCentre) (i : Fin 9) (m : ℕ) := digit m 3+otherExponent b m+localH i m+digit m 6
def positionShift (b : SlopeCentre) (i : Fin 9) (m : ℕ) := 4*(branchOrd b i m+localH i m)

def branchExps (b : SlopeCentre) (i : Fin 9) (m : ℕ) (j : Fin 19) : ℕ :=
  match j.val with
  | 0 => digit m 3
  | 1 => otherExponent b m
  | 2 => localH i m
  | 3 => digit m 0 + positionShift b i m
  | 4 => digit m 1 + positionShift b i m
  | 5 => digit m 2 + positionShift b i m
  | n+6 => digit m (n+8)

def branchLowCode (b : SlopeCentre) (i : Fin 9) (m : ℕ) :=
  packDigits (List.ofFn (fun j : Fin 6 => branchExps b i m (j.castLE (by decide))))

def branchCode (b : SlopeCentre) (i : Fin 9) (m : ℕ) := branchLowCode b i m + 256^6*(m/256^8)

def branchCodeFits (b : SlopeCentre) (i : Fin 9) (m : ℕ) :=
  decide (branchLowCode b i m < 256^6) && (List.finRange 6).all fun j =>
    digit (branchLowCode b i m) j == branchExps b i m (j.castLE (by decide))

def branchSlice (b : SlopeCentre) (i : Fin 9) (e : Fin 5) : CPoly :=
  ((storedRow i).filter fun t => decide (branchOrd b i t.2 ≤ 4) && digit t.2 6 == e.val).map
    fun t => (t.1,branchCode b i t.2)

def branchProgram (b : SlopeCentre) (i : Fin 9) : Option Place.Poly :=
  let o := filteredOps localDegree 4
  let pivot := some (mixedJet (branchPivot b))
  o.sum ((List.finRange 5).map fun j =>
    o.mul (some (sortedPoly (branchSlice b i j))) (o.product (List.replicate j.val pivot)))

def branchPrimitive (b : SlopeCentre) (i : Fin 9) : Jet :=
  if i.val=0 then ⟨[],1⟩ else (branchJets b).getD (i.val-1) ⟨[],1⟩

def unitFactorCode (i : Fin 9) :=
  let n := positionBias i + 4
  256^3*((n+(unitExponent (nineIndex i)).toNat)+256*((n+1)+256*(n+1)))

def branchExpected (b : SlopeCentre) (i : Fin 9) :=
  ordinaryOps.mul (some ⟨[(storedDen i,unitFactorCode i)],1⟩) (some (mixedJet (branchPrimitive b i)))

def branchSourceCheck (b : SlopeCentre) (i : Fin 9) := samePoly (branchProgram b i) (branchExpected b i)

-- The C1 generator stored twenty-one slots and the mixed comparison uses nineteen nonnegative bytes.
set_option maxRecDepth 16000 in
set_option maxHeartbeats 1500000 in
theorem branch_code_fits (b : SlopeCentre) (i : Fin 9) :
    (storedRow i).all (fun t => if branchOrd b i t.2 ≤ 4 then branchCodeFits b i t.2 else true) = true := by
  cases b <;> fin_cases i <;> decide +kernel

theorem branch_pivot_valid (b : SlopeCentre) :
    0<(branchPivot b).den ∧ ∀ t ∈ (branchPivot b).terms, t.1 < 256^3 ∧ 0 < localDegree t.1 := by
  have H : 0 < (branchPivot b).den ∧ ((branchPivot b).terms.all fun t => decide (t.1<256^3 ∧ 0<localDegree t.1)) = true := by
    cases b <;> decide +kernel
  exact ⟨H.1,fun t ht => of_decide_eq_true (List.all_eq_true.mp H.2 t ht)⟩

end
end QS.NineRowsGenericFibreProof
