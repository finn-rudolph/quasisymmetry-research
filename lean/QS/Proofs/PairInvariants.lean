module

public import QS.Proofs.VacuumGradient
public import QS.Defs.Profile
import QS.Proofs.N_defs
import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.FDeriv.WithLp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The field invariants and constant normalization in M156, Proposition 6. -/

public section

namespace QS

open scoped ContDiff Topology
open NWitness

variable {γ : ℝ → E3} {N : Set E3} {B u : E3 → E3}

theorem IsPair.differentiableAt_B (hp : IsPair ∞ γ N B u) {x : E3} (hx : x ∈ N) :
    DifferentiableAt ℝ B x := (hp.contDiffOn_B.contDiffAt (hp.isOpen.mem_nhds hx)).differentiableAt (by simp)

theorem IsPair.differentiableAt_u (hp : IsPair ∞ γ N B u) {x : E3} (hx : x ∈ N) :
    DifferentiableAt ℝ u x := (hp.contDiffOn_u.contDiffAt (hp.isOpen.mem_nhds hx)).differentiableAt one_ne_zero

theorem IsPair.contDiffOn_F (hp : IsPair ∞ γ N B u) : ContDiffOn ℝ ∞ (fieldF B) N :=
  hp.contDiffOn_B.norm_sq ℝ

theorem IsPair.contDiffOn_fieldDeriv (hp : IsPair ∞ γ N B u) {f : E3 → ℝ} (hf : ContDiffOn ℝ ∞ f N) :
    ContDiffOn ℝ ∞ (fieldDeriv B f) N :=
  (hf.fderiv_of_isOpen hp.isOpen (by simp)).clm_apply hp.contDiffOn_B

theorem IsPair.contDiffOn_G (hp : IsPair ∞ γ N B u) : ContDiffOn ℝ ∞ (fieldG B) N :=
  hp.contDiffOn_fieldDeriv hp.contDiffOn_F

theorem IsPair.contDiffOn_H (hp : IsPair ∞ γ N B u) : ContDiffOn ℝ ∞ (fieldH B) N :=
  hp.contDiffOn_fieldDeriv hp.contDiffOn_G

/-- Differentiate the normalization in direction B and use commutation and curl-freeness. -/
theorem IsPair.u_F (hp : IsPair ∞ γ N B u) {x : E3} (hx : x ∈ N) : fieldDeriv u (fieldF B) x = 0 := by
  have hb := hp.differentiableAt_B hx
  have hu := hp.differentiableAt_u hx
  have he : (fun y => inner ℝ (u y) (B y)) =ᶠ[𝓝 x] fun _ => (1 : ℝ) :=
    Filter.eventuallyEq_of_mem (hp.isOpen.mem_nhds hx) hp.inner_eq_one
  have h := DFunLike.congr_fun (he.fderiv_eq (𝕜 := ℝ)) (B x)
  rw [fderiv_inner_apply ℝ hu hb, fderiv_const_apply, zero_apply] at h
  have hc : fderiv ℝ B x (u x) = fderiv ℝ u x (B x) := sub_eq_zero.mp (hp.bracket x hx)
  have hs := inner_fderiv_eq_of_curl_eq_zero (hp.curl_B x hx) (u x) (B x)
  rw [← hc, hs] at h
  unfold fieldDeriv
  rw [← inner_gradient_left, gradient_fieldF_eq hb (hp.curl_B x hx), real_inner_smul_left, real_inner_comm]
  linarith

