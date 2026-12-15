module

public import QS.Proofs.ClockCurveExclusionMixed
public import QS.Lib.ClockCurveExclusionLaurentA
public import QS.Lib.ClockCurveExclusionSecondHalf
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

/-- Q. Cancellation at order 3/2 and boundedness after removal
of the corresponding eigenfunction. -/
theorem Common.sum_top (h : u.Common r L) (w : EndPlace u) :
    u.H (-1) 0 - u.Principal (-1) 0 r L ∈ w.reg := by
  by_cases hn : IntegralTop w r L
  · exact hn.principal (h w) (-1) 0
  obtain ⟨t,ht⟩ := (h w).expand
  have ht' : t ≠ 0 := fun hz => h.coeff.ng (by rw [← ht.spin,hz,zero_pow (by decide : 2 ≠ 0)])
  exact ht.sum_bound ht' h.coeff.nr hn

/-- Q and X151 J. In the hfree chart put U₃ = 1 (index 3/2),
so V₃ = 4. After Riccati, Q and C at 5/2, use M, N and the
coefficient of G+K if it has a Laurent representation. -/
theorem Expansion.half_rows {p : EndPlace u} {t : ℂ} (h : Expansion p r L t)
    (hc : u.Coeff r L) (hg : u.g = -1/4)
    (f : Fraction p) (b d : ℂ) (hs : f.order = 3/2) (hd : d ≠ 0)
    (hy : p.small ((u.Y/u.k-c t-c (t^2*(2-L)/u.n)/u.k)/f.e-c b))
    (hz : p.small ((u.z/u.k-c (-u.n/(t*r))-c (-L/r)/u.k)/f.e-c d))
    (he : 2*(t^2+1)*u.n*(t*r)*d + 2*u.n^2*t*b = 0) :
    12*u.W+10*L-7*u.d₀-2 = 0 ∧ 108*u.W+6*L+33*u.d₀+80 = 0 ∧
    (u.LaurentH (-1) 0 r L →
      (24*u.W/5+12*L-12*u.d₀/5-164/15)/8 -
      (24*u.W/5+5*L-32*u.d₀/5+317/30)/2 + 1 - L/2 = 0) := sorry

theorem FullAt.half_test {w : EndPlace u} (hc : FullAt w r L)
    (hg : u.g = -1/4) (hn : ¬ IntegralTop w r L) :
    12*u.W+10*L-7*u.d₀-2 = 0 ∧ 108*u.W+6*L+33*u.d₀+80 = 0 ∧
    (u.LaurentH (-1) 0 r L → 37*u.d₀-119 = 0) := by
  obtain ⟨t,ht⟩ := hc.expand
  have ht' : t ≠ 0 := fun hz => hc.ng (by rw [← ht.spin,hz,zero_pow (by decide : 2 ≠ 0)])
  obtain ⟨f,b,d,hs,hd,hy,hz,he⟩ := ht.half ht' hc.nr hn
  obtain ⟨hm,hN,hH⟩ := ht.half_rows hc.toCoeff hg f b d hs hd hy hz he
  refine ⟨hm,hN,fun hl => ?_⟩
  linear_combination 20*hH hl + 3*hm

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
    have hl := laurent_H (hk.sum_ord u.finite_bounds) h.sum_top
    intro p
    by_contra hi'
    exact he.guard (((h p).half_test hn hi').2.2 hl)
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
