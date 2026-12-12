module

public import QS.Proofs.NineRowsGenericFibreEdgeChecks
public import QS.Lib.NineRowsGenericFibreWeightedMul
import Mathlib.Tactic.FinCases

/-! Weighted truncations of the scalar norm of the first divided row
and the linear combination of the minors specified in M165 C8. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

def tableDiff {E : Type} (o : TableOps E) (a b : E) := o.add a (o.mul (o.rat (-1)) b)

def scalarTable {E : Type} (o : TableOps E) (c : CollisionCase) (n : Bool)
    (s t : E) (a b : Fin 4 → E) : E :=
  let minor (j : Fin 4) := tableDiff o (o.mul (a 0) (b j)) (o.mul (b 0) (a j))
  if n then tableDiff o (o.add (o.mul (a 0) (a 0)) (o.mul t (o.mul (a 0) (b 0)))) (o.mul s (o.mul (b 0) (b 0)))
  else if c=.k135 then minor 1 else o.add (o.mul (o.rat 20) (minor 1))
    (o.add (o.mul (o.rat (-9)) (minor 2)) (o.mul (o.rat 9) (minor 3)))

def scalarValue {A : Type} [CommRing A] (c : CollisionCase) (n : Bool) (s t : A) (a b : Fin 4 → A) :=
  let minor (j : Fin 4) := a 0*b j-b 0*a j
  if n then a 0*a 0+t*(a 0*b 0)-s*(b 0*b 0)
  else if c=.k135 then minor 1 else 20*minor 1+(-9*minor 2+9*minor 3)

theorem scalarTable_read {A E : Type} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    (c : CollisionCase) (n : Bool) {S T : E} {s t : A} {P Q : Fin 4 → E} {a b : Fin 4 → A}
    (hS : r.rel S s) (hT : r.rel T t) (ha : ∀ i, r.rel (P i) (a i)) (hb : ∀ i, r.rel (Q i) (b i)) :
    r.rel (scalarTable o c n S T P Q) (scalarValue c n s t a b) := by
  have diff {p q v w} (h₁ : r.rel p v) (h₂ : r.rel q w) : r.rel (tableDiff o p q) (v-w) := by
    simpa only [tableDiff,map_neg,map_one,neg_one_mul,sub_eq_add_neg] using r.add h₁ (r.mul (r.rat (-1)) h₂)
  have hm (j : Fin 4) := diff (r.mul (ha 0) (hb j)) (r.mul (hb 0) (ha j))
  cases n with
  | true => exact diff (r.add (r.mul (ha 0) (ha 0)) (r.mul hT (r.mul (ha 0) (hb 0)))) (r.mul hS (r.mul (hb 0) (hb 0)))
  | false =>
    unfold scalarTable scalarValue
    simp only [Bool.false_eq_true,ite_false]
    split
    · exact hm 1
    · simpa only [map_ofNat,map_neg] using r.add (r.mul (r.rat 20) (hm 1)) (r.add (r.mul (r.rat (-9)) (hm 2)) (r.mul (r.rat 9) (hm 3)))

def scalarOrder (c : CollisionCase) (n : Bool) := if n then c.pOrder else c.dOrder

def scalarProgram (c : CollisionCase) (n : Bool) : Option Poly :=
  let o := lightOps (faceWeight c.wz c.wh) (scalarOrder c n)
  scalarTable o c n (some (c.pivot 4)) (some (c.pivot 5))
    (fun j => some (c.residual j).1) (fun j => some (c.residual j).2)

def residualScalar {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase) (n : Bool) :=
  scalarValue c n ((c.pivot 4).qeval x) ((c.pivot 5).qeval x)
    (fun j => (c.residual j).1.qeval x) (fun j => (c.residual j).2.qeval x)

theorem scalarProgram_read {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase) (n : Bool)
    (hz : ∀ a b, scalarOrder c n < faceWeight c.wz c.wh a + faceWeight c.wz c.wh b → mono x a*mono x b=0) :
    polyRep x (scalarProgram c n) (residualScalar x c n) := by
  let t := lightRep x _ _ hz
  have hP (p : Poly) (h : 0<p.den) : t.rel (some p) (p.qeval x) := by
    intro s hs; cases Option.some.inj hs; exact ⟨h,rfl⟩
  have hs : 0<(c.pivot 4).den ∧ 0<(c.pivot 5).den := by cases c <;> decide +kernel
  have hr (j : Fin 4) : 0<(c.residual j).1.den ∧ 0<(c.residual j).2.den := by cases c <;> fin_cases j <;> decide +kernel
  exact scalarTable_read t c n (hP _ hs.1) (hP _ hs.2) (fun j => hP _ (hr j).1) (fun j => hP _ (hr j).2)

theorem scalar_zero_of_root {A : Type} [CommRing A] (c : CollisionCase) (n : Bool) (s t u : A) (a b : Fin 4 → A)
    (h : u*u=s+t*u) (hv : ∀ j, a j+b j*u=0) : scalarValue c n s t a b=0 := by
  have he (j : Fin 4) : a j = -(b j*u) := eq_neg_of_add_eq_zero_left (hv j)
  cases n with
  | true =>
    change a 0*a 0+t*(a 0*b 0)-s*(b 0*b 0)=0
    rw [he]
    linear_combination b 0 ^ 2 * h
  | false =>
    simp only [scalarValue,Bool.false_eq_true,ite_false,he]
    split <;> ring

end
end QS.NineRowsGenericFibreProof
