module

public import QS.Proofs.PairVolume
public import QS.Proofs.ProfilePartials
import QS.Lib.GradientCross
import QS.Proofs.N_defs
import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Two test vectors for the definite normal form at an elliptic axis point. -/

public section

namespace QS

open scoped ContDiff Topology
open NWitness

variable {γ : ℝ → E3} {N : Set E3} {B u : E3 → E3}

theorem IsPair.cross_axis_zero (hp : IsPair ∞ γ N B u) (t : ℝ) : cross (B (γ t)) (u (γ t)) = 0 := by
  obtain ⟨c, hc⟩ := Submodule.mem_span_singleton.mp (hp.u_parallel t)
  ext i
  rw [← hc]
  fin_cases i <;> simp [cross_eq] <;> ring

theorem IsPair.cross_mem_normalPlane (hp : IsPair ∞ γ N B u) (t : ℝ) (v : E3) :
    cross v (B (γ t)) ∈ normalPlane γ t := by
  obtain ⟨c, he⟩ := (mem_tangentLine_iff _ _ _).mp (hp.B_tangent t)
  apply (mem_normalPlane_iff _ _ _).mpr
  rw [← he]
  simp [inner_eq, cross_eq]
  ring

/-- If u(f) = 0, then B(f) is the pairing of B × u with ∇f × B. On the axis only
the derivative of the first factor survives. -/
theorem IsPair.d_fieldDeriv_eq_beta (hp : IsPair ∞ γ N B u) {f : E3 → ℝ}
    (hf : ContDiffOn ℝ ∞ f N) (huf : ∀ x ∈ N, fieldDeriv u f x = 0) (t : ℝ) (v : E3) :
    fderiv ℝ (fieldDeriv B f) (γ t) v = beta B u (γ t) v (cross (gradient f (γ t)) (B (γ t))) := by
  have hx := hp.curve_subset (Set.mem_range_self t)
  have hn := hp.isOpen.mem_nhds hx
  have hb := hp.differentiableAt_B hx
  have hu := hp.differentiableAt_u hx
  have he : fieldDeriv B f =ᶠ[𝓝 (γ t)] fun y => inner ℝ (cross (B y) (u y)) (cross (gradient f y) (B y)) := by
    apply Filter.eventuallyEq_of_mem hn
    intro y hy
    dsimp only
    have ho : inner ℝ (u y) (gradient f y) = 0 := by
      rw [real_inner_comm, inner_gradient_left]
      exact huf _ hy
    rw [inner_cross_cross, hp.inner_eq_one y hy, mul_one, ho, mul_zero, sub_zero, real_inner_comm, inner_gradient_left]
    rfl
  rw [he.fderiv_eq, fderiv_inner_apply ℝ (differentiableAt_cross_of_factors hb hu)
    (differentiableAt_cross_of_factors (differentiableAt_gradient (hf.contDiffAt hn)) hb), hp.cross_axis_zero,
    inner_zero_left]
  simp [beta]

theorem IsPair.W_eq_neg_beta (hp : IsPair ∞ γ N B u) (t : ℝ) :
    fieldW B (γ t) = -beta B u (γ t) (cross (gradient (fieldF B) (γ t)) (B (γ t)))
      (cross (gradient (fieldF B) (γ t)) (B (γ t))) := by
  rw [← hp.d_fieldDeriv_eq_beta hp.contDiffOn_F (fun _ => hp.u_F)]
  change _ = - fderiv ℝ (fieldG B) (γ t) _
  rw [← inner_gradient_left]
  simp [fieldW, -inner_gradient_left, inner_eq, cross_eq]
  ring

theorem IsPair.W_ne_zero_of_elliptic (hp : IsPair ∞ γ N B u) {t : ℝ} (he : IsEllipticAt γ B u t)
    (ha : gradient (fieldF B) (γ t) ≠ 0) : fieldW B (γ t) ≠ 0 := by
  let Z := cross (gradient (fieldF B) (γ t)) (B (γ t))
  have hnorm := hp.cross_mem_normalPlane t (gradient (fieldF B) (γ t))
  have horth : inner ℝ (gradient (fieldF B) (γ t)) (B (γ t)) = 0 := by
    rw [hp.B_eq_F_smul_u t, real_inner_smul_right, inner_gradient_left]
    change _ * fieldDeriv u (fieldF B) (γ t) = 0
    rw [hp.u_F (hp.curve_subset ⟨t, rfl⟩), mul_zero]
  have hZ : Z ≠ 0 := by
    intro hz
    have h := inner_cross_cross (gradient (fieldF B) (γ t)) (B (γ t)) (gradient (fieldF B) (γ t)) (B (γ t))
    change inner ℝ Z Z = _ at h
    rw [hz, inner_zero_left, horth, zero_mul, sub_zero] at h
    exact (mul_ne_zero (real_inner_self_pos.mpr ha).ne' (real_inner_self_pos.mpr (hp.B_ne_zero t)).ne') h.symm
  rw [hp.W_eq_neg_beta, neg_ne_zero]
  rcases he with h | h
  · exact (h Z hnorm hZ).ne'
  · exact (h Z hnorm hZ).ne

