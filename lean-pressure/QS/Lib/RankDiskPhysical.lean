module

public import QS.Statements.RankOneDisk
import QS.Lib.RankDiskFrenet
import QS.Lib.RankDiskAxis
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

/-! M225. The physical half of companion 12, split into the construction of the gauged disk and the
finite equations that hold on every gauged strength disk.

* `exists_gauged_disk` (open): rank one, from the filling of 41 and the core data of 05, gives one
  pair of units and one actual strength and area chart (`RankOne.Covers`), in the diagonal gauge and
  in one of the two kernel orientations.
* `hasRows_of_isStrengthDisk`: every strength disk in this gauge carries the rows of 12. The axial
  slope relation `central`, the periodicity and the regularity of the axial data (RankDiskAxis) are
  proved; the smoothness of the free coefficients, the tilt law and the cumulative reconstruction
  are named open lemmas. -/

@[expose] public section

namespace QS.RankDisk

open QS.RankOne
open scoped ContDiff

/-- **Open.** The construction of the normalized rank-one disk (statements/RankOneDisk.md,
"Physical conclusion" and the two gauges of "Coefficients and the two orientations"). -/
theorem exists_gauged_disk :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ ε : ℝ),
          HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ →
          HasPrimitiveSignature Γ K Ψ 1 ε →
            ∃ (c : DiskScale) (d : RankOne.Disk),
              RankOne.Covers U Γ B p Φ K Ψ F₀ A₀ Ψ₀ ε c d ∧
              BoozerDisk.jet d.H 1 1 = 0 ∧ (d.data.c.InV ∨ d.data.c.InL) := sorry

variable {V : Set E3} {B : E3 → E3} {p : E3 → ℝ} {d : RankOne.Disk}

theorem zero_mem_base (hd : IsStrengthDisk V B p d) : (0 : ℝ × ℝ) ∈ d.base := by
  show (0 : ℝ × ℝ).1 ^ 2 + (0 : ℝ × ℝ).2 ^ 2 < d.radius ^ 2
  simpa using pow_pos hd.radius_pos 2

/-- At the center the normalized pairing gives `q = 1`. -/
theorem speed_zero (hd : IsStrengthDisk V B p d) : d.q 0 = 1 := by
  have h := hd.normalized 0 (zero_mem_base hd)
  rw [hd.H_zero, hd.pairing_unit, map_zero, mul_zero, sub_zero, one_mul] at h
  exact h

/-- The axial slope of the pairing profile, `a'(0) = -2I - P`. -/
theorem central (hd : IsStrengthDisk V B p d) :
    BoozerDisk.slope d.a 0 = -2 * d.data.c.I - d.data.c.P := by
  have h := hd.force 0 (zero_mem_base hd)
  rw [hd.H_zero, speed_zero hd, map_zero, add_zero] at h
  show BoozerDisk.slope d.a 0 = -2 * d.Λ 0 - BoozerDisk.slope d.p 0
  have h1 : ((1 : ℝ) + (0 : ℝ × ℝ).1) ^ 2 = 1 := by simp
  rw [h1, div_one, one_mul] at h
  linarith

/-- **Open.** The actual binormal coefficients `f m l = ∂ₓᵐ binormal(l, x, 0) / m!` are smooth in
`l`. Needs: `(l, x) ↦ binormal (l, x, 0)` is `C^∞` on the open set `{(l, x) | (x, -s(l)x) ∈ base}`
(from `smooth`, `tilt_contDiff` and the Frenet smoothness of RankDiskFrenet), and a parametric
version of `ContDiff.iterate_deriv`: the `m`-th partial derivative in `x` at `x = 0` of a function
`C^∞` on an open set containing `ℝ × {0}` is `C^∞` in `l`. Used in `regular` and `free`. -/
theorem free_smooth (hd : IsStrengthDisk V B p d) :
    ∀ m : ℕ, 2 ≤ m → m ≤ 4 → ContDiff ℝ ∞ (d.data.f m) := sorry

/-- Smoothness of the Frenet data, the tilt and the free coefficients of an actual disk. -/
theorem regular (hd : IsStrengthDisk V B p d) : d.data.RegularOn Set.univ where
  isOpen := isOpen_univ
  positive := fun l _ => hd.curvature_pos l
  curvature := (curvature_contDiff hd.smooth_axis hd.curvature_pos).contDiffOn
  torsion := (torsion_contDiff hd.smooth_axis hd.curvature_pos).contDiffOn
  tilt := (tilt_contDiff hd).contDiffOn
  free := fun _ m h2 h4 => (free_smooth hd m h2 h4).contDiffOn

/-- One turn of the axis is a common period of the Frenet data, the tilt and the free
coefficients. -/
theorem periodic (hd : IsStrengthDisk V B p d) : d.data.HasPeriod d.period where
  positive := by
    have := hd.g_pos
    unfold Disk.period
    positivity
  curvature := curvature_periodic (axis_periodic hd)
  torsion := torsion_periodic (axis_periodic hd)
  tilt := tilt_periodic hd
  free := fun _ m _ _ => free_periodic hd m

/-- The actual binormal coefficients are smooth and periodic. -/
theorem free (hd : IsStrengthDisk V B p d) : ∀ m : ℕ, 2 ≤ m → m ≤ 4 →
    ContDiff ℝ ∞ (d.data.f m) ∧ Function.Periodic (d.data.f m) d.period :=
  fun m h2 h4 => ⟨free_smooth hd m h2 h4, free_periodic hd m⟩

/-- **Open.** The tilt law (statements/RankOneDisk.md, the displayed `Ds`), from the curl at
degree one in the diagonal gauge. -/
theorem riccati (hd : IsStrengthDisk V B p d) (hdiag : BoozerDisk.jet d.H 1 1 = 0) :
    d.data.RiccatiOn Set.univ := sorry

/-- **Open.** The cumulative reconstruction and the vanishing rows, by induction on the degree:
the actual Taylor coefficients solve the same triangular equations, the curl of the actual pairing
is flat at the axis since `ρ` is, and the free identity (`RankDisk.change`) selects `f_m`. -/
theorem reconstruction (hd : IsStrengthDisk V B p d) (hdiag : BoozerDisk.jet d.H 1 1 = 0)
    (hbranch : d.data.c.InV ∨ d.data.c.InL) :
    d.Reconstructed ∧
    (d.data.c.InV → ∀ m : ℕ, 2 ≤ m → m ≤ 4 →
      d.data.f m = d.data.selectFree m (d.data.before m)) ∧
    (d.data.c.InL → ∀ m : ℕ, 2 ≤ m → m ≤ 4 → ∀ l : ℝ,
      deriv (d.data.f m) l = -d.data.initial m 0 l / ((m : ℝ) * d.data.K l)) ∧
    (∀ m : ℕ, 2 ≤ m → m ≤ 4 → ∀ i : ℕ, i < m → ∀ l : ℝ, d.data.row m i l = 0) := sorry

theorem hasRows_of_isStrengthDisk (hd : IsStrengthDisk V B p d)
    (hdiag : BoozerDisk.jet d.H 1 1 = 0) (hbranch : d.data.c.InV ∨ d.data.c.InL) :
    d.HasRows := by
  obtain ⟨hrec, htr, hbin, hrows⟩ := reconstruction hd hdiag hbranch
  exact
    { diagonal := hdiag
      branch := hbranch
      central := central hd
      regular := regular hd
      periodic := periodic hd
      free := free hd
      riccati := riccati hd hdiag
      reconstructed := hrec
      transverse := htr
      binormal := hbin
      rows := hrows }

end QS.RankDisk
