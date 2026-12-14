module

import QS.Proofs.CircleTubeMain
import QS.Proofs.CircleTubeGeometry
import QS.Proofs.CircleTubeResonant
import QS.Proofs.CircleTubeDense
import QS.Statements.CircleRotation_witness
import Mathlib.Tactic.NormNum

/-! Interface tests of the reduction of 40 (lane M241) on both examples of 41. Every paper
theorem is an explicit argument. The supplied normal is `-north`; every route must reverse it.
The resonant example has speed zero (branch of 32 and 33), the varying one speed `-1` and
Hessian rank two (branch of 36 and 37). -/

namespace QS

open FillingExample

private theorem rotationField_zero_north : rotationField 0 north = cross north := by
  funext x
  rw [rotationField, sub_zero]

/-- On the examples the value on the core forces the normal `north`. -/
private theorem forced_north (circle : IsAxisCircle Γ 0 (-north) 1) {x₀ : E3} (hx₀ : x₀ ∈ Γ)
    {n : E3} (sign : n = -north ∨ n = - -north)
    (eq : Set.EqOn (cross north) (rotationField 0 n) Γ) : n = north := by
  have h := circle.normal_unique hx₀ sign (Or.inr rfl) fun x hx => by
    show rotationField 0 n x = rotationField 0 (- -north) x
    rw [neg_neg, ← eq hx, rotationField_zero_north]
  rw [h, neg_neg]

private theorem north_ne (circle : IsAxisCircle Γ 0 (-north) 1) : north ≠ -north := by
  intro h
  have h1 := circle.1
  rw [← h] at h1
  have hsum : north + north = 0 := by
    conv_lhs => arg 2; rw [h]
    exact add_neg_cancel north
  have h2 : north = 0 := by
    rw [← two_smul ℝ] at hsum
    exact (smul_eq_zero.mp hsum).resolve_left two_ne_zero
  rw [h2, norm_zero] at h1
  exact zero_ne_one h1

-- The whole reduction reverses the supplied normal on both examples.
example (ranks : PrimitiveRanks) (close : ClosedFrenetCircle) (res : ResonantAzimuthal)
    (join : NonzeroPairingJoin) (formal : FormalRotation) (trace : BinormalTraceRotation)
    (kernel : BinormalKernelRotation) (zeroH : ZeroHessianRotation)
    (w : CircleRotation_witness) (p₀ : ℝ) :
    (∃ n : E3, n = north ∧ n ≠ -north ∧ ∃ t₀ ∈ I,
      Set.EqOn (cross north) (rotationField 0 n) Γ ∧
      MatchesRotationOn (U \ Γ) s (I ∩ Set.Iio t₀) (cross north) 0 n) ∧
    (∃ n : E3, n = north ∧ n ≠ -north ∧ ∃ t₀ ∈ I,
      Set.EqOn (cross north) (rotationField 0 n) Γ ∧
      MatchesRotationOn (U \ Γ) s (I ∩ Set.Iio t₀) (cross north) 0 n) := by
  have main := circleRotation_of_inputs ranks close res join formal trace kernel zeroH
  obtain ⟨circle, fill₀, core₀, fill₁, core₁⟩ := w p₀
  obtain ⟨γ, L, _, image, _⟩ := fill₀.axis.2
  have hx₀ : γ 0 ∈ Γ := image ▸ Set.mem_range_self 0
  obtain ⟨n₀, sign₀, t₀, ht₀, _, _, eq₀, sh₀⟩ :=
    main _ _ _ _ _ _ fill₀ _ _ _ _ _ _ _ _ core₀ _ _ _ circle
  obtain ⟨n₁, sign₁, t₁, ht₁, _, _, eq₁, sh₁⟩ :=
    main _ _ _ _ _ _ fill₁ _ _ _ _ _ _ _ _ core₁ _ _ _ circle
  have h₀ := forced_north circle hx₀ sign₀ eq₀
  have h₁ := forced_north circle hx₀ sign₁ eq₁
  refine ⟨⟨n₀, h₀, ?_, t₀, ht₀, eq₀, sh₀⟩, ⟨n₁, h₁, ?_, t₁, ht₁, eq₁, sh₁⟩⟩
  · rw [h₀]; exact north_ne circle
  · rw [h₁]; exact north_ne circle

-- The resonant branch alone on the zero-speed example.
example (close : ClosedFrenetCircle) (res : ResonantAzimuthal) (join : NonzeroPairingJoin)
    (w : CircleRotation_witness) (p₀ : ℝ) :
    ∃ t₀ ∈ I, Set.EqOn (cross north) (rotationField 0 north) Γ ∧
      MatchesRotationOn (U \ Γ) s (I ∩ Set.Iio t₀) (cross north) 0 north := by
  obtain ⟨circle, fill₀, core₀, _, _⟩ := w p₀
  obtain ⟨γ, L, _, image, _⟩ := fill₀.axis.2
  have hx₀ : γ 0 ∈ Γ := image ▸ Set.mem_range_self 0
  obtain ⟨tc, htc⟩ := fill₀.label.interval_nonempty
  obtain ⟨_, op, oc, ne⟩ :=
    isBandInterval_Iio fill₀.label.interval_open fill₀.label.interval_connected htc
  obtain ⟨n, sign, t₀, ht₀, _, _, eq, sh⟩ := tube_of_zero_interval close res join fill₀ core₀
    circle (tc := tc) (fun _ _ _ => one_ne_zero) ⟨subset_rfl, op, oc, ne⟩ (fun _ _ => rfl)
  have h := forced_north circle hx₀ sign eq
  subst h
  exact ⟨t₀, ht₀, eq, sh⟩

-- The dense branch alone on the example with speed -1 and Hessian rank two.
example (ranks : PrimitiveRanks) (formal : FormalRotation) (trace : BinormalTraceRotation)
    (kernel : BinormalKernelRotation) (zeroH : ZeroHessianRotation)
    (w : CircleRotation_witness) (p₀ : ℝ) :
    MatchesRotationNearCore U Γ (cross north) 0 north := by
  obtain ⟨circle, _, _, fill₁, core₁⟩ := w p₀
  obtain ⟨γ, L, _, image, _⟩ := fill₁.axis.2
  have hx₀ : γ 0 ∈ Γ := image ▸ Set.mem_range_self 0
  obtain ⟨tc, htc⟩ := fill₁.label.interval_nonempty
  have dense : DenseNonzeroSpeedNearCore I (fun _ => -1) :=
    ⟨tc, htc, fun D hD => by
      obtain ⟨t, ht⟩ := hD.2.2.2
      exact ⟨t, ht, by norm_num⟩⟩
  obtain ⟨n, sign, W, op, inc, sub, eq⟩ :=
    near_of_dense ranks formal trace kernel zeroH fill₁ core₁ circle dense
  have h := forced_north circle hx₀ sign (eq.mono inc)
  subst h
  exact ⟨W, op, inc, sub, eq⟩

end QS
