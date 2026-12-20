module

public import QS.Proofs.ZeroJoinHighTrace
import QS.Lib.FrenetCross
import QS.Lib.Vector3
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.Analytic
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Tactic.FieldSimp

/-! The tangent, curvature, speed and radius are analytic along the
magnetic lines. Compactness excludes a straight line and a vertical one. -/

public section

namespace QS.Meridian.High.Join

open Set Filter Topology
open scoped ContDiff

variable {b : Join} {x : E3} {u v : E3 → ℝ}

namespace Path

variable (p : b.Path)

theorem cross_an {u v : ℝ → E3} {t} (hu : AnalyticAt ℝ u t) (hv : AnalyticAt ℝ v t) :
    AnalyticAt ℝ (fun s => cross (u s) (v s)) t := by
  apply ContDiffAt.analyticAt
  rw [← contDiffWithinAt_univ]
  obtain ⟨U,hU,h⟩ := (hu.contDiffAt (n := ω)).contDiffOn le_rfl (fun _ => rfl)
  obtain ⟨V,hV,h'⟩ := (hv.contDiffAt (n := ω)).contDiffOn le_rfl (fun _ => rfl)
  exact ((contDiffOn_cross (h.mono inter_subset_left)
    (h'.mono inter_subset_right)).contDiffAt (inter_mem hU hV)).contDiffWithinAt

theorem R_an (t) : AnalyticAt ℝ (b.f.R ∘ p.γ) t :=
  cross_an analyticAt_const ((p.curve t).sub analyticAt_const)

theorem rho_an (t) : AnalyticAt ℝ (b.f.ρ ∘ p.γ) t :=
  ((p.R_an t).contDiffAt.norm ℝ (b.reg.axis _ (p.onU t))).analyticAt

theorem T_an (t) : AnalyticAt ℝ (b.f.T ∘ p.γ) t := by
  have he : b.f.T ∘ p.γ = fun s => (b.f.b (p.γ s))⁻¹ • deriv p.γ s := by
    funext s
    rw [(p.speed s).deriv,inv_smul_smul₀ (p.pos s).ne']
    rfl
  rw [he]
  exact ((p.speed_an t).inv (p.pos t).ne').smul (p.curve t).deriv

theorem N_an (t) : AnalyticAt ℝ (b.f.N ∘ p.γ) t := by
  rw [show b.f.N ∘ p.γ = fun s => cross (b.f.T (p.γ s)) (b.f.E (p.γ s))
    from funext fun s => (b.reg.cross_TE (p.onU s)).symm]
  exact cross_an (p.T_an t)
    (((p.rho_an t).inv (b.reg.rho_pos (p.onU t)).ne').smul (p.R_an t))

theorem k_an (t) : AnalyticAt ℝ (b.f.k ∘ p.γ) t := by
  have he : b.f.k ∘ p.γ = fun s => inner ℝ ((b.f.b (p.γ s))⁻¹ •
      deriv (b.f.T ∘ p.γ) s) (b.f.N (p.γ s)) := by
    funext s
    have h := (b.reg.diff b.reg.smooth_T (p.onU s)).hasFDerivAt.comp_hasDerivAt s (p.speed s)
    rw [h.deriv,map_smul,inv_smul_smul₀ (p.pos s).ne']
    rfl
  rw [he]
  exact ((((p.speed_an t).inv (p.pos t).ne').smul
    (p.T_an t).deriv).contDiffAt.inner ℝ (p.N_an t).contDiffAt).analyticAt

end Path

variable (b)

theorem trace_k : b.Trace b.f.k :=
  ⟨⟨b.reg.smooth_k,fun _ hx => b.reg.inv_k hx⟩,fun p => p.k_an⟩
theorem trace_b : b.Trace b.f.b :=
  ⟨⟨b.reg.smooth_b,fun _ hx => b.reg.inv_b hx⟩,fun p => p.speed_an⟩
theorem trace_rho : b.Trace b.f.ρ :=
  ⟨⟨b.reg.smooth_rho,fun x _ => b.reg.inv_rho x⟩,fun p => p.rho_an⟩
theorem trace_t : b.Trace b.f.t := by
  apply (b.trace_rho.T.mul (b.trace_rho.inv fun _ h => (b.reg.rho_pos h).ne')).congr
    ⟨b.reg.smooth_t,fun _ hx => b.reg.inv_t hx⟩
  intro x _
  exact (div_eq_mul_inv _ _).symm
theorem trace_g : b.Trace b.f.g := by
  apply (b.trace_b.T.mul (b.trace_b.inv fun _ h => (b.reg.b_pos h).ne')).congr
    ⟨b.reg.smooth_g,fun _ hx => b.reg.inv_g hx⟩
  intro x _
  exact (div_eq_mul_inv _ _).symm

theorem max_point (hu : ContDiffOn ℝ ∞ u b.U) (hx : x ∈ b.S) (hm : IsMaxOn u b.S x) :
    along b.f.T u x = 0 := by
  obtain ⟨p,_,_,_,h₀,_⟩ := path hx hx
  have h : IsLocalMax (u ∘ p.γ) 0 :=
    Eventually.of_forall fun t => by simp only [Function.comp_apply,h₀]; exact hm (p.stays t)
  have he := h.hasDerivAt_eq_zero (p.scalar hu 0)
  rw [h₀] at he
  exact (mul_eq_zero.mp he).resolve_left (b.reg.b_pos (b.inside hx)).ne'

theorem curved (hx : x ∈ b.S) : ¬ EqOn b.f.k 0 b.S := by
  intro h
  let u := fun y => inner ℝ y (b.f.T y)
  have hu : ContDiffOn ℝ ∞ u b.U := contDiffOn_id.inner ℝ b.reg.smooth_T
  obtain ⟨y,hy,hm⟩ := b.compact.exists_isMaxOn ⟨x,hx⟩ (hu.continuousOn.mono b.inside)
  have he := b.max_point hu hy hm
  have hk : b.f.k y = 0 := h hy
  unfold along u at he
  change fderiv ℝ (fun y => inner ℝ (id y) (b.f.T y)) y (b.f.T y) = 0 at he
  rw [fderiv_inner_apply ℝ (differentiableAt_id)
    (b.reg.diff b.reg.smooth_T (b.inside hy)),b.reg.dT_T (b.inside hy),hk,zero_smul] at he
  simp [b.reg.norm_T (b.inside hy)] at he

theorem turns (hx : x ∈ b.S) : ¬ EqOn b.f.t 0 b.S := by
  intro h
  let u := fun y => inner ℝ b.e y
  have hu : ContDiffOn ℝ ∞ u b.U := contDiffOn_const.inner ℝ contDiffOn_id
  obtain ⟨y,hy,hm⟩ := b.compact.exists_isMaxOn ⟨x,hx⟩ (hu.continuousOn.mono b.inside)
  have he := b.max_point hu hy hm
  have ht : b.f.t y = 0 := h hy
  have hc := b.reg.dR_T (b.inside hy)
  rw [R_deriv,ht,zero_smul] at hc
  change cross b.e (b.f.T y) = 0 at hc
  have hn := norm_cross_sq_eq b.e (b.f.T y)
  have ho : inner ℝ b.e (b.f.T y) = 0 := by
    unfold along u at he
    change fderiv ℝ (fun y => inner ℝ b.e (id y)) y (b.f.T y) = 0 at he
    rw [fderiv_inner_apply ℝ (differentiableAt_const _) differentiableAt_id] at he
    simpa using he
  simp [hc,ho,b.setting.unit,b.reg.norm_T (b.inside hy)] at hn

theorem varying (hl : HasAngularLeaves b.V b.B b.s b.I) :
    ∃ x ∈ b.S, ∃ y ∈ b.S, b.f.b x ≠ b.f.b y := by
  obtain ⟨X,M,N,v,hX,hc,_,⟨u,w,hne⟩,hv⟩ := hl _ b.setting.mem
  have hs (r : ℝ) : ∃ x ∈ b.S, b.f.b x = v r := by
    obtain ⟨z,hz⟩ : ∃ z : ℝ × ℝ, (M:ℝ)*z.1 - (N:ℝ)*z.2 = r := by
      by_cases hm : M = 0
      · have hn : N ≠ 0 := by intro he; simp [hm,he] at hc
        have hn' : (N:ℝ) ≠ 0 := by exact_mod_cast hn
        exact ⟨(0,-r/N),by simp [hm]; field_simp⟩
      · have hm' : (M:ℝ) ≠ 0 := by exact_mod_cast hm
        exact ⟨(r/M,0),by simp; field_simp⟩
    have hm : X z ∈ b.S := by rw [S,← hX.range_eq]; exact ⟨_,rfl⟩
    exact ⟨_,hm,by rw [← strength hm,hv,hz]⟩
  obtain ⟨x,hx,he⟩ := hs u
  obtain ⟨y,hy,hf⟩ := hs w
  exact ⟨x,hx,y,hy,by rwa [he,hf]⟩

end QS.Meridian.High.Join
