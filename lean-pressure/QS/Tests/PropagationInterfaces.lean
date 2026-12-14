module

import QS.Defs.CoreAction
import QS.Statements.ResonantAzimuthal
import QS.Statements.NonzeroPairingJoin
import QS.Statements.ZeroPairingJoin
import QS.Statements.ZeroPairingJoin_witness
import QS.Statements.PropagateRotation
import QS.Statements.PropagateRotation_witness
import QS.Statements.PreferredHelicity
import Mathlib.Topology.Order.Basic

/-! Tests of the regular continuation interfaces. Paper results and witnesses
are explicit inputs. See AngularInterfaces and MagneticTimeInterfaces for 03 and 31. -/

namespace QS

-- The order-zero test includes the value at every point of S.
example (S : Set E3) (K : E3 → E3) (o e : E3) (flat : MatchesRotationToAllOrders S K o e) :
    Set.EqOn K (rotationField o e) S := by
  intro x hx
  exact sub_eq_zero.mp (DFunLike.congr_fun (flat x hx 0) 0)

-- At an interior endpoint, 33 takes the known side and 34 takes the
-- resulting jets. Both keep the same interval bound and the same rotation.
example (nonzeroJoin : NonzeroPairingJoin) (zeroJoin : ZeroPairingJoin)
    (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (band : IsRegularBand V B p s I) (angles : HasAngularLeaves V B s I)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ)
    (act : IsRegularAngularAction V B s I Φ K Ψ A a)
    (o e : E3) (unit : ‖e‖ = 1) (D : Set ℝ) (sub : IsBandInterval I D) (t₀ : ℝ) (ht : t₀ ∈ D)
    (side : MatchesRotationOn V s (D ∩ Set.Iio t₀) K o e ∨
      MatchesRotationOn V s (D ∩ Set.Ioi t₀) K o e)
    (flat : MatchesRotationToAllOrders (leaf V s t₀) K o e) :
    ∃ E : Set ℝ, IsBandInterval D E ∧ t₀ ∈ E ∧ MatchesRotationOn V s E K o e := by
  by_cases h : A t₀ = 0
  · exact zeroJoin _ _ _ _ _ band angles _ _ _ _ _ act o e unit D sub t₀ ht h flat
  · exact nonzeroJoin _ _ _ _ _ band angles _ _ _ _ _ act o e unit D sub t₀ ht h side

-- A resonant interval can supply the shell and its orientation directly.
example (res : ResonantAzimuthal) (propagate : PropagateRotation)
    (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (band : IsRegularBand V B p s I) (angles : HasAngularLeaves V B s I)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ)
    (act : IsRegularAngularAction V B s I Φ K Ψ A a)
    (D : Set ℝ) (sub : IsBandInterval I D) (zero : ∀ t ∈ D, a t = 0) :
    ∃ o e : E3, ‖e‖ = 1 ∧ MatchesRotationOn V s I K o e ∧ IsRotationSymmetry V ∅ B s I o e := by
  obtain ⟨o, e, _, unit, _, shell, _⟩ := res _ _ _ _ _ band angles _ _ _ _ _ act D sub zero
  exact ⟨o, e, unit, propagate _ _ _ _ _ band angles _ _ _ _ _ act o e unit D sub shell⟩

-- For 41 and 43, use the orientation of 05 and the open tube planned in 40.
-- Shrinking supplies an open shell without a regular value of s on the core.
example (propagate : PropagateRotation)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (fill : IsAngularFilling U Γ B p s I)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    (o e : E3) (r : ℝ) (circle : IsAxisCircle Γ o e r)
    (W : Set E3) (hW : IsOpen W) (inc : Γ ⊆ W) (tube : Set.EqOn K (rotationField o e) W) :
    Set.EqOn K (rotationField o e) U ∧ IsRotationSymmetry (U \ Γ) ∅ B s I o e := by
  have eq := fill.equilibrium
  have band : IsRegularBand (U \ Γ) B p s I :=
    ⟨⟨fill.label.isOpen, eq.field_smooth.mono Set.sdiff_subset,
      eq.pressure_smooth.mono Set.sdiff_subset, fun x hx => eq.nonzero x hx.1,
      fun x hx => eq.solenoidal x hx.1, fun x hx => eq.balance x hx.1⟩, fill.label⟩
  obtain ⟨t₀, ht₀, inner⟩ := fill.shrinking W hW inc
  obtain ⟨l, u, ⟨hl, hu⟩, sub⟩ :=
    mem_nhds_iff_exists_Ioo_subset.mp (fill.label.interval_open.mem_nhds ht₀)
  have hD : IsBandInterval I (Set.Ioo l t₀) :=
    ⟨(Set.Ioo_subset_Ioo le_rfl hu.le).trans sub, isOpen_Ioo, Set.ordConnected_Ioo,
      Set.nonempty_Ioo.mpr hl⟩
  have shell : MatchesRotationOn (U \ Γ) s (Set.Ioo l t₀) K o e := by
    intro t ht x hx
    exact tube (inner (Or.inr ⟨hx.1, hx.2.le.trans ht.2.le⟩))
  obtain ⟨full, symm⟩ := propagate _ _ _ _ _ band fill.angular _ _ _ _ _ core.extended.regular
    o e circle.1 _ hD shell
  refine ⟨?_, symm⟩
  intro x hx
  by_cases hΓ : x ∈ Γ
  · exact tube (inc hΓ)
  · have hv : x ∈ U \ Γ := ⟨hx, hΓ⟩
    have hs : s x ∈ I := fill.label.image_eq ▸ Set.mem_image_of_mem s hv
    exact full (s x) hs ⟨hv, rfl⟩

