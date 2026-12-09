module

public import QS.Defs.CertCheck

/-! Polynomial operations for the branch checker (M152/1, Steps). Each product that adds
packed monomial codes goes through a carry check, including intermediate powers. -/

@[expose] public section

namespace QS.Cert.Branch

noncomputable section

def one : CPoly := [(1, 0)]

def coord (j : ℕ) : CPoly := [(1, Nat.pow 256 j)]

/-- Increasing codes, all below the limit, with nonzero coefficients. -/
def termsFit (limit lo : ℕ) : CPoly → Bool
  | [] => true
  | (c, m) :: ts => !intIsZero c && Nat.ble lo m && Nat.blt m limit &&
      termsFit limit (Nat.succ m) ts

def inScope (n : ℕ) (p : CPoly) : Bool := termsFit (Nat.pow 256 n) 0 p

def requireB (b : Bool) : Option Unit := bif b then some () else none

/-- A traversal that fails on the first missing entry. -/
def collect {α β : Type} (f : α → Option β) : List α → Option (List β)
  | [] => some []
  | a :: as => do
      let b ← f a
      let bs ← collect f as
      return b :: bs

def checkedMul (p q : CPoly) : Option CPoly :=
  bif noCarry (orAll p) (orAll q) then some (mulP p q) else none

/-- Multiply an accumulator by a positive or zero number of copies of a polynomial. -/
def timesPower (p : CPoly) : ℕ → CPoly → Option CPoly
  | 0, acc => some acc
  | n + 1, acc => do
      let acc' ← checkedMul acc p
      timesPower p n acc'

/-- Multiply the given coefficient by the product of the listed powers. -/
def powerProduct : List (CPoly × ℕ) → CPoly → Option CPoly
  | [], acc => some acc
  | (p, e) :: ps, acc => do
      let _ ← requireB (Nat.blt 0 e)
      let acc' ← timesPower p e acc
      powerProduct ps acc'

/-- Compare a positive multiple of a polynomial with a sum of polynomial products. -/
def checkCombination (s : ℕ) (p : CPoly) (pairs : List (CPoly × CPoly)) : Bool :=
  Nat.blt 0 s && checkSum (([(Int.neg (Int.ofNat s), 0)], p) :: pairs)

/-- Greatest exponent of the selected coordinate among the terms (zero for an empty sum). -/
def degreeAt (j : ℕ) (p : CPoly) : ℕ :=
  p.foldr (fun t d => Nat.max (digit t.2 j) d) 0

/-- Form the polynomial D^d f(x_j=b/D), term by term and without division.
The removed digit contributes k copies of b and d-k copies of D. -/
def pivotForm (j : ℕ) (D b f : CPoly) : Option CPoly :=
  let d := degreeAt j f
  bif Nat.beq d 0 then some f else do
    let terms ← collect (fun t => do
      let k := digit t.2 j
      let rest := Nat.sub t.2 (Nat.mul k (Nat.pow 256 j))
      let a ← timesPower b k [(t.1, rest)]
      timesPower D (Nat.sub d k) a) f
    return sumAll terms

/-- Set coordinate j to one. Codes that become equal have their coefficients added. -/
def atOne (j : ℕ) (p : CPoly) : CPoly :=
  sumAll (p.map fun t => [(t.1, Nat.sub t.2 (Nat.mul (digit t.2 j) (Nat.pow 256 j)))])

/-- Weighted degree of one monomial. Unlisted trailing weights are zero. -/
def weight : List ℤ → ℕ → ℤ
  | [], _ => 0
  | w :: ws, m =>
      Int.add (Int.mul w (Int.ofNat (Nat.mod m 256))) (weight ws (Nat.div m 256))

def hasWeight (ws : List ℤ) (d : ℤ) (p : CPoly) : Bool :=
  p.all fun t => intIsZero (Int.sub (weight ws t.2) d)

def homogeneous (ws : List ℤ) : CPoly → Bool
  | [] => true
  | t :: ts => hasWeight ws (weight ws t.2) ts

end

end QS.Cert.Branch