theorem IsPair.u_fieldDeriv (hp : IsPair ∞ γ N B u) {f : E3 → ℝ}
    (hf : ContDiffOn ℝ ∞ f N) (huf : ∀ x ∈ N, fieldDeriv u f x = 0) {x : E3} (hx : x ∈ N) :
    fieldDeriv u (fieldDeriv B f) x = 0 := by
  have hn := hp.isOpen.mem_nhds hx
  have he : fieldDeriv u f =ᶠ[𝓝 x] fun _ => 0 := Filter.eventuallyEq_of_mem hn huf
  have h := VectorField.fderiv_apply_lieBracket (hf.contDiffAt hn) (by simp) (hp.differentiableAt_u hx)
    (hp.differentiableAt_B hx)
  change _ = fieldDeriv u (fieldDeriv B f) x - fderiv ℝ (fieldDeriv u f) x (B x) at h
  rw [hp.bracket x hx, map_zero, he.fderiv_eq] at h
  simpa using h.symm

theorem IsPair.u_G (hp : IsPair ∞ γ N B u) {x : E3} (hx : x ∈ N) : fieldDeriv u (fieldG B) x = 0 :=
  hp.u_fieldDeriv hp.contDiffOn_F (fun _ => hp.u_F) hx

theorem IsPair.u_H (hp : IsPair ∞ γ N B u) {x : E3} (hx : x ∈ N) : fieldDeriv u (fieldH B) x = 0 :=
  hp.u_fieldDeriv hp.contDiffOn_G (fun _ => hp.u_G) hx

theorem IsPair.B_eq_F_smul_u (hp : IsPair ∞ γ N B u) (t : ℝ) :
    B (γ t) = fieldF B (γ t) • u (γ t) := by
  obtain ⟨c, hc⟩ := Submodule.mem_span_singleton.mp (hp.u_parallel t)
  have h := hp.inner_eq_one _ (hp.curve_subset ⟨t, rfl⟩)
  rw [← hc, real_inner_smul_left, real_inner_self_eq_norm_sq] at h
  rw [← hc, smul_smul, mul_comm, fieldF, h, one_smul]

/-- An invariant of the symmetry field is constant along any regular parametrization of the axis. -/
theorem IsPair.const_on_axis (hp : IsPair ∞ γ N B u) {L : ℝ} (hc : IsClosedCurve γ L)
    {f : E3 → ℝ} (hf : DifferentiableOn ℝ f N) (hu : ∀ x ∈ N, fieldDeriv u f x = 0) (t r : ℝ) :
    f (γ t) = f (γ r) := by
  have hd (s : ℝ) : HasDerivAt (f ∘ γ) 0 s := by
    have hx := hp.curve_subset (Set.mem_range_self s)
    have hg := (hc.contDiff.differentiable one_ne_zero s).hasDerivAt
    have h := (hf.differentiableAt (hp.isOpen.mem_nhds hx)).hasFDerivAt.comp_hasDerivAt s hg
    obtain ⟨c, hvel⟩ := (mem_tangentLine_iff _ _ _).mp (hp.B_tangent s)
    have hc0 : c ≠ 0 := by rintro rfl; exact hp.B_ne_zero s (by simpa using hvel.symm)
    have hB : fderiv ℝ f (γ s) (B (γ s)) = 0 := by
      rw [hp.B_eq_F_smul_u s, map_smul]
      change fieldF B (γ s) • fieldDeriv u f (γ s) = 0
      rw [hu _ hx, smul_zero]
    rw [← hvel, map_smul, smul_eq_mul] at hB
    exact (mul_eq_zero.mp hB |>.resolve_left hc0) ▸ h
  exact is_const_of_deriv_eq_zero (fun s => (hd s).differentiableAt) (fun s => (hd s).deriv) t r

theorem IsPair.norm_axis_eq (hp : IsPair ∞ γ N B u) {L : ℝ} (hc : IsClosedCurve γ L) (t : ℝ) :
    ‖B (γ t)‖ = ‖B (γ 0)‖ := by
  have h := hp.const_on_axis hc (hp.contDiffOn_F.differentiableOn (by simp)) (fun _ => hp.u_F) t 0
  change ‖B (γ t)‖ ^ 2 = ‖B (γ 0)‖ ^ 2 at h
  nlinarith [norm_nonneg (B (γ t)), norm_nonneg (B (γ 0))]

end QS
