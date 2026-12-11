module

public import QS.Defs.CertSeries

/-! Computable hints for a staged replay. These definitions propose windows. Their
output becomes a literal, and each transition in the proof is checked against the
frozen functions. No correctness assumption about this evaluator enters a theorem. -/

@[expose] public section
namespace QS.Cert.Place.SeriesWitness

abbrev Raw := Option ℤ × List (ℤ × ℕ × CPoly)

def raw (w : Window) : Raw := (w.cut, w.terms.map fun (i,p) => (i,p.den,p.num))
def window (s : Raw) : Window := ⟨s.2.map (fun (i,d,p) => (i, ⟨p,d⟩)), s.1⟩

def one : Window := ⟨[(0, ⟨[(1,0)],1⟩)],none⟩
def zero : Window := ⟨[],none⟩

def combine (ts : CPoly) : CPoly :=
  let step (acc : CPoly) (t : ℤ × ℕ) := match acc with
    | [] => [t]
    | (d,n)::tail =>
      if t.2 == n then
        let c := t.1+d
        if c == 0 then tail else (c,n)::tail
      else t::acc
  (ts.foldl step []).reverse

def polyAdd (p q : Poly) : Poly :=
  if p.num.isEmpty then q else if q.num.isEmpty then p else
  let g := p.den.gcd q.den
  let a : ℤ := q.den / g
  let b : ℤ := p.den / g
  let ps := p.num.map fun (c,m) => (a*c,m)
  let qs := q.num.map fun (c,m) => (b*c,m)
  ⟨combine (List.merge ps qs (fun x y => x.2 ≤ y.2)),p.den*(q.den/g)⟩

def polyMul (p q : Poly) : Poly :=
  let ts := p.num.flatMap fun (c,m) => q.num.map fun (d,n) => (c*d,m+n)
  ⟨combine (ts.mergeSort (fun x y => x.2 ≤ y.2)),p.den*q.den⟩

def lower (a b : Option ℤ) := match a,b with
  | none,x | x,none => x
  | some i,some j => some (min i j)

def plus (a b : Option ℤ) := do return (← a) + (← b)
def bound (w : Window) := lower (w.terms.head?.map Prod.fst) w.cut

def collect (i : ℤ) (p : Poly) : Terms → Terms
  | [] => if p.num.isEmpty then [] else [(i,p)]
  | (j,q)::ts =>
    if p.num.isEmpty then (j,q)::ts else
    if i < j then (i,p)::(j,q)::ts else
    if i == j then
      let r := polyAdd p q
      if r.num.isEmpty then ts else (i,r)::ts
    else (j,q)::collect i p ts

def truncate (w : Window) (p : Option ℤ) : Window :=
  ⟨w.terms.filter (fun t => p.all (t.1 < ·)),lower w.cut p⟩

def add (a b : Window) : Window := Id.run do
  let mut t := b.terms
  for (i,p) in a.terms.reverse do t := collect i p t
  let cut := lower a.cut b.cut
  return truncate ⟨t,cut⟩ cut

def neg (a : Window) : Window :=
  ⟨a.terms.map (fun (i,p) => (i,⟨p.num.map (fun (c,m) => (-c,m)),p.den⟩)),a.cut⟩

def mul (a b : Window) : Window := Id.run do
  let cut := lower (plus a.cut (bound b)) (plus b.cut (bound a))
  let mut t : Terms := []
  for (i,p) in a.terms do
    for (j,q) in b.terms do
      if cut.all (i+j < ·) then t := collect (i+j) (polyMul p q) t
  return ⟨t,cut⟩

def power (a : Window) : ℕ → Window
  | 0 => one
  | n+1 => mul (power a n) a

def deriv (v a : Window) : Window :=
  let ts := a.terms.filterMap fun (i,p) =>
    if i == 0 then none else some (i-1, ⟨p.num.map (fun (c,m) => (i*c,m)),p.den⟩)
  mul ⟨ts,plus a.cut (some (-1))⟩ v

def twist (v : Window) (minus : Bool) (n : ℕ) (sigma a : Window) : Window :=
  let s := if minus then neg sigma else sigma
  (List.range n).foldl (fun b _ => add (deriv v b) (mul s b)) a

