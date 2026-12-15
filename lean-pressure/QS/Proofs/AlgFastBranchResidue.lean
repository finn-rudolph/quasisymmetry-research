module

public import QS.Proofs.AlgFastBranchFaces
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Two faces meet at the desired point. On A it suffices to
have isotropic norm, on I it suffices to have vanishing tilt. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch

open MomentField

noncomputable section

variable {w : Polar} {v : Place w.k w.G} {u : Signed w}

theorem Angle.direction (f : FiniteFace w v) (g : Angle w v)
    (h : v.Small (1+w.v^2)) : ∃ u : Signed w, Direction v u := by
  obtain ⟨j,hj,ht⟩ := Place.root h
  let u : Signed w := ⟨f.hp,j,hj⟩
  have hb := (g.eq.add h.two)
  rw [sub_add_cancel] at hb
  have ht' : v.Small (w.v- -u.J) := by
    rw [Place.At,map_neg] at ht
    exact ht
  have hb' := hb.square.sub ht'.two
  rw [show w.B+2*w.v-2*(w.v- -u.J) = w.B-2*u.J by ring] at hb'
  refine ⟨u,f.pole,g.x,g.a,ht,?_,?_⟩
  · rw [Place.At,map_mul,map_ofNat]; exact hb'
  rw [Place.At,map_mul,map_neg,map_ofNat]
  have hs := g.s.sub hb'.two
  rw [show w.S+2*w.B-2*(w.B-2*u.J) = w.S- -4*u.J by ring] at hs
  exact hs

theorem Isotropic.direction (f : FiniteFace w v) (g : Isotropic v u)
    (h : v.Small w.x) : Direction v u := by
  have ha := (g.conic.sub h).sub (h.scale f.a)
  rw [add_sub_cancel_right,add_sub_cancel_right] at ha
  have ha' := ha.times (4:Germ)⁻¹ (inv_mem (ofNat_mem _ _))
  rw [show (4:Germ)⁻¹*(4*w.a) = w.a by ring] at ha'
  have hj : u.J ∈ base w.k := (base w.k).algebraMap_mem _
  refine ⟨f.pole,h,ha',g.t,?_,?_⟩
  · rw [Place.At,map_mul,map_ofNat]
    have hb := g.b.add (ha'.times _ hj)
    rw [show w.B-u.J*(w.a+2)+u.J*w.a = w.B-2*u.J by ring] at hb
    exact hb
  have h₀ := h.scale (v.order.ge_add (v.bounded (one_mem _)) f.a)
  have h₁ := h₀.times (2:Germ)⁻¹ (inv_mem (ofNat_mem _ _))
  have h₂ := (h₁.add ha'.two).sub (ha'.scale f.a).two
  have h₃ := g.s.add (h₂.times _ hj)
  rw [Place.At,map_mul,map_neg,map_ofNat]
  rw [show w.S-u.J*(w.x*(1+w.a)/2+2*w.a-2*w.a^2-4)+
    u.J*(2⁻¹*((1+w.a)*w.x)+2*w.a-2*(w.a*w.a)) = w.S- -4*u.J by ring] at h₃
  exact h₃

end

end QS.ParticularAlg.Fast.Branch
