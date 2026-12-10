module

public import QS.Proofs.ExceptionalWallFaces
import QS.Lib.ResultantSpecialization
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Tactic.ComputeDegree
import Mathlib.Tactic.LinearCombination

namespace QS.TStar.PolarFace

open Polynomial

/-- After differentiating the quadratic profile three times, the factor
remaining on 3ℓ−4x ≠ 0, in that normal coordinate. -/
private def quartic {R : Type*} [CommRing R] (h x n : R) :=
  6*n^4 - 111*x*n^3 + (258*h+584*x^2)*n^2 - (2508*h*x+600*x^3)*n +
    1080*h^2+2880*h*x^2-320*x^4

/-- The derivative under 6D, keeping h fixed. -/
private def quarticD {R : Type*} [CommRing R] (h x n : R) :=
  (24*n^3-333*x*n^2+2*(258*h+584*x^2)*n-(2508*h*x+600*x^3))*n*(2*x-n) +
  (-111*n^3+1168*x*n^2-(2508*h+1800*x^2)*n+5760*h*x-1280*x^3)*6*(h-x^2)

private theorem map_quartic {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (h x n : R) :
    f (quartic h x n) = quartic (f h) (f x) (f n) := by simp [quartic,map_ofNat]
private theorem map_quarticD {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (h x n : R) :
    f (quarticD h x n) = quarticD (f h) (f x) (f n) := by simp [quarticD,map_ofNat]

private theorem moving_quartic_impossible {K : Type} [Field K] [Algebra ℂ K]
    (h : ℂ) (hh : h ≠ 0) (x n : K) (ht : Transcendental ℂ x)
    (hp : quartic (algebraMap ℂ K h) x n = 0) (hq : quarticD (algebraMap ℂ K h) x n = 0) : False := by
  let P := quartic (C (C h)) (C X) X
  let Q := quarticD (C (C h)) (C X) X
  let ev := (aeval (R := ℂ) x).toRingHom
  let σ := evalRingHom (0 : ℂ)
  have ep : P.eval₂ ev n = 0 := by
    change (eval₂RingHom ev n) (quartic _ _ _) = 0
    rw [map_quartic]; simpa [ev] using! hp
  have eq : Q.eval₂ ev n = 0 := by
    change (eval₂RingHom ev n) (quarticD _ _ _) = 0
    rw [map_quarticD]; simpa [ev] using! hq
  have specP : P.map σ = quartic (C h) 0 X := by
    change (mapRingHom σ) (quartic _ _ _) = _; rw [map_quartic]; simp [σ]
  have specQ : Q.map σ = quarticD (C h) 0 X := by
    change (mapRingHom σ) (quarticD _ _ _) = _; rw [map_quarticD]; simp [σ]
  have deg : P.natDegree ≤ 4 := by unfold P quartic; compute_degree!
  have deg0 : (P.map σ).natDegree = 4 := by
    rw [specP]; unfold quartic; simp; compute_degree!
  have deg' := deg.antisymm (deg0 ▸ (natDegree_map_le (p := P) (f := σ)))
  have cop : IsCoprime (P.map σ) (Q.map σ) := by
    rw [specP,specQ]
    apply (Polynomial.isCoprime_iff_aeval_ne_zero_of_isAlgClosed ℂ ℂ _ _).mpr
    intro a
    by_contra! hh'
    obtain ⟨p0,q0⟩ := hh'
    change (aeval a).toRingHom (quartic _ _ _) = 0 at p0
    change (aeval a).toRingHom (quarticD _ _ _) = 0 at q0
    rw [map_quartic] at p0
    rw [map_quarticD] at q0
    simp [quartic,quarticD] at p0 q0
    grobner
  obtain ⟨r,hr,er⟩ := QS.exists_relation_of_coprime_specialization P Q ev n ep eq σ
    (deg0.trans deg'.symm) (by omega) cop
  exact ht ⟨r,hr,er⟩

private theorem deriv_num {K : Type} [Field K] (d : Derivation ℤ K K) (n : ℕ) [n.AtLeastTwo] :
    d (ofNat(n) : K) = 0 := d.map_natCast n

private theorem differential_quartic {K : Type} [Field K] [CharZero K]
    (D : Derivation ℤ K K) (h x n a b c : K) (dh : D h = 0) (dx : D x = 6*(h-x^2))
    (dn : D n = n*(2*x-n)) (da : D a = 0) (db : D b = 0) (dc : D c = 0)
    (H : n^2-20*n*x = a*x^2+b*x+c) (hn : n ≠ 0) :
    quartic h x n = 0 ∧ quarticD h x n = 0 := by
  have e1 := congrArg D H
  simp only [map_zero,map_add,map_sub,D.leibniz,D.leibniz_pow,deriv_num,dx,dn,da,db,dc,
    smul_eq_mul,nsmul_eq_mul,Nat.cast_ofNat,Nat.reduceSub,pow_one,mul_zero,add_zero] at e1
  have e2 := congrArg D e1
  simp only [map_zero,map_add,map_sub,D.leibniz,D.leibniz_pow,deriv_num,dx,dn,dh,da,db,
    smul_eq_mul,nsmul_eq_mul,Nat.cast_ofNat,Nat.reduceSub,pow_one,mul_zero,add_zero] at e2
  have e3 := congrArg D e2
  simp only [map_zero,map_add,map_sub,D.leibniz,D.leibniz_pow,deriv_num,dx,dn,dh,da,db,
    smul_eq_mul,nsmul_eq_mul,Nat.cast_ofNat,Nat.reduceSub,pow_one,mul_zero,add_zero] at e3
  have prod : n*quartic h x n = 0 := by
    unfold quartic
    linear_combination -(e3+36*x*e2+(72*(h-x^2)+288*x^2)*e1)/4
  have h0 := (mul_eq_zero.mp prod).resolve_left hn
  refine ⟨h0,?_⟩
  have e := congrArg D h0
  simp only [quartic,map_zero,map_add,map_sub,D.leibniz,D.leibniz_pow,deriv_num,dx,dn,dh,
    smul_eq_mul,nsmul_eq_mul,Nat.cast_ofNat,Nat.reduceSub,pow_one,mul_zero,add_zero] at e
  unfold quarticD
  linear_combination e

/-- At amplitude four, differentiating C₃ removes its quadratic polynomial in
the centre. Specializing the resulting pair at x=0 rules out a nonzero normal. -/
public theorem four_amplitude_slope {K : Type} [Field K] [Algebra ℂ K] [CharZero K]
    (k : Constants ℂ) (j : Jet K) (m : WallMotion j)
    (hk : j.k = mapConstants (algebraMap ℂ K) k) (hh : k.hF ≠ 0)
    (ht : Transcendental ℂ j.x) (hb : j.b = 4) (hw : value j .w11 = 0)
    (hc : value j .c3 = 0) (domF : m.d j.k.omF = 0) (domG : m.d j.k.omG = 0)
    (dhFF : m.d j.k.hFF = 0) : 3*j.l = 4*j.x := by
  obtain ⟨hp,hp',_⟩ := m.half_jets (hb ▸ (by norm_num)) (hb ▸ deriv_num m.d 4)
  simp only [value,c3,w11,hb,hp,hp'] at hw hc
  let D := (6 : K) • m.d
  let n := 3*j.l-4*j.x
  have dn : D n = n*(2*j.x-n) := by
    simp only [D,n,Derivation.smul_apply,smul_eq_mul,map_sub,m.d.leibniz,deriv_num,m.dx,m.dl,
      smul_eq_mul,mul_zero,add_zero]
    linear_combination 2*hw
  have H : n^2-20*n*j.x = (12*j.k.omF)*j.x^2 + (24*j.k.hF*j.k.omG)*j.x +
      (12*j.k.hFF-36*j.k.hF) := by
    unfold n
    grobner
  by_contra hn
  have hz := differential_quartic D j.k.hF j.x n _ _ _ (by simp [D,m.dh]) (by simp [D,m.dx])
    dn (by simp [D,m.d.leibniz,deriv_num,domF]) (by simp [D,m.d.leibniz,deriv_num,domG,m.dh])
    (by simp [D,m.d.leibniz,deriv_num,dhFF,m.dh]) H (sub_ne_zero.mpr hn)
  rw [hk] at hz
  exact moving_quartic_impossible k.hF hh j.x n ht hz.1 hz.2

end QS.TStar.PolarFace
