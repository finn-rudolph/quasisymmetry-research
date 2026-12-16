module

public import QS.Proofs.TransverseCenterCircle
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Scalar recurrences on x = Y = 0. Only the slots of u at one,
and a,v at two, are free. The normalized g slot at two is recovered
from the pressure equation. -/

@[expose] public section

namespace QS.RankTransverse.V.Fast.Angle.Chart.Trace

noncomputable section

variable {A : Type} [CommRing A] [Algebra ℂ A]
  {w : Chart A} {D : Derivation ℂ A A} {χ : A →ₐ[ℂ] ℂ}
  {K : Type} [Field K] [Algebra ℂ K] {p : Trace w D χ K}

theorem cross_next (n : ℕ) (f : ℕ → K) (hn : 0 < n) :
    ∑ i ∈ Finset.range n, f i = (∑ i ∈ Finset.range (n-1), f i) + f (n-1) := by
  simpa only [Nat.sub_add_cancel hn] using Finset.sum_range_succ f (n-1)

namespace Circle

variable (q : p.Circle)

include q

theorem prod (x y : A) (hx : χ x = 0) (hy : χ y = 0) :
    p.series (x*y) = cross (p.series x) (p.series y) :=
  p.convolution (p.star_odd q.star q.laws q.x) x y hx hy

theorem u₀ : χ w.deltaU = 0 := by norm_num [deltaU,q.star.b,q.star.t,map_ofNat]
theorem v₀ : χ w.deltaV = 0 := by norm_num [deltaV,q.star.t]
theorem g₀ : χ w.deltaG = 0 := by norm_num [deltaG,q.star.s,q.star.a,q.star.b,map_ofNat]
theorem z₀ : χ w.deltaZ = 0 := by norm_num [q.z,q.star.b,q.star.t,map_ofNat]

theorem z_slot (n : ℕ) :
    p.series w.deltaZ n = p.series w.deltaU n+4*p.series w.deltaV n+
      cross (p.series w.deltaU) (p.series w.deltaV) n+
      2*cross (p.series w.deltaV) (p.series w.deltaV) n := by
  rw [deltaZ,p.series_add,p.series_scale,p.series_add,p.series_add,p.series_scale,
    q.prod _ _ q.u₀ q.v₀,q.prod _ _ q.v₀ q.v₀]

theorem u_slot (n : ℕ) (hn : 1 < n) :
    p.series w.deltaU n = (p.series w.deltaG n-6*p.series w.a n+
      cross (p.series w.deltaZ) (p.series w.deltaU) n-
      3*cross (p.series w.a) (fun i => p.series w.deltaU i+2*p.series w.deltaV i) n) /
      (2*(n:K)-2) := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  have nz : 2*(n:K)-2 ≠ 0 := sub_ne_zero.mpr (by exact_mod_cast (show 2*n ≠ 2 by omega))
  apply (eq_div_iff nz).mpr
  have e := p.series_deriv _ _ q.du n
  rw [p.series_sub,p.series_add,p.series_sub,p.series_add,p.series_scale,p.series_scale,
    p.series_scale,q.prod _ _ q.z₀ q.u₀,
    q.prod _ _ q.star.a (by simp [q.u₀,q.v₀]),p.series_add,p.series_scale] at e
  linear_combination e

theorem step (n : ℕ) (hn : 2 < n) :
    p.series w.a n =
      cross (fun i => p.series w.deltaZ i-3*p.series w.a i) (p.series w.a) n/(2*(n:K)-4) ∧
    p.series w.deltaG n =
      cross (fun i => 2*p.series w.deltaZ i-4*p.series w.a i) (p.series w.deltaG) n/
        (2*(n:K)-4) ∧
    p.series w.deltaV n =
      cross (fun i => p.series w.deltaZ i+p.series w.deltaU i+2*p.series w.deltaV i)
        (p.series w.deltaV) n/(2*(n:K)-4) := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  have nz : 2*(n:K)-4 ≠ 0 := sub_ne_zero.mpr (by exact_mod_cast (show 2*n ≠ 4 by omega))
  have a := p.series_deriv _ _ q.da n
  have g := p.series_deriv _ _ q.dg n
  have v := p.series_deriv _ _ q.dv n
  rw [p.series_add,p.series_scale,q.prod _ _ (by simp [q.z₀,q.star.a]) q.star.a,p.series_sub,
    p.series_scale] at a
  rw [p.series_add,p.series_scale,q.prod _ _ (by simp [q.z₀,q.star.a]) q.g₀,p.series_sub,
    p.series_scale,p.series_scale] at g
  rw [p.series_add,p.series_scale,q.prod _ _ (by simp [q.z₀,q.u₀,q.v₀]) q.v₀,p.series_add,
    p.series_add,p.series_scale] at v
  exact ⟨(eq_div_iff nz).mpr (by linear_combination a),
    (eq_div_iff nz).mpr (by linear_combination g),(eq_div_iff nz).mpr (by linear_combination v)⟩

theorem start :
    p.series w.a 1 = 0 ∧ p.series w.deltaV 1 = 0 ∧ p.series w.deltaG 1 = 0 ∧
    p.series w.a 2 = p.slots.a ∧ p.series w.deltaV 2 = p.slots.v ∧
    p.series w.deltaG 2 = 4*p.slots.v-p.series w.deltaU 1^2-4*p.slots.a ∧
    p.series w.deltaU 2 = -5*p.slots.a+2*p.slots.v := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  obtain ⟨a,t,g,_,v,j⟩ := q.init
  have m : p.series w.a 2 = p.slots.a := rfl
  refine ⟨a,t,g,m,v,j,?_⟩
  have e := q.u_slot 2 (by decide)
  simp (disch := decide) only [a,t,g,v,j,m,q.z_slot,cross,cross_next,
    Finset.sum_range_zero,Nat.reduceSub,Nat.reduceAdd,Nat.cast_ofNat] at e
  linear_combination e

theorem h₀ : χ w.deltaH = 0 := by
  simp [deltaH,q.star.a,q.u₀,q.v₀,q.g₀]

theorem compare (n : ℕ) :
    (2*(n:K)-12)*p.series w.deltaH n =
    cross (fun i => 4*p.series w.deltaZ i-6*p.series w.a i) (p.series w.deltaH) n := by
  have e := p.series_deriv _ _ q.dh n
  rw [p.series_add,p.series_scale,q.prod _ _ (by simp [q.z₀,q.star.a]) q.h₀,p.series_sub,
    p.series_scale,p.series_scale] at e
  linear_combination e

theorem h_low (n : ℕ) (hn : n < 6) : p.series w.deltaH n = 0 := by
  have e := p.axis q.x q.third
  rw [map_sub,map_mul,sub_eq_zero] at e
  have h := p.below (m := 12) e
    (by norm_num [speedP,rate,map_ofNat,q.star.a,q.star.b,q.star.t]) (2*n) (by omega)
  rw [coeff,q.h,PowerSeries.coeff_ofNat_mul] at h
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  exact (mul_eq_zero.mp h).resolve_left (by norm_num)

end Circle
end
end QS.RankTransverse.V.Fast.Angle.Chart.Trace
