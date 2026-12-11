module

public import QS.Lib.CertCurveReplay

/-! Evaluate the frozen chart polynomial directly on precomputed image windows.
The running sum, power order and cuts are those of the expression interpreter. -/

public section
namespace QS.Cert.Place.SeriesReplay
noncomputable section

@[expose] def addResult (a b : Option Window) : Option Window := do
  return add (← a) (← b)

@[expose] def mulResult (a b : Option Window) : Option Window := do
  mul (← a) (← b)

@[expose] def powResult (a : Option Window) (n : ℕ) : Option Window := do
  power (← a) n

@[expose] def termValue (k : Context) (images : List (Option Window))
    (den : ℕ) (t : ℤ × ℕ) : Option Window :=
  images.zipIdx.foldl (fun a ij =>
    let e := digit t.2 ij.2
    if e = 0 then a else mulResult a (powResult ij.1 e))
    (k.eval (.coeff ⟨[(t.1, 0)], den⟩))

@[expose] def polynomialValue (k : Context) (images : List (Option Window))
    (den : ℕ) (ts : CPoly) (acc : Option Window) : Option Window :=
  ts.foldl (fun a t => addResult a (termValue k images den t)) acc

private theorem evalTerm (k : Context) (images : List (Expr × ℕ)) (code : ℕ) (a : Expr) :
    k.eval (images.foldl (fun b ij =>
      let e := digit code ij.2
      if e = 0 then b else Expr.mul b (.pow ij.1 e)) a) =
    images.foldl (fun b ij =>
      let e := digit code ij.2
      if e = 0 then b else mulResult b (powResult (k.eval ij.1) e)) (k.eval a) := by
  induction images generalizing a with
  | nil => rfl
  | cons ij is ih =>
    simp only [List.foldl_cons]
    split
    · exact ih _
    · rw [ih]
      simp only [mulResult, powResult, mul_eq, power_eq]
      rfl

private theorem evalSum (k : Context) (images : List Expr) (den : ℕ) (ts : CPoly) (acc : Expr) :
    k.eval (ts.foldl (fun a t =>
      let start := Expr.coeff ⟨[(t.1, 0)], den⟩
      let term := images.zipIdx.foldl (fun b ij =>
        let e := digit t.2 ij.2
        if e = 0 then b else Expr.mul b (.pow ij.1 e)) start
      Expr.add a term) acc) =
    polynomialValue k (images.map k.eval) den ts (k.eval acc) := by
  induction ts generalizing acc with
  | nil => rfl
  | cons t ts ih =>
    simp only [List.foldl_cons, polynomialValue] at *
    rw [ih]
    congr 1
    unfold addResult
    rw [add_eq]
    change (do return (← k.eval _).add (← k.eval _)) = _
    rw [evalTerm]
    simp [termValue, List.zipIdx_map, List.foldl_map]

theorem evalPolynomial (k : Context) (images : List Expr) (p : Poly) :
    k.eval (chartPolynomial images p) =
      polynomialValue k (images.map k.eval) p.den p.num (k.eval (.coeff .zero)) :=
  evalSum k images p.den p.num _

theorem polynomialValue_append (k : Context) (images : List (Option Window)) (den : ℕ)
    (a b : CPoly) (acc : Option Window) :
    polynomialValue k images den (a ++ b) acc =
      polynomialValue k images den b (polynomialValue k images den a acc) := List.foldl_append

/-- A closed power checked once for one chart image. -/
structure PowerValue (a : Option Window) where
  exponent : ℕ
  window : Window
  check : powResult a exponent = some window

@[expose] def getPower (a : Option Window) (cs : List (PowerValue a)) (n : ℕ) : Option Window :=
  List.rec (powResult a n)
    (fun c _ rest => bif Nat.beq n c.exponent then some c.window else rest) cs

private theorem getPower_eq (a : Option Window) (cs : List (PowerValue a)) (n : ℕ) :
    getPower a cs n = powResult a n := by
  induction cs with
  | nil => rfl
  | cons c cs ih =>
    change (bif Nat.beq n c.exponent then some c.window else getPower a cs n) = _
    cases h : Nat.beq n c.exponent with
    | false => exact ih
    | true => rw [Nat.beq_eq.mp h]; exact c.check.symm

structure Image (k : Context) where
  node : Node k
  powers : List (PowerValue node.value)

@[expose] def Image.apply {k : Context} (a : Image k) (n : ℕ) := getPower a.node.value a.powers n

/-- Read the source code a byte at a time. Trailing zero exponents do no work. -/
@[expose] def evalDigits {k : Context} (images : List (Image k)) (m : ℕ) (a : Option Window) :
    Option Window :=
  (List.rec (motive := fun _ : List (Image k) => ℕ → Option Window → Option Window)
    (fun _ a => a) (fun im _ r m a =>
      bif Nat.beq m 0 then a else
      let e := Nat.mod m 256
      r (Nat.div m 256) (bif Nat.beq e 0 then a else mulResult a (im.apply e))) images) m a

private theorem evalDigits_zero {k : Context} (xs : List (Image k)) (a : Option Window) :
    evalDigits xs 0 a = a := by cases xs <;> rfl

