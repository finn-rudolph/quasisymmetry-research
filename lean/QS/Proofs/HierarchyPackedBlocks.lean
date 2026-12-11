module

public import QS.Proofs.HierarchyPackedCheck

/-! Checked intermediate coefficient tables permit separate kernel reductions.
No entry of a block is available until its equation has been checked against
the previously established entries. -/

@[expose] public section
namespace QS.Hierarchy.Packed
open Coefficients

noncomputable section

abbrev Block := List (Step × P)

def confirm (n : ℕ) (m : State) (st : Step) (q : P) : Bool :=
  match calcStep n m st with
  | none => false
  | some p => p.equal q && 0 < q.den

theorem confirm_spec {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {m : State} (hm : Correct m A x I) {s : ℝ} (hs : s ∈ I)
    {st : Step} {q : P} (h : confirm n m st q = true) : Models (x s) q (val A x s st.target) := by
  cases hp : calcStep n m st with
  | none => simp [confirm,hp] at h
  | some p =>
    obtain ⟨he,hd⟩ := Bool.and_eq_true_iff.mp (show p.equal q && (0 < q.den) from by simpa only [confirm,hp] using h)
    have hm := step_spec d hm hs hp
    exact ⟨of_decide_eq_true hd,(Cert.Place.qeval_equal (x s) hm.1 (of_decide_eq_true hd) he).symm.trans hm.2⟩

def extend : Block → State → State
  | [],m => m
  | (st,q)::b,m => extend b ((st.target,q)::m)

def checkBlock (n : ℕ) : Block → State → Bool
  | [],_ => true
  | (st,q)::b,m => confirm n m st q && checkBlock n b ((st.target,q)::m)

theorem block_spec {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) (b : Block) {m : State} (hm : Correct m A x I)
    (h : checkBlock n b m = true) : Correct (extend b m) A x I := by
  induction b generalizing m with
  | nil => exact hm
  | cons st b ih =>
    obtain ⟨st,q⟩ := st
    obtain ⟨hc,hb⟩ := Bool.and_eq_true_iff.mp h
    apply ih (m := (st.target,q)::m) _ hb
    intro v p hp s hs
    by_cases e : v = st.target
    · subst v
      have ep : q=p := by simpa using hp
      exact ep ▸ confirm_spec d hm hs hc
    · apply hm _ _ _ s hs
      simpa [List.lookup,beq_eq_false_iff_ne.mpr e] using hp

theorem insert_correct {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {m : State} (hm : Correct m A x I) {st : Step} {q : P}
    (h : confirm n m st q = true) : Correct ((st.target,q)::m) A x I :=
  block_spec d [(st,q)] hm (by simpa [checkBlock] using h)

theorem empty_correct (A : ResidualSeries) (x : AxisLetters) (I : Set ℝ) : Correct [] A x I :=
  fun _ _ h => by cases h

theorem lower_three {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 4) : A.Satisfies x I 3 where
  axis := d.axis
  normalized := d.normalized
  fields_F := d.fields_F
  fields_G := d.fields_G
  lower_H := fun s hs i j hij => d.lower_H s hs i j (by omega)
  lower_W := fun s hs i j hij => d.lower_W s hs i j (by omega)
  pure := fun s hs => d.lower_W s hs 0 2 (by decide)

theorem row_spec {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {m : State} (hm : Correct m A x I) {s : ℝ} (hs : s ∈ I)
    {w : Bool} {i j : ℕ} {r : Cert.CPoly} {den : ℕ}
    (h : confirm n m (residualStep w i j) ⟨r,den⟩ = true) :
    val A x s (.residual w i j) = jetValue r den (x s) := by
  have he := (confirm_spec d hm hs h).2.symm
  exact he.trans (by simp [Cert.Place.Poly.qeval,jetValue,div_eq_inv_mul])

/-- At the last degree, use the raw field coefficient once, without storing it. -/
def lastCheck (n : ℕ) (m : State) (w : Bool) (i j : ℕ) (r : Cert.CPoly) (den : ℕ) : Bool :=
  let st := fieldStep (if w then .volume else .alongG) (if w then .W else .H) (i,j)
  let ok := do
    let m' ← advance n m st
    return confirm n m' (residualStep w i j) ⟨r,den⟩
  ok == some true

theorem last_spec {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {m : State} (hm : Correct m A x I) {s : ℝ} (hs : s ∈ I)
    {w : Bool} {i j : ℕ} {r : Cert.CPoly} {den : ℕ}
    (h : lastCheck n m w i j r den = true) :
    val A x s (.residual w i j) = jetValue r den (x s) := by
  obtain ⟨m',hm',e⟩ := Option.bind_eq_some_iff.mp (beq_iff_eq.mp h)
  exact row_spec d (advance_spec d hm hm') hs (Option.some.inj e)

end
end QS.Hierarchy.Packed
