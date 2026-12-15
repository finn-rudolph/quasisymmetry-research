module

public import QS.Proofs.ParticularPlaceFast
public import QS.Lib.ParticularPlaceQuadraticApply

/-! Local obligations at poles of k. -/

public section

namespace QS.PressurePlace.Orbit

open scoped WithZero

variable {d : PressureData} {U : Set ℝ} {s : ℝ} (a : Orbit d U s)
  {v : Valuation (d.germField s) ℤᵐ⁰}

include a

open Pole

/-- Remaining rows at sublinear and linear tilt. These
are the exclusions and shifts of X151 H, I and K on the normalized jet. -/
theorem tilt_edge (hv : IsPlace v) (hk : 1 < v (d.coord s 0)) {b : ℚ} {g : ℂ}
    (L : High a.curve v (d.germX s) (d.coord s 2) (d.coord s 2 - d.germX s)⁻¹ b)
    (hb : 0 < b) (hs : b ≤ 1)
    (hy : v (d.coord s 3) ≤ max (v (d.coord s 0)) (v (d.germX s)))
    (hg : HasLimit v ((d.coord s 0)⁻¹ ^ 2 * (d.coord s 2 ^ 2 + d.coord s 3 ^ 2)) g)
    (he : (b : ℂ) * dCoef d.profiles = 4 * (b + 4 : ℂ) * g + 4 * (b + 1 : ℂ)) :
    b = 1 ∧ v (d.coord s 3) ≤ 1 ∧
      TiltProfile (delta d.profiles) (dCoef d.profiles) (Hcoef d.profiles)
        (Ccoef d.profiles) (g / 4) := sorry

theorem tilt_pole (hv : IsPlace v) (hk : 1 < v (d.coord s 0)) (hx : 1 < v (d.germX s)) :
    ∃ y, Lin d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) y := by
  let b := ord v (d.germX s) / ord v (d.coord s 0)
  have hb : 0 < b := div_pos_of_neg_of_neg ((ord_neg (pole_ne hx)).mpr hx)
    ((ord_neg (pole_ne hk)).mpr hk)
  have hh := (reg_pow ((limit_inv_pole hk).reg hv) 2).trans_lt hx
  have hq := (Face.raw_germ a.reg a.mem a.part a.rows.1 a.curve).1
  have hm := Rows.m_germ a.reg a.mem a.part a.rows.1 a.curve
  have L := high_limit a.motion (u := Rows.constants d s) rfl a.q hq a.c a.nonzero hv
    (.inr hk) hx hh (.inr hb) rfl
  have hs := L.linear_bound a.motion a.q hq a.c hm a.constants_inverse a.n_identity a.nonzero hk
  have hy := L.spin_bound a.motion a.q a.c a.nonzero (ord_ne_of_pole hk)
  obtain ⟨g, hg, he⟩ := L.relation a.motion a.q a.c a.nonzero hk hb
  obtain ⟨h1, hY, ht⟩ := a.tilt_edge hv hk L hb hs hy hg he
  exact ⟨g / 4, ht, hY, L.linear hk hY h1 hg⟩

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
