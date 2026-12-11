module

public import QS.Proofs.ChartRowSpecialization
public import QS.Proofs.PlaceTwisted
public import QS.Data.FrenetFieldRows
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases

/-! The frame dictionary at a field-valued point of the Laurent chart.
The scale K can be 1, or the curvature frame K²t = 1 on a cover.
I is the odd-row factor; setting I = 1 evaluates the stripped rows. -/

@[expose] public section
namespace QS.TStar.Frenet

open Cert Cert.ChartRowCert ChartRows

variable {F : Type} [Field F] [Algebra ℂ F]

/-- Raw letters in an arbitrary frame, using the two iterated Frenet derivatives. -/
noncomputable def letters (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F) (K I : F) : ℕ → F
  | 0 => I
  | 1 => K
  | 2 => (φ (coord .t) * K)⁻¹
  | 3 => K⁻¹
  | 4 => φ (coord .t) * K
  | 5 => φ (coord .a) * K
  | 6 => (φ (coord .a) / φ (coord .t) + algebraMap ℂ F k.dl) / K
  | i+7 =>
    if i < 13 then φ (chartVal k (i+8)) else
      let n := i-13
      if n%2 = 0 then φ (coord .t) * K^2 * φ (twistC k (n/2))
      else φ (twistD k (n/2)) / (φ (coord .t)*K^2)

theorem ringJet_eq (k : Constants ℂ) (b : Bool) (n : ℕ) :
    ringJet k b n = (if b then jetS k n else jetR k n) := by
  induction n with
  | zero => cases b <;> rfl
  | succ n ih =>
    cases n with
    | zero => cases b <;> simp [ringJet,jetS,jetR]
    | succ n => cases b <;> simp only [ringJet,jetS,jetR,ih,Bool.false_eq_true,ite_false,ite_true]

theorem letters_eq (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F) (K I : F) :
    letters k φ K I = rawAt (φ ∘ chartVal k) K I (fun b n => φ (ringJet k b n)) := by
  funext j
  match j with
  | 0 | 1 | 2 | 3 | 4 | 5 => rfl
  | 6 => exact congrArg (fun a => (φ (coord .a) / φ (coord .t) + a) / K) (φ.commutes k.dl).symm
  | i+7 =>
    simp only [letters,rawAt,Function.comp_apply]
    split
    · rfl
    · have h := (PlaceTwisted.proof k).1 ((i-13)/2)
      split
      · rw [←h.1,map_mul,ringJet_eq]; simp [show chartVal k 0 = coord .t from rfl,
          show chartVal k 1 = coord .c from rfl]; ring
      · rw [←h.2,map_mul,ringJet_eq]; simp [show chartVal k 0 = coord .t from rfl,
          show chartVal k 2 = coord .d from rfl]; ring

private theorem fieldDivision (w : Bool) :
    divisionCheck 23 1048576 5986310706507378352962293074805895248510699698135072 0 0 rel
      (if w then JetRows.W11 else JetRows.C3) [] (if w then W11Cs else C3Cs) = true := by
  cases w <;> decide +kernel

/-- C₃ and W₁₁ are identities of the true jets at every chart point. -/
theorem raw_field (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F) {K : F} (hK : K ≠ 0) (I : F) (w : Bool) :
    eval (letters k φ K I) (if w then JetRows.W11 else JetRows.C3) = 0 := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  let v := φ ∘ chartVal k
  let J := fun b n => φ (ringJet k b n)
  let X := ambient v K I J
  have ht : v 0 ≠ 0 := (isUnit_coord_t.map φ).ne_zero
  have hc : v 1 ≠ 0 := (isUnit_coord_c.map φ).ne_zero
  have hd : v 2 ≠ 0 := (isUnit_coord_d.map φ).ne_zero
  have e := division_sound X (relations_at k φ K I ht hK) (fieldDivision w)
  rw [show (fun i => X (23+i)) = letters k φ K I from
    (funext (raw_ambient v K I J)).trans (letters_eq ..).symm,
    mon5986310706507378352962293074805895248510699698135072] at e
  simp only [eval_nil,mul_zero,Int.cast_ofNat] at e
  apply (mul_eq_zero.mp e).resolve_left
  change 1048576 * (v 0^32*v 1^32*v 2^32*K^16) ≠ 0
  exact mul_ne_zero (by norm_num) (by simp [ht,hc,hd,hK])

def rowDen : Fin 4 → ℕ := ![JetRows.H03_den,JetRows.W12_den,JetRows.W21_den,JetRows.H04_den]

noncomputable def rowFactor (K I : F) : Fin 4 → F := ![K^3/6,K*I,I/K,K^4]

private def chartDen : Fin 4 → ℕ := ![64,1024,1024,196608]

private theorem chart_scale (j : Fin 4) : (rowTable j).scale * chartDen j = 1 := by
  fin_cases j <;> norm_num [chartDen,rowTable,Data.R0_Xi,Data.R1_W12,Data.R2_W21,Data.R3_H04]

