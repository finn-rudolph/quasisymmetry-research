module

public import QS.Defs.CertSeries

/-! M155 clause T. The alphabet starts in the frozen order t,c,d,a,u,v,η,ti,ci,di and the
fourteen constants. Next are Dt,Da, then pairs r₁,s₁,r₂,s₂,… on input and c_[1],d_[1],…
on output. Clearing is checked before the series substitution, even when c or d has
zero or symbolic leading coefficient. -/

@[expose] public section

namespace QS.Cert.Place

noncomputable section

def Poly.variable (j : ℕ) : Poly := ⟨Branch.coord j, 1⟩

def twistPairs : Pairs := [(0,7), (1,8), (2,9)]

/-- c_[j]/c or d_[j]/d at slot j in the paired tail. -/
def ratioAt (j : ℕ) : Poly :=
  ⟨[(1, 256^(26+j) + 256^(8+j%2))],1⟩

def twistImage (i : ℕ) : Poly :=
  if i == 4 then ratioAt 0 else if i == 5 then ratioAt 1 else if i == 6 then
    ⟨addP (ratioAt 2).num (negP (ratioAt 3).num), 2⟩
  else if 26 ≤ i then ratioAt (i-26) else .variable i

def Poly.times (ps : Pairs) (q : Poly) : ℕ → Poly → Option Poly
  | 0, acc => some acc
  | e+1, acc => do q.times ps e (← acc.mul ps q)

/-- Substitute one fixed image per digit and collect Laurent coefficients before testing
which inverse letters survive. All products of monomial codes are guarded. -/
def Poly.substitute (n : ℕ) (ps : Pairs) (image : ℕ → Poly) (p : Poly) : Option Poly :=
  p.num.foldlM (fun acc (c,m) => do
    let t ← (List.range n).foldlM (fun a j => (image j).times ps (digit m j) a)
      (Poly.mk [(c,0)] p.den)
    return acc.add t) .zero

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
