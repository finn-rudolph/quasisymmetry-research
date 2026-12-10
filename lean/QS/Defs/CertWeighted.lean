module

public import QS.Defs.CertPlacePoly

/-! M152/1, static chart and `expect`. The input is the polynomial after chart substitution. -/

@[expose] public section

namespace QS.Cert.Place

noncomputable section

structure Weighted where
  weights : List ℤ
  inverses : Pairs
  source : Poly
  degree : ℤ
  form : Poly

/-- Check an upper bound and its entire component. A block of a large polynomial may
contribute zero to the component at the common bound. -/
def checkBand (ws : List ℤ) (ps : Pairs) (d : ℤ) (block : Poly × Poly) : Bool :=
  let (src, form) := block
  let n := ws.length
  src.valid n && form.valid n &&
    let p := src.reduce ps
    p.num.all (fun t => Branch.weight ws t.2 ≤ d) &&
      (Poly.mk (p.num.filter fun t => Branch.weight ws t.2 == d) p.den).equal form

/-- A nonzero component attains the indicated maximal weight. -/
def checkWeighted (c : Weighted) : Bool :=
  pairsValid c.weights.length c.inverses && !c.form.num.isEmpty &&
    checkBand c.weights c.inverses c.degree (c.source, c.form)

/-- Kind 11 in the frozen `TStar.Grading.Universal` alphabet. -/
def chartWeights (ws : List ℤ) (p : Poly) (d : ℤ) (q : Poly) : Bool :=
  ws.length == 24 && checkWeighted ⟨ws, [(0,7),(1,8),(2,9)], p, d, q⟩

structure WeightedBlocks where
  weights : List ℤ
  inverses : Pairs
  degree : ℤ
  blocks : List (Poly × Poly)
  form : Poly

/-- The block inputs add to the polynomial. Possible overlaps between blocks require
adding the top components before checking that the bound is attained. -/
def checkBlocks (c : WeightedBlocks) : Bool :=
  pairsValid c.weights.length c.inverses && c.form.valid c.weights.length && !c.form.num.isEmpty &&
    c.blocks.all (checkBand c.weights c.inverses c.degree) &&
    (c.blocks.foldl (fun out b => out.add b.2) Poly.zero).equal c.form

end

end QS.Cert.Place
