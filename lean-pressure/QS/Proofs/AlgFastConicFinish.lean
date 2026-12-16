module

public import QS.Proofs.AlgFastConicResolve
public import QS.Proofs.AlgFastConicBoundary
import Mathlib.Tactic.LinearCombination

/-! Both principal tests follow from the same classification at
the original place. In a finite chart the only alternatives are
vanishing angular speed and isotropic norm. This is stronger than the
requested moving test, which also assumes the conic equations. -/

@[expose] public section

namespace QS.Conic20

open ParticularAlg ParticularAlg.Fast.Branch Pressure IndependentClock

noncomputable section

variable {d : PressureData} {J : Set ℝ} {s : ℝ} {h : ParticularAlg.Chart d J s}
  {v : Place (polar h).k (polar h).G}

theorem faces (h : ParticularAlg.Chart d J s) (v : Place (polar h).k (polar h).G) :
    Face (polar h) v := by
  obtain ⟨e,q⟩ := patch h v
  obtain ⟨L,_,_,_,y,c,r,hn,g⟩ := q.resolve
  let := charZero_of_injective_algebraMap (algebraMap ℂ L).injective
  rcases g with hv|hi|⟨hb,hs,⟨hx,hp,ha⟩|⟨ht,hp,ha⟩|⟨hp,hg⟩⟩
  · exact r.vertical c hn hv
  · exact r.iso c hn hi
  · exact r.isolated c hn hp hx ha hb hs
  · exact r.tilt c hn hp ht ha hb hs
  exact (r.ratios c hp).straight c hp hb hs hg

theorem finite_choice (f : FiniteFace (polar h) v) :
    v.Small (1+(polar h).v^2) ∨ v.Small (polar h).B := by
  obtain ⟨L,_,_,π,y,c,r,_,g⟩ := (at_p f).resolve
  have hp : y 5 = 1 := by
    have hu := r.p.sub (Seen.one π)
    apply sub_eq_zero.mp
    apply (hu.small c).mp
    rw [(polar h).cp f.hp,sub_self,map_zero]
    exact zero_lt_one
  rcases g with ⟨_,hu,_⟩|⟨j,hj,ht,_⟩|⟨hb,_⟩
  · exact (one_ne_zero (hp.symm.trans hu)).elim
  · left
    rw [Polar.v,mul_comm]
    apply ((Seen.one π).add (r.t.pow 2)).vanish c
    rw [hp,mul_one] at ht
    linear_combination hj+(y 12-j)*ht
  right
  rw [Polar.B,mul_comm]
  exact r.b.vanish c hb

end

end QS.Conic20
