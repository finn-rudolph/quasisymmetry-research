module

public import QS.Proofs.TransverseCenterPlane
public import QS.Proofs.TransverseCenterCubic
public import QS.Proofs.TransverseCenterExtra
public import QS.Proofs.TransverseCenterAlternatives
public import QS.Proofs.TransverseCenterMiddleHigh
public import QS.Proofs.TransverseCenterTransfer

/-! The normalized section in the V chart, with the finite
pressure tests as separate inputs. -/

@[expose] public section

namespace QS.RankTransverse.V.Fast.Angle

open QS.RankMixed.MixedArc

noncomputable section

variable [CharZero LField] {z : Jet LField} {J : LField}

theorem from_tests (h : Path z) (hj : J^2 = -1)
    (hs : z.orbit ≤ closure (pairBase J z.K z.G)) (a : Axis z J)
    (tests : ∀ u : Signed z, u.chart.Tests (u.D h)) : Center z J := by
  obtain ⟨u,χ,g⟩ := axis hj a
  let _ := u.finite
  have f := u.rules h
  obtain ⟨_,p⟩ := Chart.select (u.two h hj hs) u.cn f (tests u) g
  exact u.center h hj hs (u.val h) f.toBasic p

theorem Chart.Trace.multiplier {A : Type} [CommRing A] [Algebra ℂ A]
    {w : Chart A} {D : Derivation ℂ A A} {χ : A →ₐ[ℂ] ℂ}
    {K : Type} [Field K] [Algebra ℂ K] (p : Chart.Trace w D χ K)
    (mx : p.φ w.x ≠ 0) (my : p.φ w.y ≠ 0) (hv : p.slots.v ≠ 0)
    {d : ℂ} {v : A} (r : w.c*v = algebraMap ℂ A d * w.x^3 * w.y^2 * (1-w.t^2)) :
    d = 0 := by
  have t := p.varying (z := w.t) (by decide : 0 < 4) hv
  have mt : 1-p.φ w.t^2 ≠ 0 := by
    rw [sub_ne_zero]
    intro e
    rcases sq_eq_one_iff.mp e.symm with r|r
    · apply t 1
      rw [map_one,map_sub,map_one,r,sub_self]
    apply t (-1)
    rw [map_neg,map_one,map_sub,map_neg,map_one,r,sub_self]
  have g := congrArg p.φ r
  simp only [map_mul,map_sub,map_one,map_pow,p.c,zero_mul,p.φ.commutes] at g
  have j := (mul_eq_zero.mp g.symm).resolve_right mt
  have k := (mul_eq_zero.mp j).resolve_right (pow_ne_zero _ my)
  have l := (mul_eq_zero.mp k).resolve_right (pow_ne_zero _ mx)
  exact (algebraMap ℂ (PowerSeries K)).injective (l.trans (map_zero _).symm)

namespace Signed

variable {u : Signed z} {h : Path z}
  {K : Type} [Field K] [Algebra ℂ K] {χ : u.R →ₐ[ℂ] ℂ}
  (p : Chart.Trace u.chart (u.D h) χ K)

/-- Multiplication of W by c removes the pole. Thus a genuinely mixed
moving angular branch forces the constant multiplier to vanish. -/
theorem pole_zero (hx : p.φ u.chart.x ≠ 0) (hy : p.φ u.chart.y ≠ 0) (hv : p.slots.v ≠ 0) :
    M.pi z = 0 := by
  have mem : W z ∈ u.R := by
    simpa only [add_sub_cancel_right] using
      sub_mem (u.pole h).mem (u.chart.remainder (u.D h)).2
  let d : ℂ := 9*(z.c.e:ℂ)*z.c.j-36*z.c.higher 1 3
  have e : algebraMap ℂ LField d = M.pi z := by
    simp only [d,M.pi,map_sub,map_mul,map_ofNat,QS.PressurePlace.mapR]
  have r : u.chart.c * (⟨_,mem⟩ : u.R) =
      algebraMap ℂ u.R d * u.chart.x^3 * u.chart.y^2 * (1-u.chart.t^2) := by
    apply Subtype.ext
    change c z * W z = algebraMap ℂ LField d * x z^3 * y z^2 * (1-u.t^2)
    rw [e,W]
    linear_combination M.pi z*x z^3*y z*u.kscale h
  rw [← e,p.multiplier hx hy hv r,map_zero]

theorem mixed_zero (hx : p.slots.x ≠ 0) (hy : p.slots.y ≠ 0) (hv : p.slots.v ≠ 0) :
    M.pi z = 0 := by
  have mx := p.varying (z := u.chart.x) (by decide : 0 < 2) hx 0
  have my := p.varying (z := u.chart.y) (by decide : 0 < 2) hy 0
  rw [map_zero,sub_zero] at mx my
  exact pole_zero p mx my hv

/-- X158's two polynomial systems. -/
theorem mixed_fixed (g : u.chart.Star χ) (hv : p.slots.v = 0) :
    p.slots.x^8*p.slots.y^7 = 0 := sorry

theorem mixed_varying (g : u.chart.Star χ) (hv : p.slots.v ≠ 0)
    (hx : p.slots.x ≠ 0) (hy : p.slots.y ≠ 0) (hπ : M.pi z = 0) :
    p.slots.x^14*p.slots.y^2 = 0 := sorry

theorem mixed_products (g : u.chart.Star χ) : p.slots.Products :=
  ⟨mixed_fixed p g,fun hv hx hy => mixed_varying p g hv hx hy (mixed_zero p hx hy hv)⟩

