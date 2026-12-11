module

public import QS.Lib.ConstantCurvatureEuler
public import QS.Lib.LaurentPolynomialFace

/-! Newton-face tests at a pole of the constant-curvature mean. At the two endpoints
where both quadrupoles are O(x), the mixed rows can retain their Bishop jets as
letters. This avoids forming high-order Euler derivatives in the symbolic check. -/

@[expose] public section
namespace QS.TStar.FixedCurvature.Pole
open ChartCalc LaurentBoundary
noncomputable section

inductive Test | middle | upper | huge | doubleC | doubleW | diagW | diagHalf | lowW | lowShort | lowLong
  deriving DecidableEq

def Test.row (left : Bool) : Test → Row
  | .middle | .upper | .huge | .doubleC => .c3
  | .doubleW | .diagW | .lowW => .w11
  | .diagHalf => .w12
  | .lowShort => if left then .w12 else .w21
  | .lowLong => if left then .w21 else .w12

def Test.partialJets : Test → Bool
  | .diagW | .diagHalf | .lowW | .lowShort | .lowLong => true
  | _ => false

def Test.low : Test → Bool
  | .lowW | .lowShort | .lowLong => true
  | _ => false

def Test.cone : Test → Cone
  | .middle => ⟨⟨1,-1⟩,⟨1,1⟩⟩
  | .upper => ⟨⟨1,1⟩,⟨1,2⟩⟩
  | .huge => ⟨⟨1,2⟩,⟨0,1⟩⟩
  | .doubleC | .doubleW => ⟨⟨1,2⟩,⟨1,2⟩⟩
  | .diagW | .diagHalf => ⟨⟨1,1⟩,⟨1,1⟩⟩
  | _ => ⟨⟨1,-1⟩,⟨1,-1⟩⟩

def Test.corner : Test → Degree
  | .middle => ⟨3,1⟩ | .upper => ⟨2,2⟩ | .huge => ⟨-2,4⟩
  | .doubleC => ⟨6,0⟩ | .doubleW => ⟨8,0⟩ | .diagW => ⟨5,0⟩
  | .diagHalf => ⟨7,0⟩ | .lowW => ⟨3,0⟩ | _ => ⟨5,0⟩

def partialLetter (left : Bool) (i : ℕ) : Expr :=
  if 22 ≤ i then .var (i+4) else letter left i

def Test.expr (s : Test) (left : Bool) : Expr :=
  let r := s.row left
  if s.partialJets then Expr.raw (partialLetter left) 32 (table r) (denominator r)
  else equation left r

def small (left bar : Bool) := bar != left

def Test.weight (s : Test) (left : Bool) (i : ℕ) : Degree :=
  if i = 0 then ⟨1,0⟩ else if i < 17 then ⟨0,0⟩
  else if s.partialJets && 24 ≤ i then
    let j := (i-24)/2
    if small left ((i-24)%2 != 0) then ⟨j,1⟩ else ⟨j+1,0⟩
  else ⟨0,1⟩

scoped instance (n : ℕ) : OfNat Expr n := ⟨.rat n⟩
scoped instance : Add Expr := ⟨.add⟩
scoped instance : Neg Expr := ⟨.neg⟩
scoped instance : Sub Expr := ⟨sub⟩
scoped instance : Mul Expr := ⟨.mul⟩
scoped instance : Pow Expr ℕ := ⟨.pow⟩

section
variable {K : Type*} [Field K] [CharZero K] (x : ℕ → K) (f g : Expr)

@[simp] theorem value_add : (f+g).value x = f.value x + g.value x := rfl
@[simp] theorem value_neg : (-f).value x = -f.value x := rfl
@[simp] theorem value_sub : (f-g).value x = f.value x - g.value x := (sub_eq_add_neg ..).symm
@[simp] theorem value_mul : (f*g).value x = f.value x * g.value x := rfl
@[simp] theorem value_pow (n : ℕ) : (f^n).value x = f.value x ^ n := rfl
@[simp] theorem value_nat (n : ℕ) : (OfNat.ofNat n : Expr).value x = (n : K) := by
  change ((n : ℚ) : K) = (n : K)
  simp
end

def Test.slope : Test → Expr
  | .doubleC | .doubleW => 2
  | .diagW | .diagHalf => 1
  | .lowW | .lowShort | .lowLong => -1
  | _ => .var 0

def Test.amp (s : Test) : Expr := if s = .diagHalf then .rat (1/2) else .var 17

def orientation (left : Bool) : Expr := if left then 1 else -1

def Test.twist (s : Test) (left : Bool) : Expr :=
  2 * orientation left * (if s.low then -1 else 2*s.amp-1)

def Test.jetLead (s : Test) (left bar : Bool) : ℕ → Expr
  | 0 => (if bar then .invVar 1 else T) *
    (if small left bar then s.amp else if s.low then 1 else 1-s.amp)
  | j+1 => s.jetLead left bar j *
    ((if bar then s.twist left else -(s.twist left)) -
      ((if small left bar then s.slope else 1) + .rat j))

def Test.leading (s : Test) (left : Bool) (i : ℕ) : Expr :=
  if i=0 then 1 else if i<17 then .var i
  else if s.partialJets && 24 ≤ i then s.jetLead left ((i-24)%2 != 0) ((i-24)/2)
  else s.amp * s.slope^(i-17)

/-- The actual leading coefficients, with the frozen rows' rational denominators. -/
def Test.expected (s : Test) (left : Bool) : Expr :=
  let A := s.amp
  let p := s.slope
  let eps := orientation left
  let L := eps*A*T*dl
  let B := eps*T*dl*(.var 9)
  let i := Expr.var 3
  let ti := Expr.invVar 1
  match s with
  | .middle => 4*A*(p-1)*(2*p+3)*ti
  | .upper => -8*A^2*(p-1)*(4*p+1)*ti
  | .huge => -64*A^4*T*dl^2*p*(3*p-1)
  | .doubleC => -8*A^2*(80*L^2+57*L+9)*ti
  | .doubleW => eps*32*A^3*i*(160*L^2+176*L+49)
  | .diagW => eps*288*A*i*(A-1)*(2*A-1)
  | .diagHalf => 2880*i*T
  | .lowW => eps*2*i*ti*(256*A*T-20*B-5)
  | .lowShort => times (-63/2) (eps*i*(if left then 1 else ti)*(40*A*T+4*B+5))
  | .lowLong => times (-3/2) (eps*i*(if left then ti else 1)*(20120*A*T-556*B-55))

def Test.shiftedCorner (s : Test) (p : Frac) : Degree := ⟨s.corner.x+p.depth,s.corner.y⟩

def Test.top (s : Test) (left : Bool) (p : Frac) : Cert.CPoly :=
  p.num.filter fun t => s.cone.ties (s.shiftedCorner p) (monDegree (s.weight left) 36 t.2)

def Test.check (s : Test) (left : Bool) : Bool := Id.run do
  let some p := (s.expr left).compile 257 | return false
  let v := s.shiftedCorner p
  return p.num.all (fun t => decide (t.2 < 256^36) && s.cone.bounds v (monDegree (s.weight left) 36 t.2)) &&
    (sub (Expr.raw (s.leading left) 36 (s.top left p) p.den)
      ((s.expected left).mul (T.pow p.depth))).zeroCheck 256

end
end QS.TStar.FixedCurvature.Pole
