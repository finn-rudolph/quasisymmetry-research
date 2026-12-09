module

public import QS.Defs.CertBranchPoly

/-! Finite branch certificates in the polynomial format of M169. Indices into equation and
hypothesis lists start at zero. Appending a generator preserves earlier indices. After a
`keep`, the selected equations occur in the specified order. See `statements/CertBranchSound.md`. -/

@[expose] public section

namespace QS.Cert.Branch

/-- A reference to an equation or to the inverse relation for a nonzero hypothesis. -/
inductive GenRef where
  | eq (index : ℕ)
  | hyp (index : ℕ)

/-- A nonzero integer coefficient times powers of current hypotheses (index, exponent). -/
structure UnitProduct where
  coeff : ℤ
  powers : List (ℕ × ℕ)

/-- Equation transformations. Rational data are entered by clearing denominators. -/
inductive Step where
  | lincomb (scale : ℕ) (result : CPoly) (terms : List (ℕ × CPoly))
  | divide (eq : ℕ) (scale : ℕ) (divisor : UnitProduct) (quotient : CPoly)
  | reduce (eq divisor : ℕ) (scale : ℕ) (quotient remainder : CPoly)
  | keep (indices : List ℕ)
  | nonzeroDivisor (hyp scale : ℕ) (factor quotient : CPoly)
  | define (denominator : UnitProduct) (rhs : CPoly)
  | pivot (eq var scale : ℕ) (denominator : UnitProduct) (rhs : CPoly)
  | normalize (var hyp : ℕ) (weights : List ℤ)

/-- A finite proof tree. The factors and their children are supplied separately and matched
exactly by the checker. An identity leaf uses the current form of the certificate's target. -/
inductive Tree where
  | unit (scale : ℕ) (cofactors : List (GenRef × CPoly))
  | identity (scale : ℕ) (cofactors : List (GenRef × CPoly))
  | step (op : Step) (child : Tree)
  | zeroNonzero (p : CPoly) (zero nonzero : Tree)
  | factors (eq scale : ℕ) (coeff : ℤ) (powers : List (CPoly × ℕ)) (children : List Tree)

/-- The statement presented to the checker: original equations and nonzeros in the first
`arity` coordinates, a refutation (`none`) or a target, and a tree. -/
structure Certificate where
  arity : ℕ
  equations : List CPoly
  nonzero : List CPoly
  target : Option CPoly
  tree : Tree

/-- The polynomial context at a node. A hypothesis entry pairs its polynomial with the
index of its own inverse coordinate. The next fresh coordinate has index `arity`. -/
structure State where
  arity : ℕ
  eqs : List CPoly
  hyps : List (CPoly × ℕ)
  target : Option CPoly

noncomputable section

def State.addEq (st : State) (p : CPoly) : State :=
  { st with eqs := st.eqs ++ [p] }

def State.addHyp (st : State) (p : CPoly) : State :=
  { st with arity := Nat.succ st.arity, hyps := st.hyps ++ [(p, st.arity)] }

def State.unitValue (st : State) (d : UnitProduct) : Option CPoly := do
  let _ ← requireB (!intIsZero d.coeff)
  let fs ← collect (fun (i, e) => do
    let (h, _) ← st.hyps[i]?
    return (h, e)) d.powers
  powerProduct fs [(d.coeff, 0)]

def State.generator (st : State) : GenRef → Option CPoly
  | .eq i => st.eqs[i]?
  | .hyp i => do
      let (h, j) ← st.hyps[i]?
      let hi ← checkedMul h (coord j)
      return addP hi [(-1, 0)]

/-- Resolve all cofactors in the current context, then call M169's sum checker. -/
def checkCofactors {α : Type} (n : ℕ) (get : α → Option CPoly) (s : ℕ) (p : CPoly)
    (terms : List (α × CPoly)) : Bool :=
  let pairs := collect (fun (i, a) => do
    let g ← get i
    let _ ← requireB (inScope n a)
    return (a, g)) terms
  pairs.elim false (checkCombination s p)

def checkTarget (test : CPoly → Bool) (target : Option CPoly) : Bool :=
  target.elim true test