/-- The two remaining axes with a nonzero first slot. -/
theorem tilt_slots (g : u.chart.Star χ) (hy : p.slots.y = 0) (hx : p.slots.x ≠ 0) :
    16*p.slots.a+p.slots.x^2 = 0 ∧ p.slots.v = 0 ∧ p.slots.b = 0 := sorry

theorem norm_slots (g : u.chart.Star χ) (hx : p.slots.x = 0) (hy : p.slots.y ≠ 0) :
    (16*p.slots.a+p.slots.y^2)^4 = 0 ∧ p.slots.v*p.slots.discr = 0 ∧
      (2*p.slots.b+p.slots.y)*p.slots.discr = 0 := sorry

theorem axis_products (g : u.chart.Star χ) : p.slots.Axes := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  have f := u.rules h
  have circ (x : p.slots.x = 0) (y : p.slots.y = 0) : p.Circle :=
    ⟨g,f,u.third h,p.moving_x f g x,p.atRate (n := 2) (p.dy f)
      (by norm_num [map_ofNat,g.x,g.a]) y⟩
  refine ⟨tilt_slots p g,norm_slots p g,?_,?_,?_⟩
  · intro x y b
    exact (circ x y).alternatives.resolve_right (fun k => b k.1)
  · intro x y b v
    rcases (circ x y).alternatives with ⟨_,e⟩|⟨_,e⟩
    · rw [b] at e
      exact (v (by linear_combination e/16)).elim
    exact e
  intro x y _ v
  rcases (circ x y).alternatives with ⟨a,_⟩|⟨_,a⟩
  · rw [a]; ring
  rw [a,v]; ring

/-- X153 L at H1, specialized to the corrected V rows. -/
theorem quadratic (h : Path z) {ψ : u.R →ₐ[ℂ] ℂ}
    (g : u.chart.HOne ψ) : u.chart.Quadratic ψ := sorry

theorem tilt
    (g : u.chart.Star χ) (hx : p.slots.x ≠ 0) (hy : p.slots.y = 0)
    (ha : 16*p.slots.a+p.slots.x^2 = 0) (hv : p.slots.v = 0)
    (hb : p.slots.b = 0) : False := by
  let _ := u.finite
  have f := u.rules h
  have t : p.φ u.chart.t = 1 := by
    have v : p.coeff 4 (u.chart.t-1) = 0 := by
      rw [p.sub,show p.coeff 4 1 = 0 by rw [Chart.Trace.coeff,map_one,
        PowerSeries.coeff_one,ite_eq_right (by decide)],sub_zero]
      exact hv
    have e := p.atRate (n := 4) (p.dt f) (by norm_num [map_ofNat,g.b,g.t]) v
    rwa [map_sub,map_one,sub_eq_zero] at e
  have y := p.atRate (n := 2) (p.dy f) (by norm_num [map_ofNat,g.x,g.a]) hy
  have r := p.tilt_match f g t y ha hb (p.tilt_pressure f (u.auxiliary h) g t y)
  obtain ⟨ψ,k⟩ := Chart.Trace.Tilt.point p r g hx
  exact k.exclude f u.cn (quadratic h k)

theorem extra
    (g : u.chart.Star χ) (hx : p.slots.x = 0) (hy : p.slots.y = 0)
    (hb : p.slots.b = 0) (hv : p.slots.v ≠ 0) (ha : p.slots.a = p.slots.v) : False := by
  have f := u.rules h
  have x := p.moving_x f g hx
  have y := p.atRate (n := 2) (p.dy f) (by norm_num [map_ofNat,g.x,g.a]) hy
  obtain ⟨a,b,s⟩ := p.extra_match f g x y (u.third h) hb ha
  let _ := u.finite
  have e : p.Isolated := ⟨x,y,a,b,s⟩
  exact e.exclude f (u.auxiliary h) u.cn g (p.varying (z := u.chart.t) (by decide : 0 < 4) hv)

/-- The first angular resonance forces the pole multiplier to vanish.
The sixth and seventh slots of M then suffice without N. -/
theorem middle_excluded (g : u.chart.Side χ 2) : False := by
  have x := p.middle_moving (u.rules h) (u.third h) g
  have f := section_rows p
  have mx := p.varying (z := u.chart.x) (by decide : 0 < 1) x 0
  rw [map_zero,sub_zero] at mx
  have my : p.φ u.chart.y ≠ 0 := by
    intro e
    have a := p.eval e
    rw [g.y] at a
    norm_num at a
  exact f.exclude_middle g x (no_pole p (pole_zero p mx my (f.moving g x)))

theorem right_x (g : u.chart.Side χ 3) : p.coeff 2 u.chart.x = 0 := sorry

theorem right_coefficients (g : u.chart.Side χ 3) :
    p.coeff 2 u.chart.x = 0 ∧ 51*p.coeff 2 u.chart.y^3 = 0 := by
  have f := u.rules h
  have x := right_x p g
  have hx := p.atRate (n := 2) (p.dx f) (by norm_num [Chart.rate,map_ofNat,g.x,g.a,g.b,g.t]) x
  have r : p.Right := ⟨g,f,hx,u.third h⟩
  exact ⟨x,by rw [r.cubic,mul_zero]⟩

theorem pressure (u : Signed z) (h : Path z) : u.chart.Pressure (u.D h) where
  third := u.third h
  products p g := ⟨mixed_products p g,axis_products p g⟩
  tilt p := tilt p
  extra p := extra p
  middle p g := (middle_excluded p g).elim
  right p := right_coefficients p

end Signed

end
end QS.RankTransverse.V.Fast.Angle
