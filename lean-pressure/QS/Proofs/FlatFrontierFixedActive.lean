module

public import QS.Proofs.FlatFrontierFixedNormal
import QS.Proofs.FlatFrontierEstimatesInterpolate
import QS.Proofs.FlatFrontierModeLocal
import QS.Proofs.FlatFrontierPhaseSource
import Mathlib.Analysis.Calculus.ContDiff.Operations

/-! E2b, active levels. Products of two quantities controlled by C with
exponent 1 - δ/2 pay for their own transverse derivative in the budget. -/

@[expose] public section

namespace QS.FlatFixed

open Set Filter Topology Meridian FlatCollar FrontierStrip
open scoped ContDiff

variable {d : FlatCollar} (hv : d.Valid) {ε δ : ℝ} {n : ℤ} {P : Budget}

noncomputable def linearCost (d : FlatCollar) (δ : ℝ) : Budget :=
  fun ψ K => K = d.F ψ ^ (1 - δ/2)

include hv

theorem product_cost {f g : Field} (hp : Pays d δ P)
    (hf : Est (cut (linearCost d δ) d.active) f)
    (hg : Est (linearCost d δ) g) : Est (cut P d.active) (f*g) := by
  obtain ⟨C,hC,hf⟩ := hf
  obtain ⟨B,hB,hg⟩ := hg
  refine ⟨C*B,mul_pos hC hB,?_⟩
  filter_upwards [hp.floor,hf,hg,Ioc_mem_nhdsGT hv.width] with ψ he h₁ h₂ hψ
  intro K hK m
  have hn := d.F_nonneg_of_valid hv ψ hψ
  have h₃ := h₁ _ ⟨rfl,hK.2⟩ m
  have h₄ := h₂ _ rfl m
  rw [Pi.mul_apply,norm_mul]
  refine (mul_le_mul h₃ h₄ (norm_nonneg _) ((norm_nonneg _).trans h₃)).trans ?_
  rw [mul_mul_mul_comm C _ B,← Real.rpow_add_of_nonneg hn (by linarith [hp.delta.2])
    (by linarith [hp.delta.2]),show 1-δ/2+(1-δ/2) = 2-δ by ring]
  exact mul_le_mul_of_nonneg_left (he K hK.1) (mul_pos hC hB).le

theorem small_u (hV : d.VectorBound 1 d.departure) :
    d.ScalarBound 1 (d.frame.u d.departure) := by
  refine physical_bound hv hv.width le_rfl (at_slab hv
    (hv.regular.smooth_u (smooth_v hv))) ?_
  let c (x) := (d.frame.ρ x)⁻¹ • d.frame.E x
  have hc : ContDiffOn ℝ ∞ c d.regularSet :=
    (hv.regular.smooth_rho.inv (fun _ hx => (hv.regular.rho_pos hx).ne')).smul hv.regular.smooth_E
  refine (hV.small hv).scale hv hv.width le_rfl
    (fun x hx => (at_slab hv hc x hx).continuousAt) (fun x _ => ?_)
  rw [show d.frame.u d.departure x = inner ℝ (c x) (d.departure x) by
    rw [real_inner_comm]; simp only [c,real_inner_smul_right,Meridian.u,div_eq_inv_mul]]
  exact norm_inner_le_norm _ _

omit hv in
theorem cost_mode {a : Modes} (h : d.ModeBound 1 {a}) (hn : n ≠ 0)
    (hδ : δ ∈ Ioo (0:ℝ) (1/2)) :
    Est (linearCost d δ) (a n) ∧ Est (linearCost d δ) (chartX (a n)) := by
  obtain ⟨η,hη,hs⟩ := h.1
  obtain ⟨C,hC,b,hb,hb'⟩ := h.2 0 1 (δ/2) (by linarith [hδ.1]) (by linarith [hδ.2])
    (by linarith [hδ.2])
  constructor
  · refine ⟨C,hC,?_⟩
    filter_upwards [Ioc_mem_nhdsGT hb.1] with ψ hψ
    rintro K rfl m
    simpa only [pow_zero,one_mul,norm_iteratedFDeriv_zero] using
      hb' ψ hψ a rfl n hn (ψ,m) ⟨hψ.1.le,le_rfl⟩ 0 (by decide)
  · refine ⟨C,hC,?_⟩
    filter_upwards [Ioc_mem_nhdsGT hb.1,Ioc_mem_nhdsGT hη.1] with ψ hψ hη'
    rintro K rfl m
    have hh := hb' ψ hψ a rfl n hn (ψ,m) ⟨hψ.1.le,le_rfl⟩ 1 le_rfl
    rw [pow_zero,one_mul,norm_iteratedFDeriv_one] at hh
    rw [chartX_eq ((hs a rfl n hn (ψ,m) ⟨hη'.1.le,hη'.2⟩).differentiableAt (by simp))]
    refine (ContinuousLinearMap.le_opNorm _ _).trans ?_
    simpa [Prod.norm_def] using hh

theorem cost_H (hδ : δ ∈ Ioo (0:ℝ) (1/2))
    (h : d.BoundOn 1 {(d.active ∩ Ioo 0 d.ε, fun y => (d.Hcoef (d.χ y) : ℂ))}) :
    Est (cut (linearCost d δ) d.active) (value d d.Hcoef) ∧
    Est (cut (linearCost d δ) d.active) (chartX (value d d.Hcoef)) := by
  let a : Signal := fun y => d.Hcoef (d.χ y)
  let p := (d.active ∩ Ioo 0 d.ε,a)
  obtain ⟨η,hη,hs⟩ := h.1
  obtain ⟨C,hC,b,hb,hb'⟩ := h.2 1 (δ/2) (by linarith [hδ.1]) (by linarith [hδ.2])
    (by linarith [hδ.2])
  constructor
  · refine ⟨C,hC,?_⟩
    filter_upwards [Ioc_mem_nhdsGT hb.1,Ioo_mem_nhdsGT hv.width] with ψ hψ hu
    rintro K ⟨rfl,hK⟩ m
    have hh := hb' ψ hψ p rfl (ψ,m,0) ⟨⟨hψ.1.le,le_rfl⟩,trivial⟩ ⟨hK,hu⟩ 0 (by decide)
    rw [norm_iteratedFDeriv_zero] at hh
    exact hh
  · refine ⟨C,hC,?_⟩
    filter_upwards [Ioc_mem_nhdsGT hb.1,Ioc_mem_nhdsGT hη.1,Ioo_mem_nhdsGT hv.width]
      with ψ hψ hη' hu
    rintro K ⟨rfl,hK⟩ m
    have hh := hb' ψ hψ p rfl (ψ,m,0) ⟨⟨hψ.1.le,le_rfl⟩,trivial⟩ ⟨hK,hu⟩ 1 le_rfl
    rw [norm_iteratedFDeriv_one] at hh
    have h₁ : HasDerivAt (fun z => (z,m,(0:ℝ))) (1,0,0) ψ :=
      (hasDerivAt_id' ψ).prodMk (hasDerivAt_const _ (m,(0:ℝ)))
    have hd := ((hs p rfl (ψ,m,0) ⟨⟨hη'.1.le,hη'.2⟩,trivial⟩ ⟨hK,hu⟩).differentiableAt
      (by simp)).hasFDerivAt.comp_hasDerivAt ψ h₁
    rw [show chartX (value d d.Hcoef) (ψ,m) = fderiv ℝ a (ψ,m,0) (1,0,0) from hd.deriv]
    refine (ContinuousLinearMap.le_opNorm _ _).trans ?_
    simpa [p,Prod.norm_def] using hh

end QS.FlatFixed
