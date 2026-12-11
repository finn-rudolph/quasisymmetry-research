module

public import QS.Proofs.NineRowsGenericFibreSplitH
import Mathlib.Tactic.FinCases

/-! Truncated quadratic division of the finite straight-line rows. The
inner algebra records the first divided difference in h exactly. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

abbrev SymPair := Option Poly × Option Poly

def splitPoly (p : Poly) : SymPair := (some (withoutH p),some (afterH p))

def coordTriples {E : Type} (o : TableOps E) (X V F : E) (m : ℕ) :=
  o.mul (tablePower o X (digit m 0)) (o.mul (tablePower o V (digit m 1)) (tablePower o F (digit m 2)))

def quadraticProgram (c : CollisionCase) (i : Fin 9) (n : ℕ) : SymPair × SymPair :=
  let o := lightOps (faceWeight c.wz c.wh) n
  let inner := o.quadratic (o.rat 0) (some (varPoly 1))
  let q := inner.quadratic (splitPoly (c.pivot 4)) (splitPoly (c.pivot 5))
  let v := (splitPoly (c.pivot 0),splitPoly (c.pivot 1))
  let e := (splitPoly (c.pivot 2),splitPoly (c.pivot 3))
  let x := (inner.rat 0,inner.rat 1)
  q.sum ((coefficientTable c i).map fun t =>
    let s := splitPoly t.2
    let m := coordTriples q x v e t.1
    (inner.mul s m.1,inner.mul s m.2))

def rowResidual (c : CollisionCase) (i : Fin 9) : Poly × Poly :=
  if i=1 then c.residual 0 else if i=2 then c.residual 1 else if i=4 then c.residual 2
  else if i=7 then c.residual 3 else (Poly.zero,Poly.zero)

def quadraticCheck (c : CollisionCase) (i : Fin 9) : Bool :=
  let v := quadraticProgram c i c.pOrder
  matchesPoly v.1.2 (rowResidual c i).1 && matchesPoly v.2.2 (rowResidual c i).2

def splitQuadEval {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase) (i : Fin 9) :
    QuadraticAlgebra (HSplit A (x 1)) ((c.pivot 4).qeval (splitInput x)) ((c.pivot 5).qeval (splitInput x)) :=
  let S := HSplit A (x 1)
  let Q := QuadraticAlgebra S ((c.pivot 4).qeval (splitInput x)) ((c.pivot 5).qeval (splitInput x))
  let X : Q := ⟨0,1⟩
  let V : Q := ⟨(c.pivot 0).qeval (splitInput x),(c.pivot 1).qeval (splitInput x)⟩
  let F : Q := ⟨(c.pivot 2).qeval (splitInput x),(c.pivot 3).qeval (splitInput x)⟩
  ((coefficientTable c i).map fun t => algebraMap S Q (t.2.qeval (splitInput x)) *
    (X^digit t.1 0*(V^digit t.1 1*F^digit t.1 2))).sum

private theorem quadScalar_mul {D : Type} [CommRing D] (s t a : D) (b : QuadraticAlgebra D s t) :
    (algebraMap D _ a*b).re=a*b.re ∧ (algebraMap D _ a*b).im=a*b.im := by
  simp [QuadraticAlgebra.re_mul,QuadraticAlgebra.im_mul]

theorem quadProgram_read {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase) (i : Fin 9) (n : ℕ)
    (hz : ∀ a b,n<faceWeight c.wz c.wh a+faceWeight c.wz c.wh b → mono x a*mono x b=0)
    (hden : ∀ t ∈ coefficientTable c i, 0<t.2.den) :
    let out := quadraticProgram c i n
    let q := splitQuadEval x c i
    polyRep x out.1.2 q.re.im ∧ polyRep x out.2.2 q.im.im := by
  let R := HSplit A (x 1)
  let o := lightOps (faceWeight c.wz c.wh) n
  let r := lightRep x _ _ hz
  have h0 : r.rel (o.rat 0) 0 := by simpa only [map_zero] using r.rat 0
  let inner := r.quadRep 0 (x 1) h0 (ordinaryRep_var x 1)
  have splitp (p : Poly) (hd : 0<p.den) : inner.rel (splitPoly p) (p.qeval (splitInput x)) := by
    rw [splitPoly_read]
    constructor <;> intro s hs <;> cases Option.some.inj hs <;> exact ⟨hd,rfl⟩
  have hd (j : Fin 6) : 0<(c.pivot j).den := by cases c <;> fin_cases j <;> decide +kernel
  let q := inner.quadRep _ _ (splitp _ (hd 4)) (splitp _ (hd 5))
  let Q := QuadraticAlgebra R ((c.pivot 4).qeval (splitInput x)) ((c.pivot 5).qeval (splitInput x))
  let X : Q := ⟨0,1⟩
  let V : Q := ⟨(c.pivot 0).qeval (splitInput x),(c.pivot 1).qeval (splitInput x)⟩
  let F : Q := ⟨(c.pivot 2).qeval (splitInput x),(c.pivot 3).qeval (splitInput x)⟩
  let innerOps := o.quadratic (o.rat 0) (some (varPoly 1))
  have hx : q.rel (innerOps.rat 0,innerOps.rat 1) X := ⟨by simpa only [map_zero] using inner.rat 0,by simpa only [map_one] using inner.rat 1⟩
  have hv : q.rel (splitPoly (c.pivot 0),splitPoly (c.pivot 1)) V := ⟨splitp _ (hd 0),splitp _ (hd 1)⟩
  have he : q.rel (splitPoly (c.pivot 2),splitPoly (c.pivot 3)) F := ⟨splitp _ (hd 2),splitp _ (hd 3)⟩
  have hmul (v : R) (w : Q) : (algebraMap R Q v*w).re=v*w.re ∧ (algebraMap R Q v*w).im=v*w.im := by
    exact quadScalar_mul _ _ v w
  have H : q.rel (quadraticProgram c i n) (splitQuadEval x c i) := by
    apply q.sum
    intro t ht
    have hm := q.mul (tablePower_rep q hx (digit t.1 0)) (q.mul (tablePower_rep q hv (digit t.1 1)) (tablePower_rep q he (digit t.1 2)))
    have hs := splitp t.2 (hden t ht)
    constructor
    · change inner.rel _ ((algebraMap R Q _ * _).re)
      rw [(hmul _ _).1]
      exact inner.mul hs hm.1
    · change inner.rel _ ((algebraMap R Q _ * _).im)
      rw [(hmul _ _).2]
      exact inner.mul hs hm.2
  exact ⟨H.1.2,H.2.2⟩

end
end QS.NineRowsGenericFibreProof
