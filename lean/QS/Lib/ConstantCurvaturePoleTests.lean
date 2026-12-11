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

/-- Left-associated products make the small displayed face equations evaluable
without an auxiliary ring structure on the syntax of expressions. -/
@[simp] def product (a : Expr) : List Expr → Expr
  | [] => a
  | b :: bs => product (a.mul b) bs

@[simp] def quadratic (a b c : ℚ) (z : Expr) : Expr :=
  ((times a (z.pow 2)).add (times b z)).add (.rat c)

@[simp] theorem times_value {K : Type*} [Field K] [CharZero K] (x : ℕ → K) (q : ℚ) (f : Expr) :
    (times q f).value x = (q : K) * f.value x := rfl

@[simp] theorem sub_value {K : Type*} [Field K] [CharZero K] (x : ℕ → K) (f g : Expr) :
    (sub f g).value x = f.value x - g.value x := (sub_eq_add_neg ..).symm

def Test.slope : Test → Expr
  | .doubleC | .doubleW => .rat 2
  | .diagW | .diagHalf => .rat 1
  | .lowW | .lowShort | .lowLong => .rat (-1)
  | _ => .var 0

def Test.amp (s : Test) : Expr := if s = .diagHalf then .rat (1/2) else .var 17

def orientation (left : Bool) : Expr := if left then .rat 1 else .rat (-1)

def Test.twist (s : Test) (left : Bool) : Expr :=
  product (.rat 2) [orientation left, if s.low then .rat (-1) else sub (times 2 s.amp) (.rat 1)]

def Test.jetLead (s : Test) (left bar : Bool) : ℕ → Expr
  | 0 => (if bar then (Expr.invVar 1) else T).mul
    (if small left bar then s.amp else if s.low then .rat 1 else sub (.rat 1) s.amp)
  | j+1 => (s.jetLead left bar j).mul <| sub (if bar then s.twist left else (s.twist left).neg)
      ((if small left bar then s.slope else .rat 1).add (.rat j))

def Test.leading (s : Test) (left : Bool) (i : ℕ) : Expr :=
  if i=0 then .rat 1 else if i<17 then .var i
  else if s.partialJets && 24 ≤ i then s.jetLead left ((i-24)%2 != 0) ((i-24)/2)
  else s.amp.mul (s.slope.pow (i-17))

/-- The actual leading coefficients, with the frozen rows' rational denominators. -/
def Test.expected (s : Test) (left : Bool) : Expr :=
  let A := s.amp
  let p := s.slope
  let eps := orientation left
  let L := product eps [A,T,dl]
  let B := product eps [T,dl,.var 9]
  let i := Expr.var 3
  let ti := Expr.invVar 1
  match s with
  | .middle => product (.rat 4) [A,sub p (.rat 1),(times 2 p).add (.rat 3),ti]
  | .upper => product (.rat (-8)) [A.pow 2,sub p (.rat 1),(times 4 p).add (.rat 1),ti]
  | .huge => product (.rat (-64)) [A.pow 4,T,dl.pow 2,p,sub (times 3 p) (.rat 1)]
  | .doubleC => product (.rat (-8)) [A.pow 2,quadratic 80 57 9 L,ti]
  | .doubleW => product eps [.rat 32,A.pow 3,i,quadratic 160 176 49 L]
  | .diagW => product eps [.rat 288,A,i,sub A (.rat 1),sub (times 2 A) (.rat 1)]
  | .diagHalf => product (.rat 2880) [i,T]
  | .lowW => product eps [.rat 2,i,ti,sub (sub (product (.rat 256) [A,T]) (times 20 B)) (.rat 5)]
  | .lowShort => times (-63/2) (product eps [i,if left then .rat 1 else ti,
      (((times 40 A).mul T).add (times 4 B)).add (.rat 5)])
  | .lowLong => times (-3/2) (product eps [i,if left then ti else .rat 1,
      sub (sub (product (.rat 20120) [A,T]) (times 556 B)) (.rat 55)])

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
