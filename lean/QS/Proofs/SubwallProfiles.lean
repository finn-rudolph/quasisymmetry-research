module

public import QS.Proofs.SubwallResidues
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace QS.TStar.PolarFace

open Polynomial

public structure SubwallProfile (k : Constants ℂ) : Prop where
  omF : k.omF = 4
  hFF : k.hFF = 5*k.hF
  lFG : k.lFG = -2*k.omG
  hg : k.hF*k.omG = 0
  lFF : k.lFF = -4-k.hF*k.lGG
  hFFF : k.hFFF = 11*k.hF
  mFGG : k.mFGG = -4*k.lGG
  mFFF : k.mFFF = 8+3*k.hF*k.lGG
  hFFFF : k.hFFFF = 6*k.hF
  mFFG : k.mFFG = 6*k.omG
  hm : k.hF*k.mGGG = 0

private def radial {R : Type*} [CommRing R] (k : Constants R) (x : R) : Jet R :=
  ⟨0,x,2*x,0,2*(k.hF-x^2),0,0,0,k⟩

private theorem map_radial {R S : Type} [CommRing R] [CommRing S] (f : R →+* S)
    (k : Constants R) (x : R) :
    (radial k x).map f = radial (mapConstants f k) (f x) := by
  simp only [radial,Jet.map,mapConstants,map_zero,map_mul,map_sub,map_ofNat,map_pow]

