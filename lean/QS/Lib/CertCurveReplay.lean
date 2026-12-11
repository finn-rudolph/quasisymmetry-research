module

public import QS.Lib.CertSeriesReplay
public import QS.Lib.CertWindowReplay

/-! A structural curve interpreter with the verified monomial fast paths. -/

public section
namespace QS.Cert.Place.SeriesReplay
noncomputable section

@[expose] def derivative (speed a : Window) := mul a.dp speed

private theorem derivative_eq (v w : Window) : derivative v w = Window.derivative [] none v w := by
  unfold derivative Window.derivative
  rw [mul_eq]
  cases Window.mul [] w.dp v <;> rfl

@[expose] def inverse (a ans : Window) : Option Window := do
  let (v,lc) ← a.terms.head?
  let _ ← Branch.requireB (match lc.num with | [(c,0)] => c != 0 | _ => false)
  let prod ← mul a {ans with cut := none}
  let err := add prod (.single 0 Poly.one.neg)
  let _ ← Branch.requireB ((ans.cut.plus (some v)).atMost err.bound)
  return ans

private theorem inverse_eq : inverse = Window.reciprocal [] := by
  funext a b
  simp only [inverse, Window.reciprocal, mul_eq, add_eq]
  rfl

@[expose] def Context.run (k : Context) : Expr → Option Window :=
  Expr.rec (motive := fun _ => Option Window)
    (fun i => k.inputs[i]?)
    (some (.single 1 .one))
    (fun p => do
      let _ ← Branch.requireB (p.valid k.arity)
      return .single 0 p)
    (fun _ a => do return (← a).neg)
    (fun _ _ a b => do return add (← a) (← b))
    (fun _ _ a b => do mul (← a) (← b))
    (fun _ n a => do power (← a) n)
    (fun _ w a => do
      let ans ← w.read k.arity []
      inverse (← a) ans)
    (fun _ a => do derivative (← k.speed) (← a))
    (fun _ p a => do return (← a).truncate (some p))
    (fun minus n _ _ sigma a => do
      let v ← k.speed
      let s ← sigma
      let f ← a
      (List.range n).foldlM (fun b _ => do
        return add (← derivative v b) (← mul (if minus then s.neg else s) b)) f)

theorem Context.run_eq (k : Context) (e : Expr) : k.run e = k.eval e := by
  unfold Context.eval
  induction e <;> unfold Context.run at * <;>
    simp only [*] <;>
    simp only [expand, mul_eq, add_eq, power_eq, derivative_eq, inverse_eq] <;> rfl

end
end QS.Cert.Place.SeriesReplay
