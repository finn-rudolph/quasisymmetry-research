module

public import QS.Proofs.AlgFastConicGround
public import QS.Proofs.AlgFastConicNormal
public import QS.Lib.IndependentClockDimensionLift
import Mathlib.Tactic.Ring

/-! Normalize the common size of the five transverse functions.
The valuation is free to have arbitrary rank here. Only the original
projective scale will use the rational order of the given place. -/

@[expose] public section

namespace QS.Conic20

open ParticularAlg ParticularAlg.Fast.Branch ActiveClock ActiveClock.Polar Pressure
  IndependentClock IndependentClock.Direction IndependentClock.Pole.Double

noncomputable section

namespace Spin

variable {V : ValuationSubring Germ} {d : PressureData} {J : Set ℝ} {s : ℝ} {h : Chart d J s}

theorem generic_excluded {e t b : Germ}
    (hc : ∀ c, algebraMap ℂ Germ c ∈ V)
    (hi : ∀ i ∈ slow, state h i ∈ V)
    (hp : e*state h 5 = 1) (ht : e*state h 12 = t) (hw : e*state h 41 = b)
    (mt : t ∈ V) (mb : b ∈ V) (mg : state h 5^2*state h 43 ∈ V)
    (ha : V.valuation (e*state h 40) < 1)
    (hl : V.valuation (e^2*state h 42+2*b) < 1)
    (hq : V.valuation (angle t b) < 1)
    (hx : V.valuation (e*state h 4) < 1)
    (he : V.valuation e < 1)
    (hb : ∀ c, ¬V.valuation (b-algebraMap ℂ Germ c) < 1) : False := by
  let x := state h
  let l := [e*x 40,e^2*x 42+2*b,angle t b,e*x 4,e]
  have en : e ≠ 0 := left_ne_zero_of_mul (hp.symm ▸ one_ne_zero)
  obtain ⟨r,hr⟩ := Lift.choose V l (c := e) (by simp [l]) en
  have sm : V.valuation r < 1 := by
    have mem := hr.mem
    simp only [l,List.mem_cons,List.mem_nil_iff,or_false] at mem
    rcases mem with rfl|rfl|rfl|rfl|rfl
    · exact ha
    · exact hl
    · exact hq
    · exact hx
    · exact he
  have aux (z : Germ) : z = r*(z/r) := (mul_div_cancel₀ _ hr.nz).symm
  have g : Frame x laurentD.intDeriv e t b r (e*x 40/r) ((e^2*x 42+2*b)/r)
      (angle t b/r) (e*x 4/r) (e/r) := by
    refine ⟨orbit h,hp,ht,hw,aux _,aux _,aux _,aux _,aux _,?_⟩
    have mem := hr.mem
    have hh := div_self hr.nz
    simp only [l,List.mem_cons,List.mem_nil_iff,or_false] at mem
    rcases mem with rfl|rfl|rfl|rfl|rfl <;> simp only [Pivot,hh] <;> tauto
  refine g.exclude hc ?_ (extra_zero h) sm ?_ hb
  · intro u hu
    rcases hu with (rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|⟨j,hj,h5,h12,h43,h4,rfl⟩)|
      ⟨j,hj,rfl⟩
    · exact mt
    · exact mb
    · exact (V.valuation_le_one_iff _).mp sm.le
    · exact hr.bounded _ (by simp [l])
    · exact hr.bounded _ (by simp [l])
    · exact hr.bounded _ (by simp [l])
    · exact hr.bounded _ (by simp [l])
    · exact hr.bounded _ (by simp [l])
    · exact mg
    · have h2 := hc (2⁻¹)
      rw [map_inv₀,map_ofNat] at h2
      exact h2
    · have hfix : ∀ j ∈ fixedState, j ≠ 5 → j ≠ 12 → j ≠ 43 → j ≠ 4 → j ∈ slow := by
        decide +kernel
      exact hi _ (hfix j hj h5 h12 h43 h4)
    have hadd : ∀ j ∈ extra, j ∈ slow := by decide
    exact hi _ (hadd j hj)
  · intro hs
    have hk : x 0*x 1 = 1 := (orbit h).model.guard_k
    have hn : x 2*x 3 = 1 := (orbit h).model.guard_nu
    have hh : x 0^2*x 3*(x 1^2*x 2) = 1 := by
      rw [show x 0^2*x 3*(x 1^2*x 2) = (x 0*x 1)^2*(x 2*x 3) by ring,hk,hn,one_pow,mul_one]
    have hm : x 0^2*x 3 ∈ V := mul_mem (pow_mem (hi 0 (by decide)) 2) (hi 3 (by decide))
    have hu := lt_of_le_of_lt (mul_le_of_le_one_left zero_le
      ((V.valuation_le_one_iff _).mpr hm)) hs
    rw [← map_mul,hh,map_one] at hu
    exact lt_irrefl _ hu

end Spin
end

end QS.Conic20
