module

public import QS.Lib.BigradedProgramSemantics
public import QS.Defs.CollisionHorner

/-! Horner polynomials over the 24 frozen letters and the two homogenizers.
Generated subexpressions may be shared between branches. -/

@[expose] public section
namespace QS.TStar.Grading.CollisionHorner

def Expression.run {E : Type*} (o : TableOps E) (x : Fin 26 → E) : Expression → E
  | .const c => o.rat (c : ℚ)
  | .times j p => o.mul (x j) (p.run o x)
  | .hor j p q => o.add (o.mul (x j) (p.run o x)) (q.run o x)

def Form.run {E : Type*} (o : TableOps E) (x : Fin 26 → E) (f : Form) : E :=
  o.mul (o.rat (1 / (f.den : ℚ))) (f.num.run o x)

noncomputable def Form.value {A : Type*} [CommRing A] [Algebra ℚ A] (x : Fin 26 → A) (f : Form) : A :=
  f.run (ringOps A) x

theorem Expression.run_rep {E A : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    {e : Fin 26 → E} {x : Fin 26 → A} (hx : ∀ j,r.rel (e j) (x j)) (p : Expression) :
    r.rel (p.run o e) (p.run (ringOps A) x) := by
  induction p with
  | const c => exact r.rat _
  | times j p ih => exact r.mul (hx j) ih
  | hor j p q ip iq => exact r.add (r.mul (hx j) ip) iq

theorem Form.run_rep {E A : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    {e : Fin 26 → E} {x : Fin 26 → A} (hx : ∀ j,r.rel (e j) (x j)) (f : Form) :
    r.rel (f.run o e) (f.value x) := r.mul (r.rat _) (f.num.run_rep r hx)

def letters {E : Type*} (x : Fin 24 → E) (z h : E) (j : Fin 26) : E :=
  if h' : j.val < 24 then x ⟨j.val,h'⟩ else if j.val=24 then z else h

end QS.TStar.Grading.CollisionHorner
