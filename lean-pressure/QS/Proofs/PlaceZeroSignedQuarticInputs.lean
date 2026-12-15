module

public import QS.Proofs.PlaceZeroSignedQuarticVars
import QS.Lib.CertSum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Ring

/-! The degree-four pressure instance at I₂ = 0. The analytic input proofs
follow PressureQuarticVars and PressureQuarticPilot with Rows.auxData. -/

@[expose] public section

namespace QS.PressurePlace.SignedZero.Quartic

open scoped ContDiff
open Cert Rows PressureInput PressureRowModel PressureQuartic

noncomputable section

def strengthE (i j : ℕ) :=
  if i+j = 4 then var (44+j) else fullP.b i j

def pE : PIns := { fullP with b := strengthE }

def qE : QIns where
  P := pE
  c4 := negP (var 38)
  a31 := var 23
  b31 := var 40
  a33 := var 24
  b33 := var 41

def insE : Ins where
  rs := rates4
  cs := constantsE
  k := cO (var 0)
  τ := cO pilotTau
  σ := cO pilotSigma
  ki := cO (var 1)
  k2i := cstO 2 (var 1)
  nk := pilotNK
  density := density4O 4 qE
  longitudinal := longitudinal4O 4 qE
  radial := radial4O qE
  angular := angularO 3 pE
  speed := speedO 4 pE


variable {d : PressureData} {J : Set ℝ}

theorem pE_ok : PInsOk (varsE d) J d pE where
  b := by
    intro i j h2 h3 l _
    have hi : i ≤ 3 := by omega
    have hj : j ≤ 3 := by omega
    interval_cases i <;> interval_cases j <;> first | omega |
      simp [pE, strengthE, fullP, pilotB, val_var, varsE, vars4, vars, auxData]
  n := fun l _ => (val_var (varsE d) l 2).symm
  ni := fun l _ => (val_var (varsE d) l 3).symm
  jn := fun l _ => (val_var (varsE d) l 34).symm
  I₂ := fun l _ => (val_var (varsE d) l 35).symm
  I₄ := fun l _ => (val_var (varsE d) l 36).symm
  j₂ := fun l _ => (val_var (varsE d) l 32).symm
  j₄ := fun l _ => (val_var (varsE d) l 33).symm
  pp := fun l _ => (val_var (varsE d) l 37).symm
  pp2 := fun l _ => (val_var (varsE d) l 38).symm
  a := fun j h1 h2 _ _ => by
    interval_cases j <;> simp [pE, strengthE, fullP, pilotP, val_var, varsE, vars4, vars, auxData]
  bm := fun j h1 h2 _ _ => by
    interval_cases j <;> simp [pE, strengthE, fullP, pilotP, val_var, varsE, vars4, vars, auxData]

theorem qE_ok (hP : d.profiles.I₂ = 0) : QInsOk (varsE d) J d qE where
  P := pE_ok
  b4 := by
    intro i j h l _
    have hi : i ≤ 4 := by omega
    obtain rfl : j = 4 - i := by omega
    interval_cases i <;> simp [qE, pE, strengthE, val_var, varsE, vars4, vars, auxData]
  c4 := fun l _ => by
    show _ = val (varsE d) l (negP (var 38))
    rw [val_negP, val_var, hP]
    simp [varsE, vars4, vars, auxData]
  a31 := fun l _ => by simp [qE, val_var, varsE, vars4, vars, auxData]
  b31 := fun l _ => by simp [qE, val_var, varsE, vars4]
  a33 := fun l _ => by simp [qE, val_var, varsE, vars4, vars, auxData]
  b33 := fun l _ => by simp [qE, val_var, varsE, vars4]

theorem e_k {m : ℕ} : Rep (varsE d) J m (Pressure.axial d.k) (cO (var 0)) :=
  rep_axial fun l _ => by rw [val_var, Nat.cast_one, one_mul]; rfl

theorem e_ki {m : ℕ} : Rep (varsE d) J m (Pressure.axial fun l => (d.k l)⁻¹) (cO (var 1)) :=
  rep_axial fun l _ => by rw [val_var, Nat.cast_one, one_mul]; rfl

theorem e_k2i {m : ℕ} : Rep (varsE d) J m (Pressure.axial fun l => 1 / (2 * d.k l)) (cstO 2 (var 1)) :=
  rep_axial fun l _ => by
    rw [val_var]
    show (2 : ℝ) * (1 / (2 * d.k l)) = (d.k l)⁻¹
    rw [one_div, mul_inv, ← mul_assoc, mul_inv_cancel₀ two_ne_zero, one_mul]

theorem e_tau (h : d.RegularOn J) {m : ℕ} : Rep (varsE d) J m (Pressure.axial d.τ) (cO pilotTau) :=
  rep_axial fun l hl => by
    rw [val_tau, Nat.cast_one, one_mul]
    simp only [varsE, vars4, vars, auxData]
    have hk : d.k l ≠ 0 := k_ne h hl
    simp only [PressureData.Yc, PressureData.kSq]
    field_simp
    ring

theorem e_sigma (h : d.RegularOn J) {m : ℕ} : Rep (varsE d) J m (Pressure.axial d.σ) (cO pilotSigma) :=
  rep_axial fun l _ => by
    rw [val_sigma, Nat.cast_one, one_mul]
    simp only [varsE, vars4, vars, auxData]
    have hn := h.transverse
    simp only [PressureData.x]
    field_simp

theorem e_nk : ∀ l ∈ J, (d.profiles.n)⁻¹ * (d.k l)⁻¹ = val (varsE d) l pilotNK := fun l _ => by
  rw [val_nk]; rfl

theorem insE_ok (h : d.RegularOn J) (hR : d.RatesOn J) (hP : d.profiles.I₂ = 0) :
    InsOk (varsE d) J d 4 insE := by
  have hQ := qE_ok (J := J) hP
  refine ⟨by norm_num, envE h hR, fun _ => e_k, fun _ => e_tau h, fun _ => e_sigma h,
    fun _ => e_ki, fun _ => e_k2i, e_nk, ?_, ?_, ?_, ?_, ?_⟩
  all_goals dsimp only [insE]
  · exact rep_density4 hQ le_rfl
  · exact rep_longitudinal4 hQ le_rfl
  · exact rep_radial4 hQ
  · exact rep_angular hQ.P le_rfl
  · exact rep_speed hQ.P (by unfold B; omega)

end

end QS.PressurePlace.SignedZero.Quartic
