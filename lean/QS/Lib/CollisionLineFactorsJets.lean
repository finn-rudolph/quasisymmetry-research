module

public import QS.Lib.CollisionLineFactorsImag
import QS.Lib.CollisionPositionWitness
import QS.Lib.CollisionAffineInput
import QS.Lib.CertElimUniversal
import QS.Proofs.VelocityBoundary
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Recover the two factors from their half trace and the degree-three
imaginary coefficient. The extra factor in M165's normalization is CD. -/

public section
namespace QS.TStar.Grading.LineFactorProof
open Cert Cert.Place
noncomputable section

private theorem position_six (k : Constants ℂ) (b d : ℂ) :
    let q : Fin 3 → ℂ := ![1,b,d]
    let s := b⁻¹^2*d⁻¹ + b⁻¹*d⁻¹^2
    posValue q collision_d6 = s/60 ∧ posValue q collision_d66 = 23*s/180 := by
  let q : Fin 3 → ℂ := ![1,b,d]
  let x := jetLetters (RingHom.id ℂ) k q 1
  have H (p : BoundaryPoly) (h : positionsOnly p) : posValue q p = p.qeval x :=
    (positionWitness_value (RingHom.id ℂ) k q 1 p h).symm
  dsimp only
  rw [H _ positionsOnly_common.1,H _ positionsOnly_common.2.1]
  simp only [collision_d6,collision_d66,Poly.qeval,Cert.eval,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil]
  simp (disch := decide) only [mono_fin x (r := 7)]
  norm_num [digit,Fin.prod_univ_succ,x,q,jetLetters,Matrix.cons_val,eq_ratCast] <;> constructor <;> ring

private theorem factor_coeff (k : Constants ℂ) (b d : ℂ) (p : FirstCorrection Series) (n : ℕ) :
    let q : Fin 3 → ℂ := ![1,b,d]
    let r := lineLayer k q p 1
    let re := r.re
    let v := re + splitRoot includeC k q radial*r.im
    let A := PowerSeries.coeff n (centeredLayer k q p 1)
    let B := PowerSeries.coeff n (radial^3*layerPart includeC k q radial p 1 true)
    let U := profileG k/(12*q 0*q 1*q 2)
    PowerSeries.coeff n re = b*d*A - b*d*(1/2)*U*B ∧
      PowerSeries.coeff n v = b*d*A + b*d*(1/2)*U*B := by
  let q : Fin 3 → ℂ := ![1,b,d]
  let re := layerPart includeC k q radial p 1 false
  let im := layerPart includeC k q radial p 1 true
  let U := profileG k/(12*q 0*q 1*q 2)
  let B := radial^3*im
  have half : centeredLayer k q p 1 = re+includeC ((1/2)*U)*B := by
    change re+includeC (1/2)*(includeC U*radial^3)*im = _
    rw [map_mul]
    dsimp [B]
    ring
  have hplus : (lineLayer k q p 1).re + splitRoot includeC k q radial*(lineLayer k q p 1).im =
      includeC (b*d)*re + includeC (b*d*U)*B := by
    change includeC (b*d)*re+(includeC U*radial^3)*(includeC (b*d)*im) = _
    rw [map_mul (f := includeC) (b*d) U]
    dsimp [B]
    ring
  dsimp only
  change PowerSeries.coeff n (includeC (b*d)*re) = _ ∧ PowerSeries.coeff n
    ((lineLayer k q p 1).re+splitRoot includeC k q radial*(lineLayer k q p 1).im) = _
  rw [hplus,half]
  simp only [map_add,PowerSeries.coeff_C_mul]
  exact ⟨by ring,by ring⟩

