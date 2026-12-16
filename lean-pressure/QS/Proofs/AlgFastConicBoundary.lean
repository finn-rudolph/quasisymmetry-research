module

public import QS.Proofs.AlgFastConicFinite
import Mathlib.Tactic.LinearCombination

/-! Change pivots on the actual residue to read the vertical
line and the two isolated axes, including the point on the pure
beta axis. -/

@[expose] public section

namespace QS.Conic20

open ParticularAlg ParticularAlg.Fast.Branch IndependentClock

noncomputable section

namespace View

variable {R : Subalgebra ℂ Germ} {L : Type} [Field L] [Algebra ℂ L]
  {π : R.toSubring →+* L} {e : Germ} {y : ℕ → L} {w : Polar}
  {v : Place w.k w.G} (q : View π w e y) (c : Centre v.V π)

omit [Algebra ℂ L] in
private theorem active (hn : ∃ i ∈ Slice.weights, y i = 1) :
    y 4 ≠ 0 ∨ y 5 ≠ 0 ∨ y 12 ≠ 0 ∨ y 40 ≠ 0 ∨ y 41 ≠ 0 := by
  by_contra! h
  obtain ⟨hx,hp,ht,ha,hb⟩ := h
  simp [Slice.weights,hx,hp,ht,ha,hb] at hn

private theorem linear {z : Germ} {i j : ℕ} (hz : y i = 0)
    {r : Germ} (h : Seen π (r⁻¹*z) (Slice.chart y j i)) (c : Centre v.V π) :
    v.Small (z/r) := by
  rw [div_eq_inv_mul]
  exact h.vanish c (by simp only [Slice.chart,hz,mul_zero])

private theorem quadratic {z r : Germ} {j : ℕ} (hz : y 42 = 0)
    (h : Seen π (r⁻¹^2*z) (Slice.chart y j 42)) (c : Centre v.V π) :
    v.Small (z/r^2) := by
  rw [div_eq_inv_mul,← inv_pow]
  exact h.vanish c (by simp only [Slice.chart,hz,mul_zero])

include q c

theorem vertical_at {r : Germ} {j : ℕ} (hr : Seen π (e*r) (y j)) (hn : y j ≠ 0)
    (g : Shell.VerticalCone y) : Vertical w v r := by
  obtain ⟨hx,hp,ht,hs⟩ := g
  obtain ⟨hn',u⟩ := q.pivot hr hn
  refine ⟨hn',u.zero.vanish c rfl,linear hx u.x c,linear ht u.t c,linear hp u.p c,
    ?_,?_,?_,?_⟩
  · rw [div_eq_inv_mul]; exact u.a.mem c
  · rw [div_eq_inv_mul]; exact u.b.mem c
  · rw [div_eq_inv_mul,← inv_pow]; exact u.s.mem c
  rw [div_eq_inv_mul,div_eq_inv_mul,← inv_pow]
  apply ((u.s.pow 2).add ((Seen.four π).mul (u.a.pow 4))).vanish c
  change ((y j)⁻¹^2*y 42)^2+4*((y j)⁻¹^1*y 40)^4 = 0
  linear_combination (y j)⁻¹^4*hs

theorem vertical (hn : ∃ i ∈ Slice.weights, y i = 1) (g : Shell.VerticalCone y) :
    Face w v := by
  by_cases ha : y 40 ≠ 0
  · exact .alpha (q.vertical_at c q.a ha g)
  have he := not_not.mp ha
  have hb := (((active hn).resolve_left (not_not.mpr g.1)).resolve_left
    (not_not.mpr g.2.1)).resolve_left (not_not.mpr g.2.2.1)
  have hu := hb.resolve_left ha
  exact .beta (q.vertical_at c q.b hu g) (linear he (q.pivot q.b hu).2.a c)

theorem tilt (hn : ∃ i ∈ Slice.weights, y i = 1)
    (hp : y 5 = 0) (ht : y 12 = 0) (ha : y 40 = 0) (hb : y 41 = 0)
    (hs : y 42 = 0) : Face w v := by
  have hx : y 4 ≠ 0 := by
    simpa [hp,ht,ha,hb] using active hn
  obtain ⟨hn',u⟩ := q.pivot q.x hx
  exact .tilt ⟨hn',u.zero.vanish c rfl,linear ht u.t c,linear hp u.p c,linear ha u.a c,
    linear hb u.b c,quadratic hs u.s c⟩

theorem isolated (hn : ∃ i ∈ Slice.weights, y i = 1)
    (hp : y 5 = 0) (hx : y 4 = 0) (ha : y 40 = 0) (hb : y 41 = 0)
    (hs : y 42 = 0) : Face w v := by
  have ht : y 12 ≠ 0 := by
    simpa [hp,hx,ha,hb] using active hn
  obtain ⟨hn',u⟩ := q.pivot q.t ht
  exact .isolated ⟨hn',u.zero.vanish c rfl,linear hx u.x c,linear hp u.p c,linear ha u.a c,
    linear hb u.b c,quadratic hs u.s c⟩

theorem iso [CharZero L] (hn : ∃ i ∈ Slice.weights, y i = 1) (g : Shell.IsotropicCone y) :
    Face w v := by
  by_cases hp : y 5 ≠ 0
  · exact (q.ratios c hp).isotropic c hp g
  have he := not_not.mp hp
  obtain ⟨j,hj,ht,hb,ha,hs⟩ := g
  rw [he,mul_zero,add_zero] at ht
  rw [he,mul_zero,add_zero,mul_zero,add_zero] at ha
  rcases mul_eq_zero.mp ha with hx|ha
  · refine q.vertical c hn ⟨hx,he,ht,?_⟩
    rw [hx,he] at hs
    have hh : y 42 = -2*j*y 40^2 := by linear_combination hs/2
    rw [hh]
    linear_combination 4*y 40^4*hj
  rw [ha,he] at hb hs
  exact q.tilt c hn he ht ha (by linear_combination hb) (by linear_combination hs/2)

end View
end

end QS.Conic20
