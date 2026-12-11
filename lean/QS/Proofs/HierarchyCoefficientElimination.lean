module

public import QS.Proofs.HierarchyCoefficientEquations
public import QS.Proofs.HierarchyCoefficientProfile

/-! Triangular elimination in the Taylor equations. Each step isolates one
symbol from a vanishing equation. Only previously obtained interval identities
may be substituted, including when taking an arclength derivative. -/

@[expose] public section

namespace QS.Hierarchy.Coefficients
open BishopTube DirectionalJets Laurent
open ProfileJet.Fibre (moment)
open scoped ComplexConjugate Topology

inductive Source
  | equation (e : Equation) (i j : ℕ)
  | profile (i j : ℕ)
  | pure (i j : ℕ)
  | residual (w : Bool) (i j : ℕ)

def rawResidual (w : Bool) (i j : ℕ) : P :=
  field (if w then .W else .H) i j - composition w i j

def source (n : ℕ) : Source → P
  | .equation e i j => if i+j ≤ limit e then pde e i j else 0
  | .profile i j => profileEq i j
  | .pure i j => if i+j+2 ≤ n ∨ ((i=0 ∨ j=0) ∧ i+j=n-1) then rawResidual true i j else 0
  | .residual w i j => .atom (.residual w i j) - rawResidual w i j

private theorem conj_moment (z : ℕ → ℕ → ℝ) (i j : ℕ) :
    conj (moment (fun a b => (z a b : ℂ)) i j) = moment (fun a b => (z a b : ℂ)) j i := by
  unfold moment
  rw [map_div₀]
  simp only [map_mul,map_sum,map_pow,map_natCast,map_ofNat,map_neg,Complex.conj_I,neg_neg,Complex.conj_ofReal]
  congr 1
  · rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro u hu
    apply Finset.sum_congr rfl
    intro v hv
    rw [Nat.add_comm v.1 u.1,Nat.add_comm v.2 u.2]
    ring
  · rw [Nat.add_comm i j]; ring

