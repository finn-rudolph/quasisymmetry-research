module

public import QS.Proofs.RankMixedJets
public import QS.Lib.RankRowsRing31Elem
import QS.Proofs.RankMixedLowTwo
import QS.Proofs.RankMixedLowThree
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.Calculus.Deriv.Basic

/-! M245. **`RankMixed.Row31Reduced`** (degree three of 14).

`R₃₁` (`RankRowsRing31Elem.rep_eR31`, the two curl coefficients of `before 3` for `b = 0`) is compared with
M232's `Data.r31` at each point of the open set, modulo the prescription `Df₂ = fd₂` (from `R₂₀ = 0` and the
proved `row20_identity_proof`, pivot `2w`) and its derivatives, which hold as identities of `smooth J`
(`gF_eq_iter`). The multipliers come from sympy (`swarm/M245/scripts/gen_ring31.py`, which writes this file). -/

@[expose] public section

namespace QS.RankMixed

open QS.Pressure QS.RankOne QS.PressureRowModel QS.RankDisk QS.RankRows

noncomputable section

set_option linter.unusedSimpArgs false

variable {d : RankOne.Data} {J : Set ℝ}

theorem δ_alg (hJ : IsOpen J) (r : ℝ) : δ hJ (algebraMap ℝ (smooth J) r) = 0 := δ_cst hJ r

/-- Elements of `smooth J` with the same values are equal. -/
theorem smooth_ext {a b : smooth J} (h : ∀ l : J, ev l a = ev l b) : a = b :=
  Subtype.ext (funext h)

