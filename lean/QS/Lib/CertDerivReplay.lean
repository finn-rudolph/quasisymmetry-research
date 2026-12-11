module
public import QS.Lib.CertSum
public import Batteries.Data.List.Basic
public import QS.Lib.CertSeriesWideWitness

/-! Reify the exact balanced additions in the frozen C1 derivation. A leaf is a shift of a
single partial derivative. Intermediate polynomial proposals are checked in separate declarations. -/
@[expose] public section
namespace QS.Cert.DerivReplay

inductive Expr where
  | zero
  | leaf (var : ℕ) (scalar : ℤ) (code : ℕ)
  | plus (l r : Expr)
  deriving DecidableEq

noncomputable def Expr.eval (B k : ℕ) (p : CPoly) : Expr → CPoly
  | .zero => []
  | .leaf v c m => shiftP c m (derivVar B k v p)
  | .plus a b => addP (a.eval B k p) (b.eval B k p)

def leaves (cs : List (ℕ × CPoly)) := cs.flatMap fun (j,f) => f.map fun (c,m) => Expr.leaf j c m

def pairs : List Expr → List Expr
  | [] => []
  | [a] => [a]
  | a::b::ts => .plus a b :: pairs ts

def tree : ℕ → List Expr → Expr
  | 0, xs => xs.foldr Expr.plus .zero
  | _+1, [] => .zero
  | _+1, [a] => a
  | n+1, a::b::ts => tree n (.plus a b :: pairs ts)

private theorem map_pairs (B k : ℕ) (p : CPoly) (xs : List Expr) :
    (pairs xs).map (Expr.eval B k p) = pairUp (xs.map (Expr.eval B k p)) := by
  match xs with
  | [] => rfl
  | [_] => rfl
  | a::b::ts => change _ :: _ = _ :: _; exact congrArg (_ :: ·) (map_pairs B k p ts)

private theorem eval_tree (B k : ℕ) (p : CPoly) (n : ℕ) (xs : List Expr) :
    (tree n xs).eval B k p = sumRounds n (xs.map (Expr.eval B k p)) := by
  induction n generalizing xs with
  | zero =>
    induction xs with
    | nil => rfl
    | cons a xs ih => exact congrArg (addP (a.eval B k p)) ih
  | succ n ih =>
    match xs with
    | [] => rfl
    | [_] => rfl
    | a::b::ts =>
      change (tree n (pairs (a::b::ts))).eval B k p = sumRounds n (pairUp _)
      rw [ih,map_pairs]

private theorem leaves_eq (B k : ℕ) (p : CPoly) (cs : List (ℕ × CPoly)) :
    (leaves cs).map (Expr.eval B k p) =
    List.rec (motive := fun _ : List (ℕ × CPoly) => List CPoly) []
      (fun comp _ r => List.rec (motive := fun _ : CPoly => List CPoly) r
        (fun t _ r' => shiftP t.1 t.2 (derivVar B k comp.1 p) :: r') comp.2) cs := by
  induction cs with
  | nil => rfl
  | cons c cs ih =>
    rcases c with ⟨j,f⟩
    simp only [leaves,List.flatMap_cons,List.map_append,List.map_map] at *
    rw [ih]
    induction f with
    | nil => rfl
    | cons t f hf => exact congrArg (_ :: ·) hf

theorem deriv_eq (B k : ℕ) (p : CPoly) (cs : List (ℕ × CPoly)) :
    derivD B k cs p = (tree (leaves cs).length (leaves cs)).eval B k p := by
  unfold derivD sumAll
  rw [← leaves_eq, List.length_map, eval_tree]

theorem add_neg_self (p : CPoly) : addP p (negP p) = [] := by
  induction p with
  | nil => rfl
  | cons t p ih =>
    change addP (t::p) ((-t.1,t.2)::negP p) = []
    rw [addP_cons,addAux_cons]
    simp [intIsZero,ih]

theorem accept (B k : ℕ) (cs : List (ℕ × CPoly)) (p q : CPoly)
    (h : compsOk p cs 0 = true) (v : (tree (leaves cs).length (leaves cs)).eval B k p = q) :
    checkDeriv B k cs p q = true := by
  unfold checkDeriv
  rw [deriv_eq,v,add_neg_self,h]; rfl

/-- The represented expression keeps the shape and the operand order of sumRounds. -/
structure Node (B k : ℕ) (p : CPoly) where
  expr : Expr
  value : CPoly
  checked : expr.eval B k p = value

noncomputable def Node.leaf {B k : ℕ} {p : CPoly} (j : ℕ) (v : CPoly)
    (h : derivVar B k j p = v) (c : ℤ) (m : ℕ) : Node B k p :=
  ⟨.leaf j c m, shiftP c m v, congrArg (shiftP c m) h⟩

noncomputable def Node.plus {B k : ℕ} {p : CPoly} (a b : Node B k p) : Node B k p :=
  ⟨.plus a.expr b.expr, addP a.value b.value, congrArg₂ addP a.checked b.checked⟩

def Node.record {B k : ℕ} {p : CPoly} (a : Node B k p) (v : CPoly)
    (h : (a.value == v) = true) : Node B k p :=
  ⟨a.expr, v, a.checked.trans (beq_iff_eq.mp h)⟩

theorem finish (B k : ℕ) (cs : List (ℕ × CPoly)) (p q : CPoly) (a : Node B k p)
    (shape : tree (leaves cs).length (leaves cs) = a.expr)
    (guard : compsOk p cs 0 = true) (res : (a.value == q) = true) :
    checkDeriv B k cs p q = true := by
  apply accept B k cs p q guard
  rw [shape, a.checked, beq_iff_eq.mp res]

open Place.SeriesWitness (Block)

def pack (p : CPoly) : List Block := (List.toChunks 16 p).map Place.SeriesWideWitness.packBlock

def unpack (bs : List Block) : CPoly := bs.flatMap Place.SeriesWideWitness.unpackBlock

def shift (c : ℤ) (m : ℕ) (p : CPoly) : CPoly := p.map fun (z,n) => (c*z,m+n)

def var (B k j : ℕ) (p : CPoly) : CPoly :=
  let u := 256^j
  let b := B/u%256
  let sub := if b==0 then u else 0
  p.filterMap fun (c,m) =>
    let a := m/u%256
    if a==k*b then none else some (c*((a:ℤ)-(k*b:ℕ)),m-sub)

def plus (p q : CPoly) : CPoly :=
  Place.SeriesWitness.combine (List.merge p q fun a b => a.2 ≤ b.2)

end QS.Cert.DerivReplay
