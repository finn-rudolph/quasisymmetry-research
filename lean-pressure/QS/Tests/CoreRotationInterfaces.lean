module

import QS.Proofs.CoreRotationBasics
import QS.Statements.FormalRotation
import QS.Statements.FormalRotation_witness
import QS.Statements.BinormalTraceRotation
import QS.Statements.BinormalTraceRotation_witness
import QS.Statements.BinormalKernelRotation
import QS.Statements.BinormalKernelRotation_witness
import Mathlib.Order.Interval.Set.OrdConnected
import Mathlib.Topology.Order.Basic

/-! Inputs to the branches of 40. All paper theorems and witnesses are explicit arguments. -/

namespace QS

-- If the density test fails, 32 gets a whole zero-speed band below any
-- chosen cutoff, in particular one on which the pairing is positive.
example (I : Set ℝ) (a : ℝ → ℝ) (fail : ¬ DenseNonzeroSpeedNearCore I a)
    (t₀ : ℝ) (ht₀ : t₀ ∈ I) :
    ∃ D : Set ℝ, IsBandInterval I D ∧ D ⊆ Set.Iio t₀ ∧ ∀ t ∈ D, a t = 0 := by
  by_contra none
  apply fail
  refine ⟨t₀, ht₀, ?_⟩
  rintro D ⟨sub, op, conn, ne⟩
  by_contra zero
  apply none
  refine ⟨D, ⟨sub.trans Set.inter_subset_left, op, conn, ne⟩, sub.trans Set.inter_subset_right, ?_⟩
  intro t ht
  exact Classical.byContradiction fun h => zero ⟨t, ht, h⟩

-- The orientation chosen by 36 works in either binormal test. This leaves
-- the rank split and the zero-Hessian branch separate.
example (formal : FormalRotation) (traceTest : BinormalTraceRotation)
    (kernelTest : BinormalKernelRotation)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (fill : IsAngularFilling U Γ B p s I)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    (o e : E3) (r : ℝ) (circle : IsAxisCircle Γ o e r) (dense : DenseNonzeroSpeedNearCore I a) :
    ∃ n : E3, IsAxisCircle Γ o n r ∧ Set.EqOn K (rotationField o n) Γ ∧
      (∀ x ∈ Γ, currentDefect B Φ x = 0) ∧
      (((∃ x ∈ Γ, inner ℝ n (primitiveHessian Ψ x n) ≠ 0) ∨
        (∀ x ∈ Γ, primitiveRank Ψ x = 1 ∧ primitiveHessian Ψ x n = 0)) →
        MatchesRotationNearCore U Γ K o n) := by
  obtain ⟨⟨n, sign, flat⟩, defect⟩ :=
    formal _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ core o e r circle dense
  have oriented : IsAxisCircle Γ o n r := by
    rcases sign with rfl | rfl
    · exact circle
    · exact circle.neg
  refine ⟨n, oriented, ?_, ?_, ?_⟩
  · intro x hx
    exact sub_eq_zero.mp (DFunLike.congr_fun (flat x hx 0) 0)
  · intro x hx
    exact DFunLike.congr_fun (defect x hx 0) 0
  · rintro (entry | kernel)
    · exact traceTest _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ core o n r oriented flat entry
    · exact kernelTest _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ core o n r oriented flat kernel

-- The same field agrees on the core and a nonempty initial interval of
-- full tori, so the regular propagation interface can use that interval.
example (U Γ : Set E3) (B K : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (fill : IsAngularFilling U Γ B p s I) (o e : E3) (near : MatchesRotationNearCore U Γ K o e) :
    ∃ t₀ ∈ I, IsBandInterval I (I ∩ Set.Iio t₀) ∧
      Set.EqOn K (rotationField o e) Γ ∧ MatchesRotationOn (U \ Γ) s (I ∩ Set.Iio t₀) K o e := by
  obtain ⟨W, op, inc, _, eq⟩ := near
  obtain ⟨t₀, ht₀, sub⟩ := fill.shrinking W op inc
  obtain ⟨l, u, ⟨hl, hu⟩, subI⟩ :=
    mem_nhds_iff_exists_Ioo_subset.mp (fill.label.interval_open.mem_nhds ht₀)
  obtain ⟨t, hlt, htt⟩ := exists_between hl
  refine ⟨t₀, ht₀, ⟨Set.inter_subset_left, fill.label.interval_open.inter isOpen_Iio,
    fill.label.interval_connected.inter Set.ordConnected_Iio,
    t, subI ⟨hlt, htt.trans hu⟩, htt⟩, eq.mono inc, ?_⟩
  intro v hv x hx
  exact eq (sub (Or.inr ⟨hx.1, hx.2.le.trans (le_of_lt hv.2)⟩))

open FillingExample

-- Use the opposite input normal and the speed in the squared label of 05.
example (formal : FormalRotation) (w : FormalRotation_witness) (p₀ C : ℝ) :
    ∃ n : E3, (n = -north ∨ n = - -north) ∧ MatchesRotationToAllOrders Γ (cross north) 0 n := by
  obtain ⟨fill, core, circle, dense, _⟩ := w p₀ C
  exact (formal _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ core _ _ _ circle dense).1

-- Each of the two nonzero entries supplies the one-point guard.
example (traceTest : BinormalTraceRotation) (w : BinormalTraceRotation_witness) (p₀ : ℝ) :
    MatchesRotationNearCore U Γ (cross north) 0 north ∧
    ∃ (W : Set E3) (b : ℝ),
      IsAngularFilling W Γ (rankOneField verticalPrimitive) (fun x => p₀ - verticalPrimitive x)
        verticalPrimitive (Set.Ioo 0 b) ∧ MatchesRotationNearCore W Γ (cross north) 0 north := by
  obtain ⟨circle, flat, fill, core, vertical, entries⟩ := w p₀
  obtain ⟨γ, _, _, image, _⟩ := fill.axis.2
  have hx : γ 0 ∈ Γ := image ▸ Set.mem_range_self _
  obtain ⟨_, h₂, h₁⟩ := entries _ hx
  obtain ⟨W, b, _, _, fill', core', _⟩ := vertical
  refine ⟨traceTest _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ core _ _ _ circle flat ⟨_, hx, ?_⟩,
    W, b, fill', traceTest _ _ _ _ _ _ fill' _ _ _ _ _ _ _ _ core' _ _ _ circle flat ⟨_, hx, ?_⟩⟩
  · rw [h₂]
    exact neg_ne_zero.mpr two_ne_zero
  · rw [h₁]
    exact one_ne_zero

-- The radial example of 06 supplies the entire kernel guard at once.
example (kernelTest : BinormalKernelRotation) (w : BinormalKernelRotation_witness) (p₀ : ℝ) :
    ∃ (W : Set E3) (b : ℝ),
      IsAngularFilling W Γ (rankOneField radialPrimitive) (fun x => p₀ - radialPrimitive x)
        radialPrimitive (Set.Ioo 0 b) ∧ MatchesRotationNearCore W Γ (cross north) 0 north := by
  obtain ⟨circle, flat, radial, kernel⟩ := w p₀
  obtain ⟨W, b, _, _, fill, core, _⟩ := radial
  exact ⟨W, b, fill, kernelTest _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ core _ _ _ circle flat kernel⟩

end QS
