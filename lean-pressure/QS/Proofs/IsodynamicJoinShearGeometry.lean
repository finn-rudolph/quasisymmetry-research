module

public import QS.Defs.FamilyTranslation
public import QS.Proofs.IsodynamicJoinShearAlgebra

/-! Geometric part of J2 (`QS.IsodynamicJoinShear`): what the field near the join gives in numbers.

The inputs are the setting of J2 and the J1 numbers (`QS.IsodynamicJoinGeometry`): the coefficient
`w` of `B × Z = w ∇s`, the force coefficient `P`, the pairing `A`, the strength `F₀`, the first
integral `K`, and the roots `x₀ < 0 < a < b` of the cubic `c`, with `x(S₀) = [a, b]`.

* `meridian_closure`: closure of the meridian, M280 B4.5_J1 J1.6.4, in the variable `t`.
* `shear_transfer`: M286 `J2_leanready.md` §§1–4 and 7 (L0, Lemma Cl, Steps A–C, Lemma FV,
  7.1–7.5, C.4 in the variable `t`). The shear `c₁c₂' - c₂c₁'` at `t₀` is a nonzero multiple of the
  integral (C_Φ), and the first jets `Φ₁ K₁ P₁ A₁` satisfy the rows (B).
-/

public section

namespace QS.JoinShear

/-- **Closure of the meridian** (M280 B4.5_J1, J1.6.4): `I = ∫_a^b (K - P x/2) dx/√c = 0`,
written in the variable `t` of `x = (a+b)/2 + (b-a)/2 cos t` (`dx/√c = -2 dt/(|P| √(x - x₀))`).
Flux jets of order one suffice. -/
theorem meridian_closure (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ)
    (hset : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hknown : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e)
    (hjet : HasFluxStrengthJet B X t₀ 1)
    (w P A F₀ K x₀ a b : ℝ) (hw : w ≠ 0) (hP : P ≠ 0) (hA : A ≠ 0) (hF₀ : 0 < F₀)
    (hS : ∀ y ∈ leaf V s t₀, 0 < ‖rotationField o e y‖ ∧
      cross (B y) (Z y) = w • gradient s y ∧
      gradient (fun a => p a + strengthSq B a / 2) y = P • cross (B y) (Z y) ∧
      angularPairing B Z y = A ∧ strengthSq B y = F₀ ∧
      inner ℝ (cross (B y) (Z y)) (gradient (fun y => ‖rotationField o e y‖) y) =
        ‖rotationField o e y‖ * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ∧
      inner ℝ (cross (B y) (Z y)) e ^ 2 =
        ‖rotationField o e y‖ ^ 2 * F₀ - A ^ 2 -
          ‖rotationField o e y‖ ^ 2 * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ^ 2)
    (hx₀ : x₀ < 0) (ha : 0 < a) (hab : a < b)
    (hroots : ∀ r, cubic F₀ A K P r = 0 ↔ r = x₀ ∨ r = a ∨ r = b)
    (himg : (fun y => ‖rotationField o e y‖ ^ 2) '' leaf V s t₀ = Set.Icc a b) :
    closureIntegral K P x₀ a b = 0 := sorry

/-- **The transfer** (M286 `J2_leanready.md` §§1–4, 7). Under the J2 hypotheses, with the J1
numbers, there are first jets `Φ₁ K₁ P₁ A₁` (of `|B|²`, of the first integral `κ`, of the force
coefficient and of the pairing, in the flux variable `Ψ`) on the rows (B), and a nonzero `κ`
(`= D² τ₀² w(t₀) / (π ς |P|)` in M286's notation), with `c₁c₂' - c₂c₁' = κ · (C_Φ)` at `t₀`. -/
theorem shear_transfer (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ)
    (hset : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hknown : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e)
    (hjet : HasFluxStrengthJet B X t₀ 2)
    (w P A F₀ K x₀ a b : ℝ) (hw : w ≠ 0) (hP : P ≠ 0) (hA : A ≠ 0) (hF₀ : 0 < F₀)
    (hS : ∀ y ∈ leaf V s t₀, 0 < ‖rotationField o e y‖ ∧
      cross (B y) (Z y) = w • gradient s y ∧
      gradient (fun a => p a + strengthSq B a / 2) y = P • cross (B y) (Z y) ∧
      angularPairing B Z y = A ∧ strengthSq B y = F₀ ∧
      inner ℝ (cross (B y) (Z y)) (gradient (fun y => ‖rotationField o e y‖) y) =
        ‖rotationField o e y‖ * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ∧
      inner ℝ (cross (B y) (Z y)) e ^ 2 =
        ‖rotationField o e y‖ ^ 2 * F₀ - A ^ 2 -
          ‖rotationField o e y‖ ^ 2 * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ^ 2)
    (hx₀ : x₀ < 0) (ha : 0 < a) (hab : a < b)
    (hroots : ∀ r, cubic F₀ A K P r = 0 ↔ r = x₀ ∨ r = a ∨ r = b)
    (himg : (fun y => ‖rotationField o e y‖ ^ 2) '' leaf V s t₀ = Set.Icc a b) :
    let c := fun (v : ℝ × ℝ) (t : ℝ) =>
      let y := X t 0
      inner ℝ (gradient s y) (cross (B y) (fderiv ℝ (X t) 0 v)) / ‖gradient s y‖ ^ 2
    let c₁ := c (1, 0)
    let c₂ := c (0, 1)
    ∃ Φ₁ K₁ P₁ A₁ κ : ℝ, κ ≠ 0 ∧ ProfileRows F₀ Φ₁ K P A K₁ P₁ A₁ ∧
      c₁ t₀ * deriv c₂ t₀ - c₂ t₀ * deriv c₁ t₀ =
        κ * shearIntegral F₀ Φ₁ K P A A₁ x₀ a b := sorry

end QS.JoinShear
