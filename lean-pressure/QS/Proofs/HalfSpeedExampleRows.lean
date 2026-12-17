module

public import QS.Lib.HalfSpeedExampleSubstitution
public import QS.Proofs.QuarticRigidityHalfTests

/-! Particular P5 on the half-speed conic. Read the existing triangular
equations backwards to *choose* profiles, setting the free c03 to zero.
Check the resulting identities directly on all six original numerators.
No necessity result about a P5 solution is used for sufficiency. -/

@[expose] public section

namespace QS.HalfSpeedExample

open Cert QuarticExample Quartic.RawHalf

noncomputable section

def unchanged (i : ℕ) : Scaled := ⟨1, [(1, 256 ^ i)]⟩

/-- Isolate the linear term in slot i. Only terms containing another
profile require back substitution. The checks below independently
validate the choices, including the slot indices and denominators. -/
def solve (i : ℕ) (p : CPoly) (σ : ℕ → Scaled := unchanged) : Scaled :=
  let coeff := (p.find? (fun t => t.2 == 256 ^ i)).getD (0,0)
  let bare := p.filter fun t => t.2 < 256 ^ 13
  let mixed := p.filter fun t => 256 ^ 13 ≤ t.2 && t.2 != 256 ^ i
  let q := Scaled.add ⟨1,bare⟩ (Scaled.subst σ mixed)
  ⟨coeff.1.toNat * q.den, negP q.num⟩

def slope := solve 16 solvepp
def curvature := solve 17 solvepp2
def current := solve 13 solveI4
def c30 := solve 38 solvec30
def b20 := solve 32 solveb20 (fun i => if i = 16 then slope else unchanged i)
def c12 := solve 28 solvec12 (fun i => if i = 38 then c30 else unchanged i)
def shear := solve 14 solvej2 fun i =>
  match i with
  | 16 => slope
  | 32 => b20
  | 38 => c30
  | 28 => c12
  | _ => unchanged i
def e40 := solve 44 solvee40 (fun i => if i = 17 then curvature else unchanged i)
def e22 := solve 34 solvee22 fun i =>
  if i = 17 then curvature else if i = 44 then e40 else unchanged i
def e04 := solve 24 solvee04 fun i =>
  if i = 17 then curvature else if i = 34 then e22 else unchanged i

def strength : ℕ → ℕ → Scaled
  | 0, 2 | 2, 0 => b20
  | 1, 2 => c12
  | 3, 0 => c30
  | 4, 0 => e40
  | 2, 2 => e22
  | 0, 4 => e04
  | _, _ => ⟨1, []⟩

def assign (i : ℕ) : Scaled :=
  if i < 20 then
    match i with
    | 13 => current
    | 14 => shear
    | 16 => slope
    | 17 => curvature
    | _ => unchanged i
  else strength ((i-20)/6) ((i-20)%6)

/-- Clear denominators in the substituted rows. -/
def common := 60 ^ 24

def checkRow (p : CPoly) (a : ℤ) (m : ℕ) (test : CPoly) : Bool :=
  let ps := parts 13 assign p
  divides common ps && noCarry m (orAll test) &&
    isNil (addP (cancel (combine common ps)) (shiftP (-a * common) m test))

/-- Only three scalar conditions remain. The shift codes in order
represent ω K¹⁰, K¹⁰ and ω² K⁹. -/
def identities : Prop :=
  checkRow pQ2 0 0 [] = true ∧ checkRow pC32 0 0 [] = true ∧
  checkRow pQ3 2160 (256^1 + 10*256^5) testQ3 = true ∧
  checkRow pC42 72 (10*256^5) testC42 = true ∧ checkRow pC43 0 0 [] = true ∧
  checkRow pQ4 864 (2*256^1 + 9*256^5) testQ4 = true

-- Full profile substitution, including all products in the order-four rows.
set_option maxHeartbeats 16000000 in
theorem rows : identities := by unfold identities; decide +kernel

end
end QS.HalfSpeedExample
