module

public import QS.Proofs.TransverseCenterSectionRows
public import QS.Proofs.TransverseCenterCubic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! M through degree three at the middle site. The profile coefficient
is (2-e) in the two field equations. We keep it in the quartic as well. -/

@[expose] public section

namespace QS.RankTransverse.V.Fast.Angle.Chart.Trace

open QS.ParticularAlg.Fast.Branch.Signed

noncomputable section

variable {A : Type} [CommRing A] [Algebra ℂ A]
  {w : Chart A} {D : Derivation ℂ A A} {χ : A →ₐ[ℂ] ℂ}
  {K : Type} [Field K] [Algebra ℂ K] (p : Trace w D χ K)

theorem one_mul_slot (x y : A) :
    p.coeff 1 (x*y) = p.coeff 0 x*p.coeff 1 y+p.coeff 1 x*p.coeff 0 y := by
  have e : Finset.HasAntidiagonal.antidiagonal (1:ℕ) = {(0,1),(1,0)} := rfl
  simp [coeff,map_mul,PowerSeries.coeff_mul,e,Finset.sum_insert]

theorem two_mul_slot (x y : A) :
    p.coeff 2 (x*y) = p.coeff 0 x*p.coeff 2 y+p.coeff 1 x*p.coeff 1 y+
      p.coeff 2 x*p.coeff 0 y := by
  have e : Finset.HasAntidiagonal.antidiagonal (2:ℕ) = {(0,2),(1,1),(2,0)} := rfl
  simp [coeff,map_mul,PowerSeries.coeff_mul,e,Finset.sum_insert,add_assoc]

theorem three_mul_slot (x y : A) :
    p.coeff 3 (x*y) = p.coeff 0 x*p.coeff 3 y+p.coeff 1 x*p.coeff 2 y+
      p.coeff 2 x*p.coeff 1 y+p.coeff 3 x*p.coeff 0 y := by
  have e : Finset.HasAntidiagonal.antidiagonal (3:ℕ) = {(0,3),(1,2),(2,1),(3,0)} := rfl
  simp [coeff,map_mul,PowerSeries.coeff_mul,e,Finset.sum_insert,add_assoc]

theorem deriv_slot (n : ℕ) (u : A) :
    p.coeff n (D u) = (n:K)*p.coeff n u := p.deriv u n

theorem scalar_slot (k : ℂ) (i : ℕ) (hi : 0 < i) :
    p.coeff i (algebraMap ℂ A k) = 0 := by
  rw [coeff,p.φ.commutes,PowerSeries.algebraMap_apply,PowerSeries.coeff_C,ite_eq_right hi.ne']

include p in
theorem zero_deriv (u : A) : χ (D u) = 0 := by
  apply (algebraMap ℂ K).injective
  rw [← p.base,p.deriv_slot,Nat.cast_zero,zero_mul,map_zero]

variable {p} {e k r : ℂ}

namespace Section

variable (q : p.Section e k r) (g : w.Side χ 2)

include q in
theorem field (n : ℕ) :
    p.coeff n (D w.x) = p.coeff n ((w.x-w.rate)*w.x) ∧
    p.coeff n (8*D w.a+qForm w.x w.t w.a w.b w.y (algebraMap ℂ A (2-e))) = 0 ∧
    p.coeff n (D w.b) = p.coeff n (w.s-w.rate*w.b) ∧
    p.coeff n (24*D w.s+sForm w.x w.t w.a w.b w.s w.y (algebraMap ℂ A (2-e)) (D w.a)) = 0 ∧
    p.coeff n (D w.y) = p.coeff n (2*(1-w.x-w.a)*w.y) := by
  unfold coeff
  rw [p.dx q.rules,map_mul p.φ (w.x-w.rate),q.rules.db,q.rules.dy,
    p.boundary q.q,p.boundary q.s,map_zero]
  exact ⟨rfl,rfl,rfl,rfl,rfl⟩

include q g

theorem t (i : ℕ) (hi : 0 < i) (lt : i < 4) : p.coeff i w.t = 0 := by
  have a := p.below (m := 4) (p.dt q.rules) (by norm_num [map_ofNat,g.t,g.b]) i lt
  rwa [p.sub,p.unit hi,sub_zero] at a

