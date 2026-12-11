module

public import QS.Lib.BigradedJetRep

public import QS.Lib.BigradedTruncatedProgram
import Mathlib.Algebra.DualNumber
import Mathlib.Tactic.Ring

/-! Evaluation of a graded program using actual ring operations, with the
same semantics for any representing arithmetic and for the cutoff at h². -/

@[expose] public section
namespace QS.TStar.Grading.RowProgram

def termValue {A : Type*} [CommRing A] (x : Fin 24 → A) (z h : A) (V S : ℤ) (t : ℤ × ℕ) : A :=
  let w := factors t.2
  h^(V-(w.map (rowLetterWeight 0)).sum).toNat *
    (z^(S-(w.map (rowLetterWeight 1)).sum).toNat * ((t.1 : A)*(w.map x).prod))

def ringTable {A : Type*} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (z h : A) (V S : ℤ) (T : TermTable) : A :=
  algebraMap ℚ A T.scale * (T.chunks.flatten.map (termValue x z h V S)).sum

private theorem rep_pow {E A : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    {b : E} {a : A} (hr : r.rel b a) (n : ℕ) : r.rel (o.product (List.replicate n b)) (a^n) := by
  induction n with
  | zero => simpa only [List.replicate_zero,TableOps.product,List.foldr_nil,pow_zero,map_one] using r.rat 1
  | succ n ih => rw [List.replicate_succ,pow_succ']; exact r.mul hr ih

theorem table_rep {A E : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    {v : Fin 24 → E} {x : Fin 24 → A} (hx : ∀ i, r.rel (v i) (x i)) {Z H : E} {z h : A}
    (hz : r.rel Z z) (hh : r.rel H h) (V S : ℤ) (T : TermTable) :
    r.rel (tableValue o v Z H V S T) (ringTable x z h V S T) := by
  apply r.mul (r.rat _)
  apply r.sum
  intro t _
  exact r.mul (rep_pow r hh _) (r.mul (rep_pow r hz _) (r.mul
    (by simpa only [map_intCast] using r.rat (t.1 : ℚ)) (r.product _ _ _ (fun i _ => hx i))))

private theorem trim_eval {A : Type*} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (z h : A)
    (hh : h^2 = 0) (V S : ℤ) (T : TermTable) : ringTable x z h V S (trimTable T V) = ringTable x z h V S T := by
  have hc (l : List (ℤ × ℕ)) :
      ((l.filter (fun t => decide (V-((factors t.2).map (rowLetterWeight 0)).sum ≤ 1))).map (termValue x z h V S)).sum =
      (l.map (termValue x z h V S)).sum := by
    induction l with
    | nil => rfl
    | cons t l ih =>
      rw [List.filter_cons]
      split
      next => simp only [List.map_cons,List.sum_cons,ih]
      next hdeg =>
        have hto : 2 ≤ (V-((factors t.2).map (rowLetterWeight 0)).sum).toNat := by
          simp only [decide_eq_true_eq] at hdeg; omega
        have hh0 : termValue x z h V S t = 0 := by simp [termValue,pow_eq_zero_of_le hto hh]
        simp only [List.map_cons,List.sum_cons,hh0,zero_add,ih]
  unfold ringTable trimTable
  simp only [List.map_flatten,List.sum_flatten,List.map_map,Function.comp_def]
  congr 2
  exact List.map_congr_left fun l _ => hc l

theorem trim_table_rep {A E : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    {v : Fin 24 → E} {x : Fin 24 → A} (hx : ∀ i, r.rel (v i) (x i)) {Z H : E} {z h : A}
    (hz : r.rel Z z) (hh : r.rel H h) (h0 : h^2=0) (V S : ℤ) (T : TermTable) :
    r.rel (trimValue o v Z H V S T) (ringTable x z h V S T) := by
  rw [← trim_eval x z h h0 V S T]
  exact table_rep r hx hz hh V S _

def ringSlope {A : Type*} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (z h : A) (i : Fin 24) : A :=
  if hi : i.val < 7 then ringTable x z h (rowLetterWeight 0 i+1) (rowLetterWeight 1 i+1)
    (fieldTable (fieldCoord ⟨i.val,hi⟩))
  else if hi' : i.val < 10 then
    (-1 * (x i*x i)) * ringTable x z h 1 2 (fieldTable (position ⟨i.val-7,by omega⟩))
  else 0

universe u

def ringEval {A : Type u} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (z h : A) : RowProgram → A
  | .zero _ _ => 0
  | .table T V S => ringTable x z h V S T
  | .add p q => p.ringEval x z h + q.ringEval x z h
  | .mul p q => p.ringEval x z h * q.ringEval x z h
  | .diff m p =>
    let f := (TrivSqZeroExt.inlAlgHom A A A).toRingHom
    let y i := tangentPair (x i) (ringSlope x z h i)
    (p.ringEval y (f z) (f h)).snd + ((m:A)*(x 3+(-2)*(h*x 1)))*p.ringEval x z h

private theorem slope_rep {A E : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    {v : Fin 24 → E} {x : Fin 24 → A} (hx : ∀ i, r.rel (v i) (x i)) {Z H : E} {z h : A}
    (hz : r.rel Z z) (hh : r.rel H h) (i : Fin 24) :
    r.rel (slope o v Z H i) (ringSlope x z h i) := by
  unfold slope ringSlope
  split
  · exact table_rep r hx hz hh _ _ _
  · split
    · exact r.mul (r.mul (by simpa only [map_neg,map_one] using r.rat (-1)) (r.mul (hx _) (hx _))) (table_rep r hx hz hh _ _ _)
    · simpa only [map_zero] using r.rat 0

private theorem trim_slope_rep {A E : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    {v : Fin 24 → E} {x : Fin 24 → A} (hx : ∀ i, r.rel (v i) (x i)) {Z H : E} {z h : A}
    (hz : r.rel Z z) (hh : r.rel H h) (h0 : h^2=0) (i : Fin 24) :
    r.rel (trimSlope o v Z H i) (ringSlope x z h i) := by
  unfold trimSlope ringSlope
  split
  · exact trim_table_rep r hx hz hh h0 _ _ _
  · split
    · exact r.mul (r.mul (by simpa only [map_neg,map_one] using r.rat (-1)) (r.mul (hx _) (hx _))) (trim_table_rep r hx hz hh h0 _ _ _)
    · simpa only [map_zero] using r.rat 0

theorem evaluate_rep (p : RowProgram) {E A : Type u} [CommRing A] [Algebra ℚ A]
    {o : TableOps E} (r : o.Represents A) {v : Fin 24 → E} {x : Fin 24 → A}
    (hx : ∀ i, r.rel (v i) (x i)) {Z H : E} {z h : A} (hz : r.rel Z z) (hh : r.rel H h) :
    r.rel (p.evaluate o v Z H) (p.ringEval x z h) := by
  induction p generalizing E A with
  | zero V S => simpa only [evaluate,ringEval,map_zero] using r.rat 0
  | table T V S => exact table_rep r hx hz hh _ _ _
  | add p q ip iq => exact r.add (ip r hx hz hh) (iq r hx hz hh)
  | mul p q ip iq => exact r.mul (ip r hx hz hh) (iq r hx hz hh)
  | diff m p ih =>
    have hr0 : r.rel (o.rat 0) 0 := by simpa only [map_zero] using r.rat 0
    let f := (TrivSqZeroExt.inlAlgHom A A A).toRingHom
    let y i := tangentPair (x i) (ringSlope x z h i)
    let w i := (v i,slope o v Z H i)
    have h1 (i) : r.jetRep.rel (w i) (y i) := ⟨hx i,slope_rep r hx hz hh i⟩
    have h2 : r.jetRep.rel (Z,o.rat 0) (f z) := ⟨hz,hr0⟩
    have h3 : r.jetRep.rel (H,o.rat 0) (f h) := ⟨hh,hr0⟩
    exact r.add (ih r.jetRep h1 h2 h3).2 (r.mul (r.mul (by simpa only [map_intCast] using r.rat (m:ℚ))
      (r.add (hx 3) (r.mul (by simpa only [map_neg,map_ofNat] using r.rat (-2)) (r.mul hh (hx 1))))) (ih r hx hz hh))

theorem trimEvaluate_rep (p : RowProgram) {E A : Type u} [CommRing A] [Algebra ℚ A]
    {o : TableOps E} (r : o.Represents A) {v : Fin 24 → E} {x : Fin 24 → A}
    (hx : ∀ i, r.rel (v i) (x i)) {Z H : E} {z h : A} (hz : r.rel Z z) (hh : r.rel H h) (h0 : h^2=0) :
    r.rel (p.trimEvaluate o v Z H) (p.ringEval x z h) := by
  induction p generalizing E A with
  | zero V S => simpa only [trimEvaluate,ringEval,map_zero] using r.rat 0
  | table T V S => exact trim_table_rep r hx hz hh h0 _ _ _
  | add p q ip iq => exact r.add (ip r hx hz hh h0) (iq r hx hz hh h0)
  | mul p q ip iq => exact r.mul (ip r hx hz hh h0) (iq r hx hz hh h0)
  | diff m p ih =>
    have hr0 : r.rel (o.rat 0) 0 := by simpa only [map_zero] using r.rat 0
    let f := (TrivSqZeroExt.inlAlgHom A A A).toRingHom
    let y i := tangentPair (x i) (ringSlope x z h i)
    let w i := (v i,trimSlope o v Z H i)
    have h1 (i) : r.jetRep.rel (w i) (y i) := ⟨hx i,trim_slope_rep r hx hz hh h0 i⟩
    have h2 : r.jetRep.rel (Z,o.rat 0) (f z) := ⟨hz,hr0⟩
    have h3 : r.jetRep.rel (H,o.rat 0) (f h) := ⟨hh,hr0⟩
    have hc : f h ^ 2 = 0 := by rw [← map_pow,h0,map_zero]
    exact r.add (ih r.jetRep h1 h2 h3 hc).2 (r.mul (r.mul (by simpa only [map_intCast] using r.rat (m:ℚ))
      (r.add (hx 3) (r.mul (by simpa only [map_neg,map_ofNat] using r.rat (-2)) (r.mul hh (hx 1))))) (ih r hx hz hh h0))

def ringRepresentation {A B : Type*} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) : (ringOps A).Represents B where
  rel a b := f a = b
  rat q := DFunLike.congr_fun (Subsingleton.elim (f.comp (algebraMap ℚ A)) (algebraMap ℚ B)) q
  add ha hb := (map_add f _ _).trans (congrArg₂ (·+·) ha hb)
  mul ha hb := (map_mul f _ _).trans (congrArg₂ (·*·) ha hb)

theorem map_ringEval {A B : Type u} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) (p : RowProgram) (x : Fin 24 → A) (z h : A) :
    f (p.ringEval x z h) = p.ringEval (f ∘ x) (f z) (f h) := by
  have e : p.evaluate (ringOps A) x z h = p.ringEval x z h := evaluate_rep p (ringRepresentation (.id A)) (fun _ => rfl) rfl rfl
  rw [← e]
  exact evaluate_rep p (ringRepresentation f) (fun _ => rfl) rfl rfl

end QS.TStar.Grading.RowProgram
