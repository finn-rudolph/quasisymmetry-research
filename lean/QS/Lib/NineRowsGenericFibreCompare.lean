module

public import QS.Lib.BoundaryChartPoints
public import QS.Lib.CertTwistedSubstitution

/-! The C3 generators are primitive integer polynomials with terms in
exponent-tuple order. Normalize their order and compare with a computed
polynomial up to an explicitly recovered nonzero rational coefficient. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading Cert Cert.Place

noncomputable section

def sortedPoly (p : CPoly) : Place.Poly := ⟨sumAll (p.map fun t => [t]),1⟩

theorem sortedPoly_value {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (p : CPoly) :
    (sortedPoly p).qeval x = Cert.eval x p := by
  simp only [sortedPoly,Place.Poly.qeval,Nat.cast_one,div_one,map_one,one_mul,eval_sumAll]
  induction p with
  | nil => simp only [List.map_nil,sumEval_nil,eval_nil]
  | cons t p ih => simp only [List.map_cons,sumEval_cons,eval_cons,eval_nil,add_zero,ih]

def comparisonScale (r : Option Place.Poly) (p : CPoly) : ℚ :=
  match r with
  | none => 0
  | some s =>
    let u := s.num.headD (0,0)
    let v := (sortedPoly p).num.headD (0,0)
    (u.1 : ℚ) / ((s.den : ℚ) * v.1)

def proportional (r : Option Place.Poly) (p : CPoly) : Bool :=
  let c := comparisonScale r p
  decide (c ≠ 0) && samePoly r (ordinaryOps.mul (ordinaryOps.rat c) (some (sortedPoly p)))

theorem proportional_value {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A)
    {r : Option Place.Poly} {p : CPoly} {v : A} (hr : polyRep x r v)
    (hc : proportional r p = true) :
    comparisonScale r p ≠ 0 ∧ v = algebraMap ℚ A (comparisonScale r p) * Cert.eval x p := by
  obtain ⟨hn,he⟩ := Bool.and_eq_true_iff.mp hc
  refine ⟨of_decide_eq_true hn, samePoly_sound x hr ((ordinaryRep x).mul ((ordinaryRep x).rat _) ?_) he⟩
  intro s hs
  cases Option.some.inj hs
  exact ⟨Nat.zero_lt_one, sortedPoly_value x p⟩

def substituteSource (n : ℕ) (im : ℕ → Place.Poly) (p : CPoly) : Option Place.Poly :=
  let s := sortedPoly p
  if s.valid n then s.substitute n [] im else none

theorem substituteSource_rep {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A)
    (n : ℕ) (im : ℕ → Place.Poly) (hi : ∀ j, 0 < (im j).den) (p : CPoly) :
    polyRep x (substituteSource n im p) (Cert.eval (fun j => (im j).qeval x) p) := by
  intro r hr
  unfold substituteSource at hr
  dsimp only at hr
  split at hr
  next hv =>
    obtain ⟨hd, he⟩ := substitute_spec x (ps := []) (by simp) (by simp) hi hv hr
    exact ⟨hd,he.trans (sortedPoly_value _ _)⟩
  next => contradiction

end
end QS.NineRowsGenericFibreProof