/-- Exact four-row dictionary, including the normalization on both mixed rows.
Applying this identity to their sum or difference gives the polarized W₃₀ and W₃₁. -/
theorem raw_row (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F) {K : F} (hK : K ≠ 0) (I : F) (j : Fin 4) :
    eval (letters k φ K I) (rawTarget j) / rowDen j = rowFactor K I j * φ (row k j) := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  let v := φ ∘ chartVal k
  let J := fun b n => φ (ringJet k b n)
  let X := ambient v K I J
  have ht : v 0 ≠ 0 := (isUnit_coord_t.map φ).ne_zero
  have hc : v 1 ≠ 0 := (isUnit_coord_c.map φ).ne_zero
  have hd : v 2 ≠ 0 := (isUnit_coord_d.map φ).ne_zero
  have e := transfer X (relations_at k φ K I ht hK) j
  rw [show (fun i => X (23+i)) = letters k φ K I from
    (funext (raw_ambient v K I J)).trans (letters_eq ..).symm,
    eval_ambient _ _ _ _ _ (target_bound j)] at e
  have hp := chart_table k (table j)
  rw [numerator_eq k _ _ (chart_scale j)] at hp
  have h := congrArg φ.toRingHom hp
  simp only [map_eval,map_mono,map_mul,map_natCast,map_intCast,Int.cast_one,one_mul,
    AlgHom.toRingHom_eq_coe,RingHom.coe_coe] at h
  change eval v (target j) = mono v 1052688 * ((chartDen j : F)*φ (row k j)) at h
  rw [h,mon1052688,mon5986310706507378352962293074805895248510699698135072] at e
  generalize eval (letters k φ K I) (rawTarget j) = a at *
  generalize φ (row k j) = r at *
  have hcancel : 1048576 * (v 0^32*v 1^32*v 2^32*K^16) ≠ 0 := by
    exact mul_ne_zero (by norm_num) (by simp [ht,hc,hd,hK])
  apply mul_left_cancel₀ hcancel
  fin_cases j
  · change _ = ((65536 : ℕ) : F) * mono X 7108743963977511794142723026332000607606455890087952 * (_ * (((64 : ℕ) : F)*r)) at e
    rw [mon7108743963977511794142723026332000607606455890087952] at e
    change _ * (a / ((24 : ℕ) : F)) = _ * ((K^3/6)*r)
    norm_num only [Nat.cast_ofNat] at e ⊢
    change 1048576 * (v 0^32*v 1^32*v 2^32*K^16)*a = _ at e
    dsimp only [X,ambient] at e
    norm_num1 at e
    simp only [ite_true,ite_false] at e
    linear_combination (norm := (field_simp [hK] <;> ring)) e / 24
  · change _ = ((8192 : ℕ) : F) * mono X 102141426429782143147419125588875587677713813564559376 * (_ * (((1024 : ℕ) : F)*r)) at e
    rw [mon102141426429782143147419125588875587677713813564559376] at e
    change _ * (a / ((8 : ℕ) : F)) = _ * ((K*I)*r)
    norm_num only [Nat.cast_ofNat] at e ⊢
    change 1048576 * (v 0^32*v 1^32*v 2^32*K^16)*a = _ at e
    dsimp only [X,ambient] at e
    norm_num1 at e
    simp only [ite_true,ite_false] at e
    linear_combination (norm := (field_simp [hK] <;> ring)) e / 8
  · change _ = ((8192 : ℕ) : F) * mono X 101393137591468720853298838954524850771649976102555664 * (_ * (((1024 : ℕ) : F)*r)) at e
    rw [mon101393137591468720853298838954524850771649976102555664] at e
    change _ * (a / ((8 : ℕ) : F)) = _ * ((I/K)*r)
    norm_num only [Nat.cast_ofNat] at e ⊢
    change 1048576 * (v 0^32*v 1^32*v 2^32*K^16)*a = _ at e
    dsimp only [X,ambient] at e
    norm_num1 at e
    simp only [ite_true,ite_false] at e
    linear_combination (norm := (field_simp [hK] <;> ring)) e / 8
  · change _ = ((1024 : ℕ) : F) * mono X 7482888383134222941202866343507369060638374621089808 * (_ * (((196608 : ℕ) : F)*r)) at e
    rw [mon7482888383134222941202866343507369060638374621089808] at e
    change _ * (a / ((192 : ℕ) : F)) = _ * ((K^4)*r)
    norm_num only [Nat.cast_ofNat] at e ⊢
    change 1048576 * (v 0^32*v 1^32*v 2^32*K^16)*a = _ at e
    dsimp only [X,ambient] at e
    norm_num1 at e
    simp only [ite_true,ite_false] at e
    linear_combination (norm := (field_simp [hK] <;> ring)) e / 192

end QS.TStar.Frenet
