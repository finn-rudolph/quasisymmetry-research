module

public import QS.Proofs.DefiniteDiskLocal
import QS.Proofs.DefiniteDiskScale
import QS.Lib.Vector3
import QS.Lib.FrenetCross
import Mathlib.Analysis.Calculus.ContDiff.Defs
import Mathlib.Analysis.InnerProductSpace.Continuous
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Analysis.Convex.PathConnected
import Mathlib.Topology.Connected.Basic

/-! Lane M246. The orientation of a Boozer chart: `S > 0`.

`B = S⁻¹ W` and `B ≠ 0` give `S ≠ 0`. On the axis `W = X_l` and `g X_l = K = (A₀/F₀) B` (05), so
`S = A₀/(F₀ g) > 0` there. `S` is continuous on the connected domain, so `S > 0` everywhere. -/

@[expose] public section

namespace QS.DefiniteDisk

open BoozerDisk
open scoped ContDiff Topology

/-- The cross product as a continuous bilinear map. -/
private noncomputable def crossL : E3 →L[ℝ] E3 →L[ℝ] E3 :=
  LinearMap.toContinuousLinearMap
    (LinearMap.toContinuousLinearMap.toLinearMap ∘ₗ
      LinearMap.mk₂ ℝ cross cross_add_left' cross_smul_left' cross_add_right' cross_smul_right')

private theorem crossL_apply (u v : E3) : crossL u v = cross u v := by
  simp [crossL]

variable {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {F₀ A₀ Ψ₀ : ℝ} {d : BoozerDisk}

theorem isPreconnected_disk (hδ : 0 < d.δ) : IsPreconnected d.disk := by
  have hstar : StarConvex ℝ (0 : ℝ × ℝ) d.disk := by
    intro z hz a b ha hb hab
    show ψ (a • (0 : ℝ × ℝ) + b • z) < d.δ
    have e : ψ (a • (0 : ℝ × ℝ) + b • z) = b ^ 2 * ψ z := by
      simp only [ψ, q, smul_zero, zero_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
      ring
    have hz' : ψ z < d.δ := hz
    have hψ0 : 0 ≤ ψ z := by simp only [ψ, q]; positivity
    have hb1 : b ^ 2 ≤ 1 := by nlinarith
    rw [e]
    calc b ^ 2 * ψ z ≤ 1 * ψ z := mul_le_mul_of_nonneg_right hb1 hψ0
      _ < d.δ := by rw [one_mul]; exact hz'
  exact (hstar.isPathConnected (zero_mem_disk hδ)).isConnected.isPreconnected

theorem continuousOn_S (hX : ContDiffOn ℝ ∞ d.X d.domain) : ContinuousOn d.S d.domain := by
  have hfc : ContinuousOn (fun y => fderiv ℝ d.X y) d.domain :=
    hX.continuousOn_fderiv_of_isOpen (isOpen_domain d) (by simp)
  have hu : ContinuousOn d.Xu d.domain := hfc.clm_apply continuousOn_const
  have hv : ContinuousOn d.Xv d.domain := hfc.clm_apply continuousOn_const
  have hl : ContinuousOn d.Xl d.domain := hfc.clm_apply continuousOn_const
  have hc : ContinuousOn (fun y => cross (d.Xv y) (d.Xl y)) d.domain :=
    (crossL.continuous₂.comp_continuousOn (hv.prodMk hl)).congr
      (fun y _ => (crossL_apply _ _).symm)
  exact hu.inner hc

/-- `S > 0` on a Boozer chart. -/
theorem positive_of (hF : IsAngularFilling U Γ B p s I)
    (hC : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀) (h : IsBoozerChart U Γ B p Φ d) :
    ∀ y ∈ d.domain, 0 < d.S y := by
  have hE := hF.equilibrium
  have hδ := h.flux_pos
  have hg := h.g_pos
  have hne : ∀ y ∈ d.domain, d.S y ≠ 0 := by
    intro y hy h0
    have := h.contravariant y hy
    rw [h0, inv_zero, zero_smul] at this
    exact hE.nonzero _ (h.image ⟨y, hy, rfl⟩) this
  have hm0 : ((0, 0) : ℝ × ℝ × ℝ) ∈ d.domain := axis_mem_domain hδ 0
  have h0 : 0 < d.S (0, 0) := by
    have hxU : d.X (0, 0) ∈ U := h.image ⟨_, hm0, rfl⟩
    have hgen := generator_of h.smooth hC.extended.action h.image h.action hm0
    rw [hC.generator _ h.base] at hgen
    have hB := h.contravariant _ hm0
    have hW : d.W (0, 0) = d.Xl (0, 0) := by simp [W]
    have hXl : d.Xl (0, 0) = (d.g⁻¹ * (A₀ / F₀)) • B (d.X (0, 0)) := by
      rw [mul_smul, ← hgen, smul_smul, inv_mul_cancel₀ hg.ne', one_smul]
    rw [hW, hXl, smul_smul] at hB
    have hc : (d.S (0, 0))⁻¹ * (d.g⁻¹ * (A₀ / F₀)) = 1 := by
      have h1 : ((d.S (0, 0))⁻¹ * (d.g⁻¹ * (A₀ / F₀)) - 1) • B (d.X (0, 0)) = 0 := by
        rw [sub_smul, one_smul, ← hB, sub_self]
      have := (smul_eq_zero.1 h1).resolve_right (hE.nonzero _ hxU)
      linarith
    have hpos : 0 < d.g⁻¹ * (A₀ / F₀) :=
      mul_pos (inv_pos.2 hg) (div_pos hC.pairing_pos hC.axial.positive)
    have hSi : 0 < (d.S (0, 0))⁻¹ := by
      by_contra hcon
      push Not at hcon
      have := mul_nonpos_of_nonpos_of_nonneg hcon hpos.le
      linarith
    exact inv_pos.1 hSi
  have hconn : IsPreconnected d.domain := isPreconnected_univ.prod (isPreconnected_disk hδ)
  intro y hy
  by_contra hcon
  push Not at hcon
  have hlt : d.S y < 0 := lt_of_le_of_ne hcon (hne y hy)
  obtain ⟨z, hz, hz0⟩ :=
    hconn.intermediate_value hy hm0 (continuousOn_S h.smooth) ⟨hlt.le, h0.le⟩
  exact hne z hz hz0

theorem isOrientedChart_of (hF : IsAngularFilling U Γ B p s I)
    (hC : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀) (h : IsBoozerChart U Γ B p Φ d) :
    IsOrientedChart U Γ B p Φ d :=
  { toIsBoozerChart := h, positive := positive_of hF hC h }

end QS.DefiniteDisk
