module

import QS.Statements.JointBoozerAtlas
import QS.Statements.RegularAngularAction
import QS.Statements.AngularDefect
import QS.Statements.AngularRigidity

/-! Check the interfaces of 01–03 against the input of 41 and the two cases
for regular continuation. All the paper results used here are explicit arguments. -/

namespace QS

private theorem restrictEquilibrium {U V : Set E3} {B : E3 → E3} {p : E3 → ℝ}
    (h : IsEquilibrium U B p) (ho : IsOpen V) (hv : V ⊆ U) : IsEquilibrium V B p :=
  ⟨ho, h.field_smooth.mono hv, h.pressure_smooth.mono hv, fun x hx => h.nonzero x (hv hx),
   fun x hx => h.solenoidal x (hv hx), fun x hx => h.balance x (hv hx)⟩

private theorem puncturedBand {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (h : IsAngularFilling U Γ B p s I) : IsRegularBand (U \ Γ) B p s I :=
  ⟨restrictEquilibrium h.equilibrium h.label.isOpen Set.sdiff_subset, h.label⟩

-- An arbitrary open subinterval keeps exactly the same full leaves.
example (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I D : Set ℝ)
    (band : IsRegularBand V B p s I) (angles : HasAngularLeaves V B s I)
    (sub : IsBandInterval I D) :
    IsRegularBand (V ∩ s ⁻¹' D) B p s D ∧ HasAngularLeaves (V ∩ s ⁻¹' D) B s D := by
  obtain ⟨hDI, ho, hc, hn⟩ := sub
  have h := band.label
  have hV : V ∩ s ⁻¹' D ⊆ V := Set.inter_subset_left
  have hW := h.smooth.continuousOn.isOpen_inter_preimage h.isOpen ho
  have same (t : ℝ) (ht : t ∈ D) : leaf (V ∩ s ⁻¹' D) s t = leaf V s t := by
    ext x
    exact ⟨fun hx => ⟨hx.1.1, hx.2⟩, fun hx => ⟨⟨hx.1, show s x ∈ D from hx.2.symm ▸ ht⟩, hx.2⟩⟩
  refine ⟨⟨restrictEquilibrium band.equilibrium hW hV,
    ⟨hW, ho, hc, hn, ?_, h.smooth.mono hV, fun x hx => h.regular x (hV hx),
      fun x hx => h.tangent x (hV hx), ?_, ?_, ?_⟩⟩, ?_⟩
  · rw [Set.image_inter_preimage, h.image_eq, Set.inter_eq_right.mpr hDI]
  · intro t ht
    rw [same t ht]
    exact h.compact t (hDI ht)
  · intro t ht
    rw [same t ht]
    exact h.connected t (hDI ht)
  · intro t ht
    rw [same t ht]
    exact h.pressure t (hDI ht)
  · intro t ht
    rw [same t ht]
    exact angles t (hDI ht)

-- Use the leafwise choices of 41 directly. The family from 01 supplies
-- exactly the phase required by 02's orientation property. No core action yet.
example (atlas : JointBoozerAtlas) (actions : RegularAngularAction) (defect : AngularDefect)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (h : IsAngularFilling U Γ B p s I) :
    ∃ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
      IsRegularAngularAction (U \ Γ) B s I Φ K Ψ A a ∧
      HasRegularDefect (U \ Γ) B p s Φ K Ψ a ∧
      ∀ t ∈ I, ∃ D : Set ℝ, IsBandInterval I D ∧ t ∈ D ∧
        ∃ X : ℝ → ℝ × ℝ → E3, IsJointFamily (U \ Γ) B s D X ∧
          ∃ M N : ℤ, HasFamilyPhase B D X M N ∧
            ∃ ε : ℝ, (ε = 1 ∨ ε = -1) ∧ ∀ r ∈ D, HasAngularOrbit Φ K (X r) M N ε := by
  have band := puncturedBand h
  have charts : HasJointCharts (U \ Γ) B s I := by
    intro t ht
    obtain ⟨X, _, _, _, joint, _⟩ := h.angular t ht
    exact ⟨X, joint⟩
  obtain ⟨families, phases⟩ := atlas _ _ _ _ _ band charts
  obtain ⟨Φ, K, Ψ, A, a, act, _⟩ := actions _ _ _ _ _ band h.angular
  refine ⟨Φ, K, Ψ, A, a, act, defect.1 _ _ _ _ _ band h.angular Φ K Ψ A a act, ?_⟩
  intro t ht
  obtain ⟨D, sub, htD, X, joint⟩ := families.local_family t ht
  obtain ⟨M, N, phase, _⟩ := phases h.angular D sub X joint
  exact ⟨D, sub, htD, X, joint, M, N, phase, act.orientation D sub X joint M N phase⟩

-- The extension in 05 can pass the same functions to both parts of 03.
example (defect : AngularDefect) (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (h : IsAngularFilling U Γ B p s I) (Φ : ℝ → E3 → E3) (K : E3 → E3)
    (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (act : IsExtendedAngularAction U Γ B s I Φ K Ψ A a) :
    HasRegularDefect (U \ Γ) B p s Φ K Ψ a ∧ HasAngularIdentities U B p Φ K Ψ :=
  ⟨defect.1 _ _ _ _ _ (puncturedBand h) h.angular Φ K Ψ A a act.regular,
   (defect.2 U Γ B p s I h Φ K Ψ A a act).1⟩

-- At zero speed the ds coefficient is still transported (33).
-- At zero pairing the profile primitive has nonzero derivative (34).
example (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ)
    (act : IsRegularAngularAction V B s I Φ K Ψ A a)
    (d : HasRegularDefect V B p s Φ K Ψ a) (t : ℝ) (ht : t ∈ I) :
    (a t = 0 → A t ≠ 0 ∧ ∀ x ∈ leaf V s t,
      fderiv ℝ p x = 0 ∧ fderiv ℝ (fun y => a (s y) * currentDefect B Φ y) x (B x) = 0) ∧
    (A t = 0 → a t ≠ 0 ∧ ∃ ψ : ℝ → ℝ, HasDerivAt ψ (a t) t ∧ ∀ x ∈ V, Ψ x = ψ (s x)) := by
  constructor
  · intro ha
    refine ⟨(act.no_common_zero t ht).resolve_right (fun ne => ne ha), ?_⟩
    intro x hx
    have hz : a (s x) = 0 := (congrArg a hx.2).trans ha
    exact ⟨(d.zero_speed x hx.1 hz).2.1, d.label_transport x hx.1⟩
  · intro hA
    obtain ⟨ψ, _, deriv, radial⟩ := act.radial
    exact ⟨(act.no_common_zero t ht).resolve_left (fun ne => ne hA), ψ, deriv t ht, radial⟩

end QS
