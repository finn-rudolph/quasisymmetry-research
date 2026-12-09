-- M167 pilot: a minimal reflective checker for sparse Laurent polynomial identities over ℤ.
-- Core Lean only (no Mathlib). Every function is structurally recursive, so the kernel can
-- reduce it (`decide +kernel`) and the compiler can run it (`native_decide`).
--
-- A polynomial is a list of terms (c, m): integer coefficient c, monomial code m.
-- The code packs 21 exponents into 8-bit fields: field i is bits 8i..8i+7.
-- Fields 0,1,2 (t, c, d) are Laurent: a factor stores e + 16 there (depth 1). A product of
-- k factors stores e + 16k ("depth k"); all terms compared in one identity have the same depth.
-- Inputs pass `valid`: fields < 32, Laurent fields >= 1, strictly ascending codes. Then sums of
-- at most 8 codes never carry, and a derivative never borrows (see result.md, soundness).
set_option autoImplicit false

namespace M167

abbrev Poly := List (Int × Nat)

/-- Merge `x` into the sorted list `ys`; `k` merges the rest of the first list. -/
def addAux (x : Int × Nat) (k : Poly → Poly) : Poly → Poly
  | [] => x :: k []
  | y :: ys =>
    bif Nat.blt x.2 y.2 then x :: k (y :: ys)
    else bif Nat.beq x.2 y.2 then
      (bif x.1 + y.1 == 0 then k ys else (x.1 + y.1, x.2) :: k ys)
    else y :: addAux x k ys

/-- Sum of two sorted polynomials (structural recursion on the first). -/
def addP : Poly → Poly → Poly
  | [], ys => ys
  | x :: xs, ys => addAux x (addP xs) ys

/-- Multiply by the term c·X^m (order preserving: codes are shifted by a constant). -/
def shiftP (c : Int) (m : Nat) : Poly → Poly
  | [] => []
  | (d, n) :: ps => (c * d, m + n) :: shiftP c m ps

def pairUp : List Poly → List Poly
  | p :: q :: rest => addP p q :: pairUp rest
  | l => l

/-- Balanced sum: `n` rounds of pairwise merges. -/
def sumRounds : Nat → List Poly → Poly
  | _, [] => []
  | _, [p] => p
  | 0, p :: ps => ps.foldl addP p
  | n + 1, ps => sumRounds n (pairUp ps)

def sumAll (ps : List Poly) : Poly := sumRounds ps.length ps

/-- Product, as a balanced sum of shifted copies of `p`, one per term of `q`. -/
def mulP (q p : Poly) : Poly := sumAll (q.map fun t => shiftP t.1 t.2 p)

/-- Partial derivative in the variable whose field starts at bit `sh`, with `unit = 2^sh`;
`bias` is what the field holds for exponent 0 (16·depth for Laurent fields, else 0). -/
def derivP (sh unit bias : Nat) : Poly → Poly
  | [] => []
  | (c, m) :: ps =>
    let f := (m >>> sh) &&& 255
    bif Nat.beq f bias then derivP sh unit bias ps
    else (c * (Int.ofNat f - Int.ofNat bias), m - unit) :: derivP sh unit bias ps

/-- A component of the derivation: (shift, unit, bias, D_x). -/
abbrev FieldComp := Nat × Nat × Nat × Poly

/-- D p = Σ_x ∂_x p · D_x as one balanced sum. -/
def derivD (fld : List FieldComp) (p : Poly) : Poly :=
  sumAll (fld.flatMap fun comp =>
    let dp := derivP comp.1 comp.2.1 comp.2.2.1 p
    comp.2.2.2.map fun t => shiftP t.1 t.2 dp)

def validAux (g : Nat) (prev : Nat) : Poly → Bool
  | [] => true
  | (_, m) :: ps =>
    Nat.blt prev m && Nat.beq (m &&& g) 0 && Nat.ble 1 (m &&& 255) &&
      Nat.ble 1 ((m >>> 8) &&& 255) && Nat.ble 1 ((m >>> 16) &&& 255) && validAux g m ps

/-- Strictly ascending codes, every field below the guard `g`, Laurent fields at least 1. -/
def valid (g : Nat) : Poly → Bool
  | [] => true
  | (_, m) :: ps =>
    Nat.beq (m &&& g) 0 && Nat.ble 1 (m &&& 255) && Nat.ble 1 ((m >>> 8) &&& 255) &&
      Nat.ble 1 ((m >>> 16) &&& 255) && validAux g m ps

def isNil : Poly → Bool
  | [] => true
  | _ => false

def allValid (g : Nat) : List Poly → Bool
  | [] => true
  | p :: ps => valid g p && allValid g ps

/-- The identity Σ q_i · p_i = 0, with every p_i valid at guard g. -/
def checkLin (g : Nat) (ps : List Poly) (terms : List (Poly × Poly)) : Bool :=
  allValid g ps && isNil (sumAll (terms.map fun t => mulP t.1 t.2))

end M167
open M167
-- (x+1)(x-1) - (x^2 - 1) = 0 with x at field 3 (code 2^24), Laurent fields 16 at depth 1
def one1 : Nat := 16 + 16*256 + 16*65536
#eval checkLin 0 [] [([(1, one1 + 2^24), (1, one1)], [(-1, one1), (1, one1 + 2^24)]), ([(-1, one1)], [(-1, one1), (1, one1 + 2*2^24)])]
example : checkLin 0 [] [([(1, one1 + 2^24), (1, one1)], [(-1, one1), (1, one1 + 2^24)]), ([(-1, one1)], [(-1, one1), (1, one1 + 2*2^24)])] = true := by decide +kernel
example : checkLin 0 [] [([(1, one1 + 2^24), (1, one1)], [(-1, one1), (1, one1 + 2^24)]), ([(-1, one1)], [(-1, one1), (1, one1 + 2*2^24)])] = true := by native_decide
