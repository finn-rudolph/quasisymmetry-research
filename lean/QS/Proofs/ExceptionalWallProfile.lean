module

public import QS.Proofs.ExceptionalWallFaces
import Mathlib.Tactic.LinearCombination

namespace QS.TStar.PolarFace

open Polynomial

@[expose] public def WallProfile (k : Constants ℂ) : Prop :=
  k.hFF = 3*k.hF ∧ k.hFFF = 3*k.hF ∧ k.omF = 0 ∧ k.omG = 0 ∧ k.lFG = 0 ∧
  k.hFFFF = 0 ∧ k.mFFG = 0 ∧ k.mFGG = 0 ∧ k.mGGG = 0 ∧
  3*k.lFF = k.mFFF ∧ k.lFF = -k.hF*k.lGG

private theorem quartic_coeffs {K : Type} [Field K] [Algebra ℂ K] {x : K}
    (ht : Transcendental ℂ x) (a b c d e : ℂ)
    (hz : algebraMap ℂ K a + algebraMap ℂ K b*x + algebraMap ℂ K c*x^2 +
      algebraMap ℂ K d*x^3 + algebraMap ℂ K e*x^4 = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 ∧ e = 0 := by
  let q := C a + C b*X^1 + C c*X^2 + C d*X^3 + C e*X^4
  have hq : q = 0 := by
    by_contra hn
    exact ht ⟨q,hn,by simpa only [q,map_add,map_mul,map_pow,aeval_C,aeval_X,pow_one] using! hz⟩
  have hc (i : ℕ) := congrArg (fun f : Polynomial ℂ => f.coeff i) hq
  refine ⟨?_,?_,?_,?_,?_⟩
  all_goals first
    | simpa [q,coeff_C,coeff_X_pow] using hc 0
    | simpa [q,coeff_C,coeff_X_pow] using hc 1
    | simpa [q,coeff_C,coeff_X_pow] using hc 2
    | simpa [q,coeff_C,coeff_X_pow] using hc 3
    | simpa [q,coeff_C,coeff_X_pow] using hc 4

/-- Only the three radial faces are required to identify the full profile. -/
public theorem four_amplitude_profile {K : Type} [Field K] [Algebra ℂ K] [CharZero K]
    (k : Constants ℂ) (j : Jet K) (m : WallMotion j)
    (hk : j.k = mapConstants (algebraMap ℂ K) k) (hh : k.hF ≠ 0)
    (ht : Transcendental ℂ j.x) (hb : j.b = 4) (hL : 3*j.l = 4*j.x)
    (hC : value j .c3 = 0) (h3 : value j .h30 = 0) (h4 : value j .h40 = 0) : WallProfile k := by
  have dn (n : ℕ) [n.AtLeastTwo] : m.d (ofNat(n) : K) = 0 := m.d.map_natCast n
  obtain ⟨hp,hp',_⟩ := m.half_jets (hb ▸ (by norm_num)) (hb ▸ dn 4)
  have hU := congrArg m.d hL
  simp only [m.d.leibniz,dn,m.dl,m.dx,smul_eq_mul,mul_zero,add_zero] at hU
  have hl : j.l = 4*j.x/3 := by linear_combination hL/3
  have hu : j.dl = 4*(j.k.hF-j.x^2)/3 := by linear_combination hU/3
  simp only [value,c3,h30,h40,hb,hp,hp',hl,hu,hk,mapConstants] at hC h3 h4
  obtain ⟨a,b,c,_,_⟩ := quartic_coeffs ht (3*k.hF-k.hFF) (-2*k.hF*k.omG) (-k.omF) 0 0 (by
    simp only [map_sub,map_mul,map_neg,map_zero,map_ofNat]
    linear_combination hC/4)
  have hff : k.hFF = 3*k.hF := by linear_combination -a
  have hom : k.omF = 0 := by linear_combination -c
  have hg : k.omG = 0 := (mul_eq_zero.mp b).resolve_left (mul_ne_zero (by norm_num) hh)
  simp only [hom,hg,hff,map_zero,map_mul,map_ofNat,mul_zero,zero_mul] at h3 h4
  obtain ⟨a,_,c,d,_⟩ := quartic_coeffs ht (3*k.hF-k.hFFF) (-6*k.hF*k.lFG)
      (-3*(k.hF*k.lGG+k.lFF)) (-2*k.lFG) 0 (by
    simp only [map_sub,map_add,map_neg,map_mul,map_zero,map_ofNat]
    linear_combination h3/32)
  have hfff : k.hFFF = 3*k.hF := by linear_combination -a
  have lfg : k.lFG = 0 := by linear_combination -d/2
  have lff : k.lFF = -k.hF*k.lGG := by linear_combination -c/3
  simp only [hfff,lfg,lff,map_zero,map_mul,map_neg,map_ofNat,mul_zero,zero_mul] at h4
  obtain ⟨a,b,c,d,e⟩ := quartic_coeffs ht k.hFFFF (12*k.hF*k.mFFG)
      (6*(3*k.hF*k.lGG+2*k.hF*k.mFGG+k.mFFF)) (4*k.hF*k.mGGG+8*k.mFFG)
      (3*k.mFGG) (by
    simp only [map_add,map_mul,map_ofNat]
    linear_combination -h4/256)
  have ffg : k.mFFG = 0 := (mul_eq_zero.mp b).resolve_left (mul_ne_zero (by norm_num) hh)
  have fgg : k.mFGG = 0 := by linear_combination e/3
  rw [ffg,mul_zero,add_zero] at d
  have ggg : k.mGGG = 0 := (mul_eq_zero.mp d).resolve_left (mul_ne_zero (by norm_num) hh)
  refine ⟨hff,hfff,hom,hg,lfg,a,ffg,fgg,ggg,?_,lff⟩
  rw [lff]; linear_combination -c/6 + 2*k.hF*fgg

end QS.TStar.PolarFace
