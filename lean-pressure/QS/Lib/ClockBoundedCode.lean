module

public import QS.Lib.ClockDivergentCode
public import QS.Lib.ClockDiskInputWeightFive

/-!
# Bounded integer jets on the disk rows

Use h = 1/k². Each pair of degree j gets hʲ. The checked disk weight
then leaves a factor h in every term of a degree m row scaled by hᵐ.
Project the remaining row at indices 0, 1, 2.

As in X266, coordinates 0–4 are i, r, n, 1/n, t. Coordinates 5–10 are
the two higher coefficients of x, P, Y. The strengths and pressures use
their pilot numbers, extended by slots 39 and 54–65 at the higher levels.
-/

@[expose] public section

namespace QS.ClockCurve.Curve.Bounded

open ActiveClock Packed Cert RowLift PressurePlace IntegerJet Coeffs Divergent.Eliminate
open Divergent (seed sub iOverN)

noncomputable section

def waves : DiskWeight.Powers := ⟨0, 2, 4, 6, 6, 8⟩

def rest (m q : ℕ) := (2 * (m-1) + digit q 1 - DiskWeight.mass waves q) / 2

def tilt := seed (Packed.neg (times (v 0) (v 2))) 5
def speed := seed (times (times (v 0) (v 2)) (v 1)) 7
def spin := seed (v 4) 9

def axial (isY : Bool) : ℕ → Coeffs
  | 0 => if isY then spin else Coeffs.add speed tilt
  | j+1 => Coeffs.deriv 2 speed (axial isY j)

/-- The saturation term in Riccati first occurs at index two. -/
def ric (j : ℕ) :=
  sub (Packed.plus (sub (Coeffs.deriv 2 speed tilt (j+1)) (Coeffs.mul tilt tilt (j+1)))
       (if j+1 = 2 then sq (v 2) else zeroP))
    (times (times (const 2) (v 2)) (spin j))

def wave22 := seed zeroP 11
def wave33 := seed zeroP 15
def wave31 := Coeffs.shift 2 (scalar (v 19))

def sine22 := byConst (Packed.neg (v 0)) wave22
def sine33 := byConst (Packed.neg (v 0)) wave33
def sine31 := byConst (Packed.neg (v 0)) wave31

def pilot (i : ℕ) : Coeffs :=
  if i < 2 then scalar (const 1) else
  if i < 4 then scalar (v i) else
  if i = 4 then tilt else
  if i < 12 then axial false (i-5) else
  if i < 19 then axial true (i-12) else
  if i = 21 then wave22 else
  if i = 22 then sine22 else
  if i < 25 then Coeffs.zero else scalar (v i)

/-- The unmasked cubic waves occur in all three quartic rows and
in both quintic rows. Remove precisely the fourth harmonics, handled
on the other side of the equation by the exact increment formulas. -/
def disk (i : ℕ) : Coeffs :=
  if i = 23 then wave31 else
  if i = 24 then wave33 else
  if i < 31 then pilot i else
  if i < 35 then Coeffs.zero else
  if i < 40 then pilot i else
  if i = 40 then sine31 else
  if i = 41 then sine33 else
  if i = 42 then axial false 7 else
  if i = 43 then axial true 7 else
  if i < 48 then pilot (i-13) else
  if i < 54 then axial (i%2 == 1) (i/2-16) else
  if 61 ≤ i ∧ i ≤ 64 then Coeffs.zero else scalar (v i)

def C := Coeffs.row pilot (rest 3) 39 jet_C32_0 1
def Q := Coeffs.row disk (rest 4) 50 Quartic.rowQ4 2
def U := Coeffs.row disk (rest 4) 48 Quartic.row42 2
def V := Coeffs.row disk (rest 4) 48 Quartic.row 2
def A := Coeffs.row disk (rest 5) 66 Quintic.row52
def Z := Coeffs.row disk (rest 5) 66 Quintic.row54

def plusPair := Packed.plus (A 2) (times (const 3) (Z 2))
def unitPair := sub (times (const 2) (A 2)) (times (const 3) (Z 2))

