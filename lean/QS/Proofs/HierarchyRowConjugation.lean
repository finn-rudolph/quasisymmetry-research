module

public import QS.Statements.Hierarchy
public import QS.Lib.ChartExpressions
public import QS.Lib.CertChart
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Conjugation swaps the barred and unbarred slots of a genuine Bishop jet. These
coefficientwise checks eliminate the conjugate halves of M145's residual expansions. -/

@[expose] public section

namespace QS.Hierarchy

open Cert ChartCalc
open scoped ComplexConjugate

noncomputable section

private def partnerList : Fin 34 → Fin 34 :=
  ![0,2,1,4,3,6,5,7,8,9,10,11,12,13,14,15,16,17,18,19,21,20,23,22,25,24,27,26,29,28,31,30,33,32]

private def partner : ℕ → ℕ := fun j => if h : j < 34 then (partnerList ⟨j,h⟩).val else j

private def exchange : Equiv.Perm (Fin 34) where
  toFun := partnerList
  invFun := partnerList
  left_inv := of_decide_eq_true (by decide +kernel)
  right_inv := of_decide_eq_true (by decide +kernel)

private def pack : ℕ → (ℕ → ℕ) → ℕ
  | 0, _ => 0
  | n+1, f => f 0 + 256 * pack n (fun i => f (i+1))

private theorem mono_pack (x : ℕ → ℂ) (n : ℕ) (f : ℕ → ℕ) (h : ∀ i, f i < 256) :
    mono x (pack n f) = ∏ i : Fin n, x i.val ^ f i.val := by
  induction n generalizing f x with
  | zero => simp [pack,mono_zero]
  | succ n ih =>
    rw [pack,Expr.mono_uncons,Fin.prod_univ_succ]
    simp only [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (h 0), Nat.add_mul_div_left _ _ (by decide : 0<256),
      Nat.div_eq_of_lt (h 0), zero_add, Fin.val_zero,Fin.val_succ]
    rw [ih _ _ (fun i => h (i+1))]

private def barCode (m : ℕ) : ℕ := pack 34 (fun j => digit m (partner j))

private def barTerms (p : CPoly) : List CPoly := p.map fun t =>
  [(t.1 * (-1 : ℤ)^digit t.2 0,barCode t.2)]

private def barCheck (p q : CPoly) : Bool :=
  p.all (fun t => t.2 < 256^34) && isNil (addP (sumAll (barTerms p)) (negP q))

private theorem bar_mon (x : ℕ → ℂ) (hx : ∀ j : Fin 34, conj (x j.val) =
    if j = 0 then -x (partnerList j).val else x (partnerList j).val) {m : ℕ} (hm : m < 256^34) :
    conj (mono x m) = (-1 : ℂ)^digit m 0 * mono x (barCode m) := by
  rw [mono_eq_prod_of_lt x hm, map_prod, ← Fin.prod_univ_eq_prod_range,
    barCode,mono_pack _ _ _ (fun i => digit_lt _ _)]
  have hp (j : Fin 34) : partner j.val = (partnerList j).val := dif_pos j.isLt
  simp only [hp]
  change (∏ i : Fin 34, conj (x i.val ^ digit m i.val)) = _
  have hswap : (∏ j : Fin 34, x (partnerList j).val ^ digit m j.val) =
      ∏ i : Fin 34, x i.val ^ digit m (partnerList i).val := by
    apply Fintype.prod_equiv exchange
    intro i
    change _ = x (partnerList i).val ^ digit m (partnerList (partnerList i)).val
    rw [show partnerList (partnerList i) = i from exchange.left_inv i]
  rw [← hswap]
  rw [Fin.prod_univ_succ (fun j : Fin 34 => conj (x j.val ^ digit m j.val)),
    Fin.prod_univ_succ (fun j : Fin 34 => x (partnerList j).val ^ digit m j.val)]
  simp only [map_pow,hx,Fin.val_zero,if_pos rfl,Fin.succ_ne_zero,if_false]
  rw [show conj (x 0) = -x (partnerList 0).val from by simpa using hx 0]
  rw [show -x (partnerList 0).val = (-1 : ℂ) * x (partnerList 0).val by ring, mul_pow]
  ring

