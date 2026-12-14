module

import QS.Proofs.AngularDefect
import QS.Proofs.CoreRotationBasics
import QS.Statements.SingularDefectBounds
import QS.Statements.FormalRotation
import QS.Statements.ZeroHessianRotation
import QS.Statements.ZeroHessianRotation_witness
import QS.Statements.ZeroHessianRotation_witness_quartic
import QS.Statements.CircleRotation
import QS.Statements.CircleRotation_witness
import QS.Statements.PropagateRotation

/-! Check 39 and 40 using the paper statements and witnesses as explicit arguments.
The other two ranks and the failure of density are tested in CoreRotationInterfaces.
RotationMatchInterfaces checks the zero-speed interval and adjoining collar. -/

namespace QS

-- The rank test in 39 gives the inputs for the relative estimate of 07,
-- with the very same extension used for the identities of 03.
example (defect : AngularDefect) (bounds : SingularDefectBounds)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (fill : IsAngularFilling U Γ B p s I)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    (zero : ∀ x ∈ Γ, primitiveRank Ψ x = 0) :
    HasAngularIdentities U B p Φ K Ψ ∧
      ∀ x ∈ Γ, HasRelativeDefectBounds U B Φ Ψ x ∧ HasNilpotentProjection U B Φ K Ψ x := by
  refine ⟨(defect.2 _ _ _ _ _ _ fill _ _ _ _ _ core.extended).1, ?_⟩
  intro x hx
  exact (bounds _ _ _ _ _ _ fill _ _ _ _ _ core.extended).2 x (fill.axis.1 hx)
    (core.critical x hx) (by rw [zero x hx]; exact Nat.zero_le _)

-- In the dense case the rank-zero signature of 06 and the sign of 36
-- supply 39, even when the given normal of the circle has to be reversed.
example (formal : FormalRotation) (rotate : ZeroHessianRotation)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (fill : IsAngularFilling U Γ B p s I)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    (o e : E3) (r : ℝ) (circle : IsAxisCircle Γ o e r) (dense : DenseNonzeroSpeedNearCore I a)
    (σ : ℝ) (sig : HasPrimitiveSignature Γ K Ψ 0 σ) :
    ∃ n : E3, (n = e ∨ n = -e) ∧ MatchesRotationNearCore U Γ K o n := by
  obtain ⟨n, sign, flat⟩ := (formal _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ core o e r circle dense).1
  have oriented : IsAxisCircle Γ o n r := sign.elim (fun h => h.symm ▸ circle)
    (fun h => h.symm ▸ circle.neg)
  exact ⟨n, sign, rotate _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ core o n r oriented flat sig.rank⟩

-- The tube of 40 gives precisely the shell required by 35. Keep the
-- circle for 41, including the agreement on the core left out of 35.
private theorem fromCircle (localRotation : CircleRotation) (propagate : PropagateRotation)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (fill : IsAngularFilling U Γ B p s I)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    (o e : E3) (r : ℝ) (circle : IsAxisCircle Γ o e r) :
    ∃ n : E3, IsAxisCircle Γ o n r ∧ Set.EqOn K (rotationField o n) Γ ∧
      MatchesRotationOn (U \ Γ) s I K o n ∧ IsRotationSymmetry (U \ Γ) ∅ B s I o n := by
  obtain ⟨n, sign, t₀, _, interval, _, axis, shell⟩ :=
    localRotation _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ core o e r circle
  have oriented : IsAxisCircle Γ o n r := by
    rcases sign with rfl | rfl
    · exact circle
    · exact circle.neg
  exact ⟨n, oriented, axis, propagate _ _ _ _ _ fill.band fill.angular _ _ _ _ _
    core.extended.regular o n oriented.1 (I ∩ Set.Iio t₀) interval shell⟩

open FillingExample

example (rotate : ZeroHessianRotation) (w : ZeroHessianRotation_witness)
    (b p₀ c : ℝ) (hb : 0 < b) :
    MatchesRotationNearCore U Γ (cross north) 0 north := by
  obtain ⟨fill, core, circle, flat, rank⟩ := w b p₀ c hb
  exact rotate _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ core _ _ _ circle flat rank

example (rotate : ZeroHessianRotation) (w : ZeroHessianRotation_witness_quartic)
    (p₀ ε : ℝ) (hε : ε = 1 ∨ ε = -1) :
    ∃ W : Set E3, (∀ x ∈ W, 0 < q x) ∧ MatchesRotationNearCore W Γ (cross north) 0 north := by
  obtain ⟨W, _, _, _, hq, _, fill, core, circle, flat, rank, _⟩ := w p₀ ε hε
  exact ⟨W, hq, rotate _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ core _ _ _ circle flat rank⟩

-- Neither speed nor rank is an extra argument, even for the resonant field.
example (localRotation : CircleRotation) (propagate : PropagateRotation)
    (w : CircleRotation_witness) (p₀ : ℝ) :
    (∃ n, IsAxisCircle Γ 0 n 1 ∧ IsRotationSymmetry (U \ Γ) ∅ resonant s I 0 n) ∧
    (∃ n, IsAxisCircle Γ 0 n 1 ∧ IsRotationSymmetry (U \ Γ) ∅ varying s I 0 n) := by
  obtain ⟨circle, fill₀, core₀, fill₁, core₁⟩ := w p₀
  obtain ⟨n₀, c₀, _, _, sym₀⟩ :=
    fromCircle localRotation propagate _ _ _ _ _ _ fill₀ _ _ _ _ _ _ _ _ core₀ _ _ _ circle
  obtain ⟨n₁, c₁, _, _, sym₁⟩ :=
    fromCircle localRotation propagate _ _ _ _ _ _ fill₁ _ _ _ _ _ _ _ _ core₁ _ _ _ circle
  exact ⟨⟨n₀, c₀, sym₀⟩, ⟨n₁, c₁, sym₁⟩⟩

end QS
