module

public import QS.Proofs.SubwallProfiles

namespace QS.TStar.PolarFace

/-- Taylor terms of the three even rows in a quotient where products of
first-order normals vanish. The rate defect need only annihilate the amplitude. -/
public theorem subwall_linearization {R : Type} [CommRing R] (j : Jet R) (n u : R)
    (hl : j.l = 2*j.x+n) (hdl : j.dl = 2*(j.k.hF-j.x^2)+u)
    (bb : j.b^2 = 0) (bn : j.b*n = 0) (bu : j.b*u = 0) (nn : n^2 = 0)
    (bv : j.b*(j.dp-j.p*(j.x-j.p)) = 0)
    (k : Constants ℂ) (f : ℂ →+* R) (hk : j.k = mapConstants f k)
    (prof : SubwallProfile k) :
    value j .c3 = 6*j.x*n + 2*u + (j.k.hF-4*j.p^2-6*j.p*j.x)*j.b ∧
    value j .h30 = 4*(110*j.x*n + 38*u + (2*j.x^2+23*j.k.hF-76*j.p^2-98*j.p*j.x)*j.b) ∧
    value j .h40 = 16*(1570*j.x*n + 558*u + (36*j.x^2+383*j.k.hF-1116*j.p^2-1258*j.p*j.x)*j.b) := by
  obtain ⟨om,hff,lfg,hg,lff,hfff,mfgg,mfff,hffff,mffg,hm⟩ := prof
  have hg' := congrArg f hg
  have hm' := congrArg f hm
  simp only [map_mul,map_zero] at hg' hm'
  refine ⟨?_,?_,?_⟩ <;>
    simp only [value,c3,h30,h40,hl,hdl,hk,mapConstants,om,hff,lfg,lff,hfff,mfgg,
      mfff,hffff,mffg,map_sub,map_add,map_neg,map_mul,map_ofNat] <;> grobner

end QS.TStar.PolarFace