private theorem evalDigits_eq {k : Context} (images : List (Image k)) (m i : ℕ) (a : Option Window) :
    evalDigits images (m / 256^i) a =
      (images.zipIdx i).foldl (fun b ij =>
        let e := digit m ij.2
        if e = 0 then b else mulResult b (powResult ij.1.node.value e)) a := by
  induction images generalizing i a with
  | nil => rfl
  | cons im xs ih =>
    rw [List.zipIdx_cons, List.foldl_cons]
    change (bif Nat.beq (m / 256^i) 0 then a else
      evalDigits xs ((m / 256^i) / 256)
        (bif Nat.beq (digit m i) 0 then a else mulResult a (im.apply (digit m i)))) = _
    have hdiv : m / 256^i / 256 = m / 256^(i+1) := by rw [Nat.div_div_eq_div_mul, pow_succ]
    by_cases hz : m / 256^i = 0
    · have he : digit m i = 0 := by simp [digit, hz]
      have hn : m / 256^(i+1) = 0 := by rw [← hdiv, hz]
      simp [hz, he, ← ih, hn, evalDigits_zero]
    · have hb : Nat.beq (m / 256^i) 0 = false := by
        cases h : Nat.beq (m / 256^i) 0 with
        | false => rfl
        | true => exact (hz (Nat.beq_eq.mp h)).elim
      rw [hb, hdiv]
      simp only [Bool.cond_false, ih, Image.apply, getPower_eq]
      by_cases he : digit m i = 0 <;> simp [he]

@[expose] def segment (k : Context) (images : List (Image k)) (p : Poly)
    (start len : ℕ) (acc : Option Window) : Option Window :=
  ((p.num.drop start).take len).foldl (fun a t => addResult a (evalDigits images t.2
    (k.eval (.coeff ⟨[(t.1,0)], p.den⟩)))) acc

theorem segment_eq (k : Context) (images : List (Image k)) (p : Poly)
    (start len : ℕ) (acc : Option Window) :
    segment k images p start len acc =
      polynomialValue k (images.map (·.node.value)) p.den ((p.num.drop start).take len) acc := by
  unfold segment polynomialValue
  congr 1
  funext a t
  congr 1
  simpa [termValue, List.zipIdx_map, List.foldl_map] using
    evalDigits_eq images t.2 0 (k.eval (.coeff ⟨[(t.1,0)],p.den⟩))

theorem segment_step (k : Context) (images : List (Image k)) (p : Poly) (start len : ℕ)
    (first before after : Option Window)
    (prev : polynomialValue k (images.map (·.node.value)) p.den (p.num.take start) first = before)
    (step : segment k images p start len before = after) :
    polynomialValue k (images.map (·.node.value)) p.den (p.num.take (start+len)) first = after := by
  rw [List.take_add, polynomialValue_append, prev, ← segment_eq, step]

theorem segment_check (k : Context) (images : List (Image k)) (p : Poly) (start len : ℕ)
    (before : Option Window) (after : Window)
    (h : ((segment k images p start len before).map view == some (view after)) = true) :
    segment k images p start len before = some after := by
  obtain ⟨v,hv,he⟩ := Option.map_eq_some_iff.mp (beq_iff_eq.mp h)
  exact hv.trans (congrArg some (view_injective he))

theorem evalPolynomial_images (k : Context) (images : List (Image k)) (p : Poly) :
    k.eval (chartPolynomial (images.map (·.node.expr)) p) =
      polynomialValue k (images.map (·.node.value)) p.den p.num (k.eval (.coeff .zero)) := by
  rw [evalPolynomial, List.map_map]
  congr 1
  apply List.map_congr_left
  intro a _
  exact a.node.eqn

theorem sameWindow (a : Option Window) (w : Window)
    (h : (a.map view == some (view w)) = true) : a = some w := by
  obtain ⟨v,hv,he⟩ := Option.map_eq_some_iff.mp (beq_iff_eq.mp h)
  exact hv.trans (congrArg some (view_injective he))

theorem joinSegments {k : Context} {xs : List (Image k)} {p : Poly} {s n m : ℕ}
    {a b c : Option Window} (left : segment k xs p s n a = b)
    (right : segment k xs p (s+n) m b = c) : segment k xs p s (n+m) a = c := by
  unfold segment at *
  rw [List.take_add, List.foldl_append, left, List.drop_drop]
  exact right

theorem acceptSegments (cert : SeriesCert) (k : Context) (xs : List (Image k)) (p : Poly)
    (n : ℕ) (w : Window) (hk : Context.prepared cert.arity cert.inputs cert.speed = some k)
    (he : cert.residual = chartPolynomial (xs.map (·.node.expr)) p)
    (hlen : p.num.length ≤ n)
    (h : segment k xs p 0 n (k.eval (.coeff .zero)) = some w)
    (hc : checkWindow cert w = true) : checkSeries .curve cert = true := by
  apply accept cert k w hk _ hc
  rw [he,evalPolynomial_images]
  simpa only [segment_eq, List.drop_zero, List.take_of_length_le hlen] using h

end
end QS.Cert.Place.SeriesReplay
