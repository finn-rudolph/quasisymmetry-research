module

public import QS.Lib.ThreefoldFibreTilted
public import QS.Lib.IntegerPolynomialIdentity
import Mathlib.Tactic.Ring

/-! The face of row zero in the antidiagonal weights. Four times its
leading form has integral coefficients. Differentiation along
c∂c-d∂d will remove all terms but the one proportional to c+d. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading Cert Cert.Place
noncomputable section
abbrev FaceExpr := QS.IntegerPolynomialIdentity.Expr 24

@[expose] def faceRun {A : Type*} (o : TableOps A) (x : ℕ → A) : FaceExpr → A
  | .lit c => o.rat (c : ℚ)
  | .var j => x j
  | .add u v => o.add (faceRun o x u) (faceRun o x v)
  | .mul u v => o.mul (faceRun o x u) (faceRun o x v)

theorem face_rep {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (p : FaceExpr) :
    polyRep x (faceRun (laurentOps []) (fun j => some (varPoly j)) p) (p.eval (fun i => x i)) := by
  let r := laurentRep x [] (by simp) (by simp)
  induction p with
  | lit k =>
    have H := r.rat (k : ℚ)
    rw [map_intCast] at H
    exact H
  | var i =>
    intro s hs
    cases Option.some.inj hs
    exact ⟨Nat.zero_lt_one,qeval_varPoly x i⟩
  | add p q hp hq => exact r.add hp hq
  | mul p q hp hq => exact r.mul hp hq

@[expose] def fourFace : FaceExpr :=
  let t : FaceExpr := .var 0
  let c : FaceExpr := .var 1
  let d : FaceExpr := .var 2
  let a : FaceExpr := .var 3
  let s : FaceExpr := .var 4
  let m : FaceExpr := .var 5
  let e : FaceExpr := .var 6
  let dl : FaceExpr := .var 10
  let o : FaceExpr := .var 15
  let m₂ := m.mul m
  let m₃ := m₂.mul m
  let a₂ := a.mul a
  let tcd := ((t.mul t).mul c).mul d
  let term (n : ℤ) (x : FaceExpr) := (QS.IntegerPolynomialIdentity.Expr.lit n).mul x
  let v := term (-2) (m₃.mul (((t.mul dl).add c).add (term (-1) d)))
  let v := v.add (term (-4) ((s.mul s).mul m₂))
  let v := v.add (term (-4) ((s.mul m₂).mul a))
  let v := v.add (term 7 (m₂.mul a₂))
  let v := v.add (term 16 ((s.mul m).mul e))
  let v := v.add (term (-8) ((m.mul a).mul e))
  let v := v.add (term (-16) (e.mul e))
  (term 4 (tcd.mul v)).add ((((o.add (.lit (-4))).mul m₂).mul a₂).mul t)

@[expose] def faceTest : Bool :=
  let top := TiltedRow.zeroRow.symbolic.map (fun p => {p with num := packedTop tiltedWeights 6 p.num})
  let o := laurentOps []
  samePoly (o.mul (o.rat 4) top) (faceRun o (fun j => some (varPoly j)) fourFace)

-- This checks the substitution in all 768 terms of the frozen base row.
set_option maxHeartbeats 2200000 in
theorem tilted_row_bound : TiltedRow.zeroRow.boundTest = true := by decide +kernel

-- The 142 terms of Dη include cancellations after changing from u,v to s,m.
set_option maxHeartbeats 1000000 in
theorem tilted_fields_bound (i : TiltedRow) : i.boundTest = true := by
  cases i
  · exact tilted_row_bound
  all_goals decide +kernel

-- This compares the actual highest-weight part after the full row substitution.
set_option maxHeartbeats 2400000 in
theorem tilted_face_checked : faceTest = true := by decide +kernel

end
end QS.ThreefoldFibreProof
