module

public import QS.Proofs.AlgFastBranchPaths
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The scalar implications of the ideal memberships at the star.
No nonzero slot is set equal to one in these statements. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed

noncomputable section

variable {K : Type} [Field K] [Algebra ℂ K]

structure Slots (K : Type) where
  x : K
  y : K
  b : K
  v : K
  a : K

namespace Slots

variable (l : Slots K)

def discr := 16*l.v - l.b*(l.b+l.y)

structure Products : Prop where
  pure : l.v = 0 → l.x^8*l.y^7 = 0
  mixed : l.v ≠ 0 → l.x ≠ 0 → l.y ≠ 0 → l.x^14*l.y^2 = 0

structure Axes : Prop where
  tilt : l.y = 0 → l.x ≠ 0 → 16*l.a+l.x^2 = 0 ∧ l.v = 0 ∧ l.b = 0
  norm : l.x = 0 → l.y ≠ 0 →
    (16*l.a+l.y^2)^4 = 0 ∧ l.v*l.discr = 0 ∧ (2*l.b+l.y)*l.discr = 0
  conic : l.x = 0 → l.y = 0 → l.b ≠ 0 → l.a = 0 ∧ 16*l.v-l.b^2 = 0
  extra : l.x = 0 → l.y = 0 → l.b = 0 → l.v ≠ 0 → l.a = l.v
  last : l.x = 0 → l.y = 0 → l.b = 0 → l.v = 0 → 240*l.a^2 = 0

inductive Choice : Prop
  | tilt : l.x ≠ 0 → l.y = 0 → 16*l.a+l.x^2 = 0 → l.v = 0 → l.b = 0 → Choice
  | graph : l.x = 0 → l.y ≠ 0 → 16*l.a+l.y^2 = 0 → l.v ≠ 0 → l.discr = 0 → Choice
  | line (θ : ℂ) : l.x = 0 → l.y ≠ 0 → 16*l.a+l.y^2 = 0 → l.v = 0 →
      (θ = 1 ∨ θ = 0 ∨ θ = -1) → 2*l.b+(1+algebraMap ℂ K θ)*l.y = 0 → Choice
  | circle : l.x = 0 → l.y = 0 → l.b ≠ 0 → l.a = 0 → 16*l.v-l.b^2 = 0 → Choice
  | extra : l.x = 0 → l.y = 0 → l.b = 0 → l.v ≠ 0 → l.a = l.v → Choice
  | zero : l.x = 0 → l.y = 0 → l.b = 0 → l.v = 0 → l.a = 0 → Choice

theorem choose (p : l.Products) (q : l.Axes) : l.Choice := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  by_cases hx : l.x = 0
  · by_cases hy : l.y = 0
    · by_cases hb : l.b = 0
      · by_cases hv : l.v = 0
        · have ha := q.last hx hy hb hv
          exact .zero hx hy hb hv (eq_zero_of_pow_eq_zero
            ((mul_eq_zero.mp ha).resolve_left (by norm_num)))
        exact .extra hx hy hb hv (q.extra hx hy hb hv)
      exact .circle hx hy hb (q.conic hx hy hb).1 (q.conic hx hy hb).2
    obtain ⟨ha,hb,hv⟩ := q.norm hx hy
    have he := eq_zero_of_pow_eq_zero ha
    by_cases h : l.v = 0
    · rcases mul_eq_zero.mp hv with hh|hd
      · refine .line 0 hx hy he h (.inr (.inl rfl)) ?_
        rw [map_zero]; linear_combination hh
      rw [discr,h,mul_zero,zero_sub,neg_eq_zero] at hd
      rcases mul_eq_zero.mp hd with h₀|h₁
      · refine .line (-1) hx hy he h (.inr (.inr rfl)) ?_
        rw [map_neg,map_one,h₀]; ring
      refine .line 1 hx hy he h (.inl rfl) ?_
      rw [map_one]; linear_combination 2*h₁
    exact .graph hx hy he h ((mul_eq_zero.mp hb).resolve_left h)
  have hy : l.y = 0 := by
    by_contra hn
    by_cases hv : l.v = 0
    · exact mul_ne_zero (pow_ne_zero _ hx) (pow_ne_zero _ hn) (p.pure hv)
    exact mul_ne_zero (pow_ne_zero _ hx) (pow_ne_zero _ hn) (p.mixed hv hx hn)
  obtain ⟨ha,hv,hb⟩ := q.tilt hy hx
  exact .tilt hx hy ha hv hb

end Slots

variable {w : Polar} {u : Signed w} {χ : u.horizon →ₐ[ℂ] ℂ} {h : u.Regular} {N : Germ}

def Path.slots (p : Path h χ N K) : Slots K :=
  ⟨p.coeff 2 u.x₀,p.coeff 2 u.y₀,p.coeff 2 u.s₀,p.coeff 4 u.t₀,p.coeff 4 u.a₀⟩

end

end QS.ParticularAlg.Fast.Branch.Signed
