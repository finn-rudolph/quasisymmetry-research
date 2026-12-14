module

import QS.Statements.RegularAngularAction
import QS.Statements.AngularDefect
import QS.Statements.AxialStrength
import QS.Statements.CoreActionExtension
import QS.Statements.PrimitiveRanks
import QS.Statements.SingularDefectBounds

/-! Interface checks only. Every paper result used here is an explicit
argument. The atlas and family checks are in AngularInterfaces. -/

namespace QS

-- Starting at 41, use 02 on the punctured solid, then 04 and 05.
-- Apply both halves of 03 to the oriented extension with the same profiles.
example (actions : RegularAngularAction) (axial : AxialStrength)
    (extendAction : CoreActionExtension) (defect : AngularDefect)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (h : IsAngularFilling U Γ B p s I) :
    ∃ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ)
      (ε F₀ A₀ Ψ₀ : ℝ),
      (∃ t₀ ∈ I, ∀ t ∈ I, t < t₀ → A t ≠ 0) ∧
      (ε = 1 ∨ ε = -1) ∧
      HasCoreData U Γ B p s I Φ K Ψ (ε • A) (ε • a) F₀ A₀ Ψ₀ ∧
      HasCoreProducts U Γ B Φ K Ψ ∧
      HasRegularDefect (U \ Γ) B p s Φ K Ψ (ε • a) ∧
      HasAngularIdentities U B p Φ K Ψ := by
  have sub : U \ Γ ⊆ U := Set.sdiff_subset
  have e := h.equilibrium
  have band : IsRegularBand (U \ Γ) B p s I :=
    ⟨⟨h.label.isOpen, e.field_smooth.mono sub, e.pressure_smooth.mono sub,
      fun x hx => e.nonzero x (sub hx), fun x hx => e.solenoidal x (sub hx),
      fun x hx => e.balance x (sub hx)⟩, h.label⟩
  obtain ⟨Φ, K, Ψ, A, a, act, _⟩ := actions _ _ _ _ _ band h.angular
  obtain ⟨_, innerBand⟩ := axial U Γ B p s I h Φ K Ψ A a act
  obtain ⟨ε, Φ', K', Ψ', F₀, A₀, Ψ₀, sign, _, _, _, core, products⟩ :=
    extendAction U Γ B p s I h Φ K Ψ A a act
  exact ⟨Φ', K', Ψ', A, a, ε, F₀, A₀, Ψ₀, innerBand, sign, core, products,
    defect.1 _ _ _ _ _ band h.angular _ _ _ _ _ core.extended.regular,
    (defect.2 _ _ _ _ _ _ h _ _ _ _ _ core.extended).1⟩

-- A product from 05 supplies the base point and section for the disk of 06.
example (ranks : PrimitiveRanks) (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ)
    (I : Set ℝ) (h : IsAngularFilling U Γ B p s I)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    (products : HasCoreProducts U Γ B Φ K Ψ) (x : E3) (hx : x ∈ Γ) :
    ∃ (X : ℝ × ℝ × ℝ → E3) (q j : ℝ × ℝ → ℝ) (Z : ℝ × ℝ → ℝ × ℝ),
      IsOrbitProduct U Φ x X ∧ HasHamiltonianProjection B K Ψ X q j Z ∧ q (0, 0) = A₀⁻¹ := by
  obtain ⟨X, _, prod, _⟩ := products x hx
  obtain ⟨q, j, Z, data⟩ := (ranks U Γ B p s I h _ _ _ _ _ _ _ _ core).1 x hx X prod
  exact ⟨X, q, j, Z, prod, data⟩

