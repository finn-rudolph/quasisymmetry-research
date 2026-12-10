module

public import QS.Defs.CertBranchPoly
public import QS.Defs.CertElim
public import QS.Defs.CertMinor

/-! Inventory kind 9, C5 of M165's branch-points lemma. The kernel constructs all
truncated monomial multiples of the residual jets, with three local variables.
A specialized minor supplies the lower bound. Polynomial column relations supply
the upper bound over the parameter function field. -/

@[expose] public section

namespace QS.Cert.BranchRank

noncomputable section

/-- Local monomial codes on (a,s,h) paired with their polynomial coefficients.
A single positive integer clears the rational denominators of a generator. -/
structure Jet where
  terms : List (ℕ × CPoly)
  den : ℕ := 1

/-- The indicated free column times its nonzero diagonal, plus the listed multiples
of pivot columns, must vanish in every row. The weights are parameter polynomials. -/
structure Relation where
  col : ℕ
  diagonal : CPoly
  weights : List (ℕ × CPoly)

/-- The point declares the parameter alphabet. Pivot columns and multiplier monomials
are *local codes*. A selected row is a generator index and a multiplier code. -/
structure Certificate where
  order : ℕ
  rank : ℕ
  generators : List Jet
  pivots : List ℕ
  relations : List Relation
  point : List ℕ
  rows : List (ℕ × ℕ)
  prime : ℕ

/-- All standard monomials in ℚ[a,s,h]/(a,s,h)^(e+1), in increasing code order. -/
def columns (e : ℕ) : List ℕ := (List.range (e+1)).flatMap fun h =>
  (List.range (e-h+1)).flatMap fun s =>
    (List.range (e-h-s+1)).map fun a => a + 256*s + 65536*h

def localDegree (m : ℕ) : ℕ := digit m 0 + digit m 1 + digit m 2

def Jet.valid (n : ℕ) (f : Jet) : Bool :=
  0 < f.den && ModArith.ascBelow (f.terms.map Prod.fst) (256^3) &&
    f.terms.all fun t => Branch.inScope n t.2 && !t.2.isEmpty

/-- Coefficients of the truncated product of a multiplier and a generator numerator.
The degree bound below 256 in the head check prevents carries in every retained sum. -/
def productRow (e b : ℕ) (f : Jet) : List (ℕ × CPoly) :=
  let d := localDegree b
  f.terms.filterMap fun (m,q) =>
    if localDegree m + d ≤ e then some (m+b,q) else none

def head (c : Certificate) : Bool :=
  let cs := columns c.order
  let n := c.point.length
  c.order < 256 && c.generators.all (Jet.valid n) &&
    c.rank == c.pivots.length && c.pivots.Nodup && c.pivots.all cs.contains &&
    c.relations.map Relation.col == cs.filter (fun j => !c.pivots.contains j) &&
    c.relations.all (fun r => !r.diagonal.isEmpty && Branch.inScope n r.diagonal &&
      (r.weights.map Prod.fst).Nodup &&
      r.weights.all (fun (j,v) => c.pivots.contains j && Branch.inScope n v)) &&
    c.rows.length == c.rank && c.rows.all (fun (i,b) => i < c.generators.length && cs.contains b)

/-- A nonzero minor at one point, recomputed from selected generator multiples. -/
def minor (c : Certificate) : Bool :=
  ModArith.isPrimeTD c.prime &&
    let mat := c.rows.map fun (i,b) =>
      let row := productRow c.order b (c.generators[i]?.getD ⟨[],1⟩)
      c.pivots.map fun j => ModArith.modZ c.prime (evalAt c.point ((row.lookup j).getD []))
    match detLoop c.prime c.rank 1 1 mat with
    | none => false
    | some (_,num) => num % c.prime != 0

/-- An entry of the product of the coefficient matrix with a stored null vector. -/
def annihilates (row : List (ℕ × CPoly)) (r : Relation) : Bool :=
  let v := (r.col, r.diagonal) :: r.weights
  checkSum (v.filterMap fun (j,a) => (row.lookup j).map fun b => (a,b))

/-- The upper bound can be checked one generator at a time. -/
def generatorCheck (c : Certificate) (f : Jet) : Bool :=
  (columns c.order).all fun b =>
    let row := productRow c.order b f
    row.isEmpty || c.relations.all (annihilates row)

def check (c : Certificate) : Bool := head c && minor c && c.generators.all (generatorCheck c)

end
end QS.Cert.BranchRank
