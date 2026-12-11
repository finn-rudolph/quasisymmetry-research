module

public import QS.Proofs.GermPoleLeading
public import QS.Proofs.GermPoleSourceValues
public import QS.Proofs.GermPoleRowStages

@[expose] public section
namespace QS.GermPole
open ChartCalc TStar
open GermCell (State Chart ofChart sub)
noncomputable section
variable {K : Type*} [Field K] [Algebra ℂ K] [CharZero K] [CharZero (LaurentSeries K)]

def Comparisons : Prop :=
  ∀ ch eq, used ch eq = true →
    if eq = .A ∨ eq = .B then earlyCheck ch eq = true ∧ lateCheck ch eq = true
    else rowCheck ch eq = true

private theorem eq_of_check {F : Type*} [Field F] [CharZero F] (x : ℕ → F) {a b : Expr}
    (h : (sub a b).zeroCheck 0 = true) : a.value x = b.value x := by
  have he := Expr.value_zero_of_check x (by simp [Cert.mono_zero]) _ h
  simpa only [sub,Expr.value, add_neg_eq_zero] using he

theorem rows_vanish (k : Constants ℂ) (ψ : ChartRing →ₐ[ℂ] LaurentSeries K) {V : LaurentSeries K}
    (hg : IsGerm k ψ V) (hc : Comparisons) : RowsVanish (ofChart k ψ) := by
  intro ch eq hu
  let s := ofChart k ψ
  let x := s.jets ch
  have hp : (fun i => (piece ch i).value x) = sourceArg k ψ := funext (piece_value k ψ hg ch)
  have ht (a : Source) : (a.expr.substitute (piece ch)).value x = 0 := by
    rw [Expr.substitute_value _ _ _ (source_poly _), hp]
    exact source_zero k ψ hg a
  have hh := hc ch eq hu
  change rowValue x (row ch eq) = 0
  rw [← show (rowExpr .var (row ch eq)).value x = rowValue x (row ch eq) from rowExpr_value x .var _]
  split at hh <;> rename_i h
  · let y := fun i => (finishPiece ch i).value x
    have hxy : (fun i => (mixedPiece ch i).value y) = sourceArg k ψ :=
      (funext (compose_piece x ch)).trans hp
    have hz (a : Source) : (a.expr.substitute (mixedPiece ch)).value y = 0 := by
      rw [Expr.substitute_value _ _ _ (source_poly _), hxy]
      exact source_zero k ψ hg a
    rw [← eq_of_check x hh.2, Expr.substitute_value _ _ _ (middle_polynomial _ _)]
    change (middle ch eq).value y = 0
    rw [← eq_of_check y hh.1]
    have h1 := hz .R1
    have h2 := hz .R2
    change (Data.sourceR1.substitute _).value _ = 0 at h1
    change (Data.sourceR2.substitute _).value _ = 0 at h2
    unfold combine
    split <;> simp [sub, Expr.value, h1,h2]
  · rw [← eq_of_check x hh]
    cases eq with
    | S => exact slope_zero s (GermCell.ofChart_solves k ψ hg.2.1 hg.2.2.2) ch
    | F => exact ht .F
    | W => exact ht .W
    | A | B => simp at h

end
end QS.GermPole
