module
import QS.Data.ClockProfileTail
import QS.Lib.ClockProfileTail
open QS.ClockProfile
#print axioms J.packed_append
#print axioms J.cut
#print axioms Steps.suffix_eq
#print axioms Steps.Valid.splitMixed

namespace QS.ClockProfile.Kind

example (s : Kind) : Decidable (s.steps.TailCheck s.tailM) := by
  unfold Steps.TailCheck
  infer_instance

example (s : Kind) (h : s.steps.Valid) (ht : s.steps.TailCheck s.tailM) :
    Decidable s.Agrees := by
  simp only [Agrees,pivotTest,rcTest,rows,project,lower,energy,solution,rest,
    pivotR,pivotRc,H4,h.quad,h.splitMixed ht,h.full]
  infer_instance

end QS.ClockProfile.Kind