-- Branch inputs for 09, 12/15 and 17, including the estimates of 07
-- on both singular ranks and the strict sign at rank two.
example (ranks : PrimitiveRanks) (bounds : SingularDefectBounds)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (h : IsAngularFilling U Γ B p s I) (Φ : ℝ → E3 → E3) (K : E3 → E3)
    (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀) :
    HasCoreEstimates U Γ B p s I Φ K Ψ a ∧
    ∃ σ : ℝ,
      (HasPrimitiveSignature Γ K Ψ 0 σ ∧ HasZeroRankData U Γ B p K Ψ ∧
        ∀ x ∈ Γ, HasRelativeDefectBounds U B Φ Ψ x) ∨
      (HasPrimitiveSignature Γ K Ψ 1 σ ∧ HasSignedLabel U Γ B p s I K Ψ a Ψ₀ σ ∧
        ∀ x ∈ Γ, HasRelativeDefectBounds U B Φ Ψ x ∧ HasNilpotentProjection U B Φ K Ψ x) ∨
      (HasPrimitiveSignature Γ K Ψ 2 σ ∧ HasSignedLabel U Γ B p s I K Ψ a Ψ₀ σ ∧
        ∀ x ∈ Γ, ∀ v : E3, inner ℝ v (K x) = 0 → v ≠ 0 →
          0 < σ * inner ℝ v (primitiveHessian Ψ x v)) := by
  obtain ⟨_, est, d, σ, sig, zero, nonzero⟩ := ranks U Γ B p s I h _ _ _ _ _ _ _ _ core
  have singular := (bounds U Γ B p s I h _ _ _ _ _ core.extended).2
  have small (hd : d ≤ 1) (x : E3) (hx : x ∈ Γ) :=
    singular x (h.axis.1 hx) (core.critical x hx) ((sig.rank x hx).le.trans hd)
  refine ⟨est, σ, ?_⟩
  rcases sig.cases with rfl | rfl | rfl
  · exact Or.inl ⟨sig, zero rfl, fun x hx => (small (by decide) x hx).1⟩
  · exact Or.inr (Or.inl ⟨sig, nonzero (by decide), small (by decide)⟩)
  · exact Or.inr (Or.inr ⟨sig, nonzero (by decide), sig.definite rfl⟩)

-- The axis hypothesis supplies the period and parametrization in the
-- transverse return. Applying this clause needs only the given orbit.
example (U Γ : Set E3) (B : E3 → E3) (axis : IsMagneticAxis U Γ B)
    (ret : HasIdentityTransverseReturn Γ B) :
    ∃ (γ : ℝ → E3) (L : ℝ), IsClosedCurve γ L ∧ Set.range γ = Γ ∧
      (∀ t, deriv γ t = B (γ t)) ∧ ∀ w : E3, ∃ ξ : ℝ → E3, ξ 0 = w ∧
        (∀ t : ℝ, HasDerivAt ξ (fderiv ℝ B (γ t) (ξ t)) t) ∧
        ∃ c : ℝ, ξ L - w = c • B (γ 0) := by
  obtain ⟨γ, L, curve, image, velocity⟩ := axis.2
  exact ⟨γ, L, curve, image, velocity, ret γ L curve image velocity⟩

-- One application at a core point gives an estimate on an open set
-- containing the entire axis, for any specified derivative order and power.
example (U Γ : Set E3) (B : E3 → E3) (Φ : ℝ → E3 → E3) (Ψ : E3 → ℝ)
    (x : E3) (orbit : Set.range (fun v => Φ v x) = Γ)
    (bounds : HasRelativeDefectBounds U B Φ Ψ x) (m n : ℕ) :
    ∃ W : Set E3, IsOpen W ∧ Γ ⊆ W ∧ W ⊆ U ∧ ∃ C : ℝ, 0 < C ∧ ∀ y ∈ W,
      ‖iteratedFDeriv ℝ m (currentDefect B Φ) y‖ +
        ‖iteratedFDeriv ℝ m (defectPotential B Φ) y‖ ≤ C * ‖fderiv ℝ Ψ y‖ ^ n := by
  rw [← orbit]
  exact bounds m n

-- The same bound applies off the axis with no neighborhood of zero speeds.
example (bounds : SingularDefectBounds) (U Γ : Set E3) (B : E3 → E3)
    (p s : E3 → ℝ) (I : Set ℝ) (h : IsAngularFilling U Γ B p s I)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ)
    (act : IsExtendedAngularAction U Γ B s I Φ K Ψ A a)
    (x : E3) (hx : x ∈ U \ Γ) (hz : a (s x) = 0) :
    HasRelativeDefectBounds U B Φ Ψ x := by
  obtain ⟨regular, critical⟩ := bounds U Γ B p s I h _ _ _ _ _ act
  obtain ⟨h₁, h₂⟩ := regular x hx hz
  exact (critical x hx.1 h₁ h₂).1

end QS
