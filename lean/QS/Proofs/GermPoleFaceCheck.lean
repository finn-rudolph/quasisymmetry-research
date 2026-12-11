module

public import QS.Proofs.GermPoleRows

/-! Check a proposed face against every group of its source row, on the whole
rational cone. Then compare the boundary polynomial after the affine substitutions. -/

@[expose] public section
namespace QS.GermPole
open ChartCalc
noncomputable section

structure FaceRecord where
  eq : Equation
  face : Face
  answer : Expr

def FaceRecord.check (ch : GermCell.Chart) (basis : List Inequality) (ms bs qs : Expr)
    (r : FaceRecord) : Bool :=
  used ch r.eq && r.face.check basis (row ch r.eq) &&
    (GermCell.sub (rowExpr (leadLetter ms bs qs) (r.face.select (row ch r.eq))) r.answer).zeroCheck 0

theorem FaceRecord.sound {K : Type*} [Field K] [CharZero K] {p : Point K} {ch : GermCell.Chart}
    (sys : FaceSystem ch p) {basis : List Inequality} (hc : InCell p.m p.b p.q basis)
    {ms bs qs : Expr} (hm : ms.value p.env = (p.m : K)) (hb : bs.value p.env = (p.b : K))
    (hq : qs.value p.env = (p.q : K)) (r : FaceRecord) (h : r.check ch basis ms bs qs = true) :
    r.answer.value p.env = 0 := by
  obtain ⟨h₁,h₂⟩ := Bool.and_eq_true_iff.mp h
  obtain ⟨hu,hd⟩ := Bool.and_eq_true_iff.mp h₁
  have hv := sys r.eq hu r.face (r.face.dominates hc hd)
  have hl (i : ℕ) : (leadLetter ms bs qs i).value p.env = p.lead i := by
    unfold Point.lead leadLetter
    split <;> try rfl
    split <;> simp [Expr.value, Point.env, hm, hb, hq]
  have he := Expr.value_zero_of_check p.env (by simp [Cert.mono_zero]) _ h₂
  simpa only [GermCell.sub, Expr.value, rowExpr_value, hl, hv, zero_add, neg_eq_zero] using he

end
end QS.GermPole
