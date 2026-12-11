module

public import QS.Lib.BigradedRowProgram

/-! Keep only powers zero and one of h before evaluating the source words.
The same cutoff applies when taking charged derivatives since h is held fixed. -/

@[expose] public section
namespace QS.TStar.Grading.RowProgram

def trimTable (T : TermTable) (V : ℤ) : TermTable :=
  { T with chunks := T.chunks.map (fun l => l.filter fun t =>
      V-((factors t.2).map (rowLetterWeight 0)).sum ≤ 1) }

def trimValue {E : Type*} (o : TableOps E) (x : Fin 24 → E) (z h : E) (V S : ℤ) (T : TermTable) : E :=
  tableValue o x z h V S (trimTable T V)

def trimSlope {E : Type*} (o : TableOps E) (x : Fin 24 → E) (z h : E) (i : Fin 24) : E :=
  if hi : i.val < 7 then trimValue o x z h (rowLetterWeight 0 i+1) (rowLetterWeight 1 i+1)
    (fieldTable (fieldCoord ⟨i.val,hi⟩))
  else if hi' : i.val < 10 then
    o.mul (o.mul (o.rat (-1)) (o.mul (x i) (x i)))
      (trimValue o x z h 1 2 (fieldTable (position ⟨i.val-7,by omega⟩)))
  else o.rat 0

universe u

def trimEvaluate {E : Type u} (o : TableOps E) (x : Fin 24 → E) (z h : E) : RowProgram → E
  | .zero _ _ => o.rat 0
  | .table T V S => trimValue o x z h V S T
  | .add p q => o.add (p.trimEvaluate o x z h) (q.trimEvaluate o x z h)
  | .mul p q => o.mul (p.trimEvaluate o x z h) (q.trimEvaluate o x z h)
  | .diff m p =>
    let y j := (x j,trimSlope o x z h j)
    o.add (p.trimEvaluate o.jet y (z,o.rat 0) (h,o.rat 0)).2
      (o.mul (o.mul (o.rat m) (o.add (x 3) (o.mul (o.rat (-2)) (o.mul h (x 1))))) (p.trimEvaluate o x z h))

end QS.TStar.Grading.RowProgram