/-- On the two normal vectors Z = ∇F × B and Y = ∇G × B, β(Z,Z) = -W and
β(Y,Y) = W h_F. Strict definiteness gives the sign without computing the mixed entry. -/
theorem IsPair.profile_hF_neg (hp : IsPair ∞ γ N B u) {t : ℝ} (he : IsEllipticAt γ B u t)
    {U : Set E3} {h w : ℝ × ℝ → ℝ} (hpfl : IsProfile B U h w) (hx : γ t ∈ U)
    (hF : fieldF B (γ t) = 1) (hG : fieldG B (γ t) = 0) : partialFG h 1 0 (1, 0) < 0 := by
  let p := γ t
  let Y := cross (gradient (fieldG B) p) (B p)
  let Z := cross (gradient (fieldF B) p) (B p)
  have hw := hpfl.W_ne_zero p hx
  have hz : fieldW B p = -beta B u p Z Z := hp.W_eq_neg_beta t
  have hyF : fderiv ℝ (fieldF B) p Y = fieldW B p := by
    rw [← inner_gradient_left]
    exact (cross_inner_cyclic _ _ _).symm
  have hyG : fderiv ℝ (fieldG B) p Y = 0 := by
    rw [← inner_gradient_left]
    simp [Y, -inner_gradient_left, inner_eq, cross_eq]
    ring
  have hY : Y ≠ 0 := fun hy => hw (by simpa [hy] using hyF.symm)
  have hZ : Z ≠ 0 := fun hzero => hw (by simpa [hzero, beta] using hz)
  have hn := hp.isOpen.mem_nhds (hp.curve_subset ⟨t, rfl⟩)
  have hfg := ((hp.contDiffOn_F.contDiffAt hn).differentiableAt (by simp)).hasFDerivAt.prodMk
    ((hp.contDiffOn_G.contDiffAt hn).differentiableAt (by simp)).hasFDerivAt
  have hcoord : (fieldF B p, fieldG B p) = (1, 0) := Prod.ext hF hG
  have hd : DifferentiableAt ℝ h (fieldF B p, fieldG B p) := hcoord ▸ hpfl.contDiffAt_h.differentiableAt (by simp)
  have heq : fieldH B =ᶠ[𝓝 p] h ∘ (fun x => (fieldF B x, fieldG B x)) :=
    Filter.eventuallyEq_of_mem (hpfl.isOpen.mem_nhds hx) hpfl.H_eq
  have hy : beta B u p Y Y = fieldW B p * partialFG h 1 0 (1, 0) := by
    calc
      _ = fderiv ℝ (fieldH B) p Y := (hp.d_fieldDeriv_eq_beta hp.contDiffOn_G (fun _ => hp.u_G) t Y).symm
      _ = _ := by
        rw [heq.fderiv_eq, (hd.hasFDerivAt.comp p hfg).fderiv, ContinuousLinearMap.comp_apply,
          ContinuousLinearMap.prod_apply, hyF, hyG, hcoord, fderiv_apply_partialFG]
        simp
  have hmY := hp.cross_mem_normalPlane t (gradient (fieldG B) p)
  have hmZ := hp.cross_mem_normalPlane t (gradient (fieldF B) p)
  rcases he with he | he
  · have h₁ := he Y hmY hY
    have h₂ := he Z hmZ hZ
    rw [hy] at h₁
    exact (mul_pos_iff.mp h₁).resolve_left (fun hpos => by linarith [hpos.1]) |>.2
  · have h₁ := he Y hmY hY
    have h₂ := he Z hmZ hZ
    rw [hy] at h₁
    exact (mul_neg_iff.mp h₁).resolve_right (fun hneg => by linarith [hneg.1]) |>.2

end QS
