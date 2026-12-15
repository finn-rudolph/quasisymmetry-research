module

public import QS.Proofs.ClockCurveExclusionMixed
public import QS.Lib.ClockCurveExclusionExceptional
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/-! X152 P and Q. Isolate the two exceptional profiles and the
two places where the source uses separability of the function field. -/

public section

namespace QS.ClockCurve.Curve

open IntermediateField TaylorField
open scoped ComplexConjugate

variable {u : Curve} {r L : ℂ}

theorem Full.clean_free (h : u.Full) (hg : u.g = -1) (hn : ¬ u.present 2 2) :
    u.Clean ∧ ∃ a : ℂ, u.freeSum = c a ∧ conj a = a := by
  have hi : NoFraction u.g := by rw [hg]; exact free_indicial
  refine ⟨h.regular.clean u.finite_bounds ?_, h.regular.free_const u.finite_bounds h hg hn
    (fun _ _ _ hc => hc.integral hi)⟩
  intro v _ he
  obtain ⟨_,_,hc⟩ := h (Classical.choice u.infinity)
  have hd := (hc.toCoeff.exceptional hg hn).2.2.2
  rcases he.2.2 with ⟨_,hh,_⟩ | ⟨_,hh,_⟩ <;> norm_num [hd] at hh

/-- P, scaled order two in Q,C,M,N and the common profile terms. -/
theorem Full.resonant_poly (h : u.Full) (ha : u.present 1 1)
    (hg : u.g = -1) (hn : ¬ u.present 2 2) :
    ∃ b : ℂ, ∀ (v : EndPlace u) (r L : ℂ), FullAt v r L →
      62*L^2 + (44*u.W-164)*L + b = 0 := sorry

theorem Full.two_values (h : u.Full) (ha : u.present 1 1)
    (hg : u.g = -1) (hn : ¬ u.present 2 2) :
    ∃ L₀ L₁ : ℂ, ∀ (v : EndPlace u) (r L : ℂ), FullAt v r L →
      L = L₀ ∨ L = L₁ := by
  obtain ⟨b,hb⟩ := h.resonant_poly ha hg hn
  obtain ⟨_,L₀,h₀⟩ := h (Classical.choice u.infinity)
  refine ⟨L₀, (164-44*u.W)/62 - L₀, fun v r L hc => ?_⟩
  apply Or.imp sub_eq_zero.mp sub_eq_zero.mp
  apply mul_eq_zero.mp
  linear_combination (hb v r L hc - hb _ _ _ h₀)/62

/-- P, uniqueness of a lift once L is fixed, and the branch-point test
for a double cover. The last hypothesis is the scaled identity (5). -/
theorem Full.no_double (h : u.Full) (ha : u.present 1 1) (hg : u.g = -1)
    (hn : ¬ u.present 2 2) (ho : u.Clean)
    (ht : ∃ L₀ L₁ : ℂ, ∀ (v : EndPlace u) (r L : ℂ), FullAt v r L →
      L = L₀ ∨ L = L₁) (hc : ∃ a : ℂ, u.freeSum = c a ∧ conj a = a) :
    ∀ (v w : EndPlace u) (r L r' L' : ℂ), FullAt v r L → FullAt w r' L' → L = L' := sorry

theorem Full.shared (h : u.Full) (ha : u.present 1 1 ∨ u.present 2 2) :
    ∃ r L, u.Common r L := by
  apply h.common ha
  intro hg hn
  obtain ⟨ho,hc⟩ := h.clean_free hg hn
  have hp := ha.resolve_right hn
  exact h.no_double hp hg hn ho (h.two_values hp hg hn) hc

variable {v : Place}

/-- Q, the indicial minors through order two. The possible 3/2 jet
cancels in the sum even before it is excluded separately. -/
theorem Common.sum_top (h : u.Common r L) (hv : v.o u.z = 0)
    (he : u.IrregularAt v) (ho : u.F ∉ v.reg) (w : EndPlace u) :
    u.H (-1) 0 - u.Principal (-1) 0 r L ∈ w.reg := sorry

/-- Q, order 5/2 in the same sum after the cancellation at order 3/2. -/
theorem Common.split_top (h : u.Common r L) (hv : v.o u.z = 0)
    (he : u.IrregularAt v) (ho : u.F ∉ v.reg) (hl : u.LaurentH (-1) 0 r L) (w : EndPlace u) :
    IntegralTop w r L ∨ 37*u.d₀-119 = 0 := sorry

/-- Q, order two in Q,C fixes X₂, then Riccati and G fix all higher terms. -/
theorem Common.rational_A (h : u.Common r L) (hv : v.o u.z = 0)
    (he : u.IrregularAt v) (ho : u.F ∉ v.reg) (hl : u.LaurentKG r L) :
    u.A ∈ adjoin ℂ {u.z} := sorry

/-- Q, one pair above the multiple zeros of K. -/
theorem Common.multiple (h : u.Common r L) (hv : v.o u.z = 0)
    (he : u.IrregularAt v) (ho : u.F ∉ v.reg) (hl : u.LaurentKG r L)
    (hA : u.A ∈ adjoin ℂ {u.z}) (hd : u.d₀ = 33/16) : False := sorry

/-- Q, one or two pairs above K = 4 I₂². -/
theorem Common.residue (h : u.Common r L) (hv : v.o u.z = 0)
    (he : u.IrregularAt v) (ho : u.F ∉ v.reg) (hl : u.LaurentKG r L)
    (hA : u.A ∈ adjoin ℂ {u.z}) (hd : u.d₀ = 3) : False := sorry

theorem Common.clean (h : u.Common r L) : u.Clean := by
  have hf : u.Full := fun w => ⟨r,L,h w⟩
  have hk := hf.regular
  apply hk.clean u.finite_bounds
  intro w hw he
  by_contra ho
  have hl := laurent_H (hk.sum_ord u.finite_bounds) (h.sum_top hw he ho)
  have hm := hk.laurentKG u.finite_bounds
    (fun w' => (h.split_top hw he ho hl w').resolve_right he.guard)
  have ha := h.rational_A hw he ho hm
  rcases he.2.2 with ⟨_,hd,_⟩ | ⟨_,hd,_⟩
  · exact h.multiple hw he ho hm ha hd
  · exact h.residue hw he ho hm ha hd

end QS.ClockCurve.Curve
