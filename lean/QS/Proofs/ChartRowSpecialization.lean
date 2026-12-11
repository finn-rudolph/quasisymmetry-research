module

public import QS.Proofs.ChartRowRelationsSound
public import QS.Proofs.ChartRowH03Division
public import QS.Proofs.ChartRowW12Division
public import QS.Proofs.ChartRowW21Division
public import QS.Proofs.ChartRowH04Division
import QS.Proofs.Bridge_example
import Mathlib.Tactic.FinCases

/-! Specialize the four integer polynomial division identities. All cleared monomials
consist of t, c, d, K, and for the odd rows the imaginary unit. -/

@[expose] public section

namespace QS.Cert.ChartRowCert

open TStar ChartRows

noncomputable section

def target : Fin 4 → CPoly := ![A1.X0,A1.X1,X2,A1.X3]

def rawTarget : Fin 4 → CPoly := ![JetRows.H03,JetRows.W12,JetRows.W21,JetRows.H04]

def scale : Fin 4 → ℕ := ![65536,8192,8192,1024]

def shift : Fin 4 → ℕ := ![7108743963977511794142723026332000607606455890087952,
  102141426429782143147419125588875587677713813564559376,
  101393137591468720853298838954524850771649976102555664,7482888383134222941202866343507369060638374621089808]

theorem transfer {F : Type} [CommRing F] (x : ℕ → F) (hr : ∀ j, eval x (rel j) = 0) (j : Fin 4) :
    1048576 * mono x 5986310706507378352962293074805895248510699698135072 *
      eval (fun i => x (23+i)) (rawTarget j) = (scale j : F) * mono x (shift j) * eval x (target j) := by
  fin_cases j
  · change 1048576 * _ * eval _ JetRows.H03 = ((65536 : ℕ) : F) * mono x 7108743963977511794142723026332000607606455890087952 * eval x A1.X0
    simpa only [Int.cast_ofNat,Nat.cast_ofNat] using division_sound x hr H03DivisionCheck
  · change 1048576 * _ * eval _ JetRows.W12 = ((8192 : ℕ) : F) * mono x 102141426429782143147419125588875587677713813564559376 * eval x A1.X1
    simpa only [Int.cast_ofNat,Nat.cast_ofNat] using division_sound x hr W12DivisionCheck
  · change 1048576 * _ * eval _ JetRows.W21 = ((8192 : ℕ) : F) * mono x 101393137591468720853298838954524850771649976102555664 * eval x X2
    simpa only [Int.cast_ofNat,Nat.cast_ofNat] using division_sound x hr W21DivisionCheck
  · change 1048576 * _ * eval _ JetRows.H04 = ((1024 : ℕ) : F) * mono x 7482888383134222941202866343507369060638374621089808 * eval x A1.X3
    simpa only [Int.cast_ofNat,Nat.cast_ofNat] using division_sound x hr H04DivisionCheck

theorem table (j : Fin 4) : checkTable x91Alph 1052688 1 (rowTable j) (target j) = true := by
  fin_cases j
  · exact H03Table
  · exact W12Table
  · exact W21Table
  · exact H04Table

theorem target_bound (j : Fin 4) : (target j).all (fun t => t.2 < 256^21) = true := by
  fin_cases j <;> decide +kernel

private theorem scale_ne (j : Fin 4) : scale j ≠ 0 := by fin_cases j <;> decide +kernel

private theorem mono_bias16 (v : ℕ → ℂ) : mono v 1052688 = v 0^16 * v 1^16 * v 2^16 := by
  rw [mono_eq_prod_of_lt v (N := 3) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit]

private theorem shift_ne (v : ℕ → ℂ) (K : ℂ) (J : Bool → ℕ → ℂ)
    (ht : v 0 ≠ 0) (hc : v 1 ≠ 0) (hd : v 2 ≠ 0) (hK : K ≠ 0) (j : Fin 4) :
    mono (ambient v K Complex.I J) (shift j) ≠ 0 := by
  fin_cases j
  · change mono _ 7108743963977511794142723026332000607606455890087952 ≠ 0
    rw [mon7108743963977511794142723026332000607606455890087952]
    simpa [ambient] using show v 0^16 * v 1^16 * v 2^16 * K^19 ≠ 0 by simp [ht,hc,hd,hK]
  · change mono _ 102141426429782143147419125588875587677713813564559376 ≠ 0
    rw [mon102141426429782143147419125588875587677713813564559376]
    simp [ambient,ht,hc,hd,hK]
  · change mono _ 101393137591468720853298838954524850771649976102555664 ≠ 0
    rw [mon101393137591468720853298838954524850771649976102555664]
    simp [ambient,ht,hc,hd,hK]
  · change mono _ 7482888383134222941202866343507369060638374621089808 ≠ 0
    rw [mon7482888383134222941202866343507369060638374621089808]
    simp [ambient,ht,hc,hd,hK]

theorem chart_vanish {p : Coord → ℂ} {φ : ChartRing →ₐ[ℂ] ℂ} (hφ : IsChartPoint φ p)
    (k : Constants ℂ) {K : ℂ} (hK : K ≠ 0) (j : Fin 4)
    (hz : eval (rawAt (fun i => φ (chartVal k i)) K Complex.I (fun b n => φ (ringJet k b n))) (rawTarget j) = 0) :
    φ (row k j) = 0 := by
  let v := fun i => φ (chartVal k i)
  let J := fun b n => φ (ringJet k b n)
  let X := ambient v K Complex.I J
  have ht : v 0 ≠ 0 := (hφ .t).trans_ne (hφ.ne_zero 0)
  have hc : v 1 ≠ 0 := (hφ .c).trans_ne (hφ.ne_zero 1)
  have hd : v 2 ≠ 0 := (hφ .d).trans_ne (hφ.ne_zero 2)
  have e := transfer X (relations_at k φ K Complex.I ht hK) j
  rw [show (fun i => X (23+i)) = rawAt v K Complex.I J from funext (raw_ambient v K Complex.I J),hz,mul_zero] at e
  have ep := (mul_eq_zero.mp e.symm).resolve_left (mul_ne_zero (Nat.cast_ne_zero.mpr (scale_ne j)) (shift_ne v K J ht hc hd hK j))
  rw [eval_ambient _ _ _ _ _ (target_bound j)] at ep
  have hmap := congrArg φ.toRingHom (chart_table k (table j))
  simp only [Int.cast_one, one_mul, map_eval, map_mul, map_mono, AlgHom.toRingHom_eq_coe, RingHom.coe_coe] at hmap
  change eval v (target j) = mono v 1052688 * _ at hmap
  rw [ep,mono_bias16] at hmap
  have hnum := (mul_eq_zero.mp hmap.symm).resolve_left (by simp [ht,hc,hd])
  rw [row,proj_specialize,map_mul,hnum,mul_zero]

end
end QS.Cert.ChartRowCert
