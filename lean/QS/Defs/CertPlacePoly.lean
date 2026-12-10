module

public import QS.Defs.CertBranchPoly
public import Mathlib.Algebra.Field.Defs

/-! Rational multiples of M169 polynomials and the inverse pairs of M152 charts. -/

@[expose] public section

namespace QS.Cert.Place

noncomputable section

/-- The numerator uses M169's packed exponents. Each input denominator must be positive. -/
structure Poly where
  num : CPoly
  den : ℕ := 1

def Poly.valid (n : ℕ) (p : Poly) : Bool := 0 < p.den && Branch.inScope n p.num

def Poly.value {K : Type*} [Field K] (x : ℕ → K) (p : Poly) : K :=
  eval x p.num / (p.den : K)

abbrev Pairs := List (ℕ × ℕ)

/-- Each inverse symbol and each variable it inverts belongs to a single pair. -/
def pairsValid (n : ℕ) (ps : Pairs) : Bool :=
  let slots := ps.flatMap fun (i, j) => [i, j]
  slots.all (· < n) && slots.Nodup

def cancelCode (ps : Pairs) (m : ℕ) : ℕ :=
  ps.foldl (fun a (i,j) =>
    let k := min (digit a i) (digit a j)
    a - k * (256^i + 256^j)) m

/-- Use the sorted input unchanged when it already has no opposite factors. Otherwise
collect terms again: inverse cancellation can reverse the order or annihilate coefficients. -/
def reducePairs (ps : Pairs) (f : CPoly) : CPoly :=
  if ps.isEmpty || f.all (fun t => ps.all fun (i,j) => digit t.2 i == 0 || digit t.2 j == 0)
  then f else sumAll (f.map fun (c,m) => [(c, cancelCode ps m)])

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

def Poly.equal (p q : Poly) : Bool := (p.add q.neg).num.isEmpty

def Poly.mul (ps : Pairs) (p q : Poly) : Option Poly := do
  let f ← Branch.checkedMul p.num q.num
  return ⟨reducePairs ps f, p.den * q.den⟩

end

end QS.Cert.Place
