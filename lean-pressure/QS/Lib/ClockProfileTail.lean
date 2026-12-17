module

public import QS.Lib.ClockProfileStages

/-! Split the packed mixed row before the terms involving parameter
slots. Carry the original right fold through the cut so that even the
order of addition of the sparse lists is unchanged. -/

@[expose] public section
namespace QS.ClockProfile
open ClockCurve.Curve.Mixed RowLift
variable {s : Kind}

namespace J

def resume (v : ℕ → J s) (t : J s) : List Jet.Term → J s
  | [] => t
  | (a,l)::r => add (conv (scalar (P.num a)) (product v l)) (resume v t r)

theorem packed_append (v : ℕ → J s) (l r : List Jet.Term) :
    packed v (l ++ r) = resume v (packed v r) l := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    rcases a with ⟨b,t⟩
    rw [List.cons_append,packed,resume,ih]

theorem cut (v : ℕ → J s) (p : List (ℤ × ℕ)) (n : ℕ) :
    packed v (Jet.codes 2 p) =
      resume v (packed v (Jet.codes 2 (p.drop n))) (Jet.codes 2 (p.take n)) := by
  conv_lhs => rw [← List.take_append_drop n p,Jet.codes,List.flatMap_append,packed_append]
  rfl

end J

namespace Steps
variable (w : Steps s) (a : J s)

/-- Input codes are sorted. The first 211 have no slot at index 25 or higher. -/
def suffix := J.packed ((w.state 6).slot w.current) (Jet.codes 2 (jet_M_0.drop 211))

def TailCheck : Prop := ∀ i : Fin 7, w.suffix i = a i

def saved : J s := fun i => if i < 7 then a i else w.suffix i

theorem suffix_eq (h : w.TailCheck a) : w.suffix = w.saved a := by
  funext i
  unfold saved
  split
  · exact h ⟨i,by assumption⟩
  · rfl

def splitMixed (i : ℕ) : P s :=
  P.mul (J.mul (J.pow (w.state 6).U 2)
    (J.resume ((w.state 6).slot w.current) (w.saved a) (Jet.codes 2 (jet_M_0.take 211))) i)
    (P.con (⟨1/12,0⟩ : s.K))

theorem Valid.splitMixed {w : Steps s} (h : w.Valid) {a : J s} (ha : w.TailCheck a) :
    s.M = w.splitMixed a := by
  funext i
  rw [h.mixed,Steps.mixed,J.cut _ jet_M_0 211,Steps.splitMixed,← w.suffix_eq a ha]
  rfl

end Steps
end QS.ClockProfile
