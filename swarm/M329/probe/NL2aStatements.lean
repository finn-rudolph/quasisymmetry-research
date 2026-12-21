module

public import QS.Defs.PressureClock
public import QS.Defs.PressureArc

/-! M329 probe (not for the tree): NL2a's four statement drafts against copies of X325's D1, D2 (29e70de)
and 26C. The copies live in the namespace `M329` so that nothing clashes with a later tree. -/

@[expose] public section

namespace M329

open QS QS.Pressure

/-- Copy of X325's D1. -/
def HasConicTypeOn (d : PressureData) (J : Set ℝ) (a A ω l₀ : ℝ) : Prop :=
  (a = 1 ∨ a = 2 ∨ a = 4 / 3) ∧ 1 < A ∧ ω ≠ 0 ∧ d.profiles.n = a * ω ∧
    ∀ l ∈ J,
      d.kSq l = A + Real.sqrt (A ^ 2 - 1) * Real.cos (2 * ω * (l - l₀)) ∧
      d.σ l = (deriv d.k l / d.k l) / ω ∧
      d.τ l = d.profiles.I₂ + (1 - a) * A * ω - ω / d.kSq l

/-- Copy of X325's D2. -/
def HasLowerWaveOn (d : PressureData) (J : Set ℝ) (a A ω U V : ℝ) : Prop :=
  let ξ := fun l => d.kSq l - A
  let η := fun l => -(d.k l * deriv d.k l) / ω
  let wave := fun (j m : ℕ) (x y : ℝ → ℝ) =>
    ∀ l ∈ J, d.modes.a j m l = U * x l - V * y l ∧
      d.modes.b j m l = V * x l + U * y l
  d.modes.AbsentOn J 1 1 ∧
    ((a = 1 ∧ wave 2 2 ξ η ∧ d.modes.AbsentOn J 3 1 ∧ d.modes.AbsentOn J 3 3) ∨
     (a = 2 ∧ d.modes.AbsentOn J 2 2 ∧ wave 3 1 ξ η ∧ d.modes.AbsentOn J 3 3) ∨
     (a = 4 / 3 ∧ d.modes.AbsentOn J 2 2 ∧ d.modes.AbsentOn J 3 1 ∧
       wave 3 3 (fun l => ξ l ^ 2 - η l ^ 2) (fun l => 2 * ξ l * η l)))

/-- Copy of X325's 26C. -/
def ThirdSpeedExclusion : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    d.profiles.j₂ = 0 → ∀ A ω l₀ U V : ℝ, HasConicTypeOn d J (4 / 3) A ω l₀ →
      HasLowerWaveOn d J (4 / 3) A ω U V → 0 < U ^ 2 + V ^ 2 → ¬ Pressure.P5 d J

/-- 25E. -/
def EarlyPairConic : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.CompatibleOn J →
    ∀ s ∈ J, TaylorRowsThrough d s 3 → d.ActiveThroughAt s 2 →
      IsAlgebraic (d.clockField s) (taylorAt d.k s) →
        ¬d.modes.ActiveAt s 1 1 ∧ ¬d.modes.ActiveAt s 3 3 ∧
          taylorAt d.pD s = 0 ∧ taylorAt d.Yc s = 0

/-- 25C, on 20's subarc. -/
def CubicPairConic : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    d.CompatibleOn J → d.AnalyticOn J → (∀ l ∈ J, deriv d.k l ≠ 0) →
    ((∀ l ∈ J, 0 < d.Gc l) ∨ (∀ l ∈ J, d.Gc l = 0)) → (∀ s ∈ J, d.LowerAlgebraicAt s) →
    d.ParticularThrough J 2 → Pressure.P5 d J → ¬d.ParticularThrough J 3 →
      ∃ a A ω l₀ U V : ℝ, (a = 2 ∨ a = 4 / 3) ∧ HasConicTypeOn d J a A ω l₀ ∧
        HasLowerWaveOn d J a A ω U V ∧ 0 < U ^ 2 + V ^ 2

/-- 26′. -/
def CubicFirstConic : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    d.CompatibleOn J → d.ParticularThrough J 2 → Pressure.P5 d J → ¬d.ParticularThrough J 3 →
      d.modes.AbsentOn J 3 3 ∧
        ∃ I ⊆ J, I.Nonempty ∧ IsOpen I ∧ IsPreconnected I ∧ (∀ l ∈ I, deriv d.k l ≠ 0) ∧
          ∃ A ω l₀ U V : ℝ, HasConicTypeOn d I 2 A ω l₀ ∧ HasLowerWaveOn d I 2 A ω U V ∧
            0 < U ^ 2 + V ^ 2

/-- 25F, the frequency filter on an interval with a conic. -/
def ConicCubicFrequency : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    ∀ a A ω l₀ : ℝ, HasConicTypeOn d J a A ω l₀ →
      d.modes.AbsentOn J 1 1 → (a ≠ 1 → d.modes.AbsentOn J 2 2) →
      (∀ l ∈ J, Pressure.C d 4 3 l = 0) →
        (a ≠ 2 → d.modes.AbsentOn J 3 1) ∧ (a = 1 → d.modes.AbsentOn J 3 3)

/-- The 4/3 branch of 25C meets 26C on the same J; only j₂ = 0 is supplied by the caller. -/
example (h26C : ThirdSpeedExclusion) (h25C : CubicPairConic) {d : PressureData} {J : Set ℝ}
    (hne : J.Nonempty) (hj : IsPreconnected J) (hr : d.RegularOn J) (hc : d.CompatibleOn J)
    (han : d.AnalyticOn J) (hk : ∀ l ∈ J, deriv d.k l ≠ 0)
    (hg : (∀ l ∈ J, 0 < d.Gc l) ∨ (∀ l ∈ J, d.Gc l = 0)) (hl : ∀ s ∈ J, d.LowerAlgebraicAt s)
    (hp : d.ParticularThrough J 2) (h5 : Pressure.P5 d J) (h3 : ¬d.ParticularThrough J 3)
    (hj₂ : d.profiles.j₂ = 0) :
    ∃ A ω l₀ U V : ℝ, HasConicTypeOn d J 2 A ω l₀ ∧ HasLowerWaveOn d J 2 A ω U V ∧
      0 < U ^ 2 + V ^ 2 := by
  obtain ⟨a, A, ω, l₀, U, V, ha, hcon, hw, hpos⟩ := h25C d J hne hj hr hc han hk hg hl hp h5 h3
  rcases ha with rfl | rfl
  · exact ⟨A, ω, l₀, U, V, hcon, hw, hpos⟩
  · exact (h26C d J hne hj hr hj₂ A ω l₀ U V hcon hw hpos h5).elim

/-- E's use of 25E at one center gives values, by coefficient zero. -/
example (h25E : EarlyPairConic) {d : PressureData} {J : Set ℝ} (hr : d.RegularOn J)
    (hc : d.CompatibleOn J) {s : ℝ} (hs : s ∈ J) (h : TaylorRowsThrough d s 3)
    (ha : d.ActiveThroughAt s 2) (hk : IsAlgebraic (d.clockField s) (taylorAt d.k s)) :
    (taylorAt d.pD s).coeff 0 = 0 := by
  rw [(h25E d J hr hc s hs h ha hk).2.2.1]
  simp

end M329