/-- A pivot can multiply a hypothesis value by a nontrivial unit. Allocate a new inverse for
each hypothesis with positive degree. Keep old coordinates available at their old values. -/
def pivotHyps (j : ℕ) (D b : CPoly) :
    List (CPoly × ℕ) → ℕ → Option (List (CPoly × ℕ) × ℕ)
  | [], n => some ([], n)
  | (h, inv) :: hs, n => do
      let changed := Nat.blt 0 (degreeAt j h)
      let h' ← pivotForm j D b h
      let (tail, next) ← pivotHyps j D b hs (bif changed then Nat.succ n else n)
      return ((h', bif changed then n else inv) :: tail, next)

def admissibleCoord (st : State) (j : ℕ) : Bool :=
  Nat.blt j st.arity && st.hyps.all (fun h => !Nat.beq j h.2)

def applyPivot (st : State) (i j s : ℕ) (den : UnitProduct) (b : CPoly) : Option State := do
  let p ← st.eqs[i]?
  let D ← st.unitValue den
  let _ ← requireB (admissibleCoord st j && inScope st.arity b &&
    Nat.beq (degreeAt j b) 0 && Nat.beq (degreeAt j D) 0 &&
    checkCombination s p [(D, coord j), ([(-1, 0)], b)])
  let eqs ← collect (pivotForm j D b) (st.eqs.eraseIdx i)
  let (hyps, n) ← pivotHyps j D b st.hyps st.arity
  let target ← match st.target with
    | none => some none
    | some t => (pivotForm j D b t).map some
  return ⟨n, eqs, hyps, target⟩

def applyNormalize (st : State) (j i : ℕ) (ws : List ℤ) : Option State := do
  let (h, _) ← st.hyps[i]?
  let w := fun k : ℕ => ws[k]?.getD 0
  let _ ← requireB (admissibleCoord st j && Nat.ble ws.length st.arity &&
    !intIsZero (w j) && checkCombination 1 (coord j) [(one, h)] &&
    st.eqs.all (homogeneous ws) && checkTarget (homogeneous ws) st.target &&
    st.hyps.all (fun (g, inv) => hasWeight ws (Int.neg (w inv)) g))
  return { st with eqs := st.eqs.map (atOne j),
                   hyps := st.hyps.map fun (g, inv) => (atOne j g, inv),
                   target := st.target.map (atOne j) }

/-- Each successful step returns the context for its child. -/
def applyStep (st : State) : Step → Option State
  | .lincomb s p terms => do
      let _ ← requireB (inScope st.arity p &&
        checkCofactors st.arity (fun i => st.eqs[i]?) s p terms)
      return st.addEq p
  | .divide i s divisor q => do
      let f ← st.eqs[i]?
      let D ← st.unitValue divisor
      let _ ← requireB (inScope st.arity q && checkCombination s f [(D, q)])
      return { st with eqs := st.eqs.set i q }
  | .reduce i j s q r => do
      let f ← st.eqs[i]?
      let h ← st.eqs[j]?
      let _ ← requireB (inScope st.arity q && inScope st.arity r &&
        checkCombination s f [(q, h), (one, r)])
      return { st with eqs := st.eqs.set i r }
  | .keep indices => do
      let eqs ← collect (fun i => st.eqs[i]?) indices
      return { st with eqs }
  | .nonzeroDivisor i s g q => do
      let (h, _) ← st.hyps[i]?
      let _ ← requireB (!isNil g && inScope st.arity g && inScope st.arity q &&
        checkCombination s h [(g, q)])
      return st.addHyp g
  | .define den b => do
      let _ ← requireB (inScope st.arity b)
      let D ← st.unitValue den
      let lhs ← checkedMul D (coord st.arity)
      return { st.addEq (addP lhs (negP b)) with arity := Nat.succ st.arity }
  | .pivot i j s den b => applyPivot st i j s den b
  | .normalize j i ws => applyNormalize st j i ws

/-- The product must account for the entire equation, up to a nonzero rational scalar. -/
def checkFactors (st : State) (i s : ℕ) (c : ℤ) (fs : List (CPoly × ℕ)) : Bool :=
  (do
    let f ← st.eqs[i]?
    let _ ← requireB (!intIsZero c && fs.all (fun t => inScope st.arity t.1))
    let prod ← powerProduct fs [(c, 0)]
    return prod.any (fun t => !Nat.beq t.2 0) &&
      checkCombination s f [(one, prod)]).getD false

/-- Simultaneous structural recursion on a tree and its list of factor children. The list
case consumes one factor for each child and succeeds at the end only if both lists end. -/
def checkTree : Tree → State → Bool :=
  Tree.rec (motive_1 := fun _ => State → Bool)
    (motive_2 := fun _ => State → List (CPoly × ℕ) → Bool)
    (fun s terms st => checkCofactors st.arity st.generator s one terms)
    (fun s terms st => st.target.elim false fun t =>
      checkCofactors st.arity st.generator s t terms)
    (fun op _ child st => (applyStep st op).elim false child)
    (fun p _ _ zero nonzero st => inScope st.arity p && !isNil p &&
      zero (st.addEq p) && nonzero (st.addHyp p))
    (fun i s c fs _ children st => checkFactors st i s c fs && children st fs)
    (fun _ fs => fs.isEmpty)
    (fun _ _ child rest st fs => match fs with
      | [] => false
      | (h, _) :: hs => child (st.addEq h) && rest st hs)

/-- Check the public inputs before allocating any auxiliary coordinate. Initial inverses
occupy consecutive slots starting at the original arity, in hypothesis order. -/
def check (c : Certificate) : Bool :=
  c.equations.all (inScope c.arity) &&
    c.nonzero.all (fun h => inScope c.arity h && !isNil h) &&
    checkTarget (inScope c.arity) c.target &&
    checkTree c.tree ⟨Nat.add c.arity c.nonzero.length, c.equations,
      c.nonzero.zipIdx c.arity, c.target⟩

end

end QS.Cert.Branch
