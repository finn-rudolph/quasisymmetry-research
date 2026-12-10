module

public import QS.Defs.CertPlacePoly

/-! The series checker of kind 10 (`lean/statements/CertPlaceSound.md`, Series data; `swarm/M152/lemma.md`,
Lemma C1, clauses C and R; M152/1 Laurent and congruence charts; M155/1 §2).

A *window* is a sparse list of (order, coefficient polynomial), sorted by strictly increasing order, with an
exclusive absolute precision (`none`: exact, a finite Laurent polynomial). An expression (`Expr`) is evaluated on
windows by the precision rules of Lemma C1; its meaning (`Expr.value`) is its value in a differential field. -/

@[expose] public section

namespace QS.Cert.Place

noncomputable section

/-- An exclusive precision: coefficients below it are known; `none` is exact. -/
abbrev Order := Option ℤ
abbrev Terms := List (ℤ × Poly)

/-- The sum of two precisions; `none` if either is `none`. -/
def Order.plus : Order → Order → Order
  | some a, some b => some (a + b)
  | _, _ => none

/-- The smaller precision (`none` is the largest). -/
def Order.lower : Order → Order → Order
  | none, b => b
  | a, none => a
  | some a, some b => some (min a b)

/-- The order `i` lies below the precision. -/
def Order.below (i : ℤ) (p : Order) : Bool := p.elim true (i < ·)

/-- `a ≤ b`, with `none` the largest. -/
def Order.atMost : Order → Order → Bool
  | _, none => true
  | none, some _ => false
  | some a, some b => a ≤ b

/-- A truncated Laurent series: listed coefficients and an exclusive precision. -/
structure Window where
  terms : Terms
  cut : Order

def Window.zero : Window := ⟨[], none⟩

def Window.single (i : ℤ) (c : Poly) : Window :=
  ⟨if c.num.isEmpty then [] else [(i,c)], none⟩

/-- A lower bound of the valuation: the first listed order, or the precision if smaller. -/
def Window.bound (a : Window) : Order := Order.lower (a.terms.head?.map Prod.fst) a.cut

/-- Forget the precision beyond `p`. -/
def Window.truncate (a : Window) (p : Order) : Window :=
  ⟨a.terms.filter (fun t => Order.below t.1 p), a.cut.lower p⟩

/-- Add the coefficient `p` at order `i` to a sorted list, merging equal orders. -/
def insertTerm (i : ℤ) (p : Poly) : Terms → Terms
  | [] => if p.num.isEmpty then [] else [(i,p)]
  | (j,q) :: rest =>
    if p.num.isEmpty then (j,q) :: rest
    else if i < j then (i,p) :: (j,q) :: rest
    else if i == j then
      let s := p.add q
      if s.num.isEmpty then rest else (i,s) :: rest
    else (j,q) :: insertTerm i p rest

/-- The sum: the smaller precision. -/
def Window.add (a b : Window) : Window :=
  let cut := a.cut.lower b.cut
  let ts := a.terms.foldr (fun (i,p) acc => insertTerm i p acc) b.terms
  (Window.mk ts cut).truncate cut

def Window.neg (a : Window) : Window :=
  {a with terms := a.terms.map fun (i,p) => (i,p.neg)}

