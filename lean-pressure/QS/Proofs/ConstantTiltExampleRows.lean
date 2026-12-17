module

public import QS.Lib.ConstantTiltExampleLaurent
public import QS.Lib.ParticularAlgRows
public import QS.Lib.ParticularAlgCubic

/-! X151 B at level four. Choose the seven nontrivial profiles by the
triangular solve, then check the three *whole* rows after substitution.
Only existence is needed. The three scalar tests for the root finder are
extracted here from the row numerators themselves. -/

@[expose] public section

namespace QS.ConstantTiltExample

open Cert QuarticExample ParticularAlg.Rows RowLift

noncomputable section

/-- g = t (t² - 4 n²) / (8n). -/
def scaleG := ((C 1 8).mul ((X 2).mul (X 3))).mul
  ((sq (X 2)).add ((C (-4)).mul (sq (X 1))))

def relation := (scaleG.mul (sq (X 5))).add (neg (sq (X 2)))

def tilt := ((C 1 2).add (((X 1).mul (X 4)).mul (sq (X 6)))).mul (X 7)

/-- W = Dp. The five derivatives below follow by W' = pW. -/
def W := ((C 1 2).mul (sq (X 7))).add
  (((C 3 8).mul (sq (X 2))).add ((C 1 2).mul (sq (X 1))))

def P2 := (X 7).mul W
def P3 := (W.add (sq (X 7))).mul W
def P4 := (((C 4).mul W).add (sq (X 7))).mul P2
def P5 := ((((C 4).mul W).add ((C 11).mul (sq (X 7)))).mul W).add
  (sq (sq (X 7))) |>.mul W

/-- Slots 8 through 14 are D, E, pp, B₁₂, B₃₀, I₄, j₂, respectively.
The change of variables in degree two is X151's D and E. -/
def b20 := (C 1 6).mul (((C 3).add ((C (-2)).mul (X 8))).add
  ((neg (X 9)).add ((C (-3)).mul (X 10))))
def b02 := (C 1 6).mul (((neg (X 8)).add ((C (-2)).mul (X 9))).add
  ((C (-3)).mul (X 10)))

/-- The order of PressureRowModel.vars at auxData, including j₂ in
slot 32. The bad scale rejects a row using any unspecified variable. -/
def jet : ℕ → Scaled
  | 0 => X 5
  | 1 => X 6
  | 2 => X 1
  | 3 => X 3
  | 4 => tilt
  | 5 => X 7
  | 6 => W
  | 7 => P2
  | 8 => P3
  | 9 => P4
  | 10 => P5
  | 12 => X 2
  | 13 | 14 | 15 | 16 | 17 | 19 | 20 | 21 | 22 | 26 | 29 | 31 => zero
  | 25 => b20
  | 27 => b02
  | 28 => X 12
  | 30 => X 11
  | 32 => X 14
  | 35 => X 0
  | 36 => X 13
  | 37 => X 10
  | _ => Scaled.bad

def cone (r : CPoly) := normalize (pairs relation (normalize (subst 0 jet r)))

def second := cone jet_Q2_0
def column := cone fullC
def third := cone (addP jet_Q3_0 qCorr)

structure Choice where
  D : Scaled
  E : Scaled := zero
  pp : Scaled := zero
  d : Scaled := zero
  c : Scaled := zero
  current : Scaled := zero
  shear : Scaled := zero

def Choice.slot (s : Choice) (i : ℕ) : Scaled :=
  match i with
  | 8 => s.D
  | 9 => s.E
  | 10 => s.pp
  | 11 => s.d
  | 12 => s.c
  | 13 => s.current
  | 14 => s.shear
  | _ => X i

def specialize (s : Choice) (p : Scaled) :=
  normalize (through (subst 8 s.slot p.num) p)

/-- Coefficient at k^m with no reciprocal k. -/
def coeff (m : ℕ) (p : Scaled) : Scaled :=
  ⟨p.den, (p.num.filter fun t => digit t.2 5 == m && digit t.2 6 == 0).map
    fun t => (t.1, t.2 - m * 256^5)⟩

