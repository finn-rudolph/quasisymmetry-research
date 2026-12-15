module

public import QS.Proofs.ClockCurveExclusionMixed
public import QS.Lib.ClockCurveExclusionLaurentA
public import QS.Lib.ClockCurveExclusionHalfTop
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

/-- Q. After cancellation at order 3/2, rule out another
fraction in the open interval (3/2,2). -/
theorem Common.sum_remainder (h : u.Common r L) (hi : u.g = -1/4) (hv : v.o u.z = 0)
    (he : u.IrregularAt v) (ho : u.F ∉ v.reg) (w : EndPlace u)
    (f : Fraction w) (hf : f.order = 3/2)
    (hh : w.small ((u.H (-1) 0-u.Principal (-1) 0 r L)/(u.k^2*f.e))) :
    u.H (-1) 0 - u.Principal (-1) 0 r L ∈ w.reg := sorry

theorem Common.sum_top (h : u.Common r L) (hi : u.g = -1/4) (hv : v.o u.z = 0)
    (he : u.IrregularAt v) (ho : u.F ∉ v.reg) (w : EndPlace u) :
    u.H (-1) 0 - u.Principal (-1) 0 r L ∈ w.reg := by
  by_cases hn : IntegralTop w r L
  · exact hn.principal (h w) (-1) 0
  obtain ⟨t,ht⟩ := (h w).expand
  have ht' : t ≠ 0 := fun hz => h.coeff.ng (by rw [← ht.spin,hz,zero_pow (by decide : 2 ≠ 0)])
  obtain ⟨f,hf,hh⟩ := ht.sum_half ht' h.coeff.nr hn
  exact h.sum_remainder hi hv he ho w f hf hh

/-- Q, order 5/2 in the same sum after the cancellation at order 3/2. -/
theorem Common.split_top (h : u.Common r L) (hi : u.g = -1/4) (hv : v.o u.z = 0)
    (he : u.IrregularAt v) (ho : u.F ∉ v.reg) (hl : u.LaurentH (-1) 0 r L) (w : EndPlace u) :
    IntegralTop w r L ∨ 37*u.d₀-119 = 0 := sorry

/-- Q, order two in Q,C fixes X₂, then Riccati and G fix all higher terms. -/
theorem Common.rational_A (h : u.Common r L) (hd : u.d₀ = 3) (hv : v.o u.z = 0)
    (he : u.IrregularAt v) (ho : u.F ∉ v.reg) (hl : u.LaurentKG r L) :
    u.A ∈ adjoin ℂ {u.z} := sorry

/-- Q, one pair above the multiple zeros of K. -/
theorem Common.multiple (h : u.Common r L) (hv : v.o u.z = 0)
    (he : u.IrregularAt v) (ho : u.F ∉ v.reg) (hl : u.LaurentKG r L)
    (ht : u.LaurentA r L) (hd : u.d₀ = 33/16) : False := sorry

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
  have hi : ∀ p : EndPlace u, IntegralTop p r L := by
    by_cases hn : u.g = -1/4
    swap
    · exact fun p => (h p).nonresonant hn
    have hl := laurent_H (hk.sum_ord u.finite_bounds) (h.sum_top hn hw he ho)
    exact fun p => (h.split_top hn hw he ho hl p).resolve_right he.guard
  have hm := hk.laurentKG u.finite_bounds hi
  rcases he.2.2 with ⟨_,hd,_⟩ | ⟨_,hd,_⟩
  · have hA : Ordinary u.z u.A := by
      intro v hv
      rcases (hk v hv).eq_or_lt with hu | hu
      · apply reg_A (hk.K_ord v hv)
        rcases (u.first_unit he.1 v hv hu.symm).2 with hr | hr
        · exact hr
        rcases hr.2.2 with ⟨h₁,_⟩ | ⟨_,h₁,_⟩
        · exact (ne_of_lt h₁ hu).elim
        · norm_num [hd] at h₁
      · exact (u.first_zero he.1 v hv hu).1
    exact h.multiple hw he ho hm (h.laurentA hA hi) hd
  · exact h.residue hw he ho hm (h.rational_A hd hw he ho hm) hd

end QS.ClockCurve.Curve
