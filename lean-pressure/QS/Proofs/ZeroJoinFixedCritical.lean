module

public import QS.Proofs.ZeroJoinFixedSelect
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.InnerProductSpace.Dual

/-! A normalized function tending to zero has zero limiting T derivative
when that derivative is determined by the point and the six limits.
Localize by a squared-distance penalty in position and w = Xa. -/

@[expose] public section

namespace QS.Meridian.Fixed.Scale.Pick

open Filter Topology
open scoped ContDiff

variable {b : Scale} (p q : b.Pick)

private noncomputable def cost (ε : ℝ) (z : E3) :=
  ‖z - p.point‖ ^ 2 + ‖b.m b.w ε z - p.wv‖ ^ 2

private theorem smooth_cost (ε : ℝ) : ContDiffOn ℝ ∞ (p.cost ε) b.U :=
  ((contDiffOn_id.sub contDiffOn_const).norm_sq ℝ).add
    (((b.smooth_m (g := b.w) p.w.smooth ε).sub contDiffOn_const).norm_sq ℝ)

private theorem lim_cost :
    Tendsto (fun ε => p.cost ε (q.x ε)) b.filt (𝓝 (‖q.point - p.point‖ ^ 2 +
        ‖q.wv - p.wv‖ ^ 2)) :=
  ((q.point_spec.2.sub tendsto_const_nhds).norm.pow 2).add
    ((q.w.lim.sub tendsto_const_nhds).norm.pow 2)

private theorem dcost (ε : ℝ) {y : E3} (hy : y ∈ b.U) :
    dir b.f.T (p.cost ε) y =
      2 * inner ℝ (y - p.point) (b.f.T y) +
      2 * inner ℝ (b.m b.w ε y - p.wv) (dir b.f.T (b.m b.w ε) y) := by
  have h₁ := ((hasFDerivAt_id (𝕜 := ℝ) y).sub_const p.point).norm_sq
  have h₂ := ((b.reg.diff (b.smooth_m (g := b.w) p.w.smooth ε) hy).hasFDerivAt.sub_const p.wv).norm_sq
  have h : HasFDerivAt (p.cost ε) _ y := h₁.add h₂
  rw [dir, h.fderiv]
  simp only [dir, add_apply, ContinuousLinearMap.comp_apply,
    ContinuousLinearMap.id_apply, id_eq, innerSL_apply_apply, two_smul ℕ, two_mul]

private theorem lim_dcost (hx : q.point = p.point) (hw : q.wv = p.wv) :
    Tendsto (fun ε => dir b.f.T (p.cost ε) (q.x ε)) b.filt (𝓝 0) := by
  have hy : Tendsto (fun ε => q.x ε - p.point) b.filt (𝓝 0) := by
    simpa [hx] using q.point_spec.2.sub (tendsto_const_nhds (x := p.point))
  have hz : Tendsto (fun ε => b.m b.w ε (q.x ε) - p.wv) b.filt (𝓝 0) := by
    have ht : Tendsto (fun ε => b.m b.w ε (q.x ε)) b.filt (𝓝 q.wv) := q.w.lim
    simpa [hw] using ht.sub (tendsto_const_nhds (x := p.wv))
  have ht := (q.T_w q.av_zero q.dv_zero).Tdir (g := b.w) q.w.smooth
  have hl := ((hy.inner (𝕜 := ℝ) (q.eval b.reg.smooth_T.continuousOn)).const_mul 2).add
    ((hz.inner (𝕜 := ℝ) ht).const_mul 2)
  simp only [inner_zero_left, mul_zero, add_zero] at hl
  exact hl.congr' (q.loc.mono fun ε h => (p.dcost ε h).symm)

theorem localize {g : E3 → ℝ} {d : b.Pick → ℂ}
    (h₀ : ∀ q : b.Pick, q.Seen g 0)
    (h₁ : ∀ q : b.Pick, q.Seen (along b.f.T g) (d q))
    (hd : ∀ q : b.Pick, p.Matches q → q.point = p.point → q.wv = p.wv → d q = d p) :
    d p = 0 := by
  let κ := InnerProductSpace.toDual ℝ ℂ (d p)
  let r := fun ε z => κ (b.m g ε z) - p.cost ε z
  have hs := (h₀ p).smooth
  have hr : ∀ ε, ContDiffOn ℝ ∞ (r ε) b.U := fun ε =>
    (κ.contDiff.comp_contDiffOn (b.smooth_m hs ε)).sub (p.smooth_cost ε)
  obtain ⟨y,he,hy⟩ := p.critical hr
  have ht (z : b.Pick) : Tendsto (fun ε => r ε (z.x ε)) b.filt
      (𝓝 (κ 0 - (‖z.point - p.point‖^2 + ‖z.wv - p.wv‖^2))) :=
    ((κ.continuous.tendsto 0).comp (h₀ z).lim).sub (p.lim_cost z)
  have hle := le_of_tendsto_of_tendsto (ht p) (ht y) (hy.mono fun _ h => h.1)
  simp only [sub_self, norm_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow,
    add_zero, sub_zero] at hle
  have hx : y.point = p.point := sub_eq_zero.mp (norm_eq_zero.mp (by
    nlinarith [sq_nonneg ‖y.wv - p.wv‖, norm_nonneg (y.point - p.point)]))
  have hw : y.wv = p.wv := sub_eq_zero.mp (norm_eq_zero.mp (by
    nlinarith [sq_nonneg ‖y.point - p.point‖, norm_nonneg (y.wv - p.wv)]))
  have hlim := ((κ.continuous.tendsto _).comp ((h₁ y).Tdir hs)).sub (p.lim_dcost y hx hw)
  have heq : κ (d y) - 0 = 0 := by
    refine tendsto_nhds_unique hlim (tendsto_const_nhds.congr' ?_)
    filter_upwards [hy,y.loc] with ε hε hz
    have hder := (κ.hasFDerivAt.comp _ (b.reg.diff (b.smooth_m hs ε) hz).hasFDerivAt).sub
      (b.reg.diff (p.smooth_cost ε) hz).hasFDerivAt
    have hder' : HasFDerivAt (r ε) _ (y.x ε) := hder
    have h := hε.2
    rw [dir, hder'.fderiv] at h
    exact h.symm
  rw [sub_zero, hd _ he hx hw, show κ (d p) = inner ℝ (d p) (d p) from rfl,
    real_inner_self_eq_norm_sq] at heq
  exact norm_eq_zero.mp (sq_eq_zero_iff.mp heq)

end QS.Meridian.Fixed.Scale.Pick