-- Add the core flow identities separately. The regular symmetry supplies
-- every prescribed leaf of 41 and 42 with no condition on s at Γ.
example (preferred : PreferredHelicity)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (fill : IsAngularFilling U Γ B p s I) (o e : E3) (r : ℝ) (circle : IsAxisCircle Γ o e r)
    (regular : IsRotationSymmetry (U \ Γ) ∅ B s I o e)
    (axis : ∀ v : ℝ, rotatePoint o e v '' Γ = Γ ∧
      ∀ x ∈ Γ, B (rotatePoint o e v x) = rotateVector e v (B x)) :
    IsRotationSymmetry U Γ B s I o e ∧
      ∀ t ∈ I, HasPreferredHelicity (leaf (U \ Γ) s t) B s o e r := by
  suffices symm : IsRotationSymmetry U Γ B s I o e from
    ⟨symm, preferred _ _ _ _ _ _ fill o e r circle symm⟩
  intro v
  obtain ⟨domain, field, levels⟩ := regular v
  rw [Set.sdiff_empty] at levels
  refine ⟨?_, ?_, levels⟩
  · calc
      _ = rotatePoint o e v '' ((U \ Γ) ∪ Γ) := by rw [Set.sdiff_union_of_subset fill.axis.1]
      _ = U := by rw [Set.image_union, domain, (axis v).1, Set.sdiff_union_of_subset fill.axis.1]
  · intro x hx
    by_cases hΓ : x ∈ Γ
    · exact (axis v).2 x hΓ
    · exact field x ⟨hx, hΓ⟩

open FillingExample

-- The 34 witness alone supplies all inputs at each t₀, with no known side.
example (join : ZeroPairingJoin) (w : ZeroPairingJoin_witness) (p₀ t₀ : ℝ) (ht : t₀ ∈ I) :
    ∃ E : Set ℝ, IsBandInterval I E ∧ t₀ ∈ E ∧
      MatchesRotationOn (U \ Γ) s E (cross north) 0 north := by
  obtain ⟨band, leaves, _, act, unit, hI, flat⟩ := w p₀
  exact join _ _ _ _ _ band leaves _ _ _ _ _ act 0 north unit I hI t₀ ht rfl (flat t₀ ht)

-- Both starting shells lead to whole-band statements with their original signs.
example (propagate : PropagateRotation) (w : PropagateRotation_witness) (p₀ : ℝ) :
    (MatchesRotationOn (U \ Γ) s I (cross north) 0 north ∧
      IsRotationSymmetry (U \ Γ) ∅ (varying - resonant) s I 0 north) ∧
    (MatchesRotationOn (U \ Γ) s I (-(cross north)) 0 (-north) ∧
      IsRotationSymmetry (U \ Γ) ∅ resonant s I 0 (-north)) := by
  obtain ⟨sub, b₁, l₁, a₁, n₁, shell₁, b₂, l₂, a₂, n₂, shell₂⟩ := w p₀
  exact ⟨propagate _ _ _ _ _ b₁ l₁ _ _ _ _ _ a₁ 0 north n₁ _ sub shell₁,
    propagate _ _ _ _ _ b₂ l₂ _ _ _ _ _ a₂ 0 (-north) n₂ _ sub shell₂⟩

end QS