/-- Quotient of a term by t² - 4n² in descending powers of t.
The calculation only proposes the value of B₁₂. -/
def divideTerm (a : ℤ) (m : ℕ) : ℕ → CPoly
  | 0 => []
  | j+1 =>
    let r := m - 2*256^2
    (a,r) :: divideTerm (4*a) (r + 2*256^1) j

def quotient (p : Scaled) : Scaled :=
  let q := normalize (p.mul (sq (sq (X 2))))
  let r := q.num.map fun t => divideTerm t.1 t.2 (digit t.2 2 / 2)
  normalize ((sq (sq (X 4))).mul ⟨q.den, sumAll (r.map (fun ts => ts.reverse))⟩)

/- The degree-two pivots after setting D = 8 + 20g are n² and -2. -/
def lead : Choice := { D := (C 8).add ((C 20).mul scaleG) }
def nextE := { lead with E := normalize ((neg (sq (X 3))).mul
  (coeff 2 (specialize lead second))) }
def lower := { nextE with pp := normalize ((C 1 2).mul
  (coeff 0 (specialize nextE second))) }

/- First solve the cubic column with j₂ set to zero. The pivots are
3t(t² - 4n²)/(4n²), 36n and -24. -/
def atD := { lower with d := quotient (normalize ((((C (-4) 3).mul (sq (X 1))).mul
  (X 4)).mul (coeff 4 (specialize lower column)))) }
def atC := { atD with c := normalize (((C (-1) 36).mul (X 3)).mul
  (coeff 2 (specialize atD column))) }
def atI := { atC with current := normalize ((C 1 24).mul
  (coeff 0 (specialize atC column))) }

/- The k² coefficient of the third row has pivot 48n after accounting
for the shear corrections to B₁₂ and B₃₀. I₄ stays unchanged. -/
def shear := normalize (((C (-1) 48).mul (X 3)).mul (coeff 2 (specialize atI third)))
def chosen : Choice := { atI with
  shear := shear
  d := normalize (atI.d.add (((C (-3) 4).mul (X 3)).mul shear))
  c := normalize (atI.c.add (((C (-5) 12).mul (X 3)).mul shear)) }

/-- All negative powers in Q₃ are multiples of C₃₂. This is their
multiplier, with the same factors 12 and 24 as the input rows. -/
def multiplier : Scaled :=
  let a := (((C (-2)).mul (sq (X 0))).add (((C (-10)).mul (X 0)).mul (X 2))).add
    ((((C (-18)).mul (sq (X 1))).add ((C 2).mul ((X 1).mul (X 4)))).add
      ((C 5).mul (sq (X 2))))
  let b := (((C 8).mul (sq (X 0))).add (((C (-32)).mul (X 0)).mul (X 2))).add
    (((C (-28)).mul (sq (X 1))).add ((C 95).mul (sq (X 2))))
  (((C 1 4).mul (X 3)).mul a).add
    (((((C (-1) 16).mul (X 4)).mul (sq (X 6))).mul b).add
      (((C 4).mul (X 1)).mul (sq (sq (X 6)))))

def cTest := normalize ((specialize chosen column).mul (sq (X 5)))

/-- Clear n⁻³ in the k⁴ coefficient and (nt)⁻¹ in the constant term. -/
def adjusted := normalize (((power (X 1) 3).mul (X 2)).mul
  ((specialize chosen third).add (neg (multiplier.mul (specialize chosen column)))))

def highTest := coeff 4 adjusted
def lowTest := coeff 0 adjusted

def valid (p : Scaled) := p.den != 0 && small 5 p.num

def profileCheck := (List.range 7).all fun i => valid (chosen.slot (8+i))

def complete := vanishes (specialize chosen second) &&
  vanishes (normalize (adjusted.add (neg (lowTest.add (highTest.mul (power (X 5) 4)))))) &&
  cTest.den != 0 && highTest.den != 0 && lowTest.den != 0 &&
  small 3 cTest.num && small 3 highTest.num && small 3 lowTest.num && profileCheck


end
end QS.ConstantTiltExample