theorem line_jets (k : Constants ℂ) (hk : k.dl = 1) (hh : k.hF ≠ 0) (b d : ℂ)
    (hl : (b = 3 ∧ d = 5) ∨ (b = 2 ∧ d = 3)) (p : FirstCorrection Series)
    (hp : IsPivotCorrection includeC k ![1,b,d] radial p) :
    let q : Fin 3 → ℂ := ![1,b,d]
    let r := lineLayer k q p 1
    let v := r.re+splitRoot includeC k q radial*r.im
    let g := profileG k
    let K := profileK k
    (∀ i < 5, PowerSeries.coeff i r.re = 0 ∧ PowerSeries.coeff i v = 0) ∧
    PowerSeries.coeff 5 r.re = -(9/4)*K ∧ PowerSeries.coeff 5 v = -(9/4)*K ∧
    (K = 0 → PowerSeries.coeff 6 r.re =
        (if b = 3 then -g*(43*g+42)/600 else -g*(22*g+15)/160) ∧
      PowerSeries.coeff 6 v = (if b = 3 then -g*(47*g-6)/200 else -g*(164*g-15)/480)) := by
  let q : Fin 3 → ℂ := ![1,b,d]
  have hq : ∀ j, q j ≠ 0 := by
    rcases hl with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;> intro j <;> fin_cases j <;> norm_num [q]
  have hd : k.dl*k.hF ≠ 0 := by rwa [hk,one_mul]
  have he := centered_series_jet QS.VelocityBoundary.proof k hd q hq (frozen_affine_at _ k hk q hq _) p hp 1
  obtain ⟨h0,hA⟩ := centered_coeff_at he
  let im := layerPart includeC k q radial p 1 true
  let B (n : ℕ) := PowerSeries.coeff n (radial^3*im)
  have H (n : ℕ) (hn : n < 7) : B n = if n = 6 then
      (9-(147/10)*profileG k)*(b⁻¹-d⁻¹) else 0 := by
    change PowerSeries.coeff n (PowerSeries.X^3*im) = _
    rw [PowerSeries.coeff_X_pow_mul']
    split_ifs with h1 h2 h2
    · subst n
      simpa [im,q,Matrix.cons_val] using imag_coeff k hk hh q hq p hp 3 (by decide)
    · have hj := imag_coeff k hk hh q hq p hp (n-3) (by omega)
      simpa only [if_neg (show n-3 ≠ 3 by omega)] using hj
    · omega
    · rfl
  have hi : collisionC 1 = -9/4 := by decide +kernel
  dsimp only
  constructor
  · intro n hn
    have he := factor_coeff k b d p n
    dsimp only at he
    have hz := h0 n hn
    have hB : B n = 0 := (H n (by omega)).trans (if_neg (by omega))
    dsimp only [B,im,q] at hB
    dsimp only [q] at hz
    simpa only [hz,hB,mul_zero,sub_zero,add_zero] using he
  have hB5 : B 5 = 0 := (H 5 (by decide)).trans (if_neg (by decide))
  have hB6 := H 6 (by decide)
  dsimp only [B,im,q] at hB5 hB6
  have h5 := hA 0
  have h6 := hA 1
  have hF5 := factor_coeff k b d p 5
  have hF6 := factor_coeff k b d p 6
  obtain ⟨s6,s66⟩ := position_six k b d
  change PowerSeries.coeff 5 (centeredLayer k q p 1) = _ at h5
  change PowerSeries.coeff 6 (centeredLayer k q p 1) = _ at h6
  simp only [centeredCoefficient,Matrix.cons_val,hi,q] at h5 h6
  dsimp only at hF5 hF6
  rw [h5,hB5] at hF5
  rw [h6,hB6] at hF6
  simp only [s6,s66] at hF6
  rcases hl with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  all_goals
    norm_num [Matrix.cons_val] at hF5 hF6 ⊢
    refine ⟨hF5.1.trans (by ring),hF5.2.trans (by ring),fun _ => ?_⟩
    exact ⟨hF6.1.trans (by ring),hF6.2.trans (by ring)⟩

end
end QS.TStar.Grading.LineFactorProof
