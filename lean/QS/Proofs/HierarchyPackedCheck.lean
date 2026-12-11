module

public import QS.Proofs.HierarchyCoefficientOrder
public import QS.Proofs.HierarchyPackedDerivative

/-! Execute the local elimination order on packed jet polynomials. A successful
row check implies the unscaled coefficient equality on every admissible interval. -/

@[expose] public section
namespace QS.Hierarchy.Packed
open Coefficients
noncomputable section

abbrev State := List (Sym × P)
def Correct (m : State) (A : ResidualSeries) (x : AxisLetters) (I : Set ℝ) :=
  ∀ v p, m.lookup v = some p → ∀ s ∈ I, Models (x s) p (val A x s v)

def basic (m : State) : Sym → Option P
  | .axis j => some (coord j)
  | v => m.lookup v

private theorem basic_spec {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {m : State}
    (hm : Correct m A x I) {s : ℝ} (hs : s ∈ I) (v : Sym) (p : P) (h : basic m v = some p) :
    Models (x s) p (val A x s v) := by
  cases v <;> first | exact hm _ p h s hs | skip
  cases Option.some.inj h; exact mod_coord .. 

def get (m : State) : Sym → Option P
  | .slope q i j => do derivative (← compile (basic m) (field q i j))
  | v => basic m v

private theorem get_spec {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {m : State} (hm : Correct m A x I) {s : ℝ} (hs : s ∈ I)
    (v : Sym) (p : P) (h : get m v = some p) : Models (x s) p (val A x s v) := by
  cases v <;> first | exact basic_spec hm hs _ _ h | skip
  rename_i q i j
  obtain ⟨r,hr,hp⟩ := Option.bind_eq_some_iff.mp h
  have repr (t : ℝ) (ht : t ∈ I) : Models (x t) r (A.fields q.quantity i j t) :=
    (field_value d ht q i j) ▸ mod_compile (Laurent.unitsAt d ht) (basic_spec hm ht) _ hr
  obtain ⟨hd,dh⟩ := mod_derivative d hs (repr s hs).1 hp
  refine ⟨hd,?_⟩
  exact (dh.congr_of_eventuallyEq (Filter.eventuallyEq_of_mem (d.axis.isOpen.mem_nhds hs)
    (fun t ht => (repr t ht).2.symm))).deriv.symm

def calcStep (n : ℕ) (m : State) (st : Step) : Option P := do
  sum (term (get m)) (← expression n st)

theorem step_spec {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {m : State} (hm : Correct m A x I) {s : ℝ} (hs : s ∈ I)
    {st : Step} {p : P} (h : calcStep n m st = some p) : Models (x s) p (val A x s st.target) := by
  obtain ⟨e,he,hp⟩ := Option.bind_eq_some_iff.mp h
  let u := Laurent.unitsAt d hs
  have zero : Laurent.eval (x s 1) (x s 2) (val A x s) (Laurent.compile localLetter (source n st.fromEq)) = 0 := by
    rw [Laurent.eval_compile _ _ u.k u.kb,funext (eval_localLetter d hs),source_zero d hs]
  rw [Laurent.solve_spec _ _ u.k u.kb _ zero he]
  exact mod_sum (mod_term u (get_spec d hm hs)) _ hp

def advance (n : ℕ) (m : State) (st : Step) : Option State := do
  return (st.target,← calcStep n m st) :: m

def runSteps (n : ℕ) : List Step → State → Option State
  | [],m => some m
  | st :: sts,m => do runSteps n sts (← advance n m st)

theorem advance_spec {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {m m' : State} {st : Step} (hm : Correct m A x I) (h : advance n m st = some m') :
    Correct m' A x I := by
  obtain ⟨p,hp,e⟩ := Option.bind_eq_some_iff.mp h
  rw [← Option.some.inj e]
  intro v q hq
  by_cases hv : st.target = v
  · subst v
    have e : p=q := by simpa using hq
    subst q
    exact fun _ hs => step_spec d hm hs hp
  · apply hm
    simpa [List.lookup,show (v == st.target) = false from beq_eq_false_iff_ne.mpr (Ne.symm hv)] using hq

theorem runSteps_spec {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) (sts : List Step) {m m' : State} (hm : Correct m A x I)
    (h : runSteps n sts m = some m') : Correct m' A x I := by
  induction sts generalizing m with
  | nil => cases Option.some.inj h; exact hm
  | cons st sts ih =>
    obtain ⟨m₁,h₁,h₂⟩ := Option.bind_eq_some_iff.mp h
    exact ih (advance_spec d hm h₁) h₂

def check (n : ℕ) (steps : List Step) (w : Bool) (i j : ℕ) (r : Cert.CPoly) (den : ℕ) : Bool :=
  let result := do
    let m ← runSteps n steps []
    let p ← calcStep n m (residualStep w i j)
    return p.equal ⟨r,den⟩ && 0 < den
  result == some true

theorem checked {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (steps : List Step) (w : Bool) (i j : ℕ)
    (r : Cert.CPoly) (den : ℕ) (hc : check n steps w i j r den = true) :
    val A x s (.residual w i j) = jetValue r den (x s) := by
  obtain ⟨m,hm,hc⟩ := Option.bind_eq_some_iff.mp (beq_iff_eq.mp hc)
  obtain ⟨p,hp,hc⟩ := Option.bind_eq_some_iff.mp hc
  obtain ⟨he,hd⟩ := Bool.and_eq_true_iff.mp (Option.some.inj hc)
  have empty : Correct [] A x I := fun _ _ eq => by cases eq
  have eq := step_spec d (runSteps_spec d steps empty hm) hs hp
  apply eq.2.symm.trans
  apply (Cert.Place.qeval_equal (x s) eq.1 (of_decide_eq_true hd) he).trans
  simp [Cert.Place.Poly.qeval,jetValue,div_eq_inv_mul]

end
end QS.Hierarchy.Packed