private theorem radial_points {K : Type} [Field K] [Algebra ℂ K] {j : Jet K}
    (k : Constants ℂ) (hk : j.k = mapConstants (algebraMap ℂ K) k)
    (ht : Transcendental ℂ j.x) (hb : j.b = 0) (hL : j.l = 2*j.x)
    (hu : j.dl = 2*(j.k.hF-j.x^2)) (r : Row) (hr : r = .c3 ∨ r = .h30 ∨ r = .h40)
    (hf : value j r = 0) : ∀ x : ℂ, value (radial k x) r = 0 := by
  let q := value (radial (mapConstants (Polynomial.C : ℂ →+* Polynomial ℂ) k) X) r
  have evalq {E : Type} [Field E] [Algebra ℂ E] (y : E) :
      aeval y q = value (radial (mapConstants (algebraMap ℂ E) k) y) r := by
    change (aeval y).toRingHom (value _ _) = _
    rw [map_value,map_radial]
    simp [mapConstants]
  have hz : q = 0 := by
    by_contra h
    apply ht
    refine ⟨q,h,?_⟩
    rw [evalq,←hk]
    obtain rfl | rfl | rfl := hr <;>
      simpa [value,c3,h30,h40,radial,hb,hL,hu] using hf
  intro x
  have he := evalq x
  rw [hz,map_zero] at he
  have hk' : mapConstants (algebraMap ℂ ℂ) k = k := by cases k; rfl
  rwa [hk',eq_comm] at he

private theorem coeffs_vanish (a b c d e : ℂ)
    (h : ∀ x : ℂ, a+b*x+c*x^2+d*x^3+e*x^4 = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 ∧ e = 0 := by
  refine ⟨?_,?_,?_,?_,?_⟩
  · simpa using h 0
  · linear_combination (8*(h 1 - h (-1)) - (h 2-h (-2)))/12
  · linear_combination (16*(h 1+h (-1))-(h 2+h (-2))-30*h 0)/24
  · linear_combination ((h 2-h (-2))-2*(h 1-h (-1)))/12
  · linear_combination ((h 2+h (-2))-4*(h 1+h (-1))+6*h 0)/24

/-- Take the coefficients in X of just the three radial rows. The last two
equations for mFFG and mGGG require the h = 0 split. -/
public theorem subwall_profile_of_faces {K : Type} [Field K] [Algebra ℂ K] {j : Jet K}
    (k : Constants ℂ) (hk : j.k = mapConstants (algebraMap ℂ K) k)
    (ht : Transcendental ℂ j.x) (hb : j.b = 0) (hL : j.l = 2*j.x)
    (hu : j.dl = 2*(j.k.hF-j.x^2)) (hC : value j .c3 = 0)
    (h3 : value j .h30 = 0) (h4 : value j .h40 = 0) : SubwallProfile k := by
  have samples := radial_points k hk ht hb hL hu
  have C := samples .c3 (Or.inl rfl) hC
  have H3 := samples .h30 (Or.inr (Or.inl rfl)) h3
  have H4 := samples .h40 (Or.inr (Or.inr rfl)) h4
  obtain ⟨a,b,c,_,_⟩ := coeffs_vanish (4*(5*k.hF-k.hFF)) (-8*k.hF*k.omG) (-4*(k.omF-4)) 0 0 (by
    intro x
    have H := C x
    dsimp only [value,c3,radial] at H
    linear_combination H)
  have hom : k.omF = 4 := by linear_combination -c/4
  have hff : k.hFF = 5*k.hF := by linear_combination -a/4
  have hg : k.hF*k.omG = 0 := by linear_combination -b/8
  obtain ⟨a,_,c,d,_⟩ := coeffs_vanish (32*(11*k.hF-k.hFFF)) (-96*k.hF*(2*k.lFG+11*k.omG))
      (-96*(k.hF*k.lGG+k.hF*k.omG^2+k.lFF+4)) (-64*(k.lFG+2*k.omG)) 0 (by
    intro x
    have H := H3 x
    dsimp only [value,h30,radial] at H
    rw [hom,hff] at H
    linear_combination H)
  have hlfg : k.lFG = -2*k.omG := by linear_combination -d/64
  have hlff : k.lFF = -4-k.hF*k.lGG := by linear_combination -c/96 - k.omG*hg
  have hfff : k.hFFF = 11*k.hF := by linear_combination -a/32
  obtain ⟨a,b,c,d,e⟩ := coeffs_vanish (256*(6*k.hF-k.hFFFF))
      (-128*k.hF*(24*k.mFFG+191*k.omG))
      (-768*(10*k.hF*k.lGG+4*k.hF*k.mFGG+15*k.hF*k.omG^2+2*k.mFFF-16))
      (-1024*(2*k.hF*k.lGG*k.omG+k.hF*k.mGGG+k.hF*k.omG^3+2*k.mFFG-12*k.omG))
      (-768*(4*k.lGG+k.mFGG)) (by
    intro x
    have H := H4 x
    dsimp only [value,h40,radial] at H
    rw [hom,hff,hlfg,hlff,hfff] at H
    linear_combination H)
  have hffff : k.hFFFF = 6*k.hF := by linear_combination -a/256
  have hmfg : k.mFGG = -4*k.lGG := by linear_combination -e/768
  have hmff : k.mFFF = 8+3*k.hF*k.lGG := by
    linear_combination -c/1536 - 2*k.hF*hmfg - 15*k.omG*hg/2
  have hm1 : k.hF*k.mFFG = 0 := by linear_combination -b/3072 - 191*hg/24
  have hm2 : k.hF*k.mGGG+2*k.mFFG-12*k.omG = 0 := by
    linear_combination -d/1024 - (2*k.lGG+k.omG^2)*hg
  refine ⟨hom,hff,hlfg,hg,hlff,hfff,hmfg,hmff,hffff,?_,?_⟩
  · rcases eq_or_ne k.hF 0 with hh | hh
    · rw [hh,zero_mul,zero_add] at hm2; linear_combination hm2/2
    · simp only [(mul_eq_zero.mp hm1).resolve_left hh,(mul_eq_zero.mp hg).resolve_left hh,mul_zero]
  · rcases eq_or_ne k.hF 0 with hh | hh
    · rw [hh,zero_mul]
    · rw [(mul_eq_zero.mp hm1).resolve_left hh,(mul_eq_zero.mp hg).resolve_left hh] at hm2
      simpa using hm2

end QS.TStar.PolarFace
