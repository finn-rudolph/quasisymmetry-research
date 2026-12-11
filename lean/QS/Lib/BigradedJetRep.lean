module

public import QS.Lib.BigradedRowProgram

@[expose] public section
namespace QS.TStar.Grading

/-- The two component relations of a represented tangent pair, exposed for
programs polymorphic in the underlying arithmetic. -/
def TableOps.Represents.jetRep {E A : Type*} [CommRing A] [Algebra ℚ A]
    {o : TableOps E} (r : o.Represents A) : o.jet.Represents (DualNumber A) where
  rel e a := r.rel e.1 a.fst ∧ r.rel e.2 a.snd
  rat q := ⟨r.rat q,by change r.rel (o.rat 0) 0; simpa only [map_zero] using r.rat 0⟩
  add h k := ⟨r.add h.1 k.1,r.add h.2 k.2⟩
  mul h k := ⟨r.mul h.1 k.1,by
    convert r.add (r.mul h.1 k.2) (r.mul h.2 k.1) using 1 <;> first | rfl | apply congrArg _; exact mul_comm ..⟩

end QS.TStar.Grading
