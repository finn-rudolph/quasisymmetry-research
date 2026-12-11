module

public import QS.Proofs.GermCellFaces

/-! A leaf verifies the affine comparisons against every group in each selected row,
then verifies a polynomial combination of the faces after the cell equalities. -/

@[expose] public section
namespace QS.GermCell
open ChartCalc
noncomputable section

def FaceTerm.check (ch : Chart) (basis : List Inequality) (w : FaceTerm) : Bool :=
  decide (w.eq ≠ .S ∨ ch = .Z) && w.face.check basis (row ch w.eq)

def Leaf.summand (ch : Chart) (d : Leaf) (w : FaceTerm) : Expr :=
  w.cofactor.mul (rowExpr (leadLetter d.bSub d.qSub) (w.face.select (row ch w.eq)))

def Leaf.identity (ch : Chart) (d : Leaf) : Expr :=
  sub (Expr.sum (d.terms.map (d.summand ch))) (d.guard.mul d.target)

def Leaf.check (ch : Chart) (d : Leaf) : Bool :=
  d.terms.all (FaceTerm.check ch d.basis) && (d.identity ch).zeroCheck 0

variable {K : Type*} [Field K] [CharZero K]

theorem Leaf.sound {ch : Chart} {m : Point K} (sys : FaceSystem ch m) {d : Leaf}
    (h : d.check ch = true) (hb : d.bSub.value m.env = (m.b : K)) (hq : d.qSub.value m.env = (m.q : K))
    (hc : InCell m.b m.q d.basis) : d.guard.value m.env * d.target.value m.env = 0 := by
  obtain ⟨hw,hi⟩ := Bool.and_eq_true_iff.mp h
  have hl (i : ℕ) : (leadLetter d.bSub d.qSub i).value m.env = m.lead i := by
    unfold Point.lead leadLetter
    split <;> try rfl
    split <;> simp [Expr.value, Point.env, hb, hq]
  have hz (w : FaceTerm) (hm : w ∈ d.terms) : (d.summand ch w).value m.env = 0 := by
    obtain ⟨hu,he⟩ := Bool.and_eq_true_iff.mp (List.all_eq_true.mp hw w hm)
    have hh : w.eq ≠ .S ∨ ch = .Z := of_decide_eq_true hu
    have hf := sys w.eq hh w.face (Face.dominates hc he)
    simp only [summand, Expr.value, rowExpr_value, hl, hf, mul_zero]
  have he := Expr.value_zero_of_check m.env (by simp [Cert.mono_zero]) _ hi
  have hs : ((d.terms.map (d.summand ch)).map (Expr.value m.env)).sum = 0 := by
    apply List.sum_eq_zero
    simp only [List.mem_map, forall_exists_index, and_imp]
    rintro y _ w hw rfl rfl
    exact hz w hw
  simpa only [identity, sub, Expr.value, Expr.sum_value, hs, zero_add, neg_eq_zero] using he

end
end QS.GermCell