theorem rep_gx (hreg : d.RegularOn J) (n : ℕ) : RankDisk.Rep (gx d hreg.isOpen n) (deriv^[n] d.L₀) := by
  induction n with
  | zero => exact fun p => ev_gx0 hreg p
  | succ n ih =>
    intro p
    rw [← δ_gx, Function.iterate_succ_apply']
    exact RankDisk.Rep.deriv hreg.isOpen ih p

theorem rep_gy (hreg : d.RegularOn J) (n : ℕ) : RankDisk.Rep (gy d hreg.isOpen n) (deriv^[n] (y d)) := by
  induction n with
  | zero => exact fun p => ev_gy0 hreg p
  | succ n ih =>
    intro p
    rw [← δ_gy, Function.iterate_succ_apply']
    exact RankDisk.Rep.deriv hreg.isOpen ih p

theorem xj_ev (hreg : d.RegularOn J) (p : J) (n : ℕ) : xj d p n = ev p (gx d hreg.isOpen n) :=
  (rep_gx hreg n p).symm

theorem yj_ev (hreg : d.RegularOn J) (p : J) (n : ℕ) : yj d p n = ev p (gy d hreg.isOpen n) :=
  (rep_gy hreg n p).symm

/-- `fd₂` in the generators. -/
def efd2 (d : RankOne.Data) (hJ : IsOpen J) : smooth J :=
  Data.fd2 d.c (gw d J) (gv d J) (-gs d J) (gF d hJ 0) (gx d hJ) (gy d hJ)

theorem rep_efd2 (hreg : d.RegularOn J) (hb : d.c.b = 0) :
    RankDisk.Rep (efd2 d hreg.isOpen)
      (fun l => Data.fd2 d.c (w d l) (w d l)⁻¹ (m d l) (d.f 2 l) (xj d l) (yj d l)) := fun p => by
  have hx : (fun i => ev p (gx d hreg.isOpen i)) = xj d p := funext fun i => (xj_ev hreg p i).symm
  have hy : (fun i => ev p (gy d hreg.isOpen i)) = yj d p := funext fun i => (yj_ev hreg p i).symm
  rw [efd2, Data.fd2_map, hx, hy, map_neg, ev_gw hreg p, ev_gv hreg p, ev_gs hreg p, ev_gF0 hreg hb p]
  rfl

/-- Under `R₂₀ = 0` on the open set, `Df₂ = fd₂` there, so `δⁿ f₂ = δⁿ⁻¹ fd₂` in `smooth J`. -/
theorem gF_eq_iter (hreg : d.RegularOn J) (hric : d.RiccatiOn J) (hb : d.c.b = 0) (hL : d.c.InL)
    (he : d.c.e ≠ 0) (h20 : ∀ l ∈ J, d.row 2 0 l = 0) (n : ℕ) :
    gF d hreg.isOpen (n + 1) = (δ hreg.isOpen)^[n] (efd2 d hreg.isOpen) := by
  have h1 : gF d hreg.isOpen 1 = efd2 d hreg.isOpen := by
    refine smooth_ext fun p => ?_
    rw [ev_gF1 hreg hb p, rep_efd2 hreg hb p]
    have e := row20_identity_proof d J hL he hreg hric p p.2
    rw [h20 p p.2] at e
    have hw : w d p ≠ 0 := K_ne hreg p
    rcases mul_eq_zero.mp e.symm with h | h
    · exact absurd h (mul_ne_zero two_ne_zero hw)
    · exact sub_eq_zero.mp h
  induction n with
  | zero => simpa using h1
  | succ n ih => rw [← δ_gF, ih, Function.iterate_succ_apply']

/-- `R₃₁ = r₃₁` at each point of the open set where `R₂₀ = 0`. -/
theorem row31_point (hL : d.c.InL) (he : d.c.e ≠ 0) (hreg : d.RegularOn J) (hric : d.RiccatiOn J)
    (h20 : ∀ l ∈ J, d.row 2 0 l = 0) (p : J) :
    d.row 3 1 p = Data.r31 d.c (w d p) (w d p)⁻¹ (m d p) (d.f 2 p) (xj d p) (yj d p) := by
  have hL' := hL
  obtain ⟨hh, hb, hj, _, hd⟩ := hL'
  have hd3 := hd he
  have hK : d.K p * (d.K p)⁻¹ = 1 := mul_inv_cancel₀ (K_ne hreg p)
  have h1 := congrArg (ev p) (gF_eq_iter hreg hric hb hL he h20 0)
  simp only [Function.iterate_succ_apply', Function.iterate_zero_apply, efd2, Data.fd2,
    map_zero, map_add, map_sub, map_mul, map_neg, map_pow, map_ofNat, Derivation.leibniz, Derivation.leibniz_pow, smul_eq_mul, nsmul_eq_mul, δ_cst, δ_gw hreg, δ_gv hreg, δ_gs₀ hreg hric hb, δ_gx, δ_gy, δ_gF, ev_cst, ev_gw hreg p, ev_gv hreg p, ev_gx0 hreg p, ev_gy0 hreg p, ev_gs hreg p, ev_gF0 hreg hb p, Nat.cast_ofNat, Nat.cast_one, Nat.reduceSub, Nat.reduceAdd, pow_one, pow_zero, one_mul, mul_one, zero_add, mul_zero, zero_mul, add_zero, sub_zero, neg_zero, δ_ofNat, Derivation.map_one_eq_zero, δ_alg, AlgHom.commutes, map_one, Algebra.algebraMap_self_apply] at h1
  have h2 := congrArg (ev p) (gF_eq_iter hreg hric hb hL he h20 1)
  simp only [Function.iterate_succ_apply', Function.iterate_zero_apply, efd2, Data.fd2,
    map_zero, map_add, map_sub, map_mul, map_neg, map_pow, map_ofNat, Derivation.leibniz, Derivation.leibniz_pow, smul_eq_mul, nsmul_eq_mul, δ_cst, δ_gw hreg, δ_gv hreg, δ_gs₀ hreg hric hb, δ_gx, δ_gy, δ_gF, ev_cst, ev_gw hreg p, ev_gv hreg p, ev_gx0 hreg p, ev_gy0 hreg p, ev_gs hreg p, ev_gF0 hreg hb p, Nat.cast_ofNat, Nat.cast_one, Nat.reduceSub, Nat.reduceAdd, pow_one, pow_zero, one_mul, mul_one, zero_add, mul_zero, zero_mul, add_zero, sub_zero, neg_zero, δ_ofNat, Derivation.map_one_eq_zero, δ_alg, AlgHom.commutes, map_one, Algebra.algebraMap_self_apply] at h2
  rw [← rep_eR31 hreg hric hb p]
  simp only [Data.r31, Data.r31_0, Data.r31_1, Data.r31_2, Algebra.algebraMap_self_apply, w, m,
    xj_ev hreg p, yj_ev hreg p, ev_gx0 hreg p, ev_gy0 hreg p]
  simp only [eR31, eE2B3_21, eE2B3_21_0, eE2B3_21_1, eE2B3_21_2, eE2B3_21_3, eE2B3_21_4, eE2B3_21_5, eE2B3_21_6, eE1B3_12, eE1B3_12_0, eE1B3_12_1, eE1B3_12_2, eE1B3_12_3, eE1B3_12_4, eE1B3_12_5, map_zero, map_add, map_sub, map_mul, map_neg, map_pow, map_ofNat, Derivation.leibniz, Derivation.leibniz_pow, smul_eq_mul, nsmul_eq_mul, δ_cst, δ_gw hreg, δ_gv hreg, δ_gs₀ hreg hric hb, δ_gx, δ_gy, δ_gF, ev_cst, ev_gw hreg p, ev_gv hreg p, ev_gx0 hreg p, ev_gy0 hreg p, ev_gs hreg p, ev_gF0 hreg hb p, Nat.cast_ofNat, Nat.cast_one, Nat.reduceSub, Nat.reduceAdd, pow_one, pow_zero, one_mul, mul_one, zero_add, mul_zero, zero_mul, add_zero, sub_zero, neg_zero, δ_ofNat, Derivation.map_one_eq_zero, δ_alg, AlgHom.commutes, map_one, Algebra.algebraMap_self_apply]
  simp only [hh, hj, hd3] at h1 h2 ⊢
  linear_combination (((-188 : ℝ)) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ ^ 3 * d.L₀ ↑p * (d.τ ↑p - d.c.I) ^ 4
    + ((-232 : ℝ) * d.c.I) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ ^ 3 * d.L₀ ↑p * (d.τ ↑p - d.c.I) ^ 3
    + ((-8 : ℝ) * d.c.I ^ 2) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ ^ 3 * d.L₀ ↑p * (d.τ ↑p - d.c.I) ^ 2
    + ((40 : ℝ) * d.c.I ^ 3) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ ^ 3 * d.L₀ ↑p * (d.τ ↑p - d.c.I)
    + ((4 : ℝ) * d.c.I ^ 4) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ ^ 3 * d.L₀ ↑p
    + ((358 : ℝ)) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ ^ 3 * (d.τ ↑p - d.c.I) ^ 3 * ev p (gy d hreg.isOpen 1)
    + ((292 : ℝ) * d.c.I) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ ^ 3 * (d.τ ↑p - d.c.I) ^ 2 * ev p (gy d hreg.isOpen 1)
    + ((6 : ℝ) * d.c.I ^ 2) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ ^ 3 * (d.τ ↑p - d.c.I) * ev p (gy d hreg.isOpen 1)
    + ((-8 : ℝ) * d.c.I ^ 3) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ ^ 3 * ev p (gy d hreg.isOpen 1)
    + (((-22 : ℝ) / 3)) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p * (d.τ ↑p - d.c.I) ^ 2
    + ((4 : ℝ) * d.c.I) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p * (d.τ ↑p - d.c.I)
    + (((-2 : ℝ) / 3) * d.c.I ^ 2) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p
    + (((-7 : ℝ) / 3)) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ ^ 2 * (d.τ ↑p - d.c.I) * ev p (gy d hreg.isOpen 1)
    + (((7 : ℝ) / 3) * d.c.I) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ ^ 2 * ev p (gy d hreg.isOpen 1)
    + (((-1 : ℝ) / 3)) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ * d.L₀ ↑p
    + ((12 : ℝ)) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ * (d.τ ↑p - d.c.I) ^ 3 * d.f 2 ↑p
    + ((24 : ℝ) * d.c.I) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ * (d.τ ↑p - d.c.I) ^ 2 * d.f 2 ↑p
    + ((12 : ℝ) * d.c.I ^ 2) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ * (d.τ ↑p - d.c.I) * d.f 2 ↑p
    + ((44 : ℝ)) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p ^ 3 * (d.τ ↑p - d.c.I) ^ 2
    + ((-24 : ℝ) * d.c.I) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p ^ 3 * (d.τ ↑p - d.c.I)
    + ((-36 : ℝ) * d.c.I ^ 2) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p ^ 3
    + ((-190 : ℝ)) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p ^ 2 * (d.τ ↑p - d.c.I) * ev p (gy d hreg.isOpen 1)
    + ((-34 : ℝ) * d.c.I) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p ^ 2 * ev p (gy d hreg.isOpen 1)
    + ((50 : ℝ)) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p * ev p (gx d hreg.isOpen 1) * (d.τ ↑p - d.c.I) ^ 2
    + ((88 : ℝ) * d.c.I) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p * ev p (gx d hreg.isOpen 1) * (d.τ ↑p - d.c.I)
    + ((38 : ℝ) * d.c.I ^ 2) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p * ev p (gx d hreg.isOpen 1)
    + ((-44 : ℝ)) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p * (d.τ ↑p - d.c.I) ^ 4
    + ((-76 : ℝ) * d.c.I) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p * (d.τ ↑p - d.c.I) ^ 3
    + ((-20 : ℝ) * d.c.I ^ 2) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p * (d.τ ↑p - d.c.I) ^ 2
    + (((304 : ℝ) / 3)) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p * (d.τ ↑p - d.c.I) * ev p (gy d hreg.isOpen 2)
    + ((-7 : ℝ) * d.c.e + (12 : ℝ) * d.c.I ^ 3) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p * (d.τ ↑p - d.c.I)
    + (((205 : ℝ) / 3)) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p * ev p (gy d hreg.isOpen 1) ^ 2
    + ((14 : ℝ) * d.c.I) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p * ev p (gy d hreg.isOpen 2)
    + ((-3 : ℝ) * d.c.e * d.c.I) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * d.L₀ ↑p
    + (((53 : ℝ) / 3)) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * ev p (gx d hreg.isOpen 1) * (d.τ ↑p - d.c.I) * ev p (gy d hreg.isOpen 1)
    + ((3 : ℝ) * d.c.I) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * ev p (gx d hreg.isOpen 1) * ev p (gy d hreg.isOpen 1)
    + (((-130 : ℝ) / 3)) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * ev p (gx d hreg.isOpen 2) * (d.τ ↑p - d.c.I) ^ 2
    + ((-14 : ℝ) * d.c.I) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * ev p (gx d hreg.isOpen 2) * (d.τ ↑p - d.c.I)
    + (((-8 : ℝ) / 3) * d.c.I ^ 2) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * ev p (gx d hreg.isOpen 2)
    + ((160 : ℝ)) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * (d.τ ↑p - d.c.I) ^ 3 * ev p (gy d hreg.isOpen 1)
    + ((160 : ℝ) * d.c.I) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * (d.τ ↑p - d.c.I) ^ 2 * ev p (gy d hreg.isOpen 1)
    + ((32 : ℝ) * d.c.I ^ 2) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * (d.τ ↑p - d.c.I) * ev p (gy d hreg.isOpen 1)
    + (((-34 : ℝ) / 3)) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * (d.τ ↑p - d.c.I) * ev p (gy d hreg.isOpen 3)
    + ((-18 : ℝ)) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * ev p (gy d hreg.isOpen 1) * ev p (gy d hreg.isOpen 2)
    + ((4 : ℝ) * d.c.e) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * ev p (gy d hreg.isOpen 1)
    + (((-2 : ℝ) / 3) * d.c.I) * d.K ↑p * (d.K ↑p)⁻¹ ^ 2 * ev p (gy d hreg.isOpen 3)
    + ((-38 : ℝ) * d.c.e) * d.K ↑p * (d.K ↑p)⁻¹ * d.s ↑p * (d.τ ↑p - d.c.I) ^ 2
    + ((-28 : ℝ) * d.c.e * d.c.I) * d.K ↑p * (d.K ↑p)⁻¹ * d.s ↑p * (d.τ ↑p - d.c.I)
    + ((2 : ℝ) * d.c.e * d.c.I ^ 2) * d.K ↑p * (d.K ↑p)⁻¹ * d.s ↑p
    + (((-19 : ℝ) / 3)) * d.K ↑p * (d.K ↑p)⁻¹ * d.L₀ ↑p ^ 3
    + (((-11 : ℝ) / 3)) * d.K ↑p * (d.K ↑p)⁻¹ * d.L₀ ↑p * ev p (gx d hreg.isOpen 1)
    + ((18 : ℝ) * d.c.P + ((-91 : ℝ) / 3)) * d.K ↑p * (d.K ↑p)⁻¹ * d.L₀ ↑p * (d.τ ↑p - d.c.I) ^ 2
    + ((20 : ℝ) * d.c.I * d.c.P + (-22 : ℝ) * d.c.I + (-2 : ℝ) * d.c.P) * d.K ↑p * (d.K ↑p)⁻¹ * d.L₀ ↑p * (d.τ ↑p - d.c.I)
    + ((2 : ℝ) * d.c.I ^ 2 * d.c.P + ((1 : ℝ) / 3) * d.c.I ^ 2 + (-2 : ℝ) * d.c.I * d.c.P) * d.K ↑p * (d.K ↑p)⁻¹ * d.L₀ ↑p
    + (((-1 : ℝ) / 3)) * d.K ↑p * (d.K ↑p)⁻¹ * ev p (gx d hreg.isOpen 2)
    + ((-6 : ℝ) * d.c.P) * d.K ↑p * (d.K ↑p)⁻¹ * (d.τ ↑p - d.c.I) * ev p (gy d hreg.isOpen 1)
    + ((2 : ℝ) * d.c.I * d.c.P + ((52 : ℝ) / 3) * d.c.I + (-8 : ℝ) * d.c.P) * d.K ↑p * (d.K ↑p)⁻¹ * ev p (gy d hreg.isOpen 1)
    + ((9 : ℝ) * d.c.e) * d.K ↑p * d.s ↑p ^ 2 * d.L₀ ↑p * (d.τ ↑p - d.c.I)
    + ((9 : ℝ) * d.c.e * d.c.I) * d.K ↑p * d.s ↑p ^ 2 * d.L₀ ↑p
    + ((6 : ℝ) * d.c.e * d.c.I + ((-4 : ℝ) / 3) * d.c.e) * d.K ↑p * d.s ↑p
    + ((3 : ℝ) * d.c.a₃) * d.K ↑p * d.L₀ ↑p * (d.τ ↑p - d.c.I)
    + ((-6 : ℝ)) * d.K ↑p * d.L₀ ↑p * ev p (gy d hreg.isOpen 1) * d.f 2 ↑p
    + ((3 : ℝ) * d.c.a₃ * d.c.I + (-1 : ℝ) * d.c.P) * d.K ↑p * d.L₀ ↑p
    + ((-6 : ℝ)) * d.K ↑p * ev p (gx d hreg.isOpen 1) * (d.τ ↑p - d.c.I) * d.f 2 ↑p
    + ((-6 : ℝ) * d.c.I) * d.K ↑p * ev p (gx d hreg.isOpen 1) * d.f 2 ↑p
    + ((32 : ℝ)) * (d.K ↑p)⁻¹ * d.L₀ ↑p ^ 5
    + ((-128 : ℝ)) * (d.K ↑p)⁻¹ * d.L₀ ↑p ^ 3 * ev p (gx d hreg.isOpen 1)
    + ((-64 : ℝ) * d.c.I) * (d.K ↑p)⁻¹ * d.L₀ ↑p ^ 3 * (d.τ ↑p - d.c.I)
    + ((-32 : ℝ) * d.c.I ^ 2) * (d.K ↑p)⁻¹ * d.L₀ ↑p ^ 3
    + ((48 : ℝ)) * (d.K ↑p)⁻¹ * d.L₀ ↑p ^ 2 * ev p (gx d hreg.isOpen 2)
    + ((-96 : ℝ)) * (d.K ↑p)⁻¹ * d.L₀ ↑p ^ 2 * (d.τ ↑p - d.c.I) * ev p (gy d hreg.isOpen 1)
    + ((64 : ℝ)) * (d.K ↑p)⁻¹ * d.L₀ ↑p * ev p (gx d hreg.isOpen 1) ^ 2
    + ((128 : ℝ)) * (d.K ↑p)⁻¹ * d.L₀ ↑p * ev p (gx d hreg.isOpen 1) * (d.τ ↑p - d.c.I) ^ 2
    + ((160 : ℝ) * d.c.I) * (d.K ↑p)⁻¹ * d.L₀ ↑p * ev p (gx d hreg.isOpen 1) * (d.τ ↑p - d.c.I)
    + ((32 : ℝ) * d.c.I ^ 2) * (d.K ↑p)⁻¹ * d.L₀ ↑p * ev p (gx d hreg.isOpen 1)
    + (((-32 : ℝ) / 3)) * (d.K ↑p)⁻¹ * d.L₀ ↑p * ev p (gx d hreg.isOpen 3)
    + ((-32 : ℝ)) * (d.K ↑p)⁻¹ * d.L₀ ↑p * (d.τ ↑p - d.c.I) ^ 4
    + ((-64 : ℝ) * d.c.I) * (d.K ↑p)⁻¹ * d.L₀ ↑p * (d.τ ↑p - d.c.I) ^ 3
    + ((-32 : ℝ) * d.c.I ^ 2) * (d.K ↑p)⁻¹ * d.L₀ ↑p * (d.τ ↑p - d.c.I) ^ 2
    + ((96 : ℝ)) * (d.K ↑p)⁻¹ * d.L₀ ↑p * (d.τ ↑p - d.c.I) * ev p (gy d hreg.isOpen 2)
    + (((-17 : ℝ) / 3) * d.c.e) * (d.K ↑p)⁻¹ * d.L₀ ↑p * (d.τ ↑p - d.c.I)
    + ((64 : ℝ)) * (d.K ↑p)⁻¹ * d.L₀ ↑p * ev p (gy d hreg.isOpen 1) ^ 2
    + ((16 : ℝ) * d.c.I) * (d.K ↑p)⁻¹ * d.L₀ ↑p * ev p (gy d hreg.isOpen 2)
    + ((-3 : ℝ) * d.c.e * d.c.I) * (d.K ↑p)⁻¹ * d.L₀ ↑p
    + ((-16 : ℝ)) * (d.K ↑p)⁻¹ * ev p (gx d hreg.isOpen 1) * ev p (gx d hreg.isOpen 2)
    + ((-48 : ℝ)) * (d.K ↑p)⁻¹ * ev p (gx d hreg.isOpen 2) * (d.τ ↑p - d.c.I) ^ 2
    + ((-16 : ℝ) * d.c.I) * (d.K ↑p)⁻¹ * ev p (gx d hreg.isOpen 2) * (d.τ ↑p - d.c.I)
    + ((160 : ℝ)) * (d.K ↑p)⁻¹ * (d.τ ↑p - d.c.I) ^ 3 * ev p (gy d hreg.isOpen 1)
    + ((160 : ℝ) * d.c.I) * (d.K ↑p)⁻¹ * (d.τ ↑p - d.c.I) ^ 2 * ev p (gy d hreg.isOpen 1)
    + ((32 : ℝ) * d.c.I ^ 2) * (d.K ↑p)⁻¹ * (d.τ ↑p - d.c.I) * ev p (gy d hreg.isOpen 1)
    + (((-32 : ℝ) / 3)) * (d.K ↑p)⁻¹ * (d.τ ↑p - d.c.I) * ev p (gy d hreg.isOpen 3)
    + ((-16 : ℝ)) * (d.K ↑p)⁻¹ * ev p (gy d hreg.isOpen 1) * ev p (gy d hreg.isOpen 2)
    + (((17 : ℝ) / 3) * d.c.e) * (d.K ↑p)⁻¹ * ev p (gy d hreg.isOpen 1)
    + (((-16 : ℝ) / 3) * d.c.e) * d.s ↑p * d.L₀ ↑p ^ 2
    + (((-32 : ℝ) / 3) * d.c.e) * d.s ↑p * ev p (gx d hreg.isOpen 1)
    + ((-32 : ℝ) * d.c.e) * d.s ↑p * (d.τ ↑p - d.c.I) ^ 2
    + ((-16 : ℝ) * d.c.e * d.c.I) * d.s ↑p * (d.τ ↑p - d.c.I)
    + ((8 : ℝ) * d.c.e * d.c.I ^ 2) * d.s ↑p
    + (((-8 : ℝ) / 3)) * d.L₀ ↑p ^ 3
    + ((-8 : ℝ) * d.c.P + ((8 : ℝ) / 3)) * d.L₀ ↑p * ev p (gx d hreg.isOpen 1)
    + ((8 : ℝ)) * d.L₀ ↑p * (d.τ ↑p - d.c.I) ^ 2
    + ((16 : ℝ) * d.c.I) * d.L₀ ↑p * (d.τ ↑p - d.c.I)
    + (((40 : ℝ) / 3) * d.c.e) * d.L₀ ↑p
    + (((-8 : ℝ) / 3)) * ev p (gx d hreg.isOpen 2)
    + ((-8 : ℝ) * d.c.P + ((8 : ℝ) / 3)) * (d.τ ↑p - d.c.I) * ev p (gy d hreg.isOpen 1)
    + ((20 : ℝ) * d.c.I + (-8 : ℝ) * d.c.P) * ev p (gy d hreg.isOpen 1)) * hK
    + (((-18 : ℝ)) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ * d.L₀ ↑p * (d.τ ↑p - d.c.I)
    + ((-10 : ℝ) * d.c.I) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ * d.L₀ ↑p
    + ((-8 : ℝ)) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ * ev p (gy d hreg.isOpen 1)
    + ((2 : ℝ)) * d.K ↑p * d.L₀ ↑p * (d.τ ↑p - d.c.I)
    + ((2 : ℝ) * d.c.I) * d.K ↑p * d.L₀ ↑p) * h1
    + (((-8 : ℝ)) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹ * (d.τ ↑p - d.c.I)
    + ((-4 : ℝ) * d.c.I) * d.K ↑p ^ 2 * (d.K ↑p)⁻¹) * h2

theorem row31_reduced_proof : Row31Reduced := by
  intro d J hL he hreg hric h20 l hl
  exact row31_point hL he hreg hric h20 ⟨l, hl⟩

end

end QS.RankMixed
