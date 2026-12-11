module

public import QS.Data.RegularPolarFaces
public import Mathlib.RingTheory.Derivation.Basic
public import Mathlib.RingTheory.Ideal.Quotient.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Integral differential identities for the wall faces. They hold in a
commutative differential ring, including the quotient by the reciprocal spin. -/

public section
namespace QS.TStar.PolarFace

/-- If Ds is divisible by s, D acts on the whole principal-ideal quotient. -/
theorem quotient_motion {R : Type} [CommRing R] (D : Derivation ℤ R R) (s a : R)
    (h : D s = s*a) :
    let I := Ideal.span ({s} : Set R)
    let q := Ideal.Quotient.mk I
    ∃ d : Derivation ℤ (R ⧸ I) (R ⧸ I), ∀ v, d (q v) = q (D v) := by
  let I := Ideal.span ({s} : Set R)
  let q := Ideal.Quotient.mk I
  have hs : q s = 0 := Ideal.Quotient.eq_zero_iff_mem.mpr (Ideal.mem_span_singleton_self s)
  have hd (v : R) (hv : q v = 0) : q (D v) = 0 := by
    obtain ⟨u,rfl⟩ := Ideal.mem_span_singleton.mp (Ideal.Quotient.eq_zero_iff_mem.mp hv)
    rw [D.leibniz,h]
    simp [smul_eq_mul,map_add,map_mul,hs]
  let f := q.toIntAlgHom
  have surj : Function.Surjective f := Ideal.Quotient.mk_surjective
  exact ⟨Derivation.liftOfSurjective surj (d := D) hd,Derivation.liftOfSurjective_apply surj hd⟩

private theorem deriv_num {R : Type} [CommRing R] (D : Derivation ℤ R R) (n : ℕ) [n.AtLeastTwo] :
    D (ofNat(n) : R) = 0 := D.map_natCast n

-- The two quartic odd identities expand into sums of over a hundred monomials.
set_option maxHeartbeats 2500000 in
theorem all_faces_of_six {R : Type} [CommRing R] (D : Derivation ℤ R R) (j : Jet R)
    (db : D j.b = j.b*(2*j.p-j.l)) (dx : D j.x = j.k.hF-j.x^2)
    (dl : D j.l = j.dl) (dp : D j.p = j.dp) (du : D j.dl = j.ddl) (dv : D j.dp = j.ddp)
    (dh : D j.k.hF = 0) (dhh : D j.k.hFF = 0) (doF : D j.k.omF = 0) (doG : D j.k.omG = 0)
    (hc : c3 j = 0) (hw : w11 j = 0) (hm : w30 j = 0) (hn : w31 j = 0)
    (hf : h30 j = 0) (hg : h40 j = 0) (r : Row) : value j r = 0 := by
  have dc := congrArg D hc
  have dw := congrArg D hw
  have dm := congrArg D hm
  simp only [c3,w11,w30,map_zero,map_add,map_sub,map_neg,D.leibniz,D.leibniz_pow,deriv_num,
    db,dx,dl,dp,du,dv,dh,dhh,doF,doG,smul_eq_mul,nsmul_eq_mul,Nat.cast_ofNat,
    Nat.reduceSub,pow_one,mul_zero,add_zero] at dc dw dm
  cases r with
  | c3 => exact hc
  | w11 => exact hw
  | w30 => exact hm
  | w31 => exact hn
  | h30 => exact hf
  | h40 => exact hg
  | h31 =>
    unfold value h31
    unfold c3 at hc; unfold w11 at hw
    linear_combination (4*j.x-2*j.l-2*j.p)*hc + (2*j.x+j.p)*hw + dw
  | h32 =>
    unfold value h32
    unfold c3 at hc; unfold w11 at hw
    linear_combination -hc-2*hw
  | h33 =>
    unfold value h33
    unfold w11 at hw
    linear_combination (2*j.x-2*j.l-j.p)*hw-dw
  | h41 =>
    unfold value h41
    unfold c3 at hc; unfold w11 at hw; unfold w30 at hm; unfold w31 at hn; unfold h30 at hf
    linear_combination (-24*j.x+8*j.l+j.b*(2*j.x-4*j.l+8*j.p))*hc - 4*dc +
      (-28*j.x+4*j.l-8*j.p-8*j.k.hF*j.k.omG-8*j.k.omF*j.x+j.b*(3*j.x+j.l+5*j.p))*hw +
      (-8+3*j.b)*dw + (3*j.x+j.p)*hm + dm + (2*j.x-j.l-j.p)*hf + hn
  | h42 =>
    unfold value h42
    unfold c3 at hc; unfold w11 at hw; unfold w30 at hm; unfold h30 at hf
    linear_combination (-8+2*j.b)*hc + (40-6*j.b)*hw - 4*hm - hf
  | h43 =>
    unfold value h43
    unfold c3 at hc; unfold w11 at hw; unfold w30 at hm; unfold w31 at hn
    linear_combination j.b*(-12*j.x+5*j.l+9*j.p)*hc +
      (-32*j.x+24*j.l+8*j.p+8*j.k.hF*j.k.omG+8*j.k.omF*j.x+j.b*(-3*j.x-5*j.l-j.p))*hw +
      (8-5*j.b)*dw + (j.x-2*j.l-j.p)*hm - dm - 3*hn
  | h44 =>
    unfold value h44
    unfold c3 at hc; unfold w11 at hw
    linear_combination hc+4*hw

end QS.TStar.PolarFace
