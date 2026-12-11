module

public import QS.Defs.CertStoredChart
public import QS.Lib.CertWindowReplay

/-! Checkpoints for the curve-window interpreter. Each checkpoint is an exact structural
equality, including the denominator chosen by the frozen checker. -/

public section

namespace QS.Cert.Place.SeriesReplay

noncomputable section

/-- The data on which an expression may depend during curve expansion. -/
structure Context where
  arity : ℕ
  inputs : List Window
  speed : Option Window

@[expose] def Context.eval (k : Context) (e : Expr) := expand k.arity .curve k.inputs k.speed e

@[expose] def Context.prepared (n : ℕ) (xs : List Window) (s : Expr) : Option Context := do
  let _ ← Branch.requireB (xs.all (·.cut.isSome))
  let inputs ← Branch.collect (Window.read n []) xs
  let v ← expand n .curve inputs none s
  return ⟨n, inputs, some v⟩

theorem compute_of_prepared (c : SeriesCert) (k : Context)
    (h : Context.prepared c.arity c.inputs c.speed = some k) :
    c.compute .curve = k.eval c.residual := by
  generalize hb : c.inputs.all (·.cut.isSome) = b at *
  cases b <;> simp [Context.prepared, SeriesCert.compute, hb, Branch.requireB,
    pairsValid, Mode.pairs] at h ⊢
  generalize hx : Branch.collect (Window.read c.arity []) c.inputs = x at *
  cases x with
  | none => simp at h
  | some xs =>
    generalize hv : expand c.arity .curve xs none c.speed = v at *
    cases v with
    | none => simp [hv] at h
    | some s =>
      simp [hv] at h
      subst k
      simp [hv, Context.eval]

/-- An expression together with a replacement computation for the same window. -/
structure Node (k : Context) where
  expr : Expr
  value : Option Window
  eqn : k.eval expr = value

namespace Node

variable {k : Context}

@[expose] def atom (k : Context) (e : Expr) : Node k := ⟨e, k.eval e, rfl⟩

@[expose] def known (e : Expr) (w : Window) (h : k.eval e = some w) : Node k :=
  ⟨e, some w, h⟩

@[expose] def add (a b : Node k) : Node k where
  expr := .add a.expr b.expr
  value := do return SeriesReplay.add (← a.value) (← b.value)
  eqn := by
    have ha := a.eqn
    have hb := b.eqn
    unfold Context.eval at *
    simp only [add_eq, expand, ha, hb]

@[expose] def mul (a b : Node k) : Node k where
  expr := .mul a.expr b.expr
  value := do SeriesReplay.mul (← a.value) (← b.value)
  eqn := by
    have ha := a.eqn
    have hb := b.eqn
    unfold Context.eval at *
    simp only [mul_eq, expand, ha, hb]
    rfl

@[expose] def neg (a : Node k) : Node k where
  expr := .neg a.expr
  value := do return (← a.value).neg
  eqn := by
    have ha := a.eqn
    unfold Context.eval at *
    simp only [expand, ha]

@[expose] def pow (a : Node k) (n : ℕ) : Node k where
  expr := .pow a.expr n
  value := do power (← a.value) n
  eqn := by
    have ha := a.eqn
    unfold Context.eval at *
    simp only [power_eq, expand, ha]
    rfl

@[expose] def deriv (a : Node k) : Node k where
  expr := .deriv a.expr
  value := do Window.derivative [] none (← k.speed) (← a.value)
  eqn := by
    have ha := a.eqn
    unfold Context.eval at *
    simp only [expand, ha]
    rfl

@[expose] def cut (a : Node k) (p : ℤ) : Node k where
  expr := .cut a.expr p
  value := do return (← a.value).truncate (some p)
  eqn := by
    have ha := a.eqn
    unfold Context.eval at *
    simp only [expand, ha]
    rfl

@[expose] def inv (a : Node k) (w : Window) : Node k where
  expr := .inv a.expr w
  value := do
      let ans ← w.read k.arity []
      (← a.value).reciprocal [] ans
  eqn := by
    have ha := a.eqn
    unfold Context.eval at *
    simp only [expand, ha]
    rfl

@[expose] def twist (minus : Bool) (n : ℕ) (s a : Node k) : Node k where
  expr := .twist minus n s.expr a.expr
  value := do
    let v ← k.speed
    let sigma ← s.value
    let initial ← a.value
    (List.range n).foldlM (fun b _ => do
      return SeriesReplay.add (← Window.derivative [] none v b)
        (← SeriesReplay.mul (if minus then sigma.neg else sigma) b)) initial
  eqn := by
    have hs := s.eqn
    have ha := a.eqn
    unfold Context.eval at *
    simp only [expand, hs, ha, mul_eq, add_eq]
    rfl

end Node

/-- A representation with decidable structural equality. -/
@[expose] def view (w : Window) : Order × List (ℤ × ℕ × CPoly) :=
  (w.cut, w.terms.map fun (i,p) => (i,p.den,p.num))

theorem view_injective : Function.Injective view := by
  let unpack (s : Order × List (ℤ × ℕ × CPoly)) : Window :=
    ⟨s.2.map (fun (i,d,ts) => (i, ⟨ts,d⟩)), s.1⟩
  have inv : Function.LeftInverse unpack view := by
    rintro ⟨ts, p⟩
    simp [unpack, view, List.map_map, Function.comp_def]
  exact inv.injective

set_option synthInstance.maxSize 1024 in
theorem Node.check {k : Context} (a : Node k) (w : Window)
    (h : (a.value.map view == some (view w)) = true) : k.eval a.expr = some w := by
  obtain ⟨v,hv,he⟩ := Option.map_eq_some_iff.mp (beq_iff_eq.mp h)
  rw [a.eqn, hv, view_injective he]

@[expose] def checkWindow (c : SeriesCert) (w : Window) : Bool := Id.run do
  if c.expected.isEmpty || !c.expected.all (·.valid c.arity) then return false
  if !w.terms.all (fun t => c.first ≤ t.1) then return false
  return c.expected.zipIdx.all fun (p,j) =>
    let i := c.first + j
    Order.below i w.cut && (w.atOrder i).equal p

theorem accept (c : SeriesCert) (k : Context) (w : Window)
    (hk : Context.prepared c.arity c.inputs c.speed = some k)
    (hw : k.eval c.residual = some w) (hc : checkWindow c w = true) :
    checkSeries .curve c = true := by
  have h := (compute_of_prepared c k hk).trans hw
  simpa only [checkWindow, checkSeries, h] using hc

end
end QS.Cert.Place.SeriesReplay
