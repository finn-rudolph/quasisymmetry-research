module

public import QS.Defs.CertSeries

/-! Clearing in twisted jets (`lean/statements/CertPlaceSound.md`, Clearing in twisted jets;
`swarm/M155/lemma_addendum.md`, clause T; M155/1 §2). The letters: X91's 24 (`t c d a u v η ti ci di` and the
fourteen constants, slots 0-23), then `D t`, `D a` (24, 25), then the jet pairs: `r_k, s_k` (slots `24 + 2k`,
`25 + 2k`) in the source, `c_[k], d_[k]` in the result. The check is an identity of polynomials, independent of
any series: it holds even where `c` or `d` vanishes at the place. -/

@[expose] public section

namespace QS.Cert.Place

noncomputable section

/-- The letter `j`. -/
def Poly.variable (j : ℕ) : Poly := ⟨Branch.coord j, 1⟩

/-- The inverse pairs `(t, ti)`, `(c, ci)`, `(d, di)`. -/
def twistPairs : Pairs := [(0,7), (1,8), (2,9)]

/-- c_[j]/c or d_[j]/d at slot j in the paired tail. -/
def ratioAt (j : ℕ) : Poly :=
  ⟨[(1, 256^(26+j) + 256^(8+j%2))],1⟩

/-- Clause T (i): `u = c_[1]/c`, `v = d_[1]/d`, `η = (c_[2]/c - d_[2]/d)/2`, `r_k = c_[k]/c`,
`s_k = d_[k]/d`; every other letter is itself. -/
def twistImage (i : ℕ) : Poly :=
  if i == 4 then ratioAt 0 else if i == 5 then ratioAt 1 else if i == 6 then
    ⟨addP (ratioAt 2).num (negP (ratioAt 3).num), 2⟩
  else if 26 ≤ i then ratioAt (i-26) else .variable i

/-- `acc * q ^ e`, normalized; fails on a carry. -/
def Poly.times (ps : Pairs) (q : Poly) : ℕ → Poly → Option Poly
  | 0, acc => some acc
  | e+1, acc => do q.times ps e (← acc.mul ps q)

/-- One round of a balanced sum: neighbours are added in pairs. -/
def Poly.pairUp : List Poly → List Poly
  | p :: q :: rest => p.add q :: Poly.pairUp rest
  | ps => ps

/-- `k` rounds of `pairUp`, then the rest added in a row: with `k` the length, a balanced sum. -/
def Poly.sumRounds : ℕ → List Poly → Poly
  | 0, ps => ps.foldr Poly.add .zero
  | k + 1, ps => match ps with
    | [] => .zero
    | [p] => p
    | ps => Poly.sumRounds k (Poly.pairUp ps)

/-- Substitute `image j` for every letter `j < n` term by term, normalizing every product, and add the
images of the terms in a balanced sum. Every product of monomial codes is guarded. -/
def Poly.substitute (n : ℕ) (ps : Pairs) (image : ℕ → Poly) (p : Poly) : Option Poly := do
  let ts ← Branch.collect (fun (t : ℤ × ℕ) =>
    (List.range n).foldlM (fun a j => (image j).times ps (digit t.2 j) a) (Poly.mk [(t.1, 0)] p.den)) p.num
  return Poly.sumRounds ts.length ts

/-- A clearing: the source `B` in the true jets, the powers of `c, d, t`, the scale `scaleNum / scaleDen`
and the result `C` in the twisted jets. -/
structure Clearing where
  jets : ℕ
  source : Poly
  cPower : ℕ
  dPower : ℕ
  tPower : ℕ
  scaleNum : ℤ
  scaleDen : ℕ
  result : Poly

def Clearing.arity (c : Clearing) : ℕ := 26 + 2*c.jets

/-- The check: `C` is free of `u v η ti ci di`, and `scale * c ^ m * d ^ n * t ^ g * B` with clause T (i)
substituted and normalized is `C`. -/
def checkClearing (c : Clearing) : Bool := Id.run do
  if !(2 ≤ c.jets && c.source.valid c.arity && c.result.valid c.arity &&
      c.scaleNum != 0 && 0 < c.scaleDen) then return false
  if !c.result.num.all (fun t => [4,5,6,7,8,9].all fun j => digit t.2 j == 0) then return false
  let some p := c.source.substitute c.arity twistPairs twistImage | return false
  let some cp := (Poly.variable 1).times twistPairs c.cPower p | return false
  let some dp := (Poly.variable 2).times twistPairs c.dPower cp | return false
  let some tp := (Poly.variable 0).times twistPairs c.tPower dp | return false
  return (Poly.mk (tp.scale c.scaleNum).num (tp.den * c.scaleDen)).equal c.result

end

end QS.Cert.Place