/-- The product, at precision `min (P_a + v_b) (P_b + v_a)` (Lemma C1); fails on a carry. -/
def Window.mul (ps : Pairs) (a b : Window) : Option Window := do
  let cut := (a.cut.plus b.bound).lower (b.cut.plus a.bound)
  let ts ← a.terms.foldlM (fun acc (i,p) =>
    b.terms.foldlM (fun acc' (j,q) => do
      if !Order.below (i+j) cut then return acc'
      return insertTerm (i+j) (← p.mul ps q) acc') acc) []
  return ⟨ts, cut⟩

def Window.pow (ps : Pairs) (a : Window) : ℕ → Option Window
  | 0 => some (.single 0 .one)
  | n+1 => do (← a.pow ps n).mul ps a

/-- Unknown coefficients start at the exclusive cut. The derivative can bring the first
unknown term down one order, including when every known coefficient is zero. -/
def Window.dp (a : Window) : Window :=
  ⟨a.terms.filterMap (fun (i,p) => if i == 0 then none else some (i-1, p.scale i)),
   a.cut.plus (some (-1))⟩

/-- Validate an untrusted sparse table before its first use, including the exclusive bound.
Input may contain terms that cancel after imposing the declared inverse pairs. -/
def Window.read (n : ℕ) (ps : Pairs) (w : Window) : Option Window := do
  let _ ← Branch.requireB (w.terms.all fun (i,p) => Order.below i w.cut && p.valid n)
  return ⟨w.terms.foldr (fun (i,p) acc => insertTerm i (p.reduce ps) acc) [], w.cut⟩

/-- Certify a stored reciprocal by multiplication. For requested absolute precision Q and
input order v the error in 1 - f*b must start at Q+v; an exact inverse needs exact equality. -/
def Window.reciprocal (ps : Pairs) (a answer : Window) : Option Window := do
  let (v,lc) ← a.terms.head?
  let _ ← Branch.requireB (match lc.num with | [(c,0)] => c != 0 | _ => false)
  let prod ← a.mul ps {answer with cut := none}
  let err := prod.add (.single 0 Poly.one.neg)
  let _ ← Branch.requireB ((answer.cut.plus (some v)).atMost err.bound)
  return answer

/-- An undeclared coefficient derivative is unavailable, even at the end of a jet tower.
Zero derivatives of constants are supplied explicitly in regular charts. -/
def coeffDerivative (ps : Pairs) (images : List (Option Poly)) (p : Poly) : Option Poly := do
  let mut ans := Poly.zero
  for (image,j) in images.zipIdx do
    let dp := derivP (256^j) 0 (256^j) p.num
    if !dp.isEmpty then
      let u ← image
      ans := ans.add (← (Poly.mk dp p.den).mul ps u)
  return ans

def Window.derivative (ps : Pairs) (images : Option (List (Option Poly)))
    (speed a : Window) : Option Window := do
  let main ← a.dp.mul ps speed
  match images with
  | none => return main
  | some ds =>
    let ts ← a.terms.foldrM (fun (i,p) acc => do
      return insertTerm i (← coeffDerivative ps ds p) acc) []
    return main.add ⟨ts,a.cut⟩

/-- An expression of a chart: inputs (windows), the parameter `p`, coefficient polynomials, ring
operations, a reciprocal with a proposed expansion, `D`, a cut of the precision, and the twisted
derivative `(D ∓ σ) ^ k` (`minus = true`: `D - σ`). -/
inductive Expr where
  | input (i : ℕ)
  | parameter
  | coeff (p : Poly)
  | neg (a : Expr)
  | add (a b : Expr)
  | mul (a b : Expr)
  | pow (a : Expr) (n : ℕ)
  | inv (a : Expr) (answer : Window)
  | deriv (a : Expr)
  | cut (a : Expr) (precision : ℤ)
  | twist (minus : Bool) (order : ℕ) (sigma a : Expr)

/-- The meaning of an expression in a field `K`: letters `x`, inputs `input`, parameter `z`, derivation
`D`. The proposed expansion of a reciprocal and a cut do not change the value. -/
def Expr.value {K : Type*} [Field K] (x input : ℕ → K) (z : K) (D : K → K) : Expr → K
  | .input i => input i
  | .parameter => z
  | .coeff p => p.value x
  | .neg a => -(a.value x input z D)
  | .add a b => a.value x input z D + b.value x input z D
  | .mul a b => a.value x input z D * b.value x input z D
  | .pow a n => a.value x input z D ^ n
  | .inv a _ => (a.value x input z D)⁻¹
  | .deriv a => D (a.value x input z D)
  | .cut a _ => a.value x input z D
  | .twist minus n s a =>
    let h := s.value x input z D
    let step := fun f : K => D f + (if minus then -h else h) * f
    Nat.iterate step n (a.value x input z D)

/-- Curve inputs have unknown tails. In regular mode all expressions and derivative
images are exact; `inverses` name the coefficient variables allowed to have poles. -/
inductive Mode where
  | curve
  | regular (inverses : Pairs) (images : List (Option Poly))

def Mode.pairs : Mode → Pairs
  | .curve => []
  | .regular ps _ => ps

def Mode.images : Mode → Option (List (Option Poly))
  | .curve => none
  | .regular _ ds => some ds

/-- A series certificate: letters, input windows, the expression for `D p`, the residual, the first
order and the expected coefficients from it on. -/
structure SeriesCert where
  arity : ℕ
  inputs : List Window
  speed : Expr
  residual : Expr
  first : ℤ
  expected : List Poly

/-- Run the same arithmetic on chart definitions, the parameter speed, and the residual.
The speed may use inputs but cannot differentiate before D(parameter) has been set. -/
def expand (n : ℕ) (m : Mode) (inputs : List Window) (speed : Option Window) :
    Expr → Option Window
  | .input i => inputs[i]?
  | .parameter => some (.single 1 .one)
  | .coeff p => do
    let _ ← Branch.requireB (p.valid n)
    return .single 0 (p.reduce m.pairs)
  | .neg a => do return (← expand n m inputs speed a).neg
  | .add a b => do return (← expand n m inputs speed a).add (← expand n m inputs speed b)
  | .mul a b => do (← expand n m inputs speed a).mul m.pairs (← expand n m inputs speed b)
  | .pow a k => do (← expand n m inputs speed a).pow m.pairs k
  | .inv a data => do
    let ans ← data.read n m.pairs
    let _ ← Branch.requireB (m.images.isNone || ans.cut.isNone)
    (← expand n m inputs speed a).reciprocal m.pairs ans
  | .deriv a => do Window.derivative m.pairs m.images (← speed) (← expand n m inputs speed a)
  | .cut a p => do
    let _ ← Branch.requireB m.images.isNone
    return (← expand n m inputs speed a).truncate (some p)
  | .twist minus k sigma a => do
    let V ← speed
    let s ← expand n m inputs speed sigma
    let f ← expand n m inputs speed a
    (List.range k).foldlM (fun b _ => do
      let deriv ← Window.derivative m.pairs m.images V b
      return deriv.add (← (if minus then s.neg else s).mul m.pairs b)) f

def SeriesCert.compute (c : SeriesCert) (m : Mode) : Option Window := do
  let ps := m.pairs
  let _ ← Branch.requireB (pairsValid c.arity ps)
  match m with
  | .curve => let _ ← Branch.requireB (c.inputs.all (·.cut.isSome))
  | .regular _ ds =>
    let _ ← Branch.requireB (ds.length == c.arity && ds.all (fun d => d.elim true (·.valid c.arity))
      && c.inputs.all (·.cut.isNone))
  let xs ← Branch.collect (Window.read c.arity ps) c.inputs
  let v ← expand c.arity m xs none c.speed
  expand c.arity m xs (some v) c.residual

def Window.atOrder (w : Window) (i : ℤ) : Poly :=
  (w.terms.lookup i).getD .zero

/-- Test the whole range and all preceding coefficients. In regular mode the entire exact
residual, including the terms above the range, must be free of inverse symbols. -/
def checkSeries (m : Mode) (c : SeriesCert) : Bool := Id.run do
  let some w := c.compute m | return false
  if c.expected.isEmpty || !c.expected.all (·.valid c.arity) then return false
  if !w.terms.all (fun t => c.first ≤ t.1) then return false
  if let .regular ps _ := m then
    if !(w.cut.isNone && c.expected.length == 1) then return false
    if !w.terms.all (fun t => t.2.num.all fun u => ps.all fun ij => digit u.2 ij.2 == 0)
      then return false
  return c.expected.zipIdx.all fun (p,j) =>
    let i := c.first + j
    Order.below i w.cut && (w.atOrder i).equal p

/-- A chart field check: zero below an exclusive order in a curve chart, exact zero for
a congruence chart (an intermediate coefficient there can have a pole). -/
def checkField (m : Mode) (c : SeriesCert) (upto : Order) : Bool :=
  (m.images.isNone || upto.isNone) &&
    (c.compute m).any (fun w => upto.atMost w.bound)

end

end QS.Cert.Place
