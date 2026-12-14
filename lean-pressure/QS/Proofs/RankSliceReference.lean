module

public import QS.Defs.BinormalMoments
public import QS.Defs.Frenet
import QS.Proofs.ZeroMomentFrenet
import QS.Proofs.RankSliceEnergy
import QS.Lib.FrenetCross
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Module
import Mathlib.Tactic.Ring

/-! Companion 15, part two, step 1 of the slice argument: the vectors of the reference motion
(X157/constant §1 "A reference motion for the closed curve", X157/REVIEW §3: "Differentiating the
proposed vector `f` in the Frenet frame gives zero, and `(kL + 2A_*T)' = -f × T`").

For a smooth unit-speed curve with positive curvature whose curvature and torsion satisfy the
travelling wave `x' = cy/w - w/4`, `y' = -cx/w`, `2y = v + c/w` at constant energy `E`, with
`A_* = I + v/2` and `C_* = E - v²/4 + A_*²`,

* `f = (w/2 - C_*) T + k' N + k (τ - 2A_*) L` is constant (`hasDerivAt_refVector`);
* `(k L + 2A_* T)' = -f × T` (`hasDerivAt_screw`).

These are the two identities from which X157 builds the Killing field with linear part `-f×`
and the screw curves `X⁰(l,t) = R_t γ(l - 2A_*t)`. That construction is not formalized here
(it is part of the open `slice_vanishes`). -/

namespace QS.RankSlice

open scoped ContDiff

/-- X157's reference vector `f = (w/2 - C_*) T + k' N + k (τ - 2A_*) L`. -/
public noncomputable def refVector (d : RankOne.Data) (γ : ℝ → E3) (E v : ℝ) (l : ℝ) : E3 :=
  (d.K l / 2 - (E - v ^ 2 / 4 + (d.c.I + v / 2) ^ 2)) • deriv γ l +
    deriv d.k l • Frenet.normal γ l +
    (d.k l * (d.τ l - 2 * (d.c.I + v / 2))) • Frenet.binormal γ l

variable {d : RankOne.Data} {γ : ℝ → E3}

/-- `k'' = k (x' + x²)` with `x = k'/k`. -/
theorem deriv_deriv_k (reg : d.RegularOn Set.univ) (l : ℝ) :
    deriv (deriv d.k) l = d.k l * (deriv d.L₀ l + d.L₀ l ^ 2) := by
  have hks := k_smooth reg
  have hk1 : Differentiable ℝ d.k := hks.differentiable (by simp)
  have hks1 : ContDiff ℝ ∞ (deriv d.k) := hks.deriv'
  have hk2 : Differentiable ℝ (deriv d.k) := hks1.differentiable (by simp)
  have hk0 : d.k l ≠ 0 := (k_pos reg l).ne'
  have hq : HasDerivAt d.L₀
      ((deriv (deriv d.k) l * d.k l - deriv d.k l * deriv d.k l) / d.k l ^ 2) l :=
    (hk2 l).hasDerivAt.div (hk1 l).hasDerivAt hk0
  rw [hq.deriv]
  unfold RankOne.Data.L₀
  field_simp
  ring

/-- X157/REVIEW §3: on the travelling wave the reference vector `f` is constant. -/
public theorem hasDerivAt_refVector (hs : ContDiff ℝ ∞ γ) (hu : ∀ l, ‖deriv γ l‖ = 1)
    (hkγ : d.k = Frenet.curvature γ) (hτγ : d.τ = Frenet.torsion γ)
    (reg : d.RegularOn Set.univ) {E v c : ℝ} (hE : ∀ l, d.energy l = E)
    (hw : ∀ l, deriv d.L₀ l = c * d.y l / d.K l - d.K l / 4 ∧
      deriv d.y l = -c * d.L₀ l / d.K l ∧ 2 * d.y l = v + c / d.K l) (l : ℝ) :
    HasDerivAt (refVector d γ E v) 0 l := by
  have hk : ∀ l, 0 < Frenet.curvature γ l := fun l => hkγ ▸ k_pos reg l
  have hks := k_smooth reg
  have hk1 : Differentiable ℝ d.k := hks.differentiable (by simp)
  have hks1 : ContDiff ℝ ∞ (deriv d.k) := hks.deriv'
  have hk2 : Differentiable ℝ (deriv d.k) := hks1.differentiable (by simp)
  have hτd : Differentiable ℝ d.τ := (τ_smooth reg).differentiable (by simp)
  have hk0 : d.k l ≠ 0 := (k_pos reg l).ne'
  have hK0 : d.K l ≠ 0 := (K_pos reg l).ne'
  have hT := ZeroMoment.Frenet3.hasDerivAt_tangent hs hk l
  have hN := ZeroMoment.Frenet3.hasDerivAt_normal hs hu hk l
  have hL := ZeroMoment.Frenet3.hasDerivAt_binormal hs hu hk l
  rw [← hkγ] at hT hN
  rw [← hτγ] at hN hL
  set A := d.c.I + v / 2 with hA
  set C := E - v ^ 2 / 4 + A ^ 2 with hC
  have ha : HasDerivAt (fun l => d.K l / 2 - C) (d.k l * deriv d.k l) l := by
    have h2 : HasDerivAt (fun l => d.k l ^ 2) (↑2 * d.k l ^ (2 - 1) * deriv d.k l) l :=
      (hk1 l).hasDerivAt.pow 2
    have h3 := (h2.div_const 2).sub_const C
    exact h3.congr_deriv (by push_cast; ring)
  have hb : HasDerivAt (deriv d.k) (deriv (deriv d.k) l) l := (hk2 l).hasDerivAt
  have hc : HasDerivAt (fun l => d.k l * (d.τ l - 2 * A))
      (deriv d.k l * (d.τ l - 2 * A) + d.k l * deriv d.τ l) l := by
    have := (hk1 l).hasDerivAt.mul ((hτd l).hasDerivAt.sub_const (2 * A))
    convert this using 1
  have hf := ((ha.smul hT).add (hb.smul hN)).add (hc.smul hL)
  -- the scalar identities
  obtain ⟨hx', hy', h2y⟩ := hw l
  have hen := hE l
  unfold RankOne.Data.energy at hen
  have hy : d.y l = d.τ l - d.c.I := rfl
  have hτ' : deriv d.τ l = deriv d.y l := by
    show deriv d.τ l = deriv (fun l => d.τ l - d.c.I) l
    rw [deriv_sub_const]
  have hk' : deriv d.k l = d.k l * d.L₀ l := by
    unfold RankOne.Data.L₀
    field_simp
  have hKk : d.K l = d.k l ^ 2 := rfl
  have hkk := deriv_deriv_k reg l
  obtain ⟨Q, hQ⟩ : ∃ Q, Q = c / d.K l := ⟨_, rfl⟩
  have hx'' : deriv d.L₀ l = d.y l * Q - d.K l / 4 := by
    rw [hx', hQ]
    ring
  have hy'' : deriv d.y l = -(d.L₀ l * Q) := by
    rw [hy', hQ]
    ring
  have h2y' : 2 * d.y l = v + Q := by rw [h2y, hQ]
  have hen' : d.L₀ l ^ 2 + d.y l ^ 2 + d.K l / 4 = E := hen
  have hNc : (d.K l / 2 - C) * d.k l + deriv (deriv d.k) l -
      d.k l * (d.τ l - 2 * A) * d.τ l = 0 := by
    rw [hkk, hx'', hC, hA]
    have hτy : d.τ l = d.y l + d.c.I := by rw [hy]; ring
    rw [hτy]
    linear_combination (d.k l) * hen' - d.k l * d.y l * h2y'
  have hLc : deriv d.k l * d.τ l + (deriv d.k l * (d.τ l - 2 * A) + d.k l * deriv d.τ l) = 0 := by
    rw [hτ', hy'', hk', hA]
    have hτy : d.τ l = d.y l + d.c.I := by rw [hy]; ring
    rw [hτy]
    linear_combination (d.k l * d.L₀ l) * h2y'
  have hfun : refVector d γ E v = (fun l => d.K l / 2 - C) • deriv γ +
      deriv d.k • Frenet.normal γ + (fun l => d.k l * (d.τ l - 2 * A)) • Frenet.binormal γ := by
    funext t
    rfl
  rw [hfun]
  convert hf using 1
  have hframe : (d.K l / 2 - C) • (d.k l • Frenet.normal γ l) +
        (d.k l * deriv d.k l) • deriv γ l +
      (deriv d.k l • ((-d.k l) • deriv γ l + d.τ l • Frenet.binormal γ l) +
        deriv (deriv d.k) l • Frenet.normal γ l) +
      ((d.k l * (d.τ l - 2 * A)) • ((-d.τ l) • Frenet.normal γ l) +
        (deriv d.k l * (d.τ l - 2 * A) + d.k l * deriv d.τ l) • Frenet.binormal γ l) =
      (d.k l * deriv d.k l - deriv d.k l * d.k l) • deriv γ l +
        ((d.K l / 2 - C) * d.k l + deriv (deriv d.k) l -
          d.k l * (d.τ l - 2 * A) * d.τ l) • Frenet.normal γ l +
        (deriv d.k l * d.τ l + (deriv d.k l * (d.τ l - 2 * A) + d.k l * deriv d.τ l)) •
          Frenet.binormal γ l := by
    module
  rw [hframe, hNc, hLc, show d.k l * deriv d.k l - deriv d.k l * d.k l = 0 by ring]
  simp

/-- The reference vector is one fixed vector of `E3`. -/
public theorem refVector_const (hs : ContDiff ℝ ∞ γ) (hu : ∀ l, ‖deriv γ l‖ = 1)
    (hkγ : d.k = Frenet.curvature γ) (hτγ : d.τ = Frenet.torsion γ)
    (reg : d.RegularOn Set.univ) {E v c : ℝ} (hE : ∀ l, d.energy l = E)
    (hw : ∀ l, deriv d.L₀ l = c * d.y l / d.K l - d.K l / 4 ∧
      deriv d.y l = -c * d.L₀ l / d.K l ∧ 2 * d.y l = v + c / d.K l) (l : ℝ) :
    refVector d γ E v l = refVector d γ E v 0 :=
  is_const_of_deriv_eq_zero
    (fun t => (hasDerivAt_refVector hs hu hkγ hτγ reg hE hw t).differentiableAt)
    (fun t => (hasDerivAt_refVector hs hu hkγ hτγ reg hE hw t).deriv) l 0

/-- X157/REVIEW §3: `(k L + 2A_* T)' = -f × T`. -/
public theorem hasDerivAt_screw (hs : ContDiff ℝ ∞ γ) (hu : ∀ l, ‖deriv γ l‖ = 1)
    (hkγ : d.k = Frenet.curvature γ) (hτγ : d.τ = Frenet.torsion γ)
    (reg : d.RegularOn Set.univ) (E v : ℝ) (l : ℝ) :
    HasDerivAt (fun l => d.k l • Frenet.binormal γ l + (2 * (d.c.I + v / 2)) • deriv γ l)
      (-cross (refVector d γ E v l) (deriv γ l)) l := by
  have hk : ∀ l, 0 < Frenet.curvature γ l := fun l => hkγ ▸ k_pos reg l
  have hk1 : Differentiable ℝ d.k := (k_smooth reg).differentiable (by simp)
  have hT := ZeroMoment.Frenet3.hasDerivAt_tangent hs hk l
  have hL := ZeroMoment.Frenet3.hasDerivAt_binormal hs hu hk l
  rw [← hkγ] at hT
  rw [← hτγ] at hL
  have hf := ((hk1 l).hasDerivAt.smul hL).add (hT.const_smul (2 * (d.c.I + v / 2)))
  convert hf using 1
  have hTN : inner ℝ (deriv γ l) (Frenet.normal γ l) = 0 :=
    ZeroMoment.Frenet3.inner_tangent_normal hs hu hk l
  have hTT : inner ℝ (deriv γ l) (deriv γ l) = 1 := by
    rw [real_inner_self_eq_norm_sq, hu l, one_pow]
  have hNT : cross (Frenet.normal γ l) (deriv γ l) = -Frenet.binormal γ l := by
    rw [cross_swap]
    rfl
  have hLT : cross (Frenet.binormal γ l) (deriv γ l) = Frenet.normal γ l := by
    rw [cross_swap, ZeroMoment.Frenet3.binormal_eq, cross_cross_eq, hTN, hTT]
    simp
  unfold refVector
  rw [cross_add_left', cross_add_left', cross_smul_left', cross_smul_left', cross_smul_left',
    cross_self_eq_zero, hNT, hLT]
  module

end QS.RankSlice
