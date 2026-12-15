module

public import QS.Proofs.ParticularPlaceLocal
public import QS.Lib.ParticularPlaceTypes

/-! Local obligations at poles of k. -/

public section

namespace QS.PressurePlace.Orbit

open scoped WithZero

variable {d : PressureData} {U : Set ℝ} {s : ℝ} (a : Orbit d U s)
  {v : Valuation (d.germField s) ℤᵐ⁰}

include a

open Pole

theorem speed_test (hv : IsPlace v) (hk : 1 < v (d.coord s 0))
    (hx : v (d.germX s) ≤ 1) (hl : v (d.coord s 2 - d.germX s) ≤ 1)
    (hy : v (d.coord s 3) ≤ 1) (j t : ℂ) (hj : j ^ 2 = -1)
    (hjx : HasLimit v (d.germX s) (j * d.profiles.n))
    (hjl : HasLimit v (d.coord s 2 - d.germX s) (j * d.profiles.n * t)) :
    (t + 1) ^ 2 * (2 * t + 1) = 0 := sorry

/-- The two bounded shifts of X151 P, table P1. -/
theorem bounded_shift (hv : IsPlace v) (hk : 1 < v (d.coord s 0))
    (h : BoundedInfinity v d.profiles (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3)) :
    Full (delta d.profiles) (dCoef d.profiles) (Hcoef d.profiles) (Ccoef d.profiles) ∨
      Half (delta d.profiles) (Ccoef d.profiles) := sorry

/-- X151 H fast branch, with the d and cubic shifts of I. -/
theorem speed_pole (hv : IsPlace v) (hk : 1 < v (d.coord s 0))
    (hx : v (d.germX s) ≤ 1) (hl : 1 < v (d.coord s 2 - d.germX s)) :
    Fst d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) := sorry

/-- The remaining bounded-tilt divergent spins of X151 H, J. -/
theorem spin_pole (hv : IsPlace v) (hk : 1 < v (d.coord s 0))
    (hx : v (d.germX s) ≤ 1) (hl : v (d.coord s 2 - d.germX s) ≤ 1)
    (hy : 1 < v (d.coord s 3)) :
    ∃ r g, Sp d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) r g := sorry

/-- Divergent tilt in X151 E, H, I and the local exclusion of simultaneous
linear tilt and spin in X151 K. -/
theorem tilt_pole (hv : IsPlace v) (hk : 1 < v (d.coord s 0)) (hx : 1 < v (d.germX s)) :
    ∃ y, Lin d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) y := sorry

theorem local_list :
    All (d.coord s 0) fun v => Cases d.profiles v
      (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) := by
  intro v hv hk
  rcases le_or_gt (v (d.germX s)) 1 with hx | hx
  · rcases le_or_gt (v (d.coord s 2 - d.germX s)) 1 with hl | hl
    · rcases le_or_gt (v (d.coord s 3)) 1 with hy | hy
      · have hh := a.q.bounded_of_equation a.motion hv hk hx hl hy (a.speed_test hv hk hx hl hy)
        exact .inl ⟨hh, a.bounded_shift hv hk hh⟩
      exact .inr (.inr (.inr (a.spin_pole hv hk hx hl hy)))
    exact .inr (.inl (a.speed_pole hv hk hx hl))
  exact .inr (.inr (.inl (a.tilt_pole hv hk hx)))

end QS.PressurePlace.Orbit
