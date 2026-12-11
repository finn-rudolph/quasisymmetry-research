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

end
end QS.Cert.Place.SeriesReplay