theorem source_zero {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (r : Source) :
    (source n r).value (val A x s) = 0 := by
  have raw (w : Bool) (i j : ℕ) :
      (rawResidual w i j).value (val A x s) = val A x s (.residual w i j) := by
    rw [rawResidual,JetPoly.value_sub,field_value d hs,composition_value d hs]
    cases w <;> rfl
  cases r with
  | equation e i j =>
    simp only [source]; split
    · exact pde_zero d hs e i j ‹_›
    · simp [JetPoly.value]
  | profile i j => exact profileEq_zero d hs i j
  | residual w i j => simp [source,raw,JetPoly.value]
  | pure i j =>
    simp only [source]
    split
    · rw [raw]
      change A.W i j s = 0
      rcases ‹_ ∨ _› with h | ⟨hi,h⟩
      · exact d.lower_W s hs i j h
      · rcases hi with rfl | rfl
        · simpa [← h] using d.pure s hs
        · have hz : A.W 0 i s = 0 := by simpa [← h] using d.pure s hs
          have hc := congrArg conj hz
          simpa [ResidualSeries.W,ProfileSeries.composed,d.axis.bar s hs,conj_moment,map_sub] using hc
    · simp [JetPoly.value]

def localLetter : Sym → Poly Sym
  | .axis 0 => imaginary
  | .axis 1 => Laurent.curvature false 1
  | .axis 2 => Laurent.curvature true 1
  | .axis 3 => Laurent.curvature false (-1)
  | .axis 4 => Laurent.curvature true (-1)
  | v => indet v

theorem eval_localLetter {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (v : Sym) :
    eval (x s 1) (x s 2) (val A x s) (localLetter v) = val A x s v := by
  let u := unitsAt d hs
  unfold localLetter
  split <;> simp [val,u.imag,u.ki,u.kbi]

abbrev Table := List (Sym × Poly ℕ)

def Represents (M : Table) (A : ResidualSeries) (x : AxisLetters) (I : Set ℝ) :=
  ∀ v p, M.lookup v = some p → ∀ s ∈ I, val A x s v = axisEval (x s) p

def lookup (M : Table) : Sym → Option (Poly ℕ)
  | .axis j => some (letter j)
  | v => M.lookup v

private theorem lookup_spec {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {M : Table} (hm : Represents M A x I)
    {s : ℝ} (hs : s ∈ I) (v : Sym) (p : Poly ℕ) (h : lookup M v = some p) :
    val A x s v = axisEval (x s) p := by
  cases v <;> first | exact hm _ p h s hs | skip
  cases Option.some.inj h
  exact (eval_letter (unitsAt d hs) _).symm

def readField (M : Table) (q : Field) (i j : ℕ) :=
  subst (lookup M) (compile localLetter (field q i j))

private theorem readField_spec {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {M : Table} (hm : Represents M A x I)
    {q : Field} {i j : ℕ} {p : Poly ℕ} (h : readField M q i j = some p) {s : ℝ} (hs : s ∈ I) :
    A.fields q.quantity i j s = axisEval (x s) p := by
  let u := unitsAt d hs
  have eq := eval_subst _ _ u.k u.kb _ _ _ (lookup_spec d hm hs) h
  rw [eval_compile _ _ u.k u.kb,funext (eval_localLetter d hs),field_value d hs] at eq
  exact eq

def operand (M : Table) : Sym → Option (Poly ℕ)
  | .slope q i j => (readField M q i j).map differentiate
  | v => lookup M v

private theorem operand_spec {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {M : Table} (hm : Represents M A x I)
    {s : ℝ} (hs : s ∈ I) (v : Sym) (p : Poly ℕ) (h : operand M v = some p) :
    val A x s v = axisEval (x s) p := by
  cases v <;> first | exact lookup_spec d hm hs _ _ h | skip
  rename_i q i j
  obtain ⟨r,hr,e⟩ := Option.map_eq_some_iff.mp h
  subst p
  exact (Filter.eventuallyEq_of_mem (d.axis.isOpen.mem_nhds hs) (fun _ ht => readField_spec d hm hr ht)).deriv_eq.trans
    (hasDerivAt_eval d hs r).deriv

structure Step where
  fromEq : Source
  target : Sym

def expression (n : ℕ) (st : Step) := solve st.target (compile localLetter (source n st.fromEq))

def calculate (n : ℕ) (M : Table) (st : Step) : Option (Poly ℕ) := do
  subst (operand M) (← expression n st)

theorem calculate_spec {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {M : Table} (hm : Represents M A x I) {st : Step} {p : Poly ℕ}
    (h : calculate n M st = some p) {s : ℝ} (hs : s ∈ I) :
    val A x s st.target = axisEval (x s) p := by
  obtain ⟨q,hq,hp⟩ := Option.bind_eq_some_iff.mp h
  let u := unitsAt d hs
  apply (solve_spec _ _ u.k u.kb (val A x s) (p := compile localLetter (source n st.fromEq)) _ hq).trans
    (eval_subst _ _ u.k u.kb _ _ _ (operand_spec d hm hs) hp)
  rw [eval_compile _ _ u.k u.kb,funext (eval_localLetter d hs),source_zero d hs]

def run (n : ℕ) : List Step → Table → Option Table
  | [],m => some m
  | st :: sts,m => do
    let p ← calculate n m st
    run n sts ((st.target,p) :: m)

theorem run_spec {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) (sts : List Step) {m M : Table} (hm : Represents m A x I) (h : run n sts m = some M) :
    Represents M A x I := by
  induction sts generalizing m with
  | nil => cases Option.some.inj h; exact hm
  | cons st sts ih =>
    obtain ⟨p,hp,h⟩ := Option.bind_eq_some_iff.mp h
    apply ih _ h
    intro v q hq
    by_cases hv : st.target = v
    · subst v
      have eq : p = q := by simpa using hq
      subst q
      exact fun _ hs => calculate_spec d hm hp hs
    · apply hm
      simpa [List.lookup,show (v == st.target) = false from beq_eq_false_iff_ne.mpr (Ne.symm hv)] using hq

end QS.Hierarchy.Coefficients