def nQ := times (v 2) Q
def nnU := times (sq (v 2)) U
def innV := times (times (v 0) (sq (v 2))) V
def cube := times (sq (v 2)) (v 2)
def d := Packed.plus (Packed.plus (times (const 12) (times (v 4) (v 2)))
    (times (const 8) (times (v 2) (v 35)))) (const 1)

/-- X241's combinations on the original integer rows. We remove
both fourth-degree modes before projecting. Thus the (4,2) amplitude
occurs on the right of the second identity when reading the rows. -/
def halfSpin := sub (Packed.plus (Packed.plus (A 2) (times (const 12) nQ))
    (Packed.plus (times (const 6) nnU) (times (const 3) innV)))
    (times (const 360) (times cube d))

def halfMode := sub (Packed.plus (sub plusPair (times (const 12) nQ))
    (sub (times (const 6) innV) (times (const 6) nnU))) (times (const 720) cube)

def quarters := sub (Packed.plus (sub (times (const 4) plusPair) (times (const 102) nQ))
    (sub (times (const 81) nnU) (times (const 15) innV))) (times (const 900) cube)

def Width : Prop :=
  within 50 Quartic.rowQ4 = true ∧ within 66 Quintic.row52 = true ∧ within 66 Quintic.row54 = true

/-- r4 = 4r, c48 = 48(B₃₀−B₁₂). The profile shift
B₂₀−B₀₂ = r−1/2 is shared by all three speeds. -/
def start (r4 c48 : ℤ) : List Pass :=
  [⟨⟨4,[1],const r4⟩,16⟩,
   ⟨⟨1,[26],zeroP⟩,6⟩, ⟨⟨1,[29],zeroP⟩,6⟩,
   ⟨⟨4,[25],Packed.plus (times (const 4) (v 27)) (sub (const r4) (const 2))⟩,6⟩,
   ⟨⟨48,[28],Packed.plus (times (const 48) (v 30)) (const c48)⟩,6⟩]

def post : List Pass := [⟨⟨1,[0,0],const (-1)⟩,16⟩, ⟨⟨1,[2,3],const 1⟩,16⟩]

/-- For j = 2 or 3 the retained growing wave satisfies
D A + 2j P A + q n S = 0. -/
def osc (j q : ℤ) (a : Coeffs) (k : ℕ) :=
  Packed.plus (Packed.plus (Coeffs.deriv 2 speed a k)
    (times (const (2*j)) (Coeffs.mul speed a k)))
    (times (times (const q) (v 2)) (byConst (Packed.neg (v 0)) a k))

/-- Solve Riccati for Y₀ and Y₁ so neither tilt resonance needs a
division. The (2,2) and (3,1) pivots vanish at r = 1 and r = 1/2,
respectively. The triangular reduction skips each such pivot. -/
def steps : List Step :=
  [⟨4,4,v 3,ric 0⟩,
   ⟨11,4,iOverN,osc 2 2 wave22 1⟩,
   ⟨19,4,iOverN,osc 3 1 wave31 2⟩,
   ⟨9,4,v 3,ric 1⟩,
   ⟨27,4,v 3,C⟩,
   ⟨12,4,iOverN,osc 2 2 wave22 2⟩,
   ⟨16,4,iOverN,osc 3 3 wave33 2⟩]

def before (r4 c48 : ℤ) (matched : Bool) : List Pass :=
  start r4 c48 ++ [⟨if matched then ⟨72,[15],times (v 0) cube⟩ else ⟨1,[15],zeroP⟩,2⟩]

def rules (r4 c48 : ℤ) (matched : Bool) :=
  derive post (before r4 c48 matched) steps ++ post

def test (rs : List Pass) (p : Packed) := Packed.check (Divergent.Eliminate.reduce rs p) (raw [])

def Tests : Prop :=
  test (rules 2 4 false) (A 0) = true ∧
  test (rules 2 4 false) halfSpin = true ∧
  test (rules 2 4 false) halfMode = true ∧
  test (rules 3 3 true) quarters = true ∧
  test (rules 4 8 false) unitPair = true

end

end QS.ClockCurve.Curve.Bounded