def eval (inputs : List Window) (v : Window) : Expr → Window
  | .input i => inputs[i]?.getD zero
  | .parameter => ⟨[(1,⟨[(1,0)],1⟩)],none⟩
  | .coeff p => if p.num.isEmpty then zero else ⟨[(0,p)],none⟩
  | .neg a => neg (eval inputs v a)
  | .add a b => add (eval inputs v a) (eval inputs v b)
  | .mul a b => mul (eval inputs v a) (eval inputs v b)
  | .pow a n => power (eval inputs v a) n
  | .inv _ w => w
  | .deriv a => deriv v (eval inputs v a)
  | .cut a i => truncate (eval inputs v a) (some i)
  | .twist minus n s a =>
    let sig := eval inputs v s
    let sig := if minus then neg sig else sig
    (List.range n).foldl (fun b _ => add (deriv v b) (mul sig b)) (eval inputs v a)

def evalTerm (images : List Window) (den : ℕ) (t : ℤ × ℕ) : Window := Id.run do
  let mut a : Window := ⟨[(0, ⟨[(t.1,0)],den⟩)],none⟩
  let mut code := t.2
  for w in images do
    if code == 0 then break
    let e := code % 256
    if e != 0 then a := mul a (power w e)
    code := code / 256
  return a

def segment (images : List Window) (p : Poly) (start len : ℕ) (acc : Window) : Window :=
  ((p.num.drop start).take len).foldl (fun a t => add a (evalTerm images p.den t)) acc

/-- Packed literal blocks keep the elaborated witness small. Digits are encoded as
nonzero (variable index, exponent) tokens. The proof compares the unpacked values. -/
abbrev Block := ℕ × ℕ × ℕ × ℕ
abbrev Packed := Option ℤ × List (ℤ × ℕ × List Block)

def sparseCode (m : ℕ) : ℕ := Id.run do
  let mut r := 0
  let mut n := m
  let mut len := 0
  for j in [:64] do
    if n == 0 then break
    let e := n &&& 255
    if e != 0 then
      r := r ||| (((j <<< 8) + e) <<< len)
      len := len + 14
    n := n >>> 8
  return r

def encodeInt : ℤ → ℕ
  | .ofNat n => 2*n
  | .negSucc n => 2*n+1

def decodeInt (n : ℕ) : ℤ :=
  bif Nat.beq (n &&& 1) 0 then Int.ofNat (n >>> 1) else Int.negSucc (n >>> 1)

def packBlock (p : CPoly) : Block := Id.run do
  let xs := p.map fun (c,m) => (encodeInt c,sparseCode m)
  let k := 1 + xs.foldl (fun a t => max a t.2.log2) 0
  let w := 1 + xs.foldl (fun a t => max a t.1.log2) 0
  let n := xs.foldr (fun t b => ((b <<< k ||| t.2) <<< w) ||| t.1) 0
  -- A varying odd low word avoids concentrating large literal hashes at zero.
  let tag := ((n % 18446744073709551557) ||| 1)
  return (p.length,k,w,(n <<< 64) ||| tag)

def pack (w : Window) : Packed :=
  (w.cut,w.terms.map fun (i,p) =>
    (i,p.den,(List.range ((p.num.length+31)/32)).map fun j => packBlock ((p.num.drop (32*j)).take 32)))

def expandCode (x : ℕ) : ℕ → ℕ
  | 0 => 0
  | k+1 => ((x &&& 255) <<< (8*((x >>> 8) &&& 63))) ||| expandCode (x >>> 14) k

def unpackBlock (b : Block) : CPoly :=
  let k := b.2.1
  let w := b.2.2.1
  let rec go (n data : ℕ) : CPoly := match n with
    | 0 => []
    | n+1 =>
      let c := decodeInt (data &&& (2^w-1))
      let m := expandCode ((data >>> w) &&& (2^k-1)) ((k+13)/14)
      (c,m) :: go n (data >>> (k+w))
  go b.1 (b.2.2.2 >>> 64)

def unpack (w : Packed) : Window :=
  ⟨w.2.map (fun (i,d,blocks) => (i,⟨blocks.flatMap unpackBlock,d⟩)),w.1⟩

end QS.Cert.Place.SeriesWitness