private theorem bar_sound (x : ℕ → ℂ) (hx : ∀ j : Fin 34, conj (x j.val) =
    if j = 0 then -x (partnerList j).val else x (partnerList j).val) {p q : CPoly} (h : barCheck p q = true) :
    conj (eval x p) = eval x q := by
  rw [barCheck,Bool.and_eq_true] at h
  obtain ⟨hb,h⟩ := h
  have e := congrArg (eval x) (isNil_eq_true h)
  rw [eval_addP,eval_sumAll,eval_negP,eval_nil] at e
  suffices h' : sumEval x (barTerms p) = conj (eval x p) by rw [h'] at e; linear_combination e
  clear e h
  induction p with
  | nil => simp [barTerms]
  | cons t ts ih =>
    rw [List.all_cons,Bool.and_eq_true] at hb
    obtain ⟨ht,hb⟩ := hb
    rw [show barTerms (t :: ts) = [(t.1 * (-1)^digit t.2 0,barCode t.2)] :: barTerms ts from rfl,
      sumEval_cons,ih hb]
    simp only [eval_cons,eval_nil,add_zero,map_add,map_mul,bar_mon x hx (of_decide_eq_true ht),map_intCast,Int.cast_mul,Int.cast_pow,Int.cast_neg,Int.cast_one,mul_assoc]

private theorem genuine_bar (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (h w : ℝ × ℝ → ℝ) (s : ℝ) :
    let x := axisJets B σ e₁ e₂ (profileConstants h w) s
    ∀ j : Fin 34, conj (x j.val) = if j = 0 then -x (partnerList j).val else x (partnerList j).val := by
  dsimp only
  intro j
  fin_cases j <;> simp [partnerList,axisJets,jetVal,profileConstants]

private theorem conj_row (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (h w : ℝ × ℝ → ℝ) (s : ℝ)
    (p q : CPoly) (d : ℕ) (he : barCheck p q = true) :
    conj (rowAt p d B σ e₁ e₂ h w s) = rowAt q d B σ e₁ e₂ h w s := by
  simp only [rowAt,jetValue,map_div₀,map_natCast,bar_sound _ (genuine_bar B σ e₁ e₂ h w s) he]

theorem conj_h03 (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (h w : ℝ × ℝ → ℝ) (s : ℝ) :
    conj (rowAt JetRows.H03 JetRows.H03_den B σ e₁ e₂ h w s) = rowAt JetRows.H30 JetRows.H30_den B σ e₁ e₂ h w s :=
  conj_row B σ e₁ e₂ h w s JetRows.H03 JetRows.H30 JetRows.H03_den (by decide +kernel)

theorem conj_h12 (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (h w : ℝ × ℝ → ℝ) (s : ℝ) :
    conj (rowAt JetRows.H12 JetRows.H12_den B σ e₁ e₂ h w s) = rowAt JetRows.H21 JetRows.H21_den B σ e₁ e₂ h w s :=
  conj_row B σ e₁ e₂ h w s JetRows.H12 JetRows.H21 JetRows.H12_den (by decide +kernel)

theorem conj_w12 (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (h w : ℝ × ℝ → ℝ) (s : ℝ) :
    conj (rowAt JetRows.W12 JetRows.W12_den B σ e₁ e₂ h w s) = rowAt JetRows.W21 JetRows.W21_den B σ e₁ e₂ h w s :=
  conj_row B σ e₁ e₂ h w s JetRows.W12 JetRows.W21 JetRows.W12_den (by decide +kernel)

theorem conj_h04 (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (h w : ℝ × ℝ → ℝ) (s : ℝ) :
    conj (rowAt JetRows.H04 JetRows.H04_den B σ e₁ e₂ h w s) = rowAt JetRows.H40 JetRows.H40_den B σ e₁ e₂ h w s :=
  conj_row B σ e₁ e₂ h w s JetRows.H04 JetRows.H40 JetRows.H04_den (by decide +kernel)

theorem conj_h13 (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (h w : ℝ × ℝ → ℝ) (s : ℝ) :
    conj (rowAt JetRows.H13 JetRows.H13_den B σ e₁ e₂ h w s) = rowAt JetRows.H31 JetRows.H31_den B σ e₁ e₂ h w s :=
  conj_row B σ e₁ e₂ h w s JetRows.H13 JetRows.H31 JetRows.H13_den (by decide +kernel)

end
end QS.Hierarchy
