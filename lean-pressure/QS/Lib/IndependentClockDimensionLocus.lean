module

public import QS.Lib.IndependentClockDimensionTangent
public import QS.Lib.IndependentClockDimensionAngular
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/-! The two outstanding H1 comparisons only require the polar
flow at a refined place of a differential field. No analytic germ,
projective dimension, or constraint on the speed of approach to
the phase zero enters these hypotheses. -/

@[expose] public section

namespace QS.IndependentClock.Horizon

open ActiveClock ActiveClock.Polar

variable {K : Type*} [Field K] {D : Derivation ℤ K K} {x : ℕ → K}
  {V : ValuationSubring K} {r : K}

structure Locus (D : Derivation ℤ K K) (x : ℕ → K) (V : ValuationSubring K) : Prop where
  orbit : Orbit x D
  constants : ∀ t, D t = 0 → t ∈ V
  tilt : x 4 ≠ 0
  ratio : u x-1 ∈ V.nonunits
  inverse : (x 0)⁻¹ ∈ V.nonunits
  high : x 0^2*c x ∈ V.nonunits
  zero : x 19 ∈ V.nonunits
  first : x 20 ∈ V
  second : x 21 ∈ V
  last : x 22 ∈ V

variable [CharZero K]

theorem incompatible {z : K}
    (h : 168096940864*z^2 + 480201974100*z + 235197037281 = 0)
    (g : 227240713397184*z^2 + 649687482039196*z + 318167615745387 = 0) : False := by
  have h₁ : z*1391235612558093143296 = -572817939901131427776 := by
    linear_combination 2626514701*g-3550636146831*h
  have he := (eq_div_iff (by norm_num : (1391235612558093143296:K) ≠ 0)).mpr h₁
  rw [he] at h
  norm_num at h

/-- X153, lifts H1 normal rank, and X165, norm §1. When the y
component of a limiting direction vanishes, the four columns of
the unforced principal linearization in A,B,S,G have full rank.
Here c/r is already small by the conic equation. -/
theorem h1_tangent (p : Locus D x V) (l : Direction V x r)
    (hy : y x/r ∈ V.nonunits) :
    A x/r ∈ V.nonunits ∧ B x/r ∈ V.nonunits ∧ S x/r ∈ V.nonunits ∧
      G x/r ∈ V.nonunits := sorry

/-- X165, norm §1, phase zero and X153, lifts H1. The first two
projected quadratic constraints after removing the linear columns.
The projection must cancel the forced linear term before passing
to the limiting phase, including when u merely tends to 1. -/
theorem h1_quadratic (p : Locus D x V) (l : Direction V x r)
    (hy : y x/r ∉ V.nonunits) :
    let z := Conic.d x
    168096940864*z^2 + 480201974100*z + 235197037281 = 0 ∧
    227240713397184*z^2 + 649687482039196*z + 318167615745387 = 0 := sorry

theorem exclude (p : Locus D x V) (l : Direction V x r) : False := by
  by_cases hy : y x/r ∈ V.nonunits
  · obtain ⟨ha,hb,hs,hg⟩ := h1_tangent p l hy
    exact l.nonzero hy ha hb hs hg
  obtain ⟨h₁,h₂⟩ := h1_quadratic p l hy
  exact incompatible h₁ h₂

end QS.IndependentClock.Horizon
