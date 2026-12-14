module

public import QS.Proofs.RankTransverseSpec
import QS.Proofs.RankTransverseMain
import QS.Proofs.RankTransverseData
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Algebra.Field.Periodic
import Mathlib.Topology.Order.Compact

/-! Lane M231. A stronger conclusion than 13, without rows: once `k` and `τ` are
constant, the tilt law of V is the autonomous equation `Ds = c − s²` with a constant
`c`, and a periodic solution is constant. At a maximum `s = σ` with `σ² = c`, and
`y = s − σ` satisfies `Dy = −y(s + σ)`, so `y ≡ 0` by Grönwall. -/

public section

namespace QS.RankTransverse

open Set RankOne

/-- Grönwall from a left endpoint: `(Dy)² ≤ C y²` on `[a, m]` and `y a = 0` give `y m = 0`. -/
theorem gronwall_zero {y : ℝ → ℝ} (hy : Differentiable ℝ y) {a m C : ℝ} (ham : a ≤ m)
    (hb : ∀ l ∈ Icc a m, deriv y l ^ 2 ≤ C * y l ^ 2) (ha : y a = 0) :
    y m = 0 := by
  rcases ham.eq_or_lt with rfl | ham
  · exact ha
  set c : ℝ := 1 + C
  set z : ℝ → ℝ := fun l => y l ^ 2 * Real.exp (-(c * l))
  have hz : ∀ l, HasDerivAt z ((2 * y l * deriv y l - c * y l ^ 2) * Real.exp (-(c * l))) l := by
    intro l
    have h1 := (hy l).hasDerivAt.pow 2
    have h2 := ((hasDerivAt_id l).const_mul c).neg.exp
    convert h1.mul h2 using 1
    · ext x; simp [z]
    · simp only [id, Pi.pow_apply, Pi.neg_apply, mul_one, Nat.cast_ofNat, Nat.reduceSub, pow_one]
      ring
  have hanti : AntitoneOn z (Icc a m) := by
    refine antitoneOn_of_deriv_nonpos (convex_Icc a m)
      (fun l _ => (hz l).continuousAt.continuousWithinAt)
      (fun l _ => (hz l).differentiableAt.differentiableWithinAt) ?_
    intro l hl
    rw [interior_Icc] at hl
    rw [(hz l).deriv]
    apply mul_nonpos_of_nonpos_of_nonneg _ (Real.exp_pos _).le
    have := hb l (Ioo_subset_Icc_self hl)
    nlinarith [sq_nonneg (y l - deriv y l)]
  have hle := hanti ⟨le_rfl, ham.le⟩ ⟨ham.le, le_rfl⟩ ham.le
  simp only [z, ha, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, zero_mul] at hle
  have hpos := Real.exp_pos (-(c * m))
  have : y m ^ 2 = 0 := le_antisymm (by nlinarith [sq_nonneg (y m)]) (sq_nonneg _)
  exact (pow_eq_zero_iff two_ne_zero).mp this

/-- With constant curvature and torsion, a periodic tilt obeying the tilt law of V is
constant. No row is used. -/
theorem tilt_constant {d : Data} {L : ℝ} (hV : d.c.InV) (hreg : d.RegularOn univ)
    (hper : d.HasPeriod L) (hric : d.RiccatiOn univ) (hc : d.ConstantOn univ) :
    ∃ σ, ∀ l, d.s l = σ := by
  obtain ⟨hh, hb, -⟩ := hV
  obtain ⟨κ, t, hκ, hkt⟩ := hc
  have hsd : Differentiable ℝ d.s := (s_contDiff hreg).differentiable (by simp)
  obtain ⟨c, hcdef⟩ : ∃ c : ℝ, c = -(1 / κ ^ 4) - 2 * (t - d.c.I) / κ ^ 2 := ⟨_, rfl⟩
  have hode : ∀ l, deriv d.s l = c - d.s l ^ 2 := by
    intro l
    have h := hric l trivial
    have hK : d.K l = κ ^ 2 := by
      show d.k l ^ 2 = κ ^ 2
      rw [(hkt l trivial).1]
    rw [hh, hb, hK, (hkt l trivial).2] at h
    rw [h, hcdef]
    have hκ0 : κ ≠ 0 := hκ.ne'
    field_simp
    ring
  -- a global maximum of the periodic tilt
  obtain ⟨l₁, -, hmax⟩ := (isCompact_Icc (a := 0) (b := L)).exists_isMaxOn
    (nonempty_Icc.mpr hper.positive.le) hsd.continuous.continuousOn
  have hglob : ∀ x, d.s x ≤ d.s l₁ := by
    intro x
    obtain ⟨y, hy, hxy⟩ := hper.tilt.exists_mem_Ico₀ hper.positive x
    rw [hxy]
    exact hmax (Ico_subset_Icc_self hy)
  have hd0 : deriv d.s l₁ = 0 :=
    IsLocalMax.deriv_eq_zero (Filter.Eventually.of_forall hglob)
  set σ := d.s l₁ with hσ
  have hcσ : c = σ ^ 2 := by
    have := hode l₁
    rw [hd0] at this
    linarith
  refine ⟨σ, fun x => ?_⟩
  obtain ⟨y, hy, hxy⟩ := hper.tilt.exists_mem_Ico hper.positive x l₁
  rw [hxy]
  obtain ⟨M, hM⟩ := isCompact_Icc.exists_bound_of_continuousOn (s := Icc l₁ y)
    (f := fun l => (d.s l + σ) ^ 2) ((hsd.continuous.add continuous_const).pow 2).continuousOn
  have hzero := gronwall_zero (y := fun l => d.s l - σ) (hsd.sub_const σ) hy.1
    (fun l hl => by
      have h1 := hM l hl
      rw [Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _)] at h1
      have h2 : deriv (fun l => d.s l - σ) l = -((d.s l - σ) * (d.s l + σ)) := by
        rw [deriv_sub_const, hode l, hcσ]
        ring
      rw [h2]
      calc (-((d.s l - σ) * (d.s l + σ))) ^ 2 = (d.s l + σ) ^ 2 * (d.s l - σ) ^ 2 := by ring
        _ ≤ |M| * (d.s l - σ) ^ 2 :=
          mul_le_mul_of_nonneg_right (h1.trans (le_abs_self M)) (sq_nonneg _))
    (by simp [σ])
  linarith

/-- Under the hypotheses of 13 and its two local steps, the tilt is constant as well. -/
theorem tilt_of (moving : MovingLaw) (cstate : ConstantState) (d : Data) (L : ℝ)
    (hV : d.c.InV) (hreg : d.RegularOn univ) (hper : d.HasPeriod L)
    (hric : d.RiccatiOn univ) (hrows : d.TransverseRowsOn univ) : ∃ σ, ∀ l, d.s l = σ :=
  tilt_constant hV hreg hper hric (rigidity_of moving cstate d L hV hreg hper hric hrows)

end QS.RankTransverse
