module

public import QS.Proofs.AlgFastConicFrame
public import QS.Proofs.AlgFastConicRate
import Mathlib.Tactic.NormNum

/-! At a generic point of the angular conic blow up the five normal
coordinates at once. The second differential prime kills their common
scale. The existing conic rank test then forces every pivot to vanish. -/

@[expose] public section

namespace QS.Conic20

open ParticularAlg ParticularAlg.EndPoint ParticularAlg.Fast.Branch ActiveClock ActiveClock.Polar
  IndependentClock IndependentClock.Direction IndependentClock.Pole.Double

noncomputable section

namespace Spin

variable {V : ValuationSubring Germ} {R : Subalgebra ℂ Germ} {x : ℕ → Germ}
  {e t b r A L C X E n i : Germ}

theorem no_first (hs : Stable R (rate e)) (hv : ∀ z ∈ R, V.valuation z ≤ 1)
    (h : First R.toSubring (e • laurentD.intDeriv) t b r A L C X E n i)
    (m : Inside R.toSubring t b r A L C X E n i)
    (hr : r ≠ 0) (hp : Pivot A L C X E) (hd : ∃ μ ∈ R, rate e r = r*μ)
    (hz : V.valuation r < 1) (hn : ¬V.valuation n < 1)
    (hb : ∀ c, ¬V.valuation (b-algebraMap ℂ Germ c) < 1) : False := by
  obtain ⟨μ,hm,hμ⟩ := hd
  obtain ⟨F,_,_,p,hz',_⟩ := project hs hv m.r R.zero_mem hz (by simp) ⟨μ,hm,hμ⟩
    ⟨0,R.zero_mem,0,R.zero_mem,by simp⟩
  let := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  let f := p.φ
  let z : R.toSubring := ⟨r,m.r⟩
  let M : R.toSubring := ⟨μ,hm⟩
  have sp : Specialize (e • laurentD.intDeriv) (restricted hs) p.δ f z M :=
    ⟨hr,restricted_apply hs,fun u => p.deriv u _ rfl,(rate_apply _ _).symm.trans hμ,hz'⟩
  let a : R.toSubring := ⟨_,m.a⟩
  let l : R.toSubring := ⟨_,m.l⟩
  let c : R.toSubring := ⟨_,m.c⟩
  let y : R.toSubring := ⟨_,m.x⟩
  let w : R.toSubring := ⟨_,m.b⟩
  let u : R.toSubring := ⟨_,m.e⟩
  let N : R.toSubring := ⟨_,m.n⟩
  let I : R.toSubring := ⟨_,m.i⟩
  have q := sp.normal (t := ⟨_,m.t⟩) (b := w) (A := a) (L := l) (C := c)
    (X := y) (E := u) (n := N) (i := I) h
  have hw : Transcendental ℂ (f w) := by
    intro halg
    obtain ⟨k,hk⟩ := Fast.complex_of_algebraic halg
    apply hb k
    apply p.small (w-⟨algebraMap ℂ Germ k,R.algebraMap_mem k⟩)
    rw [map_sub,p.constants]
    exact sub_eq_zero.mpr hk.symm
  obtain ⟨hN,hX,hI⟩ := q.angular_rank (π := RingHom.id F)
    (fun _ hu => isUnit_iff_ne_zero.mpr hu) hw
  have he : f u = 0 := (mul_eq_zero.mp hN).resolve_right (fun h => hn (p.small N h))
  obtain ⟨ha,hl,hc⟩ := hI (by rw [he,zero_mul])
  have aux (v : R.toSubring) (h₁ : f v = 0) (h₂ : v.val = 1) : False := by
    rw [show v = 1 from Subtype.ext h₂,map_one] at h₁
    exact one_ne_zero h₁
  rcases hp with h'|h'|h'|h'|h'
  · exact aux a ha h'
  · exact aux l hl h'
  · exact aux c hc h'
  · exact aux y hX h'
  · exact aux u he h'

def gens (x : ℕ → Germ) (t b r A L C X E : Germ) : Set Germ :=
  Generators x t b r A L C X E ∪ {u | ∃ j ∈ extra, u = x j}

theorem Frame.exclude (h : Frame x laurentD.intDeriv e t b r A L C X E)
    (hc : ∀ c, algebraMap ℂ Germ c ∈ V)
    (hg : gens x t b r A L C X E ⊆ V) (hs : ∀ j ∈ extra, laurentD.intDeriv (x j) = 0)
    (hz : V.valuation r < 1) (hn : ¬V.valuation (x 1^2*x 2) < 1)
    (hb : ∀ c, ¬V.valuation (b-algebraMap ℂ Germ c) < 1) : False := by
  let := charZero_of_injective_algebraMap (algebraMap ℂ Germ).injective
  let R := Algebra.adjoin ℂ (gens x t b r A L C X E)
  have w : Given R.toSubring x t b r A L C X E :=
    given (fun _ hu => Algebra.subset_adjoin (Or.inl hu))
  have he : ∀ j ∈ extra, x j ∈ R.toSubring :=
    fun j hj => Algebra.subset_adjoin (Or.inr ⟨j,hj,rfl⟩)
  have f := h.first w he
  obtain ⟨⟨μ,hm,hμ⟩,dr,dt,db,da,dl,dc,dx,de⟩ :=
    f.deriv w.inside h.nz h.pivot w.half (by norm_num)
  refine no_first (R := R) ?_ (inside hc hg) f w.inside h.nz h.pivot
    ⟨μ,hm,(rate_apply _ _).trans hμ⟩ hz hn hb
  refine stable_on e (show R = Algebra.adjoin ℂ (gens x t b r A L C X E) from rfl) ?_
  intro u hu
  rw [rate_apply]
  rcases hu with (rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|hu)|⟨j,hj,rfl⟩
  · exact dt
  · exact db
  · exact dr
  · exact da
  · exact dl
  · exact dc
  · exact dx
  · exact de
  · exact h.guard w
  · have hd := (rate e).map_algebraMap (2⁻¹ : ℂ)
    rw [map_inv₀,map_ofNat,rate_apply] at hd
    rw [hd]; exact R.zero_mem
  · exact h.ground w hu
  rw [hs j hj,mul_zero]
  exact R.zero_mem

end Spin
end

end QS.Conic20
