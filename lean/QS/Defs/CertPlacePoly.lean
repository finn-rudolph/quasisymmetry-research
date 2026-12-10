module

public import QS.Defs.CertBranchPoly
public import Mathlib.Algebra.Field.Defs

/-! Certificate polynomials with a denominator, and inverse pairs (`lean/statements/CertPlaceSound.md`,
Polynomials and Inverse pairs; M169's encoding, `QS/Defs/CertPoly.lean`; M152/1, Charts). -/

@[expose] public section

namespace QS.Cert.Place

noncomputable section

/-- M169's integer polynomial `num` divided by the positive integer `den`. -/
structure Poly where
  num : CPoly
  den : ℕ := 1

/-- Uses at most `n` letters (strictly increasing codes below `256 ^ n`, nonzero coefficients) and has a
positive denominator. -/
def Poly.valid (n : ℕ) (p : Poly) : Bool := 0 < p.den && Branch.inScope n p.num

/-- The value at the letters `x`. -/
def Poly.value {K : Type*} [Field K] (x : ℕ → K) (p : Poly) : K :=
  eval x p.num / (p.den : K)

/-- Inverse pairs `(i, j)`: the letters `x i` and `x j` multiply to `1`. -/
abbrev Pairs := List (ℕ × ℕ)

/-- Each inverse symbol and each variable it inverts belongs to a single pair. -/
def pairsValid (n : ℕ) (ps : Pairs) : Bool :=
  let slots := ps.flatMap fun (i, j) => [i, j]
  slots.all (· < n) && slots.Nodup

/-- Cancel the common power of the two letters of every pair in a monomial code. -/
def cancelCode (ps : Pairs) (m : ℕ) : ℕ :=
  ps.foldl (fun a (i,j) =>
    let k := min (digit a i) (digit a j)
    a - k * (256^i + 256^j)) m

/-- Use the sorted input unchanged when it already has no opposite factors. Otherwise
collect terms again: inverse cancellation can reverse the order or annihilate coefficients. -/
def reducePairs (ps : Pairs) (f : CPoly) : CPoly :=
  if ps.isEmpty || f.all (fun t => ps.all fun (i,j) => digit t.2 i == 0 || digit t.2 j == 0)
  then f else sumAll (f.map fun (c,m) => [(c, cancelCode ps m)])

/-- Laurent normalization of a polynomial. -/
def Poly.reduce (ps : Pairs) (p : Poly) : Poly := {p with num := reducePairs ps p.num}

def Poly.zero : Poly := ⟨[], 1⟩
def Poly.one : Poly := ⟨Branch.one, 1⟩

def Poly.neg (p : Poly) : Poly := {p with num := negP p.num}

def Poly.scale (s : ℤ) (p : Poly) : Poly :=
  if s == 0 then .zero else {p with num := shiftP s 0 p.num}

def Poly.add (p q : Poly) : Poly :=
  if p.num.isEmpty then q else if q.num.isEmpty then p else
  let g := p.den.gcd q.den
  let a := q.den / g
  let b := p.den / g
  ⟨addP ((p.scale a).num) ((q.scale b).num), p.den * a⟩

/-- Equality of values: the difference merges to the empty list. -/
def Poly.equal (p q : Poly) : Bool := (p.add q.neg).num.isEmpty

/-- The product, normalized; fails on a carry. -/
def Poly.mul (ps : Pairs) (p q : Poly) : Option Poly := do
  let f ← Branch.checkedMul p.num q.num
  return ⟨reducePairs ps f, p.den * q.den⟩

end

end QS.Cert.Place
