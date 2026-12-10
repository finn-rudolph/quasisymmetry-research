module

public import QS.Lib.RationalTableArithmetic
public import QS.Lib.CertTable

/-! The existing rational Laurent certificate arithmetic supplies the evaluator for
the velocity rows. A successful comparison implies equality in every rational algebra. -/

public section
namespace QS.TStar.Grading

open Cert Cert.Place

abbrev BoundaryPoly := QS.Cert.Place.Poly

@[expose] noncomputable def ratPoly (q : ℚ) : BoundaryPoly :=
  if q = 0 then .zero else ⟨[(q.num, 0)], q.den⟩

@[expose] noncomputable def varPoly (j : ℕ) : BoundaryPoly := ⟨Branch.coord j, 1⟩

@[expose] noncomputable def laurentOps (ps : Pairs) : TableOps (Option BoundaryPoly) where
  rat q := some (ratPoly q)
  add p q := do return (← p).add (← q)
  mul p q := do (← p).mul ps (← q)

variable {A : Type*} [CommRing A] [Algebra ℚ A]

theorem qeval_ratPoly (x : ℕ → A) (q : ℚ) : (ratPoly q).qeval x = algebraMap ℚ A q := by
  by_cases h : q = 0
  · simp [ratPoly,h]
  rw [ratPoly, if_neg h, QS.Cert.Place.Poly.qeval]
  simp only [eval, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, mono_zero, mul_one, add_zero]
  rw [← map_intCast (algebraMap ℚ A), ← map_mul]
  congr 1
  rw [one_div, mul_comm, ← div_eq_mul_inv, q.num_div_den]

theorem qeval_varPoly (x : ℕ → A) (j : ℕ) : (varPoly j).qeval x = x j := by
  simp [varPoly, QS.Cert.Place.Poly.qeval, Branch.coord, eval, mono_unit]

@[expose] def polyRep (x : ℕ → A) (p : Option BoundaryPoly) (v : A) : Prop :=
  ∀ s, p = some s → 0 < s.den ∧ s.qeval x = v

@[expose] def laurentRep (x : ℕ → A) (ps : Pairs) (hd : ∀ ij ∈ ps, ij.1 ≠ ij.2)
    (hx : ∀ ij ∈ ps, x ij.1*x ij.2 = 1) : (laurentOps ps).Represents A where
  rel := polyRep x
  rat q := by
    intro s hs
    cases Option.some.inj hs
    exact ⟨by unfold ratPoly; split <;> first | decide | exact q.den_pos, qeval_ratPoly x q⟩
  add {p q v w} hp hq := by
    intro s hs
    cases p with
    | none => contradiction
    | some p =>
      cases q with
      | none => contradiction
      | some q =>
        cases Option.some.inj hs
        obtain ⟨hdp, rfl⟩ := hp _ rfl
        obtain ⟨hdq, rfl⟩ := hq _ rfl
        exact ⟨add_den hdp hdq, qeval_add x hdp hdq⟩
  mul {p q v w} hp hq := by
    intro s hs
    cases p with
    | none => contradiction
    | some p =>
      cases q with
      | none => contradiction
      | some q =>
        obtain ⟨hdp, rfl⟩ := hp _ rfl
        obtain ⟨hdq, rfl⟩ := hq _ rfl
        exact mul_spec x hd hx hdp hdq hs

@[expose] noncomputable def matchesPoly (p : Option BoundaryPoly) (q : BoundaryPoly) : Bool :=
  match p with
  | none => false
  | some r => decide (0 < q.den) && r.equal q

theorem matchesPoly_sound (x : ℕ → A) {p : Option BoundaryPoly} {q : BoundaryPoly} {v : A}
    (hp : polyRep x p v) (he : matchesPoly p q = true) : v = q.qeval x := by
  cases p with
  | none => contradiction
  | some p =>
    obtain ⟨hdp, rfl⟩ := hp _ rfl
    obtain ⟨hq,h⟩ := Bool.and_eq_true_iff.mp he
    exact qeval_equal x hdp (of_decide_eq_true hq) h

@[expose] noncomputable def samePoly (p q : Option BoundaryPoly) : Bool :=
  match p, q with
  | some p, some q => p.equal q
  | _, _ => false

theorem samePoly_sound (x : ℕ → A) {p q : Option BoundaryPoly} {v w : A}
    (hp : polyRep x p v) (hq : polyRep x q w) (h : samePoly p q = true) : v = w := by
  cases p with
  | none => contradiction
  | some p =>
    cases q with
    | none => contradiction
    | some q =>
      obtain ⟨hdp,rfl⟩ := hp _ rfl
      obtain ⟨hdq,rfl⟩ := hq _ rfl
      exact qeval_equal x hdp hdq h

end QS.TStar.Grading
