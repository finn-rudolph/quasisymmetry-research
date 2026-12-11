module

public import QS.Data.PositionPoleMinor
public import QS.Lib.SpecializedKernel
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Algebra.Algebra.Rat
import Mathlib.Tactic

/-! The Macaulay kernel obstructions on the two strata of the residue system. -/

@[expose] public section
namespace QS.TStar.PositionPole
open Matrix PositionPoleData Polynomial

def intValue {A : Type*} [CommRing A] (r : A) (cs : List ℤ) : A :=
  cs.foldr (fun (c : ℤ) t => (c:A)+r*t) 0

def coeffEntry {A : Type*} [CommRing A] (r : A) (i j : ℕ) : A :=
  intValue r (((coeffs[i]?.getD [])[j]?).getD [])

def square {A : Type*} [CommRing A] (r : A) : Matrix (Fin 42) (Fin 42) A :=
  fun i j => coeffEntry r i j

def column {A : Type*} [CommRing A] (r : A) : Fin 42 → A :=
  fun i => -(coeffEntry r i 42)

theorem map_intValue {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (r : R) (cs : List ℤ) :
    f (intValue r cs) = intValue (f r) cs := by
  induction cs with
  | nil => exact map_zero f
  | cons c cs ih => simp only [intValue,List.foldr_cons,map_add,map_mul,map_intCast] at *; rw [ih]

theorem map_square {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (r : R) :
    f.mapMatrix (square r) = square (f r) := by
  ext i j
  exact map_intValue f r _

theorem map_column {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (r : R) :
    f ∘ column r = column (f r) := by
  funext i
  exact (map_neg f _).trans (congrArg Neg.neg (map_intValue _ _ _))

def leftWitness : Matrix (Fin 42) (Fin 42) (ZMod 1009) :=
  fun i j => (((inverseAtTwo[i.val]?.getD [])[j.val]?).getD 0 : ℕ)

def specialPoint : Fin 42 → ZMod 1009 :=
  fun i => (normalAtTwo[i.val]?.getD 0 : ℕ)

def specialMatrix : Matrix (Fin 42) (Fin 42) (ZMod 1009) :=
  fun i j => (((atTwo[i.val]?.getD [])[j.val]?).getD 0 : ℕ)

private theorem specialMatrix_spec : square (2 : ZMod 1009) = specialMatrix := by decide +kernel

-- A stored inverse witnesses the rank without expanding a determinant of order 42.
set_option maxHeartbeats 3000000 in
theorem leftWitness_spec : leftWitness * square (2 : ZMod 1009) = 1 := by
  rw [specialMatrix_spec]
  apply _root_.funext
  intro i
  fin_cases i <;> decide +kernel

theorem specialPoint_spec : square (2 : ZMod 1009) *ᵥ specialPoint = column 2 := by
  decide +kernel

theorem specialPoint_binomial : specialPoint 13 * specialPoint 25 ≠ specialPoint 29 := by
  decide +kernel

end QS.TStar.PositionPole
