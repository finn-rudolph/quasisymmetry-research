module

public import QS.Proofs.AlgFastConicBlow
public import QS.Proofs.AlgFastConicView
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! The moving angular cone is impossible. Centre a valuation at
the differential prime, where p is a permissible pivot and b is
transcendental. The original place may be any specialization of
that prime, even one at infinity in the p chart. -/

@[expose] public section

namespace QS.Conic20

open ParticularAlg ParticularAlg.Fast.Branch ActiveClock Pressure IndependentClock

noncomputable section

variable {R : Subalgebra ℂ Germ} {F : Type} [Field F] [Algebra ℂ F]
  {φ : R.toSubring →+* F} {e : Germ} {y : ℕ → F}
  {d : PressureData} {J : Set ℝ} {s : ℝ} {h : ParticularAlg.Chart d J s}
  {V : ValuationSubring Germ}

private theorem guard_mem [CharZero F] (c : Centre V φ)
    (q : View φ (polar h) (polar h).c y) (hp : (polar h).p ≠ 0)
    (hn : 1+y 12^2 ≠ 0) : state h 5^2*state h 43 ∈ V := by
  let w := polar h
  have hp' : w.c * state h 5 = 1 := w.cp hp
  have he : 24*(1+(w.c*state h 12)^2)*(state h 5^2*state h 43) = 1 := by
    conv_lhs => enter [1,2,1]; rw [← one_pow 2,← hp']
    calc
      _ = (w.c * state h 5)^2 * (24 * state h 43 * (state h 5^2+state h 12^2)) := by ring
      _ = 1 := by rw [hp',(orbit h).guard,one_pow,mul_one]
  have h24 : Seen φ 24 24 := by simpa using Seen.num φ 24
  rw [← inv_eq_of_mul_eq_one_right he]
  exact ((h24.mul ((Seen.one φ).add (q.t.pow 2))).inv (mul_ne_zero (by norm_num) hn)).mem c

theorem no_angular (c : Centre V φ) (hi : ∀ i ∈ slow, state h i ∈ R)
    (q : View φ (polar h) e y) (hp : y 5 ≠ 0) (g : Shell.A ℂ (Slice.chart y 5)) :
    False := by
  let := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  obtain ⟨hx,ha,hl,hq,hn,hb⟩ := g
  obtain ⟨hp',p⟩ := q.finite_p hp
  have h₂ := Seen.two φ
  have h₁ := Seen.one φ
  have hs := p.s.add (h₂.mul p.b)
  have he := ((p.b.add (h₂.mul p.t)).pow 2).sub (h₂.mul (h₁.add (p.t.pow 2)))
  refine Spin.generic_excluded (h := h) (e := (polar h).c)
    (fun z => c.bounded (R.algebraMap_mem z)) (fun i hm => c.bounded (hi i hm))
    ((polar h).cp hp') rfl rfl (p.t.mem c) (p.b.mem c) (guard_mem c p hp' hn)
    ((p.a.small c).mpr ha) ((hs.small c).mpr hl) ((he.small c).mpr (sub_eq_zero.mpr hq))
    ((p.x.small c).mpr hx) ((p.zero.small c).mpr rfl) ?_
  intro k hk
  have hh := sub_eq_zero.mp (((p.b.sub (Seen.scalar c k)).small c).mp hk)
  rw [hh] at hb
  exact hb (isAlgebraic_algebraMap k)

theorem exclude_cone {D : Derivation ℂ Germ Germ}
    (p : Projection R V D F) {e : R.toSubring} {x : ℕ → R.toSubring}
    (l : Shell.Lift e (state h) x quad) (hz : p.φ e = 0)
    (hi : ∀ i ∈ slow, state h i ∈ R)
    (hf : Shell.Free ℂ (p.φ ∘ x)) (h₁ : ∃ i ∈ Slice.weights, (p.φ ∘ x) i = 1)
    (ha : Shell.AngularCone (p.φ ∘ x)) : False := by
  let := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  obtain ⟨hp,g⟩ := hf.angular h₁ ha
  let := RingHom.ker_isPrime p.φ
  obtain ⟨W,hw,hc⟩ := centered R.toSubring (RingHom.ker p.φ)
  have c : Centre W p.φ := ⟨hw,p.constants,hc⟩
  exact no_angular c hi (View.of_lift l hz) hp g

end

end QS.Conic20
