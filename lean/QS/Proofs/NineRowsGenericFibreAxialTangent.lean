module

public import QS.Proofs.NineRowsGenericFibreFiniteLift
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! M160 C7 after the radial substitution, with C and D still variable.
All terms of first h-order at x=0, v=hV, eta=hE are read from the frozen
C1 integer rows. The tangent numerators have common denominator 40CD. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar TStar.Grading
noncomputable section

def tangentLetters {E : Type} (o : TableOps E) (x : ℕ → E) (j : ℕ) :=
  if j=0 ∨ (3≤j ∧ j≤7) then o.rat 1 else if j=12 then o.rat 4
  else if j=15 then o.mul (o.rat (-2)) (x 13) else x j

def tangentFactors {E : Type} (o : TableOps E) (x : ℕ → E) : Fin 3 → E :=
  let z := x 0
  let c := x 1
  let d := x 2
  let w := x 13
  let cd := o.mul c d
  let sum := o.add c d
  let z2w := o.mul (tablePower o z 2) w
  let z3s := o.mul (tablePower o z 3) sum
  let z4 := tablePower o z 4
  let z4fw := o.mul z4 (o.mul (x 8) w)
  let mul (n : ℚ) := o.mul (o.rat n)
  ![mul 40 cd,
    o.sum [mul 80 (o.mul cd sum),mul 20 (o.mul z2w (tableDiff o d c)),mul 6 z3s,mul 4 z4fw],
    o.sum [mul (-80) (o.mul cd d),mul (-20) (o.mul z2w d),mul (-3) z3s,mul (-2) z4fw,
      mul (-5) (o.mul z4 (o.add (x 16) (o.mul w w))) ]]

def axialDegree (i : Fin 9) (m : ℕ) := (velocityTarget i-packedVelocity m)+digit m 5+digit m 6
def tangentSlot (m : ℕ) : Fin 3 := if digit m 5=1 then 1 else if digit m 6=1 then 2 else 0
def tangentTerms (i : Fin 9) :=
  (storedRow i).filter (fun t => decide (digit t.2 4=0 ∧ axialDegree i t.2=1))

def tangentProgram {E : Type} (o : TableOps E) (x : ℕ → E) (i : Fin 9) : E :=
  let L := tangentLetters o x
  let F := tangentFactors o x
  balancedSum o ((tangentTerms i).map fun t =>
    o.mul (o.mul (packedValue o L 21 [t]) (tablePower o (x 0) (stateTarget i-packedState t.2))) (F (tangentSlot t.2)))

def tangentCheck (i : Fin 9) := matchesPoly (tangentProgram ordinaryOps (fun j => some (varPoly j)) i) Poly.zero

set_option maxRecDepth 12000 in
-- The C7 projection retains only the constant first-layer and two linear tangent terms.
set_option maxHeartbeats 1200000 in
theorem tangent_checks (i : Fin 9) : tangentCheck i=true := by fin_cases i <;> decide +kernel

end
end QS.NineRowsGenericFibreProof
