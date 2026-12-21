module

public import QS.Defs.PressureConic
public import Mathlib.Algebra.Polynomial.Eval.Defs

@[expose] public section

namespace QS.Pressure

noncomputable section

structure ConicExpansion (d : PressureData) (J : Set ℝ) (ω : ℝ) (F : ℝ → ℝ) where
  p : Polynomial ℝ
  q : Polynomial ℝ
  holds : ∀ l ∈ J, d.kSq l ^ 10 * F l =
    p.eval (d.kSq l) + (-(d.k l * deriv d.k l) / ω) * q.eval (d.kSq l)

structure FifthSlots (d : PressureData) (J : Set ℝ) (ω : ℝ) where
  q₅ : ConicExpansion d J ω (Q d 5)
  c₅₂ : ConicExpansion d J ω (C d 5 2)
  c₅₃ : ConicExpansion d J ω (C d 5 3)

namespace FifthSlots

variable {d : PressureData} {J : Set ℝ} {ω : ℝ}

def H (t : FifthSlots d J ω) : ℝ :=
  t.q₅.p.coeff 8

def L (t : FifthSlots d J ω) (A : ℝ) : ℝ :=
  t.q₅.p.coeff 10 - 2 * ω * t.c₅₂.p.coeff 10 + 4 / 3 * A * ω * t.c₅₂.p.coeff 11 +
    4 * A * ω * t.c₅₃.q.coeff 10 + 8 / 3 * (3 * A ^ 2 + 1) * ω * t.c₅₂.p.coeff 12

def B (t : FifthSlots d J ω) (A : ℝ) : ℝ :=
  t.c₅₂.p.coeff 12 - (5 * A ^ 2 + 1) * t.c₅₂.p.coeff 14

end FifthSlots

def Pi (d : PressureData) (J : Set ℝ) : Prop :=
  ∀ S ⊆ J, S.Nonempty → IsPreconnected S → d.RegularOn S →
    ∀ a A ω l₀ U V : ℝ, d.HasConicOn S a A ω l₀ → d.HasLowerWaveOn S a A ω U V →
      ∀ t : FifthSlots d S ω, (a = 1 → t.H = 0 ∧ t.L A = 0) ∧ (a = 2 → t.B A = 0)

end

end QS.Pressure
